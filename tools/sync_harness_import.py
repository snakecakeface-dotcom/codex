# -*- coding: utf-8 -*-
"""Read-only import of engineering-harness tool catalog into imports/."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from codex_knowledge import IMPORTS, ROOT

HARNESS_ROOT = ROOT.parent / "engineering-harness"


def main() -> int:
    IMPORTS.mkdir(parents=True, exist_ok=True)
    out = IMPORTS / "harness-equations.json"

    if str(HARNESS_ROOT) not in sys.path:
        sys.path.insert(0, str(HARNESS_ROOT))

    try:
        from engineering_harness.equations import REGISTRY  # type: ignore
        from engineering_harness.tools import tool_schemas  # type: ignore
    except Exception as exc:  # noqa: BLE001
        placeholder = {
            "version": 1,
            "status": "unavailable",
            "reason": str(exc),
            "harness_root": str(HARNESS_ROOT),
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "tools": [],
        }
        out.write_text(json.dumps(placeholder, indent=2), encoding="utf-8")
        print(f"wrote placeholder {out} ({exc})")
        return 0

    tools = []
    for spec in REGISTRY.values():
        tools.append(
            {
                "name": spec.name,
                "domain": spec.domain,
                "description": spec.description,
                "method": spec.method,
                "assumptions": list(spec.assumptions or ()),
                "source": "registry",
            }
        )
    # Also keep JSON schemas for AI assistants (includes legacy dispatch names)
    try:
        schemas = tool_schemas()
    except Exception:  # noqa: BLE001
        schemas = []

    registry_names = {t["name"] for t in tools}
    for schema in schemas:
        name = schema.get("name")
        if name and name not in registry_names:
            tools.append(
                {
                    "name": name,
                    "domain": schema.get("domain") or "legacy",
                    "description": schema.get("description") or "",
                    "method": "",
                    "assumptions": [],
                    "source": "tool_schema",
                }
            )
            registry_names.add(name)

    payload = {
        "version": 1,
        "status": "ok",
        "harness_root": str(HARNESS_ROOT),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "tool_count": len(tools),
        "tools": sorted(tools, key=lambda t: (t["domain"], t["name"])),
        "tool_schemas": schemas,
    }
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"wrote {out} ({len(tools)} tools, {len(schemas)} schemas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
