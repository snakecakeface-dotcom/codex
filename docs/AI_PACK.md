# AI pack layout (read-only)

Codex exposes a **file-based knowledge pack** under `knowledge/dist/` for assistants and future MCP resources. No MCP server is required to consume it.

## Resources (logical)

| Resource URI (suggested) | Path | Notes |
|---|---|---|
| `codex://pack/manifest` | `knowledge/dist/pack_manifest.json` | Version, counts, retrieval guidance |
| `codex://pack/index` | `knowledge/dist/index.json` | Same generation metadata |
| `codex://equations` | `knowledge/dist/equations.jsonl` | One JSON object per line |
| `codex://topics` | `knowledge/dist/topics.jsonl` | Topic graph and authored Markdown body |
| `codex://citations` | `knowledge/dist/citations.jsonl` | Citations |
| `codex://concepts` | `knowledge/dist/concepts.jsonl` | Concepts |
| `codex://matrix` | `knowledge/dist/matrix.json` | Discipline × methodology |
| `codex://llms` | `llms.txt` | Human/agent index |

## Tools (suggested, if wrapping MCP later)

- `lookup_equation(id)` — load one `eq.*` from equations.jsonl / YAML SSOT
- `lookup_topic(id)` — topic front-matter record
- `search_pack(query)` — keyword baseline (see `tools/eval_retrieval.py`)
- `list_matrix(domain?, methodology?)` — filter matrix cells

Implementations must remain **read-only** on Codex knowledge; harness dispatch stays outside this pack.

## Rebuild

```powershell
cd C:\code\codex\tools
C:\code\engineering-harness\.venv\Scripts\python.exe build_knowledge.py
C:\code\engineering-harness\.venv\Scripts\python.exe validate_knowledge.py
```
