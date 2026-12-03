# Codex — Engineering Learning Resource

An interactive, Wikipedia-style knowledge base for learning engineering (mechanical, electrical, chemical, nuclear) **and** a structured corpus for an AI engineering-harness assistant.

## Dual purpose

1. **Human learning** — interconnected articles, tutorials, worked examples, notebooks, cited open sources.
2. **AI reference layer** — equations, concepts, citations, and the topic graph as stable IDs under `knowledge/`, with one-way links into [`engineering-harness`](../engineering-harness) for unit-safe calculation.

Edits flow **one way**: this project *uses* the harness; it does not modify it.

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the three-layer model.

## Repository layout

| Path | Role |
|---|---|
| `inbox/` | **L0** raw ingest for agents (not SSOT) |
| `knowledge/` | **L1 SSOT** — equations, concepts, citations, methodologies, AI `dist/` |
| `content/topics/` | **L2** — topic Markdown (front matter = graph + matrix tags) |
| `notebooks/` | Interactive demos |
| `imports/` | Read-only harness tool snapshot |
| `web/` | **L3** site (`catalog.js` + `matrix-data.js` generated) |
| `tools/` | inbox / incorporate / build / validate / sync |
| `AGENTS.md` | Agent workflows (ingest vs incorporate) |
| `docs/workflows/` | Detailed ingest + incorporate checklists |

## Agent workflows

1. **Ingest:** `python tools/inbox_init.py ...` → fill `inbox/.../RAW.md` → see `docs/workflows/01-ingest-raw.md`  
   Formula-first: `python tools/wikidata_formula_ingest.py --pilot` (Wikidata P2534 → inbox only).
2. **Incorporate:** `python tools/incorporate_scaffold.py ...` → promote into `knowledge/` + `content/` → `docs/workflows/02-incorporate-knowledge.md`

AI pack entrypoints: [`llms.txt`](llms.txt), [`knowledge/dist/`](knowledge/dist/), [`docs/AI_PACK.md`](docs/AI_PACK.md).  
Retrieval smoke test: `python tools/eval_retrieval.py`.

## Build the knowledge layer

```powershell
cd C:\code\codex\tools
$py = "C:\code\engineering-harness\.venv\Scripts\python.exe"
& $py sync_harness_import.py
& $py tag_topic_methodologies.py   # optional heuristic refresh
& $py build_knowledge.py
& $py validate_knowledge.py
```

AI pack: `knowledge/dist/*.jsonl` + `matrix.json`.  
Browse matrix: [web/matrix.html](web/matrix.html).

## Browse the site

```powershell
cd C:\code\codex\web
C:\code\engineering-harness\.venv\Scripts\python.exe -m http.server 8765
```

Open [http://localhost:8765](http://localhost:8765).

### What’s in place

- Twenty disciplines on the matrix (core ME/EE/ChemE/nuclear plus civil, controls, robotics, energy, safety, manufacturing, …)
- **Controls spine** as the reference vertical (`docs/CONTROLS_SPINE.md`) — outline articles citing `eq.*` SSOT
- Mathematics outlines + notebooks viewer
- Knowledge kernel + Wikidata-backed equation pack; catalog embeds equation/concept projections
- Generated catalog from `content/topics/`
- Harness import + drift warnings

### Docs

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)
- [`docs/HARNESS_INTEGRATION.md`](docs/HARNESS_INTEGRATION.md)
- [`docs/NOTEBOOKS.md`](docs/NOTEBOOKS.md)
