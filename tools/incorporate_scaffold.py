# -*- coding: utf-8 -*-
"""Scaffold citation/equation drafts from an inbox batch (does not auto-merge)."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

from codex_knowledge import KNOWLEDGE, load_citations, load_equations

ROOT = Path(__file__).resolve().parents[1]


def _slug_from_url(url: str) -> str:
    host = re.sub(r"^https?://(www\.)?", "", url.strip())
    host = host.split("/")[0].replace(".", "-")
    return re.sub(r"[^a-z0-9-]+", "-", host.lower())[:40]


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

    # Detect possible existing equations by name overlap with title/summary
    blob = " ".join(
        [
            str(meta.get("title") or ""),
            str(meta.get("summary") or ""),
            " ".join(meta.get("candidate_equation_ids") or []),
        ]
    ).lower()
    hits = []
    for eid, eq in equations.items():
        tokens = re.findall(r"[a-z0-9]+", (eq.get("name") or "").lower())
        if tokens and sum(1 for t in tokens if t in blob) >= max(1, len(tokens) // 2):
            hits.append(eid)
    for eid in meta.get("candidate_equation_ids") or []:
        if eid in equations and eid not in hits:
            hits.append(eid)

    meta["existing_equation_hits"] = hits
    if meta.get("status") == "raw":
        meta["status"] = "ready"
    meta_path.write_text(yaml.safe_dump(meta, sort_keys=False, allow_unicode=True), encoding="utf-8")

    drafts = batch / "drafts"
    drafts.mkdir(exist_ok=True)

    url = meta.get("primary_url") or ""
    cite_id = None
    if url:
        # reuse citation with same URL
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

    promote = batch / "PROMOTE.md"
    lines = [
        f"# Promote plan — {meta.get('title')}\n",
        f"Batch: `{batch.name}`  \n",
        f"Status: `{meta.get('status')}`\n",
        "## Existing equation hits (reuse these; do not duplicate)\n",
    ]
    if hits:
        lines += [f"- `{h}`\n" for h in hits]
    else:
        lines.append("- (none found — confirm with search before creating new)\n")
    lines += [
        "\n## Draft citation\n",
        f"- `{cite_id}`\n" if cite_id else "- (no primary_url)\n",
        "\n## Actions\n",
        "1. Copy accepted drafts from `drafts/` into `knowledge/citations/` or `knowledge/equations/`.\n",
        "2. Update `content/topics/*.md` with `equations`, `methodologies`, `citations`.\n",
        "3. Run `build_knowledge.py` + `validate_knowledge.py`.\n",
        "4. Set META.status to `incorporated`.\n",
    ]
    promote.write_text("".join(lines), encoding="utf-8")
    print(f"updated {promote.relative_to(ROOT)}")
    if hits:
        print("SSOT hits:", ", ".join(hits))
    else:
        print("No existing equation hits — create at most one new eq.* if needed")


if __name__ == "__main__":
    main()
