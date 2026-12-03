# Harness imports (read-only)

`harness-equations.json` is produced by:

```powershell
python tools/sync_harness_import.py
```

It snapshots tool names/schemas from `../engineering-harness` for drift checks.  
Codex never writes back into the harness repository.
