(function () {
  const catalog = window.CODEX_CATALOG || [];
  const CODEX = window.CODEX || {};

  function currentArticleId() {
    const q = new URLSearchParams(location.search).get("id");
    if (q) return q;
    const match = location.pathname.match(/articles\/([^/]+)\.html$/);
    return match ? match[1] : null;
  }

  function basePrefix() {
    return location.pathname.includes("/articles/") ? "../" : "";
  }

  function topicHref(topic) {
    return CODEX.topicHref ? CODEX.topicHref(topic, basePrefix()) : basePrefix() + "topic.html?id=" + topic.id;
  }

  function fillDomainNav() {
    const list = document.querySelector("[data-domain-nav]");
    if (!list) return;
    const prefix = basePrefix();
    const domains = window.CODEX_DOMAINS || [];
    list.innerHTML = domains
      .map((d) => `<li><a href="${prefix}domain.html?name=${encodeURIComponent(d.id)}">${d.id}</a></li>`)
      .join("");
  }

  function fillDomainGrid() {
    const grid = document.querySelector("[data-domain-grid]");
    if (!grid) return;
    const domains = window.CODEX_DOMAINS || [];
    grid.innerHTML = domains
      .map(
        (d) =>
          `<a class="domain-card" href="domain.html?name=${encodeURIComponent(d.id)}">` +
          `<h3>${d.id}</h3>` +
          `<p>${d.blurb || ""}</p>` +
          `</a>`
      )
      .join("");
  }

  function fillSidebar() {
    fillDomainNav();
    const list = document.querySelector("[data-article-nav]");
    if (!list) return;
    const active = currentArticleId();
    const activeTopic = active ? catalog.find((t) => t.id === active) : null;

    if (activeTopic) {
      const req = (activeTopic.requires || [])
        .map((id) => catalog.find((t) => t.id === id))
        .filter(Boolean);
      const next = CODEX.dependents ? CODEX.dependents(activeTopic.id) : [];
      let html = "";
      if (req.length) {
        html += `<li class="nav-label">Requires</li>`;
        html += req.map((a) => `<li><a href="${topicHref(a)}">${a.title}</a></li>`).join("");
      }
      html += `<li class="nav-label">This topic</li>`;
      html += `<li><a class="active" href="${topicHref(activeTopic)}">${activeTopic.title}</a></li>`;
      if (next.length) {
        html += `<li class="nav-label">Builds toward</li>`;
        html += next
          .slice(0, 8)
          .map((a) => `<li><a href="${topicHref(a)}">${a.title}</a></li>`)
          .join("");
      }
      list.innerHTML = html;
      return;
    }

    // Home / utility pages: show a short sampler per domain (prefer catalog order)
    const byDomain = {};
    catalog.forEach((t) => {
      (byDomain[t.domain] ||= []).push(t);
    });
    const domainOrder = (window.CODEX_DOMAINS || []).map((d) => d.id);
    const domainIds = domainOrder.length
      ? domainOrder.filter((id) => byDomain[id])
      : Object.keys(byDomain);
    list.innerHTML = domainIds
      .flatMap((dom) => {
        const items = byDomain[dom].slice(0, 1);
        return [
          `<li class="nav-label">${dom}</li>`,
          ...items.map((a) => `<li><a href="${topicHref(a)}">${a.title}</a></li>`),
        ];
      })
      .join("");
  }

  function wireSearch() {
    const input = document.querySelector("[data-search]");
    const results = document.querySelector("[data-search-results]");
    if (!input || !results) return;

    function render(query) {
      const q = query.trim().toLowerCase();
      if (!q) {
        results.classList.remove("open");
        results.innerHTML = "";
        return;
      }
      const hits = catalog.filter((a) => {
        const hay = [a.title, a.domain, a.blurb, a.status, ...(a.tags || [])]
          .join(" ")
          .toLowerCase();
        return hay.includes(q);
      });
      if (!hits.length) {
        results.innerHTML = `<li><span class="meta">No topics match “${q}”</span></li>`;
        results.classList.add("open");
        return;
      }
      results.innerHTML = hits
        .slice(0, 20)
        .map(
          (a) =>
            `<li><a href="${topicHref(a)}"><span>${a.title}</span><span class="meta">${a.domain} · ${a.status} · ${a.blurb}</span></a></li>`
        )
        .join("");
      results.classList.add("open");
    }

    input.addEventListener("input", () => render(input.value));
    input.addEventListener("focus", () => {
      if (input.value.trim()) render(input.value);
    });
    document.addEventListener("click", (e) => {
      if (!e.target.closest(".search-wrap")) results.classList.remove("open");
    });
  }

  function fillHomeList() {
    const list = document.querySelector("[data-home-articles]");
    if (!list) return;
    const outlines = catalog.filter((t) => t.status === "outline");
    const stubs = catalog.filter((t) => t.status === "stub").slice(0, 12);
    const show = [...outlines, ...stubs].slice(0, 16);
    list.innerHTML = show
      .map(
        (a) =>
          `<li><a href="${topicHref(a)}"><div class="list-title">${a.title} <span class="chip ${a.status === "stub" ? "neutral" : ""}">${a.status}</span></div><p class="list-blurb">${a.domain} — ${a.blurb}</p></a></li>`
      )
      .join("");
  }

  function fillStats() {
    const el = document.querySelector("[data-catalog-stats]");
    if (!el) return;
    const stubs = catalog.filter((t) => t.status === "stub").length;
    const outlines = catalog.filter((t) => t.status === "outline").length;
    el.textContent = `${catalog.length} topics · ${outlines} outlined · ${stubs} stubs · ${window.CODEX_DOMAINS?.length || 0} domains`;
  }

  window.codexPlot = function codexPlot(canvas, series, opts) {
    const ctx = canvas.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    const cssW = canvas.clientWidth || 560;
    const cssH = opts?.height || 240;
    canvas.width = Math.floor(cssW * dpr);
    canvas.height = Math.floor(cssH * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const pad = { l: 48, r: 16, t: 16, b: 36 };
    const w = cssW - pad.l - pad.r;
    const h = cssH - pad.t - pad.b;

    const allX = series.flatMap((s) => s.x);
    const allY = series.flatMap((s) => s.y);
    let x0 = Math.min(...allX);
    let x1 = Math.max(...allX);
    let y0 = opts?.yMin ?? Math.min(...allY);
    let y1 = opts?.yMax ?? Math.max(...allY);
    if (y0 === y1) {
      y0 -= 1;
      y1 += 1;
    }

    const sx = (x) => pad.l + ((x - x0) / (x1 - x0)) * w;
    const sy = (y) => pad.t + h - ((y - y0) / (y1 - y0)) * h;

    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, cssW, cssH);

    ctx.strokeStyle = "#e8edf2";
    ctx.lineWidth = 1;
    for (let i = 0; i <= 4; i++) {
      const y = pad.t + (h * i) / 4;
      ctx.beginPath();
      ctx.moveTo(pad.l, y);
      ctx.lineTo(pad.l + w, y);
      ctx.stroke();
    }

    ctx.strokeStyle = "#a8b4c4";
    ctx.beginPath();
    ctx.moveTo(pad.l, pad.t);
    ctx.lineTo(pad.l, pad.t + h);
    ctx.lineTo(pad.l + w, pad.t + h);
    ctx.stroke();

    ctx.fillStyle = "#718096";
    ctx.font = "11px IBM Plex Sans, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(opts?.xLabel || "", pad.l + w / 2, cssH - 8);
    ctx.save();
    ctx.translate(14, pad.t + h / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.fillText(opts?.yLabel || "", 0, 0);
    ctx.restore();

    const colors = ["#0e5f6b", "#b45309", "#1d4ed8"];
    series.forEach((s, i) => {
      ctx.strokeStyle = s.color || colors[i % colors.length];
      ctx.lineWidth = 2;
      ctx.beginPath();
      s.x.forEach((x, j) => {
        const X = sx(x);
        const Y = sy(s.y[j]);
        if (j === 0) ctx.moveTo(X, Y);
        else ctx.lineTo(X, Y);
      });
      ctx.stroke();
    });

    if (opts?.legend) {
      opts.legend.forEach((label, i) => {
        const x = pad.l + i * 110;
        ctx.fillStyle = series[i]?.color || colors[i % colors.length];
        ctx.fillRect(x, 8, 12, 3);
        ctx.fillStyle = "#4a5568";
        ctx.textAlign = "left";
        ctx.fillText(label, x + 16, 12);
      });
    }
  };

  window.codexMoodyDemo = function (canvas) {
    function swameeJain(Re, rr) {
      const a = Math.log10(rr / 3.7 + 5.74 / Math.pow(Re, 0.9));
      return 0.25 / (a * a);
    }
    const Re = [];
    for (let e = 3; e <= 6.2; e += 0.05) Re.push(Math.pow(10, e));
    const relative = [0.0001, 0.001, 0.01];
    const series = relative.map((rr) => ({
      x: Re.map(Math.log10),
      y: Re.map((r) => Math.log10(r < 2300 ? 64 / r : swameeJain(r, rr))),
    }));
    codexPlot(canvas, series, {
      height: 260,
      xLabel: "log₁₀(Re)",
      yLabel: "log₁₀(f)",
      legend: relative.map((r) => `ε/D = ${r}`),
    });
  };

  function enrichKnowledgeCard() {
    const id = currentArticleId();
    const topic = CODEX.byId ? CODEX.byId(id) : null;
    if (!topic) return;
    const has =
      (topic.equations && topic.equations.length) ||
      (topic.harness_tools && topic.harness_tools.length) ||
      (topic.concepts && topic.concepts.length);
    if (!has) return;
    const article = document.querySelector("article.article");
    if (!article || article.querySelector("[data-knowledge-card]")) return;
    const eqIndex = window.CODEX_EQUATIONS || {};
    const conceptIndex = window.CODEX_CONCEPTS || {};
    const card = document.createElement("div");
    card.className = "harness-stub";
    card.setAttribute("data-knowledge-card", "");
    const bits = [];
    if (topic.equations?.length) {
      const rows = topic.equations
        .map((eid) => {
          const eq = eqIndex[eid];
          if (!eq) {
            return `<li><code>${eid}</code> <span class="muted">(missing from pack)</span></li>`;
          }
          const life = eq.lifecycle ? ` · ${eq.lifecycle}` : "";
          return (
            `<li><code>${eid}</code> — ${eq.name || ""}${life}` +
            (eq.latex
              ? `<div class="equation-block" style="margin:0.45rem 0 0"><div class="eq-label">SSOT</div>$$${eq.latex}$$</div>`
              : "") +
            `</li>`
          );
        })
        .join("");
      bits.push(`<p><strong>Equations</strong> (from <code>knowledge/equations</code>)</p><ul>${rows}</ul>`);
    }
    if (topic.concepts?.length) {
      const rows = topic.concepts
        .map((cid) => {
          const c = conceptIndex[cid];
          if (!c) return `<li><code>${cid}</code></li>`;
          return `<li><code>${cid}</code> — ${c.name || ""}${c.blurb ? `: ${c.blurb}` : ""}</li>`;
        })
        .join("");
      bits.push(`<p><strong>Concepts</strong></p><ul>${rows}</ul>`);
    }
    if (topic.harness_tools?.length) {
      bits.push(
        `<p><strong>Harness tools:</strong> ${topic.harness_tools
          .map((e) => `<code>${e}</code>`)
          .join(" · ")}</p>`
      );
    }
    card.innerHTML =
      `<h3>Knowledge kernel</h3>${bits.join("")}` +
      `<p class="muted" style="margin:0.4rem 0 0">Article KaTeX is a rendering; ids above are the SSOT.</p>`;
    const anchor = article.querySelector(".meta-row") || article.querySelector(".article-lead");
    if (anchor?.nextSibling) article.insertBefore(card, anchor.nextSibling);
    else article.appendChild(card);
    if (window.renderMathInElement) {
      window.renderMathInElement(card, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false },
        ],
      });
    }
  }

  function enrichWebSources() {
    const id = currentArticleId();
    const topic = CODEX.byId ? CODEX.byId(id) : null;
    if (!topic?.sources?.length) return;
    let ol = document.querySelector("ol.references");
    if (!ol) {
      const article = document.querySelector("article.article");
      if (!article) return;
      const h2 = document.createElement("h2");
      h2.id = "web-sources";
      h2.textContent = "Web sources";
      ol = document.createElement("ol");
      ol.className = "references";
      article.appendChild(h2);
      article.appendChild(ol);
    } else {
      const note = document.createElement("li");
      note.innerHTML =
        "<em>Catalog web sources (canonical for stubs/graph):</em>";
      ol.appendChild(note);
    }
    topic.sources.forEach((s) => {
      const li = document.createElement("li");
      li.innerHTML = `<cite><a href="${s.url}" target="_blank" rel="noopener noreferrer">${s.title}</a></cite>${
        s.note ? " — " + s.note : ""
      }`;
      ol.appendChild(li);
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    fillSidebar();
    fillDomainGrid();
    fillHomeList();
    fillStats();
    wireSearch();
    enrichKnowledgeCard();
    enrichWebSources();
    document.querySelectorAll("[data-plot]").forEach((el) => {
      const kind = el.getAttribute("data-plot");
      if (kind === "moody" && window.codexMoodyDemo) codexMoodyDemo(el);
      if (kind === "custom" && el.dataset.plotFn && window[el.dataset.plotFn]) {
        window[el.dataset.plotFn](el);
      }
    });
  });
})();
