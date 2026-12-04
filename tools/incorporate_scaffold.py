# -*- coding: utf-8 -*-
"""Scaffold citation/equation drafts from an inbox batch (does not auto-merge)."""
from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path
from typing import Any

import yaml

from codex_knowledge import KNOWLEDGE, load_citations, load_equations, load_harness_import

ROOT = Path(__file__).resolve().parents[1]


def _slug_from_url(url: str) -> str:
    host = re.sub(r"^https?://(www\.)?", "", url.strip())
    host = host.split("/")[0].replace(".", "-")
    return re.sub(r"[^a-z0-9-]+", "-", host.lower())[:40]


def _extract_latex_from_raw(raw_text: str) -> str | None:
    m = re.search(r"```latex\s*\n(.*?)```", raw_text, re.DOTALL | re.IGNORECASE)
    if not m:
        return None
    body = m.group(1).strip()
    if not body or "P2534 missing" in body or body.startswith("("):
        return None
    return body


def _parse_parts_from_raw(raw_text: str) -> list[dict[str, str]]:
    parts: list[dict[str, str]] = []
    for line in raw_text.splitlines():
        m = re.search(
            r"part `([^`]+)`\s+symbol=`([^`]*)`",
            line,
        )
        if not m:
            continue
        sym = m.group(2).strip() or "?"
        parts.append(
            {
                "symbol": sym,
                "meaning": f"Wikidata part {m.group(1)} (review)",
                "si_unit": "",
            }
        )
    return parts


def _harness_tool_names() -> set[str]:
    harness = load_harness_import()
    if not harness:
        return set()
    return {t["name"] for t in harness.get("tools", []) if "name" in t}


def _suggest_harness_tools(blob: str, tools: set[str]) -> list[str]:
    """Only return tools that exist in the import snapshot and match keywords."""
    blob_l = blob.lower()
    keywords = {
        "calculate_pressure_loss": ["darcy", "weisbach", "pressure loss", "friction loss"],
        "reynolds_number": ["reynolds"],
        "fourier_heat_flux": ["fourier", "conduction", "heat flux"],
        "ideal_gas": ["ideal gas"],
        "bernoulli": ["bernoulli"],
    }
    hits: list[str] = []
    for tool, keys in keywords.items():
        if tool not in tools:
            continue
        if any(k in blob_l for k in keys):
            hits.append(tool)
    # Also allow explicit META.harness_tools candidates if present in snapshot
    return hits

