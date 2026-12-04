# -*- coding: utf-8 -*-
"""Load Codex knowledge kernel + topic corpus."""
from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"
CONTENT = ROOT / "content"
IMPORTS = ROOT / "imports"
DIST = KNOWLEDGE / "dist"
WEB_JS = ROOT / "web" / "js"


def _load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected a mapping at document root")
    return data


def load_domains() -> list[dict[str, Any]]:
    raw = _load_yaml(KNOWLEDGE / "domains.yaml")
    return list(raw.get("domains") or [])


def load_methodologies() -> list[dict[str, Any]]:
    raw = _load_yaml(KNOWLEDGE / "methodologies.yaml")
    return list(raw.get("methodologies") or [])


INBOX = ROOT / "inbox"


def load_yaml_dir(folder: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    if not folder.exists():
        return out
    for path in sorted(folder.glob("*.yaml")):
        data = _load_yaml(path)
        oid = data.get("id")
        if not oid:
            raise ValueError(f"{path}: missing id")
        if oid in out:
            raise ValueError(f"duplicate id {oid} ({path.name})")
        data["_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
        out[oid] = data
    return out


def load_equations() -> dict[str, dict[str, Any]]:
    return load_yaml_dir(KNOWLEDGE / "equations")


def load_citations() -> dict[str, dict[str, Any]]:
    return load_yaml_dir(KNOWLEDGE / "citations")


def load_concepts() -> dict[str, dict[str, Any]]:
    return load_yaml_dir(KNOWLEDGE / "concepts")


def parse_topic_markdown(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path}: expected YAML front matter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: malformed front matter")
    meta = yaml.safe_load(parts[1]) or {}
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: front matter must be a mapping")
    body = parts[2].lstrip("\n")
    meta["body"] = body
    meta["_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
    return meta


def iter_topic_markdown() -> list[Path]:
    """Topic articles anywhere under content/topics (flat or domain folders)."""
    topics_dir = CONTENT / "topics"
    if not topics_dir.exists():
        return []
    return sorted(
        path
        for path in topics_dir.rglob("*.md")
        if path.is_file() and path.name.lower() != "readme.md"
    )


def load_topics() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for path in iter_topic_markdown():
        meta = parse_topic_markdown(path)
        tid = meta.get("id") or path.stem
        meta["id"] = tid
        if tid in out:
            raise ValueError(f"duplicate topic id {tid}")
        out[tid] = meta
    return out


def load_harness_import() -> dict[str, Any] | None:
    path = IMPORTS / "harness-equations.json"
    if not path.exists():
        return None
    import json

    return json.loads(path.read_text(encoding="utf-8"))


# Seed links applied when migrating / enriching topics that have equation SSOT entries.
TOPIC_EQUATION_MAP: dict[str, list[str]] = {
    "derivatives": ["eq.math.derivative_limit"],
    "integrals": ["eq.math.fundamental_theorem_calculus"],
    "ordinary-differential-equations": [
        "eq.math.separable_ode",
        "eq.math.linear_first_order_ode",
    ],
    "eigenvalues-eigenvectors": ["eq.math.eigen_equation"],
    "darcy-weisbach": ["eq.fluids.darcy_weisbach_pressure"],
    "reynolds-number": ["eq.fluids.reynolds_number_pipe"],
    "fourier-conduction": ["eq.heat.fourier_law"],
    "thermal-resistance": ["eq.heat.plane_wall_resistance"],
    "ohms-law": ["eq.elec.ohms_law"],
}

TOPIC_CONCEPT_MAP: dict[str, list[str]] = {
    "thermal-resistance": ["concept.thermal_electrical_analogy"],
    "ohms-law": ["concept.thermal_electrical_analogy"],
    "ordinary-differential-equations": ["concept.lumped_ode_balance"],
}

TOPIC_NOTEBOOK_MAP: dict[str, list[str]] = {
    "derivatives": ["math-derivatives-demo"],
    "ordinary-differential-equations": ["math-ode-demo"],
    "eigenvalues-eigenvectors": ["math-eigen-demo"],
    "linear-algebra": ["math-eigen-demo"],
}

TOPIC_HARNESS_TOOL_MAP: dict[str, list[str]] = {
    "darcy-weisbach": ["calculate_pressure_loss"],
    "reynolds-number": ["reynolds_number"],
    "fourier-conduction": ["fourier_heat_flux"],
    "thermal-resistance": ["plane_wall_resistance", "heat_rate_through_resistance"],
}
