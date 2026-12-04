# -*- coding: utf-8 -*-
"""Refresh web/articles/*.html from topic Markdown for topics that set path:.

The hand-authored additive manufacturing article is left unchanged.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "content" / "topics"
ARTICLES = ROOT / "web" / "articles"
SKIP = {"additive-manufacturing-intro"}


def load_topic(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    _, fm, body = text.split("---", 2)
    meta = yaml.safe_load(fm) or {}
    return meta, body.strip() + "\n"


def slug(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return s or "section"


def inline(text: str, article_ids: set[str]) -> str:
    code: list[str] = []

    def stash(match: re.Match) -> str:
        code.append(match.group(1))
        return f"\u0000{len(code) - 1}\u0000"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text)

    def link(match: re.Match) -> str:
        label, url = match.group(1), match.group(2)
        topic = re.fullmatch(r"topic\.html\?id=([A-Za-z0-9._-]+)", url)
        if topic and topic.group(1) in article_ids:
            url = f"{topic.group(1)}.html"
        elif topic:
            url = f"../topic.html?id={topic.group(1)}"
        external = url.startswith("http")
        extra = ' target="_blank" rel="noopener noreferrer"' if external else ""
        return f'<a href="{html.escape(url, quote=True)}"{extra}>{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = re.sub(r"\[(eq\.[A-Za-z0-9._-]+)\]", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"\$([^$]+)\$", r"\(\1\)", text)

    def restore(match: re.Match) -> str:
        return f"<code>{html.escape(code[int(match.group(1))])}</code>"

    return re.sub(r"\u0000(\d+)\u0000", restore, text)


def is_sep(row: str) -> bool:
    return bool(re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?", row.strip()))


def split_row(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def render_table(rows: list[str], article_ids: set[str]) -> str:
    parsed = [split_row(r) for r in rows if not is_sep(r)]
    if not parsed:
        return ""
    head = "".join(f"<th>{inline(c, article_ids)}</th>" for c in parsed[0])
    body = []
    for cells in parsed[1:]:
        body.append("<tr>" + "".join(f"<td>{inline(c, article_ids)}</td>" for c in cells) + "</tr>")
    return f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(body)}</tbody></table>"


def render_body(markdown: str, title: str, article_ids: set[str]) -> tuple[str, list[tuple[str, str]]]:
    lines = markdown.splitlines()
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    i = 0
    para: list[str] = []

    def flush_para() -> None:
        if para:
            out.append(f"<p>{inline(' '.join(para), article_ids)}</p>")
            para.clear()

    while i < len(lines):
        raw = lines[i]
        trimmed = raw.strip()
        if not trimmed:
            flush_para()
            i += 1
            continue
        if trimmed.startswith("```"):
            flush_para()
            buf: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(buf))}</code></pre>")
            continue
        if trimmed == "$$":
            flush_para()
            math: list[str] = []
            i += 1
            while i < len(lines) and lines[i].strip() != "$$":
                math.append(lines[i])
                i += 1
            i += 1
            label = ""
            if i < len(lines):
                nxt = lines[i].strip()
                m = re.fullmatch(r"\[(eq\.[A-Za-z0-9._-]+)\]", nxt)
                if m:
                    label = m.group(1)
                    i += 1
            latex = "\n".join(math)
            if label:
                out.append(
                    '<div class="equation-block">'
                    f'<div class="eq-label">{html.escape(label)}</div>'
                    f"$$\n{latex}\n$$</div>"
                )
            else:
                out.append(f'<div class="math-display">$$\n{latex}\n$$</div>')
            continue
        if trimmed.startswith("|") and "|" in trimmed[1:]:
            flush_para()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            out.append(render_table(rows, article_ids))
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", trimmed)
        if heading:
            flush_para()
            level = len(heading.group(1))
            text = heading.group(2).strip()
            if level == 1 and text == title:
                i += 1
                continue
            hid = slug(text)
            tag = min(6, level + 1)
            if level == 2:
                toc.append((hid, text))
            out.append(f'<h{tag} id="{hid}">{inline(text, article_ids)}</h{tag}>')
            i += 1
            continue
        if re.match(r"^[-*+]\s+", trimmed) or re.match(r"^\d+[.)]\s+", trimmed):
            flush_para()
            ordered = bool(re.match(r"^\d+[.)]\s+", trimmed))
            items = []
            while i < len(lines):
                cur = lines[i].strip()
                m = re.match(r"^(?:[-*+]|\d+[.)])\s+(.+)$", cur)
                if not m:
                    break
                items.append(f"<li>{inline(m.group(1), article_ids)}</li>")
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        para.append(trimmed)
        i += 1
    flush_para()
    return "\n".join(out), toc


def page(meta: dict, body_html: str, toc: list[tuple[str, str]], sources: list[dict]) -> str:
    title = meta.get("title") or meta.get("id")
    domain = meta.get("domain") or ""
    blurb = html.escape(meta.get("blurb") or "")
    toc_html = "\n".join(
        f'            <li><a href="#{hid}">{html.escape(label)}</a></li>' for hid, label in toc
    )
    refs = []
    for src in sources:
        url = html.escape(src.get("url") or "", quote=True)
        name = html.escape(src.get("title") or url)
        note = f" — {html.escape(src['note'])}" if src.get("note") else ""
        refs.append(f'          <li><cite><a href="{url}">{name}</a></cite>{note}</li>')
    ref_block = "\n".join(refs) or "          <li>Sources pending.</li>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(str(title))} — Codex</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <link rel="stylesheet" href="../css/site.css" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}},{{left:'\\\\(',right:'\\\\)',display:false}}]}})"></script>
</head>
<body>
  <header class="site-header">
    <a class="brand" href="../index.html">
      <span class="brand-mark">Codex</span>
      <span class="brand-tag">Engineering wiki</span>
    </a>
    <div class="search-wrap">
      <input type="search" data-search placeholder="Search articles…" aria-label="Search articles" autocomplete="off" />
      <ul class="search-results" data-search-results></ul>
    </div>
    <nav class="header-links">
      <a href="../matrix.html">Matrix</a>
      <a href="../graph.html">Graph</a>
      <a href="../about.html">About</a>
    </nav>
  </header>

  <div class="layout">
    <aside class="sidebar">
      <h2>Domains</h2>
      <ul class="nav-domains" data-domain-nav></ul>
      <h2>Path</h2>
      <ul class="nav-articles" data-article-nav></ul>
    </aside>

    <main class="main">
      <article class="article">
        <p class="breadcrumb"><a href="../index.html">Codex</a> · <a href="../domain.html?name={html.escape(str(domain), quote=True)}">{html.escape(str(domain))}</a></p>
        <h1 class="article-title">{html.escape(str(title))}</h1>
        <p class="article-lead">{blurb}</p>
        <div class="meta-row">
          <span class="chip">{html.escape(str(domain))}</span>
          <span class="chip neutral">outline</span>
        </div>
        <nav class="toc" aria-label="Contents">
          <strong>Contents</strong>
          <ol>
{toc_html}
          </ol>
        </nav>

        {body_html}

        <h2 id="references">References</h2>
        <ol class="references">
{ref_block}
        </ol>
      </article>
    </main>
  </div>

  <footer class="site-footer">
    Codex · <a href="../matrix.html">Matrix</a>
  </footer>

  <script src="../js/catalog.js"></script>
  <script src="../js/app.js"></script>
</body>
</html>
"""


def main() -> None:
    topics = [p for p in TOPICS.rglob("*.md") if p.is_file() and p.name.lower() != "readme.md"]
    metas = []
    for path in topics:
        meta, body = load_topic(path)
        meta["_body"] = body
        metas.append(meta)
    article_ids = set()
    for meta in metas:
        rel = str(meta.get("path") or "")
        if rel.startswith("articles/") and rel.endswith(".html"):
            article_ids.add(Path(rel).stem)
    written = 0
    for meta in metas:
        tid = meta.get("id")
        if tid in SKIP:
            continue
        rel = str(meta.get("path") or "")
        if not rel.startswith("articles/"):
            continue
        body_html, toc = render_body(meta["_body"], str(meta.get("title") or ""), article_ids)
        sources = list(meta.get("sources") or [])
        dest = ARTICLES / Path(rel).name
        dest.write_text(page(meta, body_html, toc, sources), encoding="utf-8")
        written += 1
        print("wrote", dest.name)
    print(f"done written={written}")


if __name__ == "__main__":
    main()
