# Codex architecture

Codex serves two audiences from one corpus:

1. **Humans** — Wikipedia-style learning site (articles, graph, notebooks).
2. **AI harness assistants** — machine-readable reference layer (equations, concepts, citations, topic graph) plus one-way calls into `engineering-harness` for unit-safe arithmetic.

## Layers

| Layer | Path | Role |
|---|---|---|
| **L0 Inbox** | `inbox/` | Raw ingest only — not authoritative |
| **L1 Knowledge kernel** | `knowledge/` | SSOT for equations, concepts, citations, methodologies |
| **L2 Pedagogical corpus** | `content/topics/`, `notebooks/`, `content/examples/` | Narratives, prereqs, worked examples |
| **L3 Presentation** | `web/` | Generated/static site + matrix UI |
| **Compute (external)** | `../engineering-harness` | Evaluation + audit only (Codex does not modify it) |

```text
inbox/  --(workflow 02)-->  knowledge/ + content/
knowledge/ + content/  ──►  tools/build_knowledge.py  ──►  web/js/catalog.js
                                                         └►  web/js/matrix-data.js
                                                         └►  knowledge/dist/*
imports/harness-equations.json  (read-only sync from harness)
```

## Matrix (two axes)

- **Discipline** — `knowledge/domains.yaml` (Mechanical, Electrical, …)
- **Methodology** — `knowledge/methodologies.yaml` (conservation, constitutive, ODEs, …)

Topics and equations carry both tags so you can dig in either way (`web/matrix.html`).

## Equation SSOT

One physical/math relation → one `knowledge/equations/eq.*.yaml`.  
All topics, articles, notebooks, and AI packs **reference that id**. Duplicate latex across equation files fails validation.

## IDs

- Topics: `darcy-weisbach` (slug)
- Equations: `eq.<domain>.<name>` e.g. `eq.fluids.darcy_weisbach_pressure`
- Citations: `cite.<slug>` e.g. `cite.openstax-calc-1`
- Concepts: `concept.<slug>`
- Harness tools: native tool names from the harness registry (imported, never redefined)

## Build

```powershell
cd C:\code\codex\tools
C:\code\engineering-harness\.venv\Scripts\python.exe build_knowledge.py
C:\code\engineering-harness\.venv\Scripts\python.exe sync_harness_import.py
C:\code\engineering-harness\.venv\Scripts\python.exe validate_knowledge.py
```

## Rules

- Articles and KaTeX **cite** equation IDs; they do not invent a second formula SSOT.
- Numerics for engineering correlations stay in the harness; Codex stores latex, assumptions, citations, and `harness_tools` links.
- Math identities that are not harness tools still live in `knowledge/equations/`.
- Edits flow Codex ← harness (import only), never Codex → harness source trees.
