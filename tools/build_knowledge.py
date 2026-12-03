# -*- coding: utf-8 -*-
"""Build presentation + AI dist from knowledge/ and content/."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from codex_knowledge import (
    DIST,
    WEB_JS,
    load_citations,
    load_concepts,
    load_domains,
    load_equations,
    load_methodologies,
    load_topics,
)


def _js_string(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def _emit_sources(topic: dict, citations: dict) -> list[dict]:
    """Prefer citation ids; fall back to inline sources."""
    out: list[dict] = []
    for cid in topic.get("citations") or []:
        c = citations.get(cid)
        if not c:
            continue
        item = {"title": c["title"], "url": c["url"]}
        if c.get("note"):
            item["note"] = c["note"]
        out.append(item)
    if out:
        return out
    return list(topic.get("sources") or [])


def generate_catalog_js(
    topics: dict, domains: list, citations: dict, methodologies: list
) -> str:
    lines = [
        "/**",
        " * GENERATED FILE — do not edit by hand.",
        " * Source: content/topics/*.md + knowledge/",
        " * Rebuild: python tools/build_knowledge.py",
        " */",
        "window.CODEX_DOMAINS = [",
    ]
    for d in domains:
        lines.append("  {")
        lines.append(f"    id: {_js_string(d['id'])},")
        lines.append(f"    blurb: {_js_string(d.get('blurb', ''))},")
        lines.append(f"    order: {int(d.get('order', 0))},")
        lines.append("  },")
    lines.append("];")
    lines.append("")
    lines.append("window.CODEX_METHODOLOGIES = [")
    for m in methodologies:
        lines.append("  {")
        lines.append(f"    id: {_js_string(m['id'])},")
        lines.append(f"    name: {_js_string(m.get('name', m['id']))},")
        lines.append(f"    blurb: {_js_string(m.get('blurb', ''))},")
        lines.append("  },")
    lines.append("];")
    lines.append("")
    lines.append("window.CODEX_CATALOG = [")

    domain_order = {d["id"]: d.get("order", 99) for d in domains}
    ordered = sorted(
        topics.values(),
        key=lambda t: (domain_order.get(t["domain"], 99), t.get("title", ""), t["id"]),
    )
    for t in ordered:
        lines.append("  {")
        lines.append(f"    id: {_js_string(t['id'])},")
        lines.append(f"    title: {_js_string(t['title'])},")
        lines.append(f"    domain: {_js_string(t['domain'])},")
        lines.append(f"    status: {_js_string(t['status'])},")
        if t.get("path"):
            lines.append(f"    path: {_js_string(t['path'])},")
        lines.append(f"    blurb: {_js_string(t['blurb'])},")
        tags = t.get("tags") or []
        lines.append(f"    tags: [{', '.join(_js_string(x) for x in tags)}],")
        methods = t.get("methodologies") or []
        if methods:
            lines.append(
                f"    methodologies: [{', '.join(_js_string(x) for x in methods)}],"
            )
        req = t.get("requires") or []
        lines.append(f"    requires: [{', '.join(_js_string(x) for x in req)}],")
        eqs = t.get("equations") or []
        if eqs:
            lines.append(f"    equations: [{', '.join(_js_string(x) for x in eqs)}],")
        concepts = t.get("concepts") or []
        if concepts:
            lines.append(f"    concepts: [{', '.join(_js_string(x) for x in concepts)}],")
        tools = t.get("harness_tools") or []
        if tools:
            lines.append(f"    harness_tools: [{', '.join(_js_string(x) for x in tools)}],")
        notebooks = t.get("notebooks") or []
        if notebooks:
            lines.append(f"    notebooks: [{', '.join(_js_string(x) for x in notebooks)}],")
        cits = t.get("citations") or []
        if cits:
            lines.append(f"    citations: [{', '.join(_js_string(x) for x in cits)}],")
        sources = _emit_sources(t, citations)
        if sources:
            lines.append("    sources: [")
            for s in sources:
                note = f', note: {_js_string(s["note"])}' if s.get("note") else ""
                lines.append(
                    f"      {{ title: {_js_string(s['title'])}, url: {_js_string(s['url'])}{note} }},"
                )
            lines.append("    ],")
        lines.append("  },")
    lines.append("];")
    lines.append("")
    lines.append("window.CODEX = {")
    lines.append("  byId(id) {")
    lines.append("    return window.CODEX_CATALOG.find((t) => t.id === id) || null;")
    lines.append("  },")
    lines.append("  dependents(id) {")
    lines.append(
        "    return window.CODEX_CATALOG.filter((t) => (t.requires || []).includes(id));"
    )
    lines.append("  },")
    lines.append("  topicHref(topic, prefix) {")
    lines.append('    const p = prefix || "";')
    lines.append("    if (topic.path) return p + topic.path;")
    lines.append('    return p + "topic.html?id=" + encodeURIComponent(topic.id);')
    lines.append("  },")
    lines.append("};")
    lines.append("")
    return "\n".join(lines)


def generate_matrix_data_js(
    topics: dict, equations: dict, domains: list, methodologies: list
) -> str:
    """Browser data for discipline × methodology matrix."""
    payload = {
        "domains": domains,
        "methodologies": methodologies,
        "topics": [
            {
                "id": t["id"],
                "title": t["title"],
                "domain": t["domain"],
                "methodologies": t.get("methodologies") or [],
                "equations": t.get("equations") or [],
                "status": t.get("status"),
                "path": t.get("path"),
            }
            for t in topics.values()
        ],
        "equations": [
            {
                "id": e["id"],
                "name": e["name"],
                "domain": e.get("domain"),
                "methodologies": e.get("methodologies") or [],
                "latex": e.get("latex"),
                "harness_tools": e.get("harness_tools") or [],
                "related_topics": e.get("related_topics") or [],
            }
            for e in equations.values()
        ],
    }
    # counts for cells
    topic_cell: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    eq_cell: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for t in topics.values():
        for m in t.get("methodologies") or []:
            topic_cell[t["domain"]][m] += 1
    for e in equations.values():
        for m in e.get("methodologies") or []:
            eq_cell[e.get("domain") or "General"][m] += 1
    payload["topic_matrix"] = {d: dict(ms) for d, ms in topic_cell.items()}
    payload["equation_matrix"] = {d: dict(ms) for d, ms in eq_cell.items()}
    return (
        "/** GENERATED — python tools/build_knowledge.py */\n"
        f"window.CODEX_MATRIX = {json.dumps(payload, ensure_ascii=False, indent=2)};\n"
    )


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            clean = {k: v for k, v in row.items() if not str(k).startswith("_") and k != "body"}
            f.write(json.dumps(clean, ensure_ascii=False) + "\n")


def main() -> None:
    domains = load_domains()
    methodologies = load_methodologies()
    topics = load_topics()
    equations = load_equations()
    citations = load_citations()
    concepts = load_concepts()

    if not topics:
        raise SystemExit("No topics in content/topics — run migrate_catalog_to_topics.py first")

    catalog = generate_catalog_js(topics, domains, citations, methodologies)
    out = WEB_JS / "catalog.js"
    out.write_text(catalog, encoding="utf-8")
    print(f"wrote {out} ({len(topics)} topics)")

    matrix_js = generate_matrix_data_js(topics, equations, domains, methodologies)
    matrix_path = WEB_JS / "matrix-data.js"
    matrix_path.write_text(matrix_js, encoding="utf-8")
    print(f"wrote {matrix_path}")

    write_jsonl(DIST / "equations.jsonl", list(equations.values()))
    write_jsonl(DIST / "citations.jsonl", list(citations.values()))
    write_jsonl(DIST / "concepts.jsonl", list(concepts.values()))
    write_jsonl(DIST / "topics.jsonl", list(topics.values()))
    (DIST / "methodologies.json").write_text(
        json.dumps(methodologies, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    topic_cell: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    eq_cell: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for t in topics.values():
        for m in t.get("methodologies") or []:
            topic_cell[t["domain"]][m] += 1
    for e in equations.values():
        for m in e.get("methodologies") or []:
            eq_cell[e.get("domain") or "General"][m] += 1
    (DIST / "matrix.json").write_text(
        json.dumps(
            {
                "domains": [d["id"] for d in domains],
                "methodologies": [m["id"] for m in methodologies],
                "topics": {d: dict(ms) for d, ms in topic_cell.items()},
                "equations": {d: dict(ms) for d, ms in eq_cell.items()},
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    pack = {
        "version": 1,
        "counts": {
            "topics": len(topics),
            "equations": len(equations),
            "citations": len(citations),
            "concepts": len(concepts),
            "methodologies": len(methodologies),
        },
        "files": [
            "equations.jsonl",
            "topics.jsonl",
            "citations.jsonl",
            "concepts.jsonl",
            "methodologies.json",
            "matrix.json",
        ],
        "ssot": "knowledge/equations/*.yaml is the only authoritative equation store",
        "usage": (
            "Retrieve equation/concept/topic by id before answering quantitatively; "
            "navigate by domain or methodologies (matrix); "
            "call engineering-harness tools listed on equations/topics for arithmetic."
        ),
    }
    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / "index.json").write_text(json.dumps(pack, indent=2), encoding="utf-8")
    print(f"wrote {DIST} AI dist pack")


if __name__ == "__main__":
    main()
