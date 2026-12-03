# Workflow 02 — Incorporate into the knowledge base

**Goal:** Promote triaged inbox material into the SSOT (`knowledge/`) and topic graph (`content/`), then rebuild.

**Actor:** Incorporate agent (or human). Different role from ingest — can be the same model, but follow this checklist.

## SSOT rule (non-negotiable)

- **One equation → one `knowledge/equations/eq.*.yaml` file.**
- Topics, articles, notebooks, and examples may only **reference** `eq.*` ids.
- If the same relation appears in Mechanical and Chemical pages, they share the same `eq.*` record.
- Harness tools attach via `harness_tools:` on that equation; do not fork the formula into the harness from Codex.

## Steps

1. **Pick an inbox batch** with `status: triaged` or `ready`.
2. **Run scaffold (optional but recommended)**
   ```powershell
   python tools/incorporate_scaffold.py ../inbox/<batch>
   ```
   This drafts citation YAML and a stub equation/topic patch list in `PROMOTE.md`.
3. **Citations first** — create `knowledge/citations/cite.*.yaml` for durable URLs (reuse existing cites when the URL matches).
4. **Equations**
   - Search `knowledge/equations/` and `knowledge/dist/equations.jsonl` for an existing id.
   - If found: add citations / related_topics / methodologies; do **not** create a duplicate.
   - If new: add `knowledge/equations/eq.<area>.<name>.yaml` with latex, symbols, assumptions, `domain`, `methodologies`, `citations`.
5. **Concepts** — only for cross-cutting ideas used in multiple disciplines (`concept.*`).
6. **Topics** — update `content/topics/<id>.md` front matter:
   - `equations: [eq....]`
   - `methodologies: [...]`
   - `citations: [cite....]` (prefer ids over inline `sources`)
   - `requires` edges for the learning graph
7. **Examples / notebooks** (optional) — reference the same `eq.*` ids in metadata.
8. **Mark inbox** `status: incorporated` and note promoted ids in `PROMOTE.md`.
9. **Rebuild & validate**
   ```powershell
   python tools/sync_harness_import.py
   python tools/build_knowledge.py
   python tools/validate_knowledge.py
   ```
10. **Presentation** — if deepening a human article, cite equation ids in the narrative; KaTeX is a rendering of the SSOT, not a second authority.

## Rejection

If the batch is low quality: set `status: rejected` with a one-line reason. Do not delete without cause (audit trail).

## Matrix tagging

Every new equation and updated topic should set `methodologies` so it appears in the discipline × methodology matrix (`web/matrix.html`).

## Wikidata formula promote rules

When the batch came from `wikidata_formula_ingest.py`:

1. Map item → `eq.<domain>.<snake_name>` (use `META.candidate_equation_ids` when present).
2. **Accept or edit** latex — Wikidata P2534 is evidence only; Codex `latex` is SSOT.
3. Copy `wikidata_qid` + `sources.wikidata` from META; add `cite.wikidata-*`.
4. Fill `symbols` from RAW P527 hints when present; leave empty `si_unit` until reviewed.
5. Scaffold writes `lifecycle.status: draft` only — promote to `reviewed`/`canonical` after review. Never auto-canonical from the tool alone.
6. Set `harness_tools` **only** when the name exists in `imports/harness-equations.json` (scaffold keyword-matches against the snapshot).
7. Reuse an existing `eq.*` if `wikidata_qid` or latex already matches — do not fork.
8. Create a thin topic stub only when no suitable `related_topics` target exists; do not mass-write articles in the formula bootstrap phase.
