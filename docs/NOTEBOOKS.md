# Interactive notebooks in Codex

Yes — Jupyter notebooks fit this project cleanly. They demonstrate concepts with runnable code while articles stay the narrative + citation layer.

## Three ways to deliver them

| Mode | User experience | When to use |
|---|---|---|
| **In-wiki viewer** (now) | Read cells + saved outputs in the browser; copy code | Always-on demos without a kernel |
| **Local Jupyter** | Full interactivity on the user’s machine | Development, harness-backed calcs, widgets |
| **JupyterLite** (next) | Full interactivity **in the browser** (Pyodide/WASM) | Public static hosting with no server |

Optional later: **Binder** badges if the repo is on GitHub/Origin and you want cloud kernels without JupyterLite.

## Ownership (one-way harness rule)

- **Codex-owned notebooks** live in `notebooks/` — math, coding drills, and article companions.
- **Harness notebooks** stay in `C:\code\engineering-harness\learning\`. Codex may *link* or *mirror rendered HTML* of them; it must not edit the harness tree.
- Prefer importing harness APIs from Codex notebooks (`pip install -e` the harness) rather than forking lesson notebooks.

## Article ↔ notebook binding

Catalog / notebook index entries declare:

```text
article_ids: [derivatives, ordinary-differential-equations]
harness_lesson: learning/01_darcy_weisbach_pressure_loss.ipynb   # optional, read-only
```

Articles show a **Try interactively** card linking to `notebook.html?id=…`.

## JupyterLite rollout (recommended next milestone)

1. Add `jupyterlite` + `jupyterlite-pyodide-kernel` as a Codex build dependency (not in the harness).
2. `jupyter lite build --contents notebooks` → static site under `web/lite/`.
3. Embed or link `web/lite/index.html` from the notebook viewer (“Run in browser”).
4. Keep notebook sources in `notebooks/`; rebuild lite artifacts in CI or a small script.

Until that lands, the viewer + local Jupyter instructions are enough to teach the pattern.

## Local run (today)

```powershell
cd C:\code\codex
# use any Python with Jupyter; harness venv is fine after:
#   python -m pip install notebook matplotlib numpy sympy
C:\code\engineering-harness\.venv\Scripts\python.exe -m pip install notebook matplotlib numpy sympy
C:\code\engineering-harness\.venv\Scripts\python.exe -m notebook notebooks
```

Open the `.ipynb` files and run cells top-to-bottom.
