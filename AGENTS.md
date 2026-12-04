# Agent guide — Codex

Codex has **two agent workflows**. Do not mix them in one undirected pass.

## Workflow A — Ingest (research → inbox)

1. Read `docs/workflows/01-ingest-raw.md`.
2. `python tools/inbox_init.py --slug ... --title ... --url ...`  
   Or formula-first: `python tools/wikidata_formula_ingest.py --pilot`
3. Fill `RAW.md`, `LINKS.md`, `META.yaml` (Wikidata path auto-fills a triaged batch).
4. Stop at `status: triaged` or `ready`.
5. **Do not** edit `knowledge/equations/` here.

## Workflow B — Incorporate (inbox → SSOT)

1. Read `docs/workflows/02-incorporate-knowledge.md`.
2. `python tools/incorporate_scaffold.py ../inbox/<batch>`
3. Reuse existing `eq.*` ids whenever the same relation already exists.
4. Promote into `knowledge/` + `content/topics/`.
5. Tag `domain` (discipline) **and** `methodologies` (method axis).
6. `python tools/build_knowledge.py && python tools/validate_knowledge.py`

## Source of truth

| Kind | Authority |
|---|---|
| Equations | `knowledge/equations/eq.*.yaml` only |
| Citations | `knowledge/citations/cite.*.yaml` |
| Concepts | `knowledge/concepts/concept.*.yaml` |
| Topic graph | `content/topics/*.md` front matter |
| Compute | `engineering-harness` (import only via `tools/sync_harness_import.py`) |
| Site catalog | **Generated** `web/js/catalog.js` — never hand-edit |

KaTeX in HTML articles is a **rendering**, not a second formula authority.

## Matrix navigation

Knowledge is a **discipline × methodology** matrix:

- Disciplines: `knowledge/domains.yaml`
- Methodologies: `knowledge/methodologies.yaml`
- UI: `web/matrix.html`

Every equation/topic should be findable on **both** axes.

## Reference vertical (framework quality)

When deepening a domain, follow the **Controls spine** pattern in [`docs/CONTROLS_SPINE.md`](docs/CONTROLS_SPINE.md): equations → citations/concepts → topic front matter → outline HTML citing `eq.*` → rebuild/validate/eval.

## Agent pack API (read-only)

For harness assistants, prefer the pack service over inventing formulas:

```powershell
python tools/pack_server.py --port 8787
# GET /v1/agent/skeleton?q=Darcy+pressure+drop
```

Contract: cite returned `eq.*` id; call harness tools from `/v1/harness_tools/{eq_id}` for arithmetic. See [`docs/AI_PACK.md`](docs/AI_PACK.md).

## Harness boundary

Never modify `../engineering-harness`. Link tools by name on equation/topic records only.
