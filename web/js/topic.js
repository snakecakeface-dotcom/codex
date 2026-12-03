(function () {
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

      <div class="stub-banner">
        <strong>Stub article.</strong> Structure, prerequisites, and web sources are in place;
        equations, worked examples, and harness-backed plots will deepen this page next.
      </div>

      <nav class="toc" aria-label="Contents">
        <strong>Contents</strong>
        <ol>
          <li><a href="#path">Learning path</a></li>
          <li><a href="#scope">Intended scope</a></li>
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

      <h2 id="scope">Intended scope</h2>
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
      </ul>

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
  }

  document.addEventListener("DOMContentLoaded", render);
})();
