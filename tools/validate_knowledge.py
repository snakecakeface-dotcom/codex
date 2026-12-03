# -*- coding: utf-8 -*-
"""Validate knowledge kernel + topic graph + SSOT + matrix facets."""
from __future__ import annotations

import re
import sys
from collections import defaultdict

from codex_knowledge import (
    TOPIC_EQUATION_MAP,
    load_citations,
    load_concepts,
    load_equations,
    load_harness_import,
    load_methodologies,
    load_topics,
)


def _norm_latex(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"\s+", "", s)
    return s


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    topics = load_topics()
    equations = load_equations()
    citations = load_citations()
    concepts = load_concepts()
    methodologies = {m["id"]: m for m in load_methodologies()}
    harness = load_harness_import()
    harness_tools = set()
    if harness:
        harness_tools = {t["name"] for t in harness.get("tools", []) if "name" in t}

    if not topics:
        errors.append("no topics loaded from content/topics")
    if not methodologies:
        errors.append("no methodologies in knowledge/methodologies.yaml")

    latex_owners: dict[str, str] = {}
    for eid, eq in equations.items():
        if not eid.startswith("eq."):
            errors.append(f"equation id must start with eq.: {eid}")
        if eq.get("canonical") is False:
            errors.append(f"equation {eid}: canonical must not be false in knowledge/")
        latex = eq.get("latex") or ""
        if not latex:
            errors.append(f"equation {eid}: missing latex")
        else:
            key = _norm_latex(latex)
            if key in latex_owners and latex_owners[key] != eid:
                errors.append(
                    f"SSOT violation: duplicate latex shared by {latex_owners[key]} and {eid}"
                )
            else:
                latex_owners[key] = eid
        for mid in eq.get("methodologies") or []:
            if mid not in methodologies:
                errors.append(f"equation {eid}: unknown methodology {mid}")
        if not (eq.get("methodologies") or []):
            warnings.append(f"equation {eid}: no methodologies (matrix gap)")
        for cid in eq.get("citations") or []:
            if cid not in citations:
                errors.append(f"equation {eid}: unknown citation {cid}")
        for tid in eq.get("related_topics") or []:
            if topics and tid not in topics:
                warnings.append(f"equation {eid}: related_topics missing topic {tid}")
        for rid in eq.get("related_equations") or []:
            if rid not in equations:
                errors.append(f"equation {eid}: unknown related_equations {rid}")
        for tool in eq.get("harness_tools") or []:
            if harness and tool not in harness_tools:
                warnings.append(
                    f"equation {eid}: harness tool {tool} not in import snapshot"
                )

    for tid, t in topics.items():
        for req in t.get("requires") or []:
            if req not in topics:
                errors.append(f"topic {tid}: requires unknown topic {req}")
        for eid in t.get("equations") or []:
            if eid not in equations:
                errors.append(f"topic {tid}: unknown equation {eid}")
        for cid in t.get("citations") or []:
            if cid not in citations:
                errors.append(f"topic {tid}: unknown citation {cid}")
        for coid in t.get("concepts") or []:
            if coid not in concepts:
                errors.append(f"topic {tid}: unknown concept {coid}")
        for mid in t.get("methodologies") or []:
            if mid not in methodologies:
                errors.append(f"topic {tid}: unknown methodology {mid}")
        if not (t.get("methodologies") or []):
            warnings.append(f"topic {tid}: no methodologies (matrix gap)")
        for tool in t.get("harness_tools") or []:
            if harness and tool not in harness_tools:
                warnings.append(
                    f"topic {tid}: harness_tools {tool} not in imports/harness-equations.json"
                )

    # Topics that share an equation must not invent alternate authority — just count fan-in
    fanin: dict[str, list[str]] = defaultdict(list)
    for tid, t in topics.items():
        for eid in t.get("equations") or []:
            fanin[eid].append(tid)
    multi = {e: ts for e, ts in fanin.items() if len(ts) > 1}
    if multi:
        print(
            f"SSOT fan-in OK: {len(multi)} equations reused across topics "
            f"(e.g. {next(iter(multi))} → {multi[next(iter(multi))]})"
        )

    for coid, concept in concepts.items():
        for eid in concept.get("equations") or []:
            if eid not in equations:
                errors.append(f"concept {coid}: unknown equation {eid}")
        for tid in concept.get("topics") or []:
            if topics and tid not in topics:
                warnings.append(f"concept {coid}: missing topic {tid}")

    for tid, eids in TOPIC_EQUATION_MAP.items():
        if tid in topics:
            have = set(topics[tid].get("equations") or [])
            missing = [e for e in eids if e not in have]
            if missing:
                warnings.append(f"topic {tid}: expected equations {missing}")

    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)

    print(
        f"checked topics={len(topics)} equations={len(equations)} "
        f"citations={len(citations)} concepts={len(concepts)} "
        f"methodologies={len(methodologies)} "
        f"errors={len(errors)} warnings={len(warnings)}"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