def _existing_equation_hits(
    meta: dict[str, Any], equations: dict[str, dict[str, Any]], blob: str
) -> list[str]:
    """Return stable-identifier matches before advisory name-overlap matches."""
    hits: list[str] = []
    for eid in meta.get("candidate_equation_ids") or []:
        if eid in equations and eid not in hits:
            hits.append(eid)

    qid = meta.get("wikidata_qid")
    if qid:
        for eid, eq in equations.items():
            if eq.get("wikidata_qid") == qid and eid not in hits:
                hits.append(eid)

    for eid, eq in equations.items():
        tokens = re.findall(r"[a-z0-9]+", (eq.get("name") or "").lower())
        if (
            tokens
            and sum(1 for token in tokens if token in blob) >= max(1, len(tokens) // 2)
            and eid not in hits
        ):
            hits.append(eid)
    return hits




def _domain_token(domain: str) -> str:
    mapping = {
        "Mathematics": "math",
        "Coding": "coding",
        "Mechanical": "mech",
        "Electrical": "elec",
        "Chemical": "chem",
        "Nuclear": "nuclear",
        "Civil": "civil",
        "Controls": "controls",
        "Mechatronics": "mechatronics",
        "Robotics": "robotics",
        "Environmental": "env",
        "Energy": "energy",
        "Safety": "safety",
        "Manufacturing": "mfg",
        "Reliability": "reliability",
        "Petrochemical": "petro",
        "Computational": "comp",
        "Aerospace": "aero",
        "Materials": "materials",
        "Systems": "systems",
        "Biomedical": "biomed",
        "Automotive": "auto",
        "Data Centers": "datacenter",
        "General": "gen",
    }
    return mapping.get(domain, "gen")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("batch", type=Path, help="path to inbox/<batch> folder")
    args = ap.parse_args()
    batch = args.batch
    if not batch.is_absolute():
        batch = (Path.cwd() / batch).resolve()
    meta_path = batch / "META.yaml"
    if not meta_path.exists():
        raise SystemExit(f"missing {meta_path}")

    meta = yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
    equations = load_equations()
    citations = load_citations()
    harness_tools = _harness_tool_names()
    raw_text = (batch / "RAW.md").read_text(encoding="utf-8") if (batch / "RAW.md").exists() else ""

    blob = " ".join(
        [
            str(meta.get("title") or ""),
            str(meta.get("summary") or ""),
            " ".join(meta.get("candidate_equation_ids") or []),
            raw_text[:2000],
        ]
    ).lower()
    hits = _existing_equation_hits(meta, equations, blob)

    meta["existing_equation_hits"] = hits
    if meta.get("status") == "raw":
        meta["status"] = "ready"
    meta_path.write_text(yaml.safe_dump(meta, sort_keys=False, allow_unicode=True), encoding="utf-8")

    drafts = batch / "drafts"
    drafts.mkdir(exist_ok=True)

    url = meta.get("primary_url") or ""
    qid = meta.get("wikidata_qid")
    cite_id = None
    if qid:
        cite_id = f"cite.wikidata-{meta.get('slug', 'item').removeprefix('wikidata-')}"
        # reuse citation with same QID or URL
        for cid, c in citations.items():
            if c.get("wikidata_qid") == qid or c.get("url") == url:
                cite_id = cid
                break
        else:
            cite_path = drafts / f"{cite_id}.yaml"
            cite_doc = {
                "id": cite_id,
                "title": f"Wikidata — {meta.get('title') or qid} ({qid})",
                "url": url or f"https://www.wikidata.org/wiki/{qid}",
                "kind": "wikidata",
                "wikidata_qid": qid,
                "note": f"Drafted from inbox/{batch.name}; P2534 provenance only.",
            }
            cite_path.write_text(
                yaml.safe_dump(cite_doc, sort_keys=False, allow_unicode=True),
                encoding="utf-8",
            )
            print(f"draft citation {cite_path.relative_to(ROOT)}")
    elif url:
        for cid, c in citations.items():
            if c.get("url") == url:
                cite_id = cid
                break
        if not cite_id:
            cite_id = f"cite.{_slug_from_url(url)}-{meta.get('slug', 'src')}"
            cite_path = drafts / f"{cite_id}.yaml"
            cite_doc = {
                "id": cite_id,
                "title": meta.get("title") or cite_id,
                "url": url,
                "kind": "other",
                "note": f"Drafted from inbox/{batch.name}",
            }
            cite_path.write_text(
                yaml.safe_dump(cite_doc, sort_keys=False, allow_unicode=True),
                encoding="utf-8",
            )
            print(f"draft citation {cite_path.relative_to(ROOT)}")

    # Wikidata / formula draft equation (never auto-canonical)
    draft_eq_id = None
    latex = _extract_latex_from_raw(raw_text)
    wd_snap = ((meta.get("sources") or {}).get("wikidata") or {})
    if not latex:
        latex = wd_snap.get("defining_formula")
    candidates = [c for c in (meta.get("candidate_equation_ids") or []) if c]
    if hits:
        draft_eq_id = hits[0]
        print(f"reuse existing equation {draft_eq_id} — no new eq draft written")
    elif latex and (qid or candidates):
        draft_eq_id = candidates[0] if candidates else None
        if not draft_eq_id:
            domains = meta.get("domains") or ["General"]
            domain = domains[0] if domains else "General"
            slug = re.sub(r"[^a-z0-9]+", "_", (meta.get("slug") or "formula").lower()).strip("_")
            draft_eq_id = f"eq.{_domain_token(str(domain))}.{slug[:40]}"
        symbols = _parse_parts_from_raw(raw_text)
        suggested_tools = _suggest_harness_tools(blob, harness_tools)
        eq_doc: dict[str, Any] = {
            "id": draft_eq_id,
            "name": meta.get("title") or draft_eq_id,
            "domain": (meta.get("domains") or ["General"])[0],
            "blurb": meta.get("summary") or "",
            "latex": latex,
            "symbols": symbols,
            "assumptions": [],
            "methodologies": list(meta.get("methodologies") or []),
            "harness_tools": suggested_tools,
            "citations": [cite_id] if cite_id else [],
            "related_topics": [],
            "canonical": True,
            "lifecycle": {
                "status": "draft",
                "reviewed_at": "",
                "review_notes": (
                    "Scaffold only — review latex/symbols before setting "
                    "lifecycle.status to reviewed|canonical."
                ),
            },
        }
        if qid:
            eq_doc["wikidata_qid"] = qid
            eq_doc["sources"] = {
                "wikidata": {
                    "defining_formula": wd_snap.get("defining_formula") or latex,
                    "retrieved_at": wd_snap.get("retrieved_at") or date.today().isoformat(),
                    "query_hash": wd_snap.get("query_hash") or "",
                }
            }
        eq_path = drafts / f"{draft_eq_id}.yaml"
        eq_path.write_text(
            yaml.safe_dump(eq_doc, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
        )
        print(f"draft equation {eq_path.relative_to(ROOT)} (lifecycle=draft)")
        if suggested_tools:
            print("harness_tools matched:", ", ".join(suggested_tools))
        else:
            print("harness_tools: (none matched import snapshot)")

    promote = batch / "PROMOTE.md"
    lines = [
        f"# Promote plan — {meta.get('title')}\n",
        f"Batch: `{batch.name}`  \n",
        f"Status: `{meta.get('status')}`\n",
    ]
    if qid:
        lines += [
            "\n## Wikidata mapping rules\n",
            f"- QID: `{qid}`\n",
            "- Accept or **edit** latex before promoting (Wikidata quality varies).\n",
            "- Keep P2534 text under `sources.wikidata`; Codex `latex` is SSOT.\n",
            "- Scaffold sets `lifecycle.status: draft` only — never auto-`canonical`.\n",
            "- Link `harness_tools` only when present in `imports/harness-equations.json`.\n",
            "- Create a thin topic stub only if no existing `related_topics` target.\n",
        ]
    lines += [
        "\n## Existing equation hits (reuse these; do not duplicate)\n",
    ]
    if hits:
        lines += [f"- `{h}`\n" for h in hits]
    else:
        lines.append("- (none found — confirm with search before creating new)\n")
    lines += [
        "\n## Draft citation\n",
        f"- `{cite_id}`\n" if cite_id else "- (no primary_url / QID)\n",
        "\n## Draft equation\n",
        f"- `{draft_eq_id}` in `drafts/`\n" if draft_eq_id and not hits else (
            f"- reuse `{hits[0]}`\n" if hits else "- (no latex / candidate)\n"
        ),
        "\n## Actions\n",
        "1. Copy accepted drafts from `drafts/` into `knowledge/citations/` or `knowledge/equations/`.\n",
        "2. Set `lifecycle.status` to `reviewed` or `canonical` only after human/agent review.\n",
        "3. Update `content/topics/*.md` with `equations`, `methodologies`, `citations`.\n",
        "4. Run `build_knowledge.py` + `validate_knowledge.py`.\n",
        "5. Set META.status to `incorporated`.\n",
    ]
    promote.write_text("".join(lines), encoding="utf-8")
    print(f"updated {promote.relative_to(ROOT)}")
    if hits:
        print("SSOT hits:", ", ".join(hits))
    else:
        print("No existing equation hits — create at most one new eq.* if needed")


if __name__ == "__main__":
    main()
