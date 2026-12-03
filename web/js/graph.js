(function () {
  const DOMAIN_COLORS = {
    Mathematics: "#0e5f6b",
    Coding: "#1d4ed8",
    Mechanical: "#b45309",
    Electrical: "#7c3aed",
    Chemical: "#047857",
    Nuclear: "#be123c",
  };

  function layout(topics, width, height) {
    const domains = window.CODEX_DOMAINS || [];
    const colW = width / Math.max(domains.length, 1);
    const positions = {};
    const byDomain = {};
    topics.forEach((t) => {
      (byDomain[t.domain] ||= []).push(t);
    });

    domains.forEach((d, di) => {
      const list = byDomain[d.id] || [];
      list.forEach((t, ti) => {
        const x = colW * (di + 0.5);
        const y = 40 + ((ti + 1) / (list.length + 1)) * (height - 80);
        positions[t.id] = { x, y, topic: t };
      });
    });
    return positions;
  }

  function draw() {
    const svg = document.querySelector("[data-graph]");
    const filter = document.querySelector("[data-graph-filter]");
    const focusId = new URLSearchParams(location.search).get("focus");
    if (!svg) return;

    const topicsAll = window.CODEX_CATALOG || [];
    const domainFilter = filter?.value || "all";
    const topics =
      domainFilter === "all"
        ? topicsAll
        : topicsAll.filter(
            (t) =>
              t.domain === domainFilter ||
              (t.requires || []).some((id) => window.CODEX.byId(id)?.domain === domainFilter)
          );

    const width = svg.clientWidth || 960;
    const height = Math.max(520, topics.length * 14);
    svg.setAttribute("viewBox", `0 0 ${width} ${height}`);
    svg.setAttribute("height", String(height));

    const pos = layout(
      domainFilter === "all" ? topicsAll : topicsAll.filter((t) => t.domain === domainFilter),
      width,
      height
    );

    // If filtered with cross-domain requires, ensure those nodes exist in pos
    topicsAll.forEach((t) => {
      if (!pos[t.id] && topics.some((x) => x.id === t.id || (x.requires || []).includes(t.id))) {
        // place orphans near left
        pos[t.id] = { x: 40, y: 40 + Object.keys(pos).length * 12, topic: t };
      }
    });

    const visibleIds = new Set(
      domainFilter === "all"
        ? topicsAll.map((t) => t.id)
        : topicsAll.filter((t) => t.domain === domainFilter).map((t) => t.id)
    );

    // Include prerequisite nodes outside domain for context
    if (domainFilter !== "all") {
      topicsAll
        .filter((t) => t.domain === domainFilter)
        .forEach((t) => (t.requires || []).forEach((id) => visibleIds.add(id)));
    }

    const nodes = topicsAll.filter((t) => visibleIds.has(t.id));
    // Re-layout only visible nodes by domain columns among visible set
    const domains = window.CODEX_DOMAINS || [];
    const colW = width / domains.length;
    const byDomain = {};
    nodes.forEach((t) => (byDomain[t.domain] ||= []).push(t));
    const positions = {};
    domains.forEach((d, di) => {
      const list = byDomain[d.id] || [];
      list.forEach((t, ti) => {
        positions[t.id] = {
          x: colW * (di + 0.5),
          y: 50 + ((ti + 0.5) / Math.max(list.length, 1)) * (height - 90),
          topic: t,
        };
      });
    });

    let edges = "";
    nodes.forEach((t) => {
      (t.requires || []).forEach((rid) => {
        if (!positions[rid] || !positions[t.id]) return;
        const a = positions[rid];
        const b = positions[t.id];
        const hl =
          focusId && (focusId === t.id || focusId === rid) ? " graph-edge-focus" : "";
        edges += `<line class="graph-edge${hl}" x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" />`;
      });
    });

    // Domain column headers
    let headers = domains
      .map((d, di) => {
        const x = colW * (di + 0.5);
        return `<text class="graph-col-label" x="${x}" y="22" text-anchor="middle">${d.id}</text>`;
      })
      .join("");

    let nodeEls = nodes
      .map((t) => {
        const p = positions[t.id];
        const color = DOMAIN_COLORS[t.domain] || "#4a5568";
        const focused = focusId === t.id;
        const r = focused ? 7 : t.status === "outline" ? 5.5 : 4;
        const href = window.CODEX.topicHref(t);
        return `
          <g class="graph-node${focused ? " is-focus" : ""}" data-id="${t.id}" transform="translate(${p.x},${p.y})">
            <a href="${href}">
              <circle r="${r}" fill="${color}" opacity="${t.domain === domainFilter || domainFilter === "all" ? 1 : 0.45}" />
              <text class="graph-label" x="10" y="4">${t.title}</text>
            </a>
          </g>`;
      })
      .join("");

    svg.innerHTML = `<rect class="graph-bg" width="100%" height="100%" />${headers}${edges}${nodeEls}`;

    const legend = document.querySelector("[data-graph-legend]");
    if (legend) {
      legend.innerHTML = domains
        .map(
          (d) =>
            `<span class="chip" style="background:${DOMAIN_COLORS[d.id]}22;color:${DOMAIN_COLORS[d.id]}">${d.id}</span>`
        )
        .join(" ");
    }

    const stats = document.querySelector("[data-graph-stats]");
    if (stats) {
      const edgeCount = topicsAll.reduce((n, t) => n + (t.requires || []).length, 0);
      stats.textContent = `${nodes.length} nodes shown · ${edgeCount} prerequisite edges in full graph`;
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const filter = document.querySelector("[data-graph-filter]");
    const params = new URLSearchParams(location.search);
    const preset = params.get("domain");
    if (filter) {
      const domains = window.CODEX_DOMAINS || [];
      filter.innerHTML =
        `<option value="all">All domains</option>` +
        domains.map((d) => `<option value="${d.id}">${d.id}</option>`).join("");
      if (preset && domains.some((d) => d.id === preset)) filter.value = preset;
      filter.addEventListener("change", draw);
    }
    draw();
    window.addEventListener("resize", draw);
  });
})();
