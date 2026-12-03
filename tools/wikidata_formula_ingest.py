# -*- coding: utf-8 -*-
"""Ingest Wikidata defining formulas (P2534) into inbox/ — never into SSOT directly."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from codex_knowledge import INBOX, ROOT, load_equations

WD_SPARQL = "https://query.wikidata.org/sparql"
WD_API = "https://www.wikidata.org/w/api.php"
USER_AGENT = "CodexKnowledgeBot/0.1 (engineering learning SSOT; local ingest)"

# Pilot set: harness-adjacent + core math. Labels are hints only.
# QIDs verified against Wikidata English labels (do not guess numeric ids).
PILOT_QIDS: list[dict[str, str]] = [
    {"qid": "Q1142285", "slug": "darcy-weisbach", "domain": "Mechanical",
     "candidate": "eq.fluids.darcy_weisbach_pressure"},
    {"qid": "Q178932", "slug": "reynolds-number", "domain": "Mechanical",
     "candidate": "eq.fluids.reynolds_number_pipe"},
    {"qid": "Q41591", "slug": "ohms-law", "domain": "Electrical",
     "candidate": "eq.elec.ohms_law"},
    {"qid": "Q12016821", "slug": "fourier-law", "domain": "Chemical",
     "candidate": "eq.heat.fourier_law"},
    {"qid": "Q181328", "slug": "bernoulli-equation", "domain": "Mechanical",
     "candidate": "eq.fluids.bernoulli"},
    {"qid": "Q217219", "slug": "continuity-equation", "domain": "Mechanical",
     "candidate": "eq.fluids.continuity"},
    {"qid": "Q191785", "slug": "ideal-gas-law", "domain": "Chemical",
     "candidate": "eq.thermo.ideal_gas"},
    {"qid": "Q2397319", "slug": "newtons-second-law", "domain": "Mechanical",
     "candidate": "eq.mech.newtons_second"},
    {"qid": "Q574576", "slug": "exponential-decay", "domain": "Nuclear",
     "candidate": "eq.nuclear.exponential_decay"},
    {"qid": "Q35875", "slug": "mass-energy", "domain": "Nuclear",
     "candidate": "eq.nuclear.mass_energy"},
    {"qid": "Q46276", "slug": "kinetic-energy", "domain": "Mechanical",
     "candidate": "eq.mech.kinetic_energy"},
    {"qid": "Q187672", "slug": "kirchhoff-laws", "domain": "Electrical",
     "candidate": "eq.elec.kirchhoff_current"},
]


def _http_get_json(url: str, params: dict[str, str], pause_s: float) -> dict[str, Any]:
    qs = urllib.parse.urlencode(params)
    req = urllib.request.Request(
        f"{url}?{qs}",
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    last_err: Exception | None = None
    for attempt in range(5):
        time.sleep(pause_s * (1.5**attempt))
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code != 429:
                raise
    assert last_err is not None
    raise last_err


def sparql_select(query: str, pause_s: float) -> list[dict[str, Any]]:
    data = _http_get_json(
        WD_SPARQL,
        {"query": query, "format": "json"},
        pause_s,
    )
    return list(data.get("results", {}).get("bindings") or [])


def fetch_entity(qid: str, pause_s: float) -> dict[str, Any]:
    data = _http_get_json(
        WD_API,
        {
            "action": "wbgetentities",
            "ids": qid,
            "props": "labels|descriptions|claims|sitelinks",
            "languages": "en",
            "format": "json",
        },
        pause_s,
    )
    ents = data.get("entities") or {}
    ent = ents.get(qid)
    if not ent or ent.get("missing"):
        raise ValueError(f"Wikidata item not found: {qid}")
    return ent


def _claim_mainsnak_values(claims: dict[str, Any], prop: str) -> list[Any]:
    out: list[Any] = []
    for claim in claims.get(prop) or []:
        snak = claim.get("mainsnak") or {}
        if snak.get("snaktype") != "value":
            continue
        out.append(snak.get("datavalue", {}).get("value"))
    return out


def extract_defining_formula(ent: dict[str, Any]) -> str | None:
    claims = ent.get("claims") or {}
    vals = _claim_mainsnak_values(claims, "P2534")
    for v in vals:
        if isinstance(v, str) and v.strip():
            return v.strip()
        if isinstance(v, dict) and v.get("text"):
            return str(v["text"]).strip()
    return None


def extract_parts(ent: dict[str, Any]) -> list[dict[str, str]]:
    """Best-effort identifiers from P527 (has part) — labels fetched lazily later."""
    claims = ent.get("claims") or {}
    parts: list[dict[str, str]] = []
    for claim in claims.get("P527") or []:
        snak = claim.get("mainsnak") or {}
        dv = (snak.get("datavalue") or {}).get("value") or {}
        if not isinstance(dv, dict):
            continue
        pid = dv.get("id")
        if not pid:
            continue
        # quantity symbol P416 on qualifiers if present
        symbol = ""
        for qprop, qlist in (claim.get("qualifiers") or {}).items():
            if qprop != "P416":
                continue
            for q in qlist:
                qv = (q.get("datavalue") or {}).get("value")
                if isinstance(qv, str):
                    symbol = qv
                elif isinstance(qv, dict) and qv.get("text"):
                    symbol = str(qv["text"])
        parts.append({"qid": pid, "symbol": symbol, "meaning": "", "si_unit": ""})
    return parts


def label_en(ent: dict[str, Any]) -> str:
    labs = ent.get("labels") or {}
    if "en" in labs:
        return labs["en"].get("value") or ent.get("id", "")
    return ent.get("id", "")


def desc_en(ent: dict[str, Any]) -> str:
    d = ent.get("descriptions") or {}
    if "en" in d:
        return d["en"].get("value") or ""
    return ""


def slugify(s: str) -> str:
    s = s.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")[:60] or "wikidata"


def existing_qids_in_equations() -> dict[str, str]:
    out: dict[str, str] = {}
    for eid, eq in load_equations().items():
        q = eq.get("wikidata_qid")
        if q:
            out[str(q)] = eid
    return out


def existing_qids_in_inbox() -> set[str]:
    found: set[str] = set()
    if not INBOX.exists():
        return found
    for meta_path in INBOX.glob("*/META.yaml"):
        try:
            meta = yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
        except Exception:
            continue
        q = meta.get("wikidata_qid")
        if q:
            found.add(str(q))
        for x in meta.get("wikidata_qids") or []:
            found.add(str(x))
    return found


def query_hash_for(qids: list[str]) -> str:
    raw = ",".join(sorted(qids)).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


def write_inbox_batch(
    *,
    qid: str,
    slug: str,
    title: str,
    domain: str,
    formula: str | None,
    description: str,
    parts: list[dict[str, str]],
    candidate: str,
    existing_eq: str | None,
    qhash: str,
    retrieved_at: str,
) -> Path:
    day = date.today().isoformat()
    folder = INBOX / f"{day}-wikidata-{slug}"
    n = 1
    while folder.exists():
        n += 1
        folder = INBOX / f"{day}-wikidata-{slug}-{n}"
    folder.mkdir(parents=True)
    (folder / "ASSETS").mkdir()

    url = f"https://www.wikidata.org/wiki/{qid}"
    candidate_ids = []
    if candidate:
        candidate_ids.append(candidate)
    if existing_eq and existing_eq not in candidate_ids:
        candidate_ids.append(existing_eq)

    meta = {
        "title": title,
        "slug": f"wikidata-{slug}",
        "created": day,
        "status": "triaged",
        "ingested_by": "wikidata_formula_ingest",
        "primary_url": url,
        "wikidata_qid": qid,
        "domains": [domain] if domain else [],
        "methodologies": [],
        "candidate_equation_ids": candidate_ids,
        "existing_equation_hits": [existing_eq] if existing_eq else [],
        "license_notes": "Wikidata CC0; store formula metadata + attribution only (no Wikipedia prose dump).",
        "summary": description,
        "sources": {
            "wikidata": {
                "defining_formula": formula,
                "retrieved_at": retrieved_at,
                "query_hash": qhash,
            }
        },
    }
    (folder / "META.yaml").write_text(
        yaml.safe_dump(meta, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )

    parts_lines = []
    if parts:
        for p in parts:
            parts_lines.append(
                f"- part `{p['qid']}` symbol=`{p.get('symbol') or '?'}` "
                f"(fill meaning/si_unit on promote)"
            )
    else:
        parts_lines.append("- (no P527 parts on item; fill symbols manually on promote)")

    formula_block = formula or "(P2534 missing — skip promote or supply latex manually)"
    raw = (
        f"# {title}\n\n"
        f"Wikidata item: `{qid}`  \n"
        f"Retrieved: `{retrieved_at}`  \n"
        f"Query hash: `{qhash}`\n\n"
        "## Defining formula (P2534 snapshot)\n\n"
        f"```latex\n{formula_block}\n```\n\n"
        "## Description\n\n"
        f"{description or '(none)'}\n\n"
        "## Identifier parts (P527)\n\n"
        + "\n".join(parts_lines)
        + "\n\n"
        "## Notes for incorporate\n\n"
        "- Codex `latex` SSOT may edit this snapshot; keep Wikidata text under `sources.wikidata`.\n"
        "- Do **not** set `lifecycle.status: canonical` from scaffold alone.\n"
        "- Link `harness_tools` only when imports/harness-equations.json matches.\n"
    )
    (folder / "RAW.md").write_text(raw, encoding="utf-8")
    (folder / "LINKS.md").write_text(
        f"# Links\n\n"
        f"- Wikidata: {url}\n"
        f"- SPARQL UI: https://query.wikidata.org/\n",
        encoding="utf-8",
    )
    (folder / "PROMOTE.md").write_text(
        "# Promote plan\n\n"
        "Fill during Workflow 02 (Wikidata formula path).\n\n"
        f"## Candidate equation\n\n- `{candidate or '(assign eq.* id)'}`\n\n"
        f"## Existing hit\n\n- `{existing_eq or '(none)'}`\n",
        encoding="utf-8",
    )
    return folder


def discover_via_sparql(limit: int, pause_s: float) -> list[str]:
    """Sample items that have a defining formula and an English Wikipedia sitelink."""
    query = f"""
    SELECT ?item WHERE {{
      ?item wdt:P2534 ?formula .
      ?article schema:about ?item ;
               schema:isPartOf <https://en.wikipedia.org/> .
    }}
    LIMIT {int(limit)}
    """
    rows = sparql_select(query, pause_s)
    qids: list[str] = []
    for row in rows:
        uri = (row.get("item") or {}).get("value") or ""
        m = re.search(r"(Q[0-9]+)$", uri)
        if m:
            qids.append(m.group(1))
    return qids


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Fetch Wikidata P2534 formulas into inbox/ (not knowledge/)"
    )
    ap.add_argument(
        "--pilot",
        action="store_true",
        help="Ingest the curated pilot QID list (recommended)",
    )
    ap.add_argument(
        "--sparql-sample",
        type=int,
        default=0,
        metavar="N",
        help="Also discover up to N items via SPARQL (rate-limited)",
    )
    ap.add_argument("--qid", action="append", default=[], help="Extra QID(s) to ingest")
    ap.add_argument("--pause", type=float, default=0.4, help="Seconds between HTTP calls")
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="Fetch and print, do not write inbox batches",
    )
    args = ap.parse_args()

    jobs: list[dict[str, str]] = []
    seen: set[str] = set()

    if args.pilot:
        for job in PILOT_QIDS:
            q = job["qid"]
            if q in seen:
                continue
            seen.add(q)
            jobs.append(dict(job))

    for q in args.qid:
        if q not in seen:
            seen.add(q)
            jobs.append({"qid": q, "slug": slugify(q), "domain": "General", "candidate": ""})

    if args.sparql_sample > 0:
        for q in discover_via_sparql(args.sparql_sample, args.pause):
            if q not in seen:
                seen.add(q)
                jobs.append(
                    {"qid": q, "slug": slugify(q), "domain": "General", "candidate": ""}
                )

    if not jobs:
        raise SystemExit("Nothing to ingest — pass --pilot and/or --qid / --sparql-sample")

    eq_qids = existing_qids_in_equations()
    inbox_qids = existing_qids_in_inbox()
    qhash = query_hash_for([j["qid"] for j in jobs])
    retrieved_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    written = 0
    skipped = 0
    for job in jobs:
        qid = job["qid"]
        if qid in inbox_qids:
            print(f"SKIP {qid}: already in inbox")
            skipped += 1
            continue
        try:
            ent = fetch_entity(qid, args.pause)
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError, TimeoutError) as e:
            print(f"ERROR {qid}: {e}")
            continue
        title = label_en(ent)
        formula = extract_defining_formula(ent)
        parts = extract_parts(ent)
        description = desc_en(ent)
        slug = job.get("slug") or slugify(title)
        existing = eq_qids.get(qid)
        print(
            f"{qid} {title!r} formula={'yes' if formula else 'NO'} "
            f"parts={len(parts)} existing_eq={existing or '-'}"
        )
        if args.dry_run:
            continue
        folder = write_inbox_batch(
            qid=qid,
            slug=slug,
            title=title,
            domain=job.get("domain") or "General",
            formula=formula,
            description=description,
            parts=parts,
            candidate=job.get("candidate") or "",
            existing_eq=existing,
            qhash=qhash,
            retrieved_at=retrieved_at,
        )
        print(f"  -> {folder.relative_to(ROOT)}")
        written += 1
        inbox_qids.add(qid)

    print(f"done written={written} skipped={skipped} queried={len(jobs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
