(function () {

  function escapeHtml(value) {
    return String(value).replace(/[&<>"]/g, (char) => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
    })[char]);
  }

  function inlineMarkdown(value) {
    const code = [];
    let text = value.replace(/`([^`]+)`/g, (_, source) => {
      const marker = `\u0000${code.length}\u0000`;
      code.push(source);
      return marker;
    });
    text = escapeHtml(text)
      .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+|topic\.html\?id=[A-Za-z0-9._-]+)\)/g, (_, label, url) => {
        const external = /^https?:\/\//.test(url);
        return `<a href="${url}"${external ? ' target="_blank" rel="noopener noreferrer"' : ""}>${label}</a>`;
      })
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*([^*]+)\*/g, "<em>$1</em>")
      .replace(/\$([^$]+)\$/g, "\\($1\\)");
    return text.replace(/\u0000(\d+)\u0000/g, (_, index) => `<code>${escapeHtml(code[index])}</code>`);
  }

  function splitTableRow(row) {
    return row.replace(/^\|/, "").replace(/\|$/, "").split("|").map((cell) => cell.trim());
  }

  function isTableSeparator(row) {
    return /^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?$/.test(row.trim());
  }

  function renderTable(rows) {
    const parsed = rows.filter((row) => !isTableSeparator(row)).map(splitTableRow);
    if (!parsed.length) return "";
    const header = parsed[0];
    const body = parsed.slice(1);
    const head = `<thead><tr>${header.map((cell) => `<th>${inlineMarkdown(cell)}</th>`).join("")}</tr></thead>`;
    const bodyHtml = body
      .map((cells) => `<tr>${cells.map((cell) => `<td>${inlineMarkdown(cell)}</td>`).join("")}</tr>`)
      .join("");
    return `<table>${head}<tbody>${bodyHtml}</tbody></table>`;
  }

  function renderMarkdown(markdown, title) {
    const output = [];
    const lines = String(markdown || "").split(/\r?\n/);
    let paragraph = [];
    let listType = "";
    let listItems = [];
    let codeLines = null;
    let mathLines = null;

    const flushParagraph = () => {
      if (paragraph.length) {
        output.push(`<p>${inlineMarkdown(paragraph.join(" "))}</p>`);
        paragraph = [];
      }
    };
    const flushList = () => {
      if (listType) {
        output.push(`<${listType}>${listItems.join("")}</${listType}>`);
        listType = "";
        listItems = [];
      }
    };

    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      const trimmed = line.trim();
      if (codeLines) {
        if (trimmed.startsWith("```")) {
          output.push(`<pre><code>${escapeHtml(codeLines.join("\n"))}</code></pre>`);
          codeLines = null;
        } else {
          codeLines.push(line);
        }
        continue;
      }
      if (mathLines) {
        if (trimmed === "$$") {
          output.push(`<div class="math-display">$$${escapeHtml(mathLines.join("\n"))}$$</div>`);
          mathLines = null;
        } else {
          mathLines.push(line);
        }
        continue;
      }
      if (trimmed.startsWith("```")) {
        flushParagraph();
        flushList();
        codeLines = [];
        continue;
      }
      if (trimmed === "$$") {
        flushParagraph();
        flushList();
        mathLines = [];
        continue;
      }
      if (trimmed.startsWith("|") && trimmed.slice(1).includes("|")) {
        flushParagraph();
        flushList();
        const tableRows = [];
        while (i < lines.length && lines[i].trim().startsWith("|")) {
          tableRows.push(lines[i].trim());
          i += 1;
        }
        i -= 1;
        output.push(renderTable(tableRows));
        continue;
      }
      const heading = /^(#{1,6})\s+(.+)$/.exec(trimmed);
      if (heading) {
        flushParagraph();
        flushList();
        if (heading[1].length === 1 && heading[2].trim() === title) continue;
        const level = Math.min(6, heading[1].length + 1);
        output.push(`<h${level}>${inlineMarkdown(heading[2])}</h${level}>`);
        continue;
      }
      const item = /^[-*+]\s+(.+)$/.exec(trimmed);
      const orderedItem = /^\d+[.)]\s+(.+)$/.exec(trimmed);
      if (item || orderedItem) {
        flushParagraph();
        const type = orderedItem ? "ol" : "ul";
        if (listType && listType !== type) flushList();
        if (!listType) listType = type;
        listItems.push(`<li>${inlineMarkdown((item || orderedItem)[1])}</li>`);
        continue;
      }
      if (!trimmed) {
        flushParagraph();
        flushList();
        continue;
      }
      paragraph.push(trimmed);
    }
    flushParagraph();
    flushList();
    if (codeLines) output.push(`<pre><code>${escapeHtml(codeLines.join("\n"))}</code></pre>`);
    if (mathLines) output.push(`<div class="math-display">$$${escapeHtml(mathLines.join("\n"))}$$</div>`);
    return output.join("\n");
  }

  function render() {
    const id = new URLSearchParams(location.search).get("id");
    const root = document.querySelector("[data-topic-root]");
    if (!root) return;

    const topic = window.CODEX?.byId(id);
    if (!topic) {
      root.innerHTML = `
        <p class="breadcrumb"><a href="index.html">Codex</a></p>
        <h1 class="article-title">Topic not found</h1>
        <p class="article-lead">No catalog entry for <code>${id || "(missing id)"}</code>.</p>
        <p><a href="graph.html">Browse the knowledge graph</a></p>`;
      return;
    }

    if (topic.path) {
      location.replace(topic.path);
      return;
    }

    document.title = `${topic.title} — Codex`;

    const requires = (topic.requires || [])
      .map((rid) => window.CODEX.byId(rid))
      .filter(Boolean);
    const leadsTo = window.CODEX.dependents(topic.id);

    const sources = (topic.sources || [])
      .map(
        (s) =>
          `<li><cite><a href="${s.url}" target="_blank" rel="noopener noreferrer">${s.title}</a></cite>
           ${s.note ? ` — ${s.note}` : ""}</li>`
      )
      .join("");

    const equations = (topic.equations || [])
      .map((id) => `<li><code>${id}</code></li>`)
      .join("");
    const tools = (topic.harness_tools || [])
      .map((id) => `<li><code>${id}</code></li>`)
      .join("");
    const concepts = (topic.concepts || [])
      .map((id) => `<li><code>${id}</code></li>`)
      .join("");
    const articleBody =
      topic.status === "outline" && topic.body
        ? renderMarkdown(topic.body, topic.title)
        : "";

    const reqLinks = requires.length
      ? `<ul class="see-also">${requires
          .map((t) => `<li><a href="${window.CODEX.topicHref(t)}">${t.title}</a></li>`)
          .join("")}</ul>`
      : `<p class="muted">No prerequisites — a starting node.</p>`;

    const nextLinks = leadsTo.length
      ? `<ul class="see-also">${leadsTo
          .map((t) => `<li><a href="${window.CODEX.topicHref(t)}">${t.title}</a></li>`)
          .join("")}</ul>`
      : `<p class="muted">No dependents listed yet.</p>`;

    root.innerHTML = `
      <p class="breadcrumb"><a href="index.html">Codex</a> ·
        <a href="domain.html?name=${encodeURIComponent(topic.domain)}">${topic.domain}</a></p>
      <h1 class="article-title">${topic.title}</h1>
      <p class="article-lead">${topic.blurb}</p>
      <div class="meta-row">
        <span class="chip">${topic.domain}</span>
        <span class="chip neutral">${topic.status}</span>
        ${(topic.tags || []).map((t) => `<span class="chip neutral">${t}</span>`).join("")}
      </div>

      ${articleBody ? "" : `
      <div class="stub-banner">
        <strong>Stub article.</strong> Structure, prerequisites, and web sources are in place;
        equations, worked examples, and harness-backed plots will deepen this page next.
      </div>`}

      <nav class="toc" aria-label="Contents">
        <strong>Contents</strong>
        <ol>
          <li><a href="#path">Learning path</a></li>
          ${articleBody ? `<li><a href="#article">Article</a></li>` : `<li><a href="#scope">Intended scope</a></li>`}
          <li><a href="#knowledge">Knowledge kernel</a></li>
          <li><a href="#sources">Web sources</a></li>
        </ol>
      </nav>

      <h2 id="path">Learning path</h2>
      <h3>Requires</h3>
      ${reqLinks}
      <h3>Builds toward</h3>
      ${nextLinks}
      <p><a href="graph.html?focus=${encodeURIComponent(topic.id)}">View in knowledge graph</a></p>

      ${articleBody
        ? `<h2 id="article">Article</h2><div class="topic-body">${articleBody}</div>`
        : `<h2 id="scope">Intended scope</h2>
      <p>
        When expanded, this topic will include governing ideas and notation, keyed equations,
        at least one worked example, links into the engineering harness where a tool exists,
        and the cited web sources below (plus primary literature as depth increases).
      </p>
      <ul>
        <li>Definitions and assumptions learners must state</li>
        <li>Core equations / algorithms (KaTeX + optional SymPy check)</li>
        <li>Worked numeric example with unit-safe workflow</li>
        <li>See-also edges already encoded in the catalog graph</li>
      </ul>`}

      <h2 id="knowledge">Knowledge kernel links</h2>
      <p class="muted">Stable IDs from <code>knowledge/</code> — the AI-referenceable layer.</p>
      ${
        equations
          ? `<h3>Equations</h3><ul>${equations}</ul>`
          : `<p class="muted">No equation IDs linked yet.</p>`
      }
      ${concepts ? `<h3>Concepts</h3><ul>${concepts}</ul>` : ""}
      ${
        tools
          ? `<h3>Harness tools</h3><ul>${tools}</ul>`
          : `<p class="muted">No harness tools linked (theory-only or not yet mapped).</p>`
      }

      <h2 id="sources">Web sources</h2>
      <ol class="references">${sources || "<li>Sources pending — do not expand without citations.</li>"}</ol>
    `;
    if (articleBody && window.renderMathInElement) {
      window.renderMathInElement(root, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "\\[", right: "\\]", display: true },
          { left: "\\(", right: "\\)", display: false },
        ],
      });
    }
  }

  document.addEventListener("DOMContentLoaded", render);
})();
