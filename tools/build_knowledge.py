# -*- coding: utf-8 -*-
"""Build presentation + AI dist from knowledge/ and content/."""
from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from codex_knowledge import (
    DIST,
    ROOT,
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
    topics: dict,
    domains: list,
    citations: dict,
    methodologies: list,
    equations: dict | None = None,
    concepts: dict | None = None,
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
        lines.append(f"    body: {_js_string(t.get('body') or '')},")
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
        topic_concepts = t.get("concepts") or []
        if topic_concepts:
            lines.append(
                f"    concepts: [{', '.join(_js_string(x) for x in topic_concepts)}],"
            )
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
    lines.append("  equation(id) {")
    lines.append("    return (window.CODEX_EQUATIONS || {})[id] || null;")
    lines.append("  },")
    lines.append("  concept(id) {")
    lines.append("    return (window.CODEX_CONCEPTS || {})[id] || null;")
    lines.append("  },")
    lines.append("};")
    lines.append("")
    if equations is not None:
        eq_browser = {
            eid: {
                "id": e["id"],
                "name": e.get("name"),
                "latex": e.get("latex"),
                "domain": e.get("domain"),
                "blurb": e.get("blurb"),
                "lifecycle": (e.get("lifecycle") or {}).get("status"),
                "harness_tools": e.get("harness_tools") or [],
            }
            for eid, e in equations.items()
        }
        lines.append(
            f"window.CODEX_EQUATIONS = {json.dumps(eq_browser, ensure_ascii=False, indent=2)};"
        )
        lines.append("")
    if concepts is not None:
        concept_browser = {
            cid: {
                "id": c["id"],
                "name": c.get("name"),
                "blurb": c.get("blurb"),
                "equations": c.get("equations") or [],
            }
            for cid, c in concepts.items()
        }
        lines.append(
            f"window.CODEX_CONCEPTS = {json.dumps(concept_browser, ensure_ascii=False, indent=2)};"
        )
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


def write_jsonl(path: Path, rows: list[dict], *, include_body: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            clean = {
                k: v
                for k, v in row.items()
                if not str(k).startswith("_") and (include_body or k != "body")
            }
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

    catalog = generate_catalog_js(
        topics, domains, citations, methodologies, equations, concepts
    )
    out = WEB_JS / "catalog.js"
    out.write_text(catalog, encoding="utf-8")
    print(f"wrote {out} ({len(topics)} topics, {len(equations)} equations)")

    matrix_js = generate_matrix_data_js(topics, equations, domains, methodologies)
    matrix_path = WEB_JS / "matrix-data.js"
    matrix_path.write_text(matrix_js, encoding="utf-8")
    print(f"wrote {matrix_path}")

    write_jsonl(DIST / "equations.jsonl", list(equations.values()))
    write_jsonl(DIST / "citations.jsonl", list(citations.values()))
    write_jsonl(DIST / "concepts.jsonl", list(concepts.values()))
    write_jsonl(DIST / "topics.jsonl", list(topics.values()), include_body=True)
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

    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    files = [
        "equations.jsonl",
        "topics.jsonl",
        "citations.jsonl",
        "concepts.jsonl",
        "methodologies.json",
        "matrix.json",
        "pack_manifest.json",
    ]
    retrieval_guidance = (
        "Resolve eq.*/concept.*/cite.*/topic ids from this pack before inventing formulas. "
        "Treat knowledge/equations latex as SSOT; sources.wikidata is provenance only. "
        "Prefer lifecycle.status reviewed|canonical. Navigate by domain × methodologies (matrix). "
        "For arithmetic, call engineering-harness tools named on harness_tools — never silent substitution."
    )
    pack = {
        "version": 2,
        "generated_at": generated_at,
        "counts": {
            "topics": len(topics),
            "equations": len(equations),
            "citations": len(citations),
            "concepts": len(concepts),
            "methodologies": len(methodologies),
        },
        "files": files,
        "ssot": "knowledge/equations/*.yaml is the only authoritative equation store",
        "usage": retrieval_guidance,
    }
    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / "index.json").write_text(json.dumps(pack, indent=2), encoding="utf-8")

    manifest = {
        "name": "codex-knowledge-pack",
        "version": 2,
        "generated_at": generated_at,
        "counts": pack["counts"],
        "ssot": pack["ssot"],
        "retrieval_guidance": retrieval_guidance,
        "entrypoints": {
            "index": "knowledge/dist/index.json",
            "equations": "knowledge/dist/equations.jsonl",
            "topics": "knowledge/dist/topics.jsonl",
            "matrix": "knowledge/dist/matrix.json",
            "llms_txt": "llms.txt",
        },
        "id_patterns": {
            "equation": "eq.<domain>.<name>",
            "citation": "cite.<slug>",
            "concept": "concept.<slug>",
            "topic": "<slug>",
        },
        "files": files,
    }
    (DIST / "pack_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    eq_lines = []
    for e in sorted(equations.values(), key=lambda x: x["id"]):
        life = (e.get("lifecycle") or {}).get("status") or ""
        qid = e.get("wikidata_qid") or ""
        eq_lines.append(
            f"- `{e['id']}` — {e.get('name')} "
            f"(domain={e.get('domain')}; lifecycle={life or 'n/a'}; wikidata={qid or '-'})"
        )
    llms = "\n".join(
        [
            "# Codex knowledge pack",
            "",
            "> Engineering learning wiki + AI reference layer. Equations are SSOT under knowledge/equations/.",
            "",
            "## Entry points",
            "",
            "- Pack index: knowledge/dist/index.json",
            "- Pack manifest: knowledge/dist/pack_manifest.json",
            "- Equations JSONL: knowledge/dist/equations.jsonl",
            "- Topics JSONL: knowledge/dist/topics.jsonl (topic graph + authored Markdown bodies)",
            "- Matrix: knowledge/dist/matrix.json / web/matrix.html",
            "- Agent workflows: AGENTS.md",
            "",
            "## Retrieval contract",
            "",
            "1. Look up `eq.*` / `concept.*` / topic slug by id before quantitative claims.",
            "2. Cite the equation id; do not treat KaTeX HTML as authority.",
            "3. Use `sources.wikidata` only as provenance; Codex `latex` wins on conflict.",
            "4. Call harness tools listed in `harness_tools` for unit-safe arithmetic.",
            "",
            "## Equations in pack",
            "",
            *eq_lines,
            "",
            "## Full dump",
            "",
            "See llms-full.txt for concatenated JSONL summaries.",
            "",
        ]
    )
    (ROOT / "llms.txt").write_text(llms, encoding="utf-8")

    full_chunks = [
        "# Codex llms-full",
        "",
        f"generated_at: {generated_at}",
        "",
        "## equations.jsonl",
        "",
    ]
    for e in sorted(equations.values(), key=lambda x: x["id"]):
        full_chunks.append(json.dumps(e, ensure_ascii=False))
    full_chunks += ["", "## topics.jsonl (topic records and authored Markdown bodies)", ""]
    for t in sorted(topics.values(), key=lambda x: x["id"]):
        slim = {
            "id": t["id"],
            "title": t.get("title"),
            "domain": t.get("domain"),
            "status": t.get("status"),
            "equations": t.get("equations") or [],
            "methodologies": t.get("methodologies") or [],
            "requires": t.get("requires") or [],
            "citations": t.get("citations") or [],
            "harness_tools": t.get("harness_tools") or [],
            "blurb": t.get("blurb"),
            "body": t.get("body") or "",
        }
        full_chunks.append(json.dumps(slim, ensure_ascii=False))
    (ROOT / "llms-full.txt").write_text("\n".join(full_chunks) + "\n", encoding="utf-8")

    print(f"wrote {DIST} AI dist pack")
    print(f"wrote {ROOT / 'llms.txt'}")
    print(f"wrote {ROOT / 'llms-full.txt'}")


if __name__ == "__main__":
    main()

