# Inbox — raw knowledge staging

Agents **ingest** raw material here. Nothing in `inbox/` is authoritative until an **incorporate** pass promotes it into `knowledge/` and `content/`.

## Layout

```text
inbox/
  <YYYY-MM-DD>-<slug>/
    META.yaml      # provenance, status, suggested facets
    RAW.md         # captured text / notes / excerpts
    LINKS.md       # URLs visited (optional)
    ASSETS/        # images, PDFs (optional)
    PROMOTE.md     # filled during incorporate (equation/topic plan)
```

## Status lifecycle

| Status | Meaning |
|---|---|
| `raw` | Dropped by research agent; not reviewed |
| `triaged` | Human/agent skimmed; keep or reject decided |
| `ready` | PROMOTE.md filled; ready to write knowledge files |
| `incorporated` | Promoted into `knowledge/` + `content/`; folder may be archived |
| `rejected` | Not useful; keep for audit or delete |

## Commands

```powershell
cd C:\code\codex\tools
$py = "C:\code\engineering-harness\.venv\Scripts\python.exe"
& $py inbox_init.py --slug reynolds-history --title "Reynolds number historical notes" --url "https://en.wikipedia.org/wiki/Reynolds_number"
# agent fills RAW.md ...
& $py incorporate_scaffold.py ../inbox/2026-12-03-reynolds-history
# agent edits drafted knowledge files, then:
& $py build_knowledge.py
& $py validate_knowledge.py
```

See `docs/workflows/01-ingest-raw.md` and `02-incorporate-knowledge.md`.
