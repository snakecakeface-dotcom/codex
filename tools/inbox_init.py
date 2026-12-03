# -*- coding: utf-8 -*-
"""Create a new inbox batch for raw knowledge ingest."""
from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / "inbox"


def slugify(s: str) -> str:
    s = s.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")[:60] or "batch"


def main() -> None:
    ap = argparse.ArgumentParser(description="Initialize an inbox ingest batch")
    ap.add_argument("--slug", required=True, help="short slug, e.g. churchill-friction")
    ap.add_argument("--title", required=True)
    ap.add_argument("--url", default="", help="primary source URL if known")
    ap.add_argument("--agent", default="agent", help="who is ingesting")
    args = ap.parse_args()

    day = date.today().isoformat()
    slug = slugify(args.slug)
    folder = INBOX / f"{day}-{slug}"
    if folder.exists():
        raise SystemExit(f"already exists: {folder}")

    folder.mkdir(parents=True)
    (folder / "ASSETS").mkdir()

    meta = {
        "title": args.title,
        "slug": slug,
        "created": day,
        "status": "raw",
        "ingested_by": args.agent,
        "primary_url": args.url or None,
        "domains": [],
        "methodologies": [],
        "candidate_equation_ids": [],
        "existing_equation_hits": [],
        "license_notes": "",
        "summary": "",
    }
    (folder / "META.yaml").write_text(
        yaml.safe_dump(meta, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    (folder / "RAW.md").write_text(
        f"# {args.title}\n\n"
        "## Excerpts\n\n"
        "> Paste quoted excerpts here with source markers.\n\n"
        "## Paraphrase / notes\n\n"
        "- \n",
        encoding="utf-8",
    )
    links = f"# Links\n\n- {args.url}\n" if args.url else "# Links\n\n- \n"
    (folder / "LINKS.md").write_text(links, encoding="utf-8")
    (folder / "PROMOTE.md").write_text(
        "# Promote plan\n\n"
        "Fill during Workflow 02 (incorporate).\n\n"
        "## Citations to create\n\n- \n\n"
        "## Equations\n\n"
        "- [ ] Reuse existing `eq.*`: \n"
        "- [ ] Create new `eq.*`: \n\n"
        "## Topics to update\n\n- \n\n"
        "## Methodologies\n\n- \n",
        encoding="utf-8",
    )
    print(f"created {folder.relative_to(ROOT)}")
    print("Next: fill RAW.md / LINKS.md, set META.status to triaged|ready")


if __name__ == "__main__":
    main()
