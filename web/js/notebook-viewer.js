(function () {
  function esc(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function joinSource(src) {
    if (Array.isArray(src)) return src.join("");
    return src || "";
  }

  function simpleMarkdown(md) {
    // Minimal: paragraphs + inline code + headers. Good enough for notebook intros.
    let html = esc(md);
    html = html.replace(/^### (.+)$/gm, "<h3>$1</h3>");
    html = html.replace(/^## (.+)$/gm, "<h2>$1</h2>");
    html = html.replace(/^# (.+)$/gm, "<h2>$1</h2>");
    html = html.replace(/`([^`]+)`/g, "<code>$1</code>");
    html = html.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    html = html.replace(/\n\n/g, "</p><p>");
    return "<p>" + html + "</p>";
  }

  function renderOutput(out) {
    if (!out) return "";
    if (out.output_type === "stream") {
      return `<pre class="nb-stream">${esc(joinSource(out.text))}</pre>`;
    }
    if (out.output_type === "error") {
      return `<pre class="nb-error">${esc((out.traceback || [out.evalue || "error"]).join("\n"))}</pre>`;
    }
    if (out.data) {
      if (out.data["text/plain"]) {
        return `<pre class="nb-stream">${esc(joinSource(out.data["text/plain"]))}</pre>`;
      }
    }
    return "";
  }

  function renderNotebook(nb) {
    return (nb.cells || [])
      .map((cell, i) => {
        const src = joinSource(cell.source);
        if (cell.cell_type === "markdown") {
          return `<section class="nb-cell nb-md" data-cell="${i}">${simpleMarkdown(src)}</section>`;
        }
        if (cell.cell_type === "code") {
          const outs = (cell.outputs || []).map(renderOutput).join("");
          return `<section class="nb-cell nb-code" data-cell="${i}">
            <div class="nb-code-label">In [${cell.execution_count ?? " "}]</div>
            <pre class="nb-source"><code>${esc(src)}</code></pre>
            ${outs ? `<div class="nb-outputs">${outs}</div>` : `<p class="muted">No saved outputs — run locally (or JupyterLite later) to compute.</p>`}
          </section>`;
        }
        return "";
      })
      .join("");
  }

  function notebooksForArticle(articleId) {
    return (window.CODEX_NOTEBOOKS || []).filter((n) =>
      (n.article_ids || []).includes(articleId)
    );
  }

  function fillArticleCards() {
    const articleId =
      new URLSearchParams(location.search).get("id") ||
      (location.pathname.match(/articles\/([^/]+)\.html$/) || [])[1];
    if (!articleId) return;
    const hits = notebooksForArticle(articleId);
    if (!hits.length) return;

    let mount = document.querySelector("[data-notebook-cards]");
    if (!mount) {
      const article = document.querySelector("article.article");
      if (!article) return;
      mount = document.createElement("div");
      mount.setAttribute("data-notebook-cards", "");
      const anchor =
        article.querySelector(".meta-row") || article.querySelector(".article-lead");
      if (anchor && anchor.nextSibling) {
        article.insertBefore(mount, anchor.nextSibling);
      } else {
        article.appendChild(mount);
      }
    }

    const prefix = location.pathname.includes("/articles/") ? "../" : "";
    mount.innerHTML = `
      <div class="notebook-card">
        <h3>Try interactively</h3>
        <p>Jupyter demos for this topic — view cells here; run fully in local Jupyter (in-browser JupyterLite planned next).</p>
        <ul class="see-also">
          ${hits
            .map(
              (n) =>
                `<li><a href="${prefix}notebook.html?id=${encodeURIComponent(n.id)}">${n.title}</a></li>`
            )
            .join("")}
        </ul>
      </div>`;
  }

  async function loadViewer() {
    const root = document.querySelector("[data-notebook-root]");
    if (!root) return;
    const id = new URLSearchParams(location.search).get("id");
    const meta = (window.CODEX_NOTEBOOKS || []).find((n) => n.id === id);
    if (!meta) {
      root.innerHTML = `<h1 class="article-title">Notebook not found</h1>
        <p><a href="notebooks.html">Back to notebooks</a></p>`;
      return;
    }
    document.title = `${meta.title} — Codex`;
    const prefix = location.pathname.includes("/articles/") ? "../" : "";
    root.innerHTML = `<p class="breadcrumb"><a href="index.html">Codex</a> · <a href="notebooks.html">Notebooks</a></p>
      <h1 class="article-title">${meta.title}</h1>
      <p class="article-lead">${meta.blurb}</p>
      <div class="meta-row">
        <span class="chip">${meta.domain}</span>
        <span class="chip neutral">notebook</span>
      </div>
      <div class="notebook-card">
        <h3>Run interactively (local)</h3>
        <pre class="code-sample">cd C:\\code\\codex
C:\\code\\engineering-harness\\.venv\\Scripts\\python.exe -m pip install notebook matplotlib numpy scipy sympy
C:\\code\\engineering-harness\\.venv\\Scripts\\python.exe -m notebook notebooks
# open ${meta.file.split("/").pop()}</pre>
        <p class="muted">Packages: ${(meta.requires_packages || []).join(", ")}. In-browser JupyterLite is planned — see repo <code>docs/NOTEBOOKS.md</code>.</p>
      </div>
      <p>Related articles:
        ${(meta.article_ids || [])
          .map((aid) => {
            const t = window.CODEX?.byId(aid);
            if (!t) return aid;
            return `<a href="${window.CODEX.topicHref(t, prefix)}">${t.title}</a>`;
          })
          .join(" · ")}
      </p>
      <div data-nb-cells class="nb-wrap"><p class="muted">Loading notebook…</p></div>`;

    try {
      const res = await fetch(meta.file);
      if (!res.ok) throw new Error(res.statusText);
      const nb = await res.json();
      root.querySelector("[data-nb-cells]").innerHTML = renderNotebook(nb);
    } catch (err) {
      root.querySelector("[data-nb-cells]").innerHTML =
        `<p class="stub-banner">Could not load <code>${meta.file}</code>: ${esc(err.message)}</p>`;
    }
  }

  function fillIndex() {
    const list = document.querySelector("[data-notebook-index]");
    if (!list) return;
    list.innerHTML = (window.CODEX_NOTEBOOKS || [])
      .map(
        (n) => `<li><a href="notebook.html?id=${encodeURIComponent(n.id)}">
          <div class="list-title">${n.title} <span class="chip neutral">${n.domain}</span></div>
          <p class="list-blurb">${n.blurb}</p>
        </a></li>`
      )
      .join("");

    const harness = document.querySelector("[data-harness-notebooks]");
    if (harness) {
      harness.innerHTML = (window.CODEX_HARNESS_NOTEBOOKS || [])
        .map(
          (n) => `<li>
            <div class="list-title">${n.title}</div>
            <p class="list-blurb"><code>${n.path}</code> — open with Jupyter from the harness repo (Codex does not modify these).</p>
          </li>`
        )
        .join("");
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    fillIndex();
    fillArticleCards();
    loadViewer();
  });
})();
