# Controls spine — reference vertical for framework quality

This path is the **template** for deepening any new discipline: SSOT equations first, then topic front matter, then outline HTML that *cites* `eq.*` ids.

## Path

1. `control-systems-overview` → `eq.controls.unity_feedback_closed_loop`, `eq.controls.open_loop_l`, `concept.feedback_loop`
2. `transfer-functions` → `eq.controls.first_order_plant`
3. `pid-control` → `eq.controls.pid_controller`
4. `stability-margins` → `eq.controls.gain_margin`

## Framework checklist (reuse for other domains)

1. Add `knowledge/equations/eq.<domain>.*` with symbols, assumptions, methodologies, citations, lifecycle.
2. Add `cite.*` and optional `concept.*`.
3. Promote topic front matter: `status: outline`, `path:`, `equations:`, `citations:`, `concepts:`.
4. Generate/write `web/articles/<id>.html` that labels each display equation with its `eq.*` id.
5. `python tools/build_knowledge.py` — catalog embeds `CODEX_EQUATIONS` / `CODEX_CONCEPTS` for knowledge cards.
6. Extend `knowledge/evals/retrieval_questions.yaml` for the new ids.
7. `validate_knowledge.py` + `eval_retrieval.py`.

## Intentionally deferred on this spine

- Live harness dispatch for controllers (no matching tools required yet)
- Phase-margin SSOT equation (documented as companion; add when ready — do not HTML-only invent)
- Full textbook depth / notebooks
