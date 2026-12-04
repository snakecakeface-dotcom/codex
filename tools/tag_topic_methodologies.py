# -*- coding: utf-8 -*-
"""Heuristic methodology tags for content/topics (idempotent merge)."""
from __future__ import annotations

import yaml

from codex_knowledge import iter_topic_markdown, load_methodologies, parse_topic_markdown

# id substring / domain → methodologies
RULES: list[tuple[list[str], list[str]]] = [
    (["derivative", "integral", "limit", "multivariable", "vector-calculus", "fourier-series", "trigonometry", "algebra", "functions", "complex"], ["calculus-foundations"]),
    (["linear-algebra", "eigen", "numpy"], ["linear-algebra-methods"]),
    (["ordinary-differential", "pde", "transient", "rc-rl", "radioactivity", "decay-heat"], ["lumped-dynamics"]),
    (["fourier-conduction", "convection", "radiation", "fick", "continuum", "compressible"], ["continuum-fields", "transport-phenomena"]),
    (["mass-balance", "energy-balance", "continuity", "bernoulli", "first-law", "second-law", "conservation"], ["conservation-laws"]),
    (["ohms", "fourier-conduction", "ideal-gas", "steam", "viscosity", "constitutive"], ["constitutive-relations"]),
    (["si-units", "reynolds", "dimensional", "nusselt", "affinity"], ["dimensional-analysis"]),
    (["darcy", "friction", "nusselt", "minor-loss", "pump"], ["dimensionless-correlations"]),
    (["thermal-resistance", "series-parallel", "network"], ["network-analogy"]),
    (["kirchhoff", "phasor", "impedance", "capacitor", "charge-current", "electrical-power"], ["circuit-analysis"]),
    (["rankine", "cycle", "brayton"], ["thermodynamic-cycles"]),
    (["steam-table", "coolprop", "pint-units", "property"], ["property-models"]),
    (["numerical", "testing-numerical"], ["numerical-approximation"]),
    (["nuclear", "fission", "neutron", "fuel-rod", "criticality", "atomic", "two-phase-boiling"], ["nuclear-methods"]),
    (["python", "jupyter", "matplotlib", "git", "json-tool", "calling-engineering", "sympy", "pint"], ["computational-workflow"]),
    (["convection", "heat-exchanger", "effectiveness", "darcy", "pipe", "pump", "porous"], ["transport-phenomena"]),
    (["control", "pid", "transfer-function", "stability-margin", "feedback"], ["feedback-control"]),
]

DOMAIN_DEFAULTS = {
    "Mathematics": ["calculus-foundations"],
    "Coding": ["computational-workflow"],
    "Mechanical": ["transport-phenomena"],
    "Electrical": ["circuit-analysis"],
    "Chemical": ["transport-phenomena"],
    "Nuclear": ["nuclear-methods"],
    "Civil": ["structural-mechanics"],
    "Controls": ["feedback-control"],
    "Mechatronics": ["feedback-control"],
    "Robotics": ["feedback-control"],
    "Environmental": ["transport-phenomena"],
    "Energy": ["thermodynamic-cycles"],
    "Safety": ["risk-safety"],
    "Manufacturing": ["manufacturing-process"],
    "Reliability": ["reliability-methods"],
    "Petrochemical": ["transport-phenomena"],
    "Computational": ["optimization-simulation"],
    "Aerospace": ["continuum-fields"],
    "Materials": ["constitutive-relations"],
    "Systems": ["systems-engineering"],
    "Biomedical": ["transport-phenomena"],
    "Automotive": ["systems-engineering"],
    "Data Centers": ["techno-economic-analysis"],
}


def infer(topic_id: str, domain: str) -> list[str]:
    found: list[str] = []
    for needles, methods in RULES:
        if any(n in topic_id for n in needles):
            for m in methods:
                if m not in found:
                    found.append(m)
    if not found:
        found = list(DOMAIN_DEFAULTS.get(domain, []))
    return found


def main() -> None:
    valid = {m["id"] for m in load_methodologies()}
    for path in iter_topic_markdown():
        meta = parse_topic_markdown(path)
        body = meta.pop("body", "")
        meta.pop("_path", None)
        inferred = infer(meta["id"], meta.get("domain", ""))
        existing = list(meta.get("methodologies") or [])
        merged = existing[:]
        for m in inferred:
            if m not in valid:
                continue
            if m not in merged:
                merged.append(m)
        meta["methodologies"] = merged
        order = [
            "id", "title", "domain", "status", "path", "blurb", "tags",
            "methodologies", "requires", "equations", "concepts",
            "harness_tools", "notebooks", "citations", "sources",
        ]
        ordered = {k: meta[k] for k in order if k in meta}
        for k, v in meta.items():
            if k not in ordered:
                ordered[k] = v
        yaml_txt = yaml.safe_dump(ordered, sort_keys=False, allow_unicode=True)
        path.write_text(f"---\n{yaml_txt}---\n\n{body.lstrip()}", encoding="utf-8")
        print(path.name, merged)


if __name__ == "__main__":
    main()
