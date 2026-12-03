# -*- coding: utf-8 -*-
"""One-shot / repeatable migration: web/js/catalog.js → content/topics/*.md."""
from __future__ import annotations

import re
from pathlib import Path

import yaml

from codex_knowledge import (
    CONTENT,
    ROOT,
    TOPIC_CONCEPT_MAP,
    TOPIC_EQUATION_MAP,
    TOPIC_HARNESS_TOOL_MAP,
    TOPIC_NOTEBOOK_MAP,
)

CATALOG_JS = ROOT / "web" / "js" / "catalog.js"


def _parse_js_string(s: str) -> str:
    return bytes(s, "utf-8").decode("unicode_escape") if "\\" in s else s


def _parse_sources(block: str) -> list[dict]:
    sources = []
    for m in re.finditer(
        r'\{\s*title:\s*"((?:\\.|[^"\\])*)"\s*,\s*url:\s*"((?:\\.|[^"\\])*)"(?:\s*,\s*note:\s*"((?:\\.|[^"\\])*)")?\s*\}',
        block,
    ):
        sources.append(
            {
                "title": _parse_js_string(m.group(1)),
                "url": _parse_js_string(m.group(2)),
                **({"note": _parse_js_string(m.group(3))} if m.group(3) else {}),
            }
        )
    return sources


def _parse_string_list(block: str, key: str) -> list[str]:
    m = re.search(rf"{key}:\s*\[(.*?)\]", block, re.S)
    if not m:
        return []
    return re.findall(r'"((?:\\.|[^"\\])*)"', m.group(1))


def extract_topics(text: str) -> list[dict]:
    # Split on top-level topic objects inside CODEX_CATALOG
    start = text.find("window.CODEX_CATALOG = [")
    if start < 0:
        raise SystemExit("CODEX_CATALOG not found")
    body = text[start:]
    topics = []
    for m in re.finditer(r"\{\s*id:\s*\"([^\"]+)\",", body):
        tid = m.group(1)
        # take until the matching closing brace at topic level — heuristic: next \n  },\n
        rest = body[m.start() :]
        end = re.search(r"\n  \},\n", rest)
        if not end:
            end = re.search(r"\n  \}\n\];", rest)
        if not end:
            continue
        block = rest[: end.start() + 1]
        title_m = re.search(r'title:\s*"((?:\\.|[^"\\])*)"', block)
        domain_m = re.search(r'domain:\s*"((?:\\.|[^"\\])*)"', block)
        status_m = re.search(r'status:\s*"((?:\\.|[^"\\])*)"', block)
        blurb_m = re.search(r'blurb:\s*"((?:\\.|[^"\\])*)"', block)
        path_m = re.search(r'path:\s*"((?:\\.|[^"\\])*)"', block)
        if not (title_m and domain_m and status_m and blurb_m):
            print("skip incomplete", tid)
            continue
        topic = {
            "id": tid,
            "title": _parse_js_string(title_m.group(1)),
            "domain": _parse_js_string(domain_m.group(1)),
            "status": _parse_js_string(status_m.group(1)),
            "blurb": _parse_js_string(blurb_m.group(1)),
            "tags": _parse_string_list(block, "tags"),
            "requires": _parse_string_list(block, "requires"),
            "sources": _parse_sources(block),
        }
        if path_m:
            topic["path"] = _parse_js_string(path_m.group(1))
        # enrich from knowledge maps
        if tid in TOPIC_EQUATION_MAP:
            topic["equations"] = TOPIC_EQUATION_MAP[tid]
        if tid in TOPIC_CONCEPT_MAP:
            topic["concepts"] = TOPIC_CONCEPT_MAP[tid]
        if tid in TOPIC_NOTEBOOK_MAP:
            topic["notebooks"] = TOPIC_NOTEBOOK_MAP[tid]
        if tid in TOPIC_HARNESS_TOOL_MAP:
            topic["harness_tools"] = TOPIC_HARNESS_TOOL_MAP[tid]
        topics.append(topic)
    return topics


def write_topic(topic: dict) -> Path:
    out_dir = CONTENT / "topics"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{topic['id']}.md"
    body = topic.pop("body", "")
    # Keep a short stub body pointing authors at the knowledge layer
    if not body:
        eqs = topic.get("equations") or []
        eq_line = (
            "Linked equations: " + ", ".join(f"`{e}`" for e in eqs)
            if eqs
            else "Add `equations:` ids from `knowledge/equations/` as this topic deepens."
        )
        body = (
            f"# {topic['title']}\n\n"
            f"{topic['blurb']}\n\n"
            f"{eq_line}\n\n"
            "Narrative HTML under `web/articles/` remains the current rendered outline; "
            "this Markdown file is the structural source for the topic graph and AI index.\n"
        )
    # dump front matter without body key
    fm = {k: v for k, v in topic.items() if not k.startswith("_") and v is not None}
    # Stable key order
    order = [
        "id",
        "title",
        "domain",
        "status",
        "path",
        "blurb",
        "tags",
        "requires",
        "equations",
        "concepts",
        "harness_tools",
        "notebooks",
        "citations",
        "sources",
    ]
    ordered = {k: fm[k] for k in order if k in fm}
    for k, v in fm.items():
        if k not in ordered:
            ordered[k] = v
    yaml_txt = yaml.safe_dump(ordered, sort_keys=False, allow_unicode=True)
    path.write_text(f"---\n{yaml_txt}---\n\n{body.lstrip()}", encoding="utf-8")
    return path


def main() -> None:
    text = CATALOG_JS.read_text(encoding="utf-8")
    topics = extract_topics(text)
    print(f"parsed {len(topics)} topics")
    for t in topics:
        p = write_topic(dict(t))  # copy
        print("wrote", p.relative_to(ROOT))


if __name__ == "__main__":
    main()
