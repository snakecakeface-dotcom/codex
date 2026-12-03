(function () {
  function render() {
    const data = window.CODEX_MATRIX;
    if (!data) return;
    const mode = document.querySelector("[data-matrix-mode]")?.value || "topics";
    const domainFilter = document.querySelector("[data-matrix-domain]")?.value || "all";
    const methodFilter = document.querySelector("[data-matrix-method]")?.value || "all";
    const table = document.querySelector("[data-matrix-table]");
    const list = document.querySelector("[data-matrix-list]");
    if (!table || !list) return;

    const domains = data.domains || [];
    const methods = data.methodologies || [];
    const counts = mode === "equations" ? data.equation_matrix || {} : data.topic_matrix || {};

    let head = "<tr><th>Methodology \\ Discipline</th>";
    domains.forEach((d) => {
      head += `<th>${d.id}</th>`;
    });
    head += "<th>Σ</th></tr>";

    let body = "";
    methods.forEach((m) => {
      let rowSum = 0;
      body += `<tr><th scope="row" title="${m.blurb || ""}">${m.name}</th>`;
      domains.forEach((d) => {
        const n = (counts[d.id] && counts[d.id][m.id]) || 0;
        rowSum += n;
        const active =
          (domainFilter === "all" || domainFilter === d.id) &&
          (methodFilter === "all" || methodFilter === m.id);
        const cls = n ? (active ? "matrix-cell has" : "matrix-cell has dim") : "matrix-cell";
        body += `<td class="${cls}" data-domain="${d.id}" data-method="${m.id}"><button type="button" data-pick-domain="${d.id}" data-pick-method="${m.id}">${n || "·"}</button></td>`;
      });
      body += `<td class="matrix-sum">${rowSum}</td></tr>`;
    });

    table.innerHTML = `<thead>${head}</thead><tbody>${body}</tbody>`;

    table.querySelectorAll("[data-pick-domain]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const dsel = document.querySelector("[data-matrix-domain]");
        const msel = document.querySelector("[data-matrix-method]");
        if (dsel) dsel.value = btn.getAttribute("data-pick-domain");
        if (msel) msel.value = btn.getAttribute("data-pick-method");
        render();
      });
    });

    const items =
      mode === "equations"
        ? (data.equations || []).filter((e) => {
            if (domainFilter !== "all" && e.domain !== domainFilter) return false;
            if (methodFilter !== "all" && !(e.methodologies || []).includes(methodFilter))
              return false;
            return true;
          })
        : (data.topics || []).filter((t) => {
            if (domainFilter !== "all" && t.domain !== domainFilter) return false;
            if (methodFilter !== "all" && !(t.methodologies || []).includes(methodFilter))
              return false;
            return true;
          });

    if (mode === "equations") {
      list.innerHTML = items
        .map(
          (e) => `<li>
            <div class="list-title"><code>${e.id}</code> — ${e.name}</div>
            <p class="list-blurb">${e.domain} · ${(e.methodologies || []).join(", ")}
            ${e.harness_tools?.length ? " · tools: " + e.harness_tools.join(", ") : ""}</p>
            <pre class="nb-stream" style="margin-top:0.35rem">$$ ${e.latex} $$</pre>
          </li>`
        )
        .join("");
    } else {
      list.innerHTML = items
        .map((t) => {
          const href = window.CODEX?.topicHref
            ? window.CODEX.topicHref(t)
            : t.path || `topic.html?id=${t.id}`;
          return `<li><a href="${href}">
            <div class="list-title">${t.title} <span class="chip neutral">${t.status}</span></div>
            <p class="list-blurb">${t.domain} · ${(t.methodologies || []).join(", ")}
            ${t.equations?.length ? " · " + t.equations.join(", ") : ""}</p>
          </a></li>`;
        })
        .join("");
    }

    const stats = document.querySelector("[data-matrix-stats]");
    if (stats) {
      stats.textContent = `${items.length} ${mode} in filter · click a matrix cell to set both axes`;
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const data = window.CODEX_MATRIX;
    const dsel = document.querySelector("[data-matrix-domain]");
    const msel = document.querySelector("[data-matrix-method]");
    if (dsel && data) {
      dsel.innerHTML =
        `<option value="all">All disciplines</option>` +
        (data.domains || []).map((d) => `<option value="${d.id}">${d.id}</option>`).join("");
    }
    if (msel && data) {
      msel.innerHTML =
        `<option value="all">All methodologies</option>` +
        (data.methodologies || [])
          .map((m) => `<option value="${m.id}">${m.name}</option>`)
          .join("");
    }
    ["data-matrix-mode", "data-matrix-domain", "data-matrix-method"].forEach((sel) => {
      document.querySelector(`[${sel}]`)?.addEventListener("change", render);
    });
    render();
  });
})();
