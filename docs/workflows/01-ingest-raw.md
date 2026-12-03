# Workflow 01 — Ingest raw information

**Goal:** Capture external material into `inbox/` without polluting the knowledge SSOT.

**Actor:** Research agent (or human).

## Steps

1. **Initialize a batch**
   ```powershell
   python tools/inbox_init.py --slug <short-slug> --title "<title>" --url "<primary-url>"
   ```
2. **Gather** open-web sources (prefer primary docs, standards, OCW, agency pages). Record every URL in `LINKS.md`.
3. **Write `RAW.md`** with excerpts, paraphrases clearly marked, and quotes in blockquotes with page/section when possible.
4. **Fill `META.yaml`**
   - `license_notes` / `tos_notes` if relevant
   - suggested `domains` and `methodologies`
   - `candidate_equation_ids` if formulas appear (do **not** invent final latex SSOT yet)
5. **Set `status: triaged`** when capture is complete enough for incorporate.
6. **Stop.** Do not write `knowledge/equations/` in this workflow.

## Rules

- Prefer link + excerpt over wholesale copyrighted dumps; summarize when unsure.
- Never treat inbox text as the equation source of truth.
- One batch ≈ one coherent subject (not an entire textbook).
- If a formula already exists under `knowledge/equations/`, note its `eq.*` id in META instead of copying latex.

## Specialized path — Wikidata defining formulas

For formula-first bootstrap from Wikidata (`defining formula` / P2534):

```powershell
python tools/wikidata_formula_ingest.py --pilot
# optional extras:
# python tools/wikidata_formula_ingest.py --qid Q186046
# python tools/wikidata_formula_ingest.py --sparql-sample 20
```

This writes `inbox/<date>-wikidata-<slug>/` with:

- `META.yaml` — `wikidata_qid`, `sources.wikidata` snapshot, `status: triaged`, candidate `eq.*` ids
- `RAW.md` — latex snapshot + P527 part hints (not Wikipedia article prose)
- `LINKS.md` — Wikidata item URL only

**Rules**

- Never write `knowledge/equations/` from this tool (SSOT stays Workflow 02).
- Prefer structured formula metadata + attribution; do not dump encyclopedia article text.
- Dedup skips QIDs already present in inbox or already linked via `wikidata_qid` on an equation (still creates inbox only when not previously ingested).

## Handoff

Create or update `PROMOTE.md` outline (optional in this phase) and leave status `triaged` or `ready` for Workflow 02.
