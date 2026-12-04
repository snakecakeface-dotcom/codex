# AI pack layout (read-only)

Codex exposes a **file-based knowledge pack** under `knowledge/dist/` and a **read-only HTTP API** for assistants. Harness arithmetic stays outside this service.

## File resources (logical MCP URIs)

| Resource URI | Path | Notes |
|---|---|---|
| `codex://pack/manifest` | `knowledge/dist/pack_manifest.json` | Version, counts, retrieval guidance |
| `codex://pack/index` | `knowledge/dist/index.json` | Same generation metadata |
| `codex://equations` | `knowledge/dist/equations.jsonl` | One JSON object per line |
| `codex://topics` | `knowledge/dist/topics.jsonl` | Topic graph |
| `codex://citations` | `knowledge/dist/citations.jsonl` | Citations |
| `codex://concepts` | `knowledge/dist/concepts.jsonl` | Concepts |
| `codex://matrix` | `knowledge/dist/matrix.json` | Discipline × methodology |
| `codex://llms` | `llms.txt` | Human/agent index |

## HTTP API (implemented)

```powershell
cd C:\code\codex\tools
C:\code\engineering-harness\.venv\Scripts\python.exe pack_server.py --port 8787
```

| Method | Path | Purpose |
|---|---|---|
| GET | `/v1/health` | Counts + read_only flag |
| GET | `/v1/manifest` | Pack manifest |
| GET | `/v1/equations/{id}` | `lookup_equation` |
| GET | `/v1/topics/{id}` | `lookup_topic` |
| GET | `/v1/concepts/{id}` | Concept lookup |
| GET | `/v1/search?q=&kinds=&k=` | `search_pack` |
| GET | `/v1/matrix?domain=&methodology=` | `list_matrix` |
| GET | `/v1/harness_tools/{eq_id}` | `resolve_harness_tools` |
| GET | `/v1/agent/skeleton?q=` | Retrieve → cite eq id → harness tool names |

Shared library: `tools/pack_service.py`.

## MCP tool mapping

When wrapping this pack as MCP, expose the same operations as tools (all read-only):

| MCP tool | HTTP |
|---|---|
| `lookup_equation` | `GET /v1/equations/{id}` |
| `lookup_topic` | `GET /v1/topics/{id}` |
| `search_pack` | `GET /v1/search?q=` |
| `list_matrix` | `GET /v1/matrix?...` |
| `resolve_harness_tools` | `GET /v1/harness_tools/{eq_id}` |

Resources can mirror the `codex://…` URIs above by returning file contents.

## Agent contract (golden path)

1. Call `search_pack` or `/v1/agent/skeleton?q=…`.
2. **Must cite** `must_cite_equation_id` when present (fail closed if missing for quantitative claims).
3. If `resolve_harness_tools` lists `in_import: true`, call **engineering-harness** `dispatch_tool` for numerics — never invent results.
4. Do not emit latex that conflicts with `equation.latex` (Codex SSOT).

Eval:

```powershell
python tools/eval_agent_path.py
# with server up:
python tools/eval_agent_path.py --via-http
```

## Rebuild

```powershell
cd C:\code\codex\tools
C:\code\engineering-harness\.venv\Scripts\python.exe build_knowledge.py
C:\code\engineering-harness\.venv\Scripts\python.exe validate_knowledge.py
C:\code\engineering-harness\.venv\Scripts\python.exe eval_retrieval.py --require-targets
C:\code\engineering-harness\.venv\Scripts\python.exe eval_agent_path.py
```
