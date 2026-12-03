# Codex notebooks

Runnable demonstrations paired with wiki articles.

## Open locally (interactive)

```powershell
cd C:\code\codex
C:\code\engineering-harness\.venv\Scripts\python.exe -m pip install notebook matplotlib numpy scipy sympy
C:\code\engineering-harness\.venv\Scripts\python.exe -m notebook notebooks
```

## Browse in the wiki (read + copy)

With the Codex static server running, open [http://127.0.0.1:8765/notebooks.html](http://127.0.0.1:8765/notebooks.html).

## Harness lessons (read-only)

Engineering worked examples already exist at  
`C:\code\engineering-harness\learning\*.ipynb` — linked from the wiki index; do not edit them from Codex.

See [docs/NOTEBOOKS.md](../docs/NOTEBOOKS.md) for JupyterLite / Binder plans.
