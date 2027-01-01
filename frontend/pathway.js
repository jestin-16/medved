/**
 * MBBS-038 — Reusable interactive metabolic pathway widget (zero-dependency ES module).
 *
 * Handles empty graphs, duplicate IDs, broken edges, cycles, and long labels safely.
 * Uses safe textContent rendering only. Includes keyboard navigation, overlays toggle,
 * reset, and a printable ordered outline fallback.
 */

export function normalizePathway(config = {}) {
  const warnings = [];
  const seenIds = new Set();
  const nodes = [];
  if (Array.isArray(config.nodes)) {
    config.nodes.forEach((n, i) => {
      const rawId = String(n?.id ?? `node-${i + 1}`).trim() || `node-${i + 1}`;
      if (seenIds.has(rawId)) {
        warnings.push(`Duplicate node ID "${rawId}" skipped.`);
        return;
      }
      seenIds.add(rawId);
      const rawX = Number(n?.x);
      const rawY = Number(n?.y);
      nodes.push({
        id: rawId,
        label: String(n?.label ?? `Step ${i + 1}`),
        x: Number.isFinite(rawX) ? rawX : 95 + i * 140,
        y: Number.isFinite(rawY) ? rawY : 80,
        enzyme: String(n?.enzyme ?? ""),
        cofactors: String(n?.cofactors ?? ""),
        disease: String(n?.disease ?? ""),
        note: String(n?.note ?? ""),
      });
    });
  }

  const nodeIds = new Set(nodes.map((n) => n.id));
  const edges = [];
  if (Array.isArray(config.edges)) {
    config.edges.forEach((e) => {
      const from = String(e?.from ?? "");
      const to = String(e?.to ?? "");
      if (!nodeIds.has(from) || !nodeIds.has(to)) {
        warnings.push(`Broken edge "${from}" -> "${to}" dropped.`);
        return;
      }
      edges.push({ from, to, label: String(e?.label ?? "") });
    });
  }

  return {
    title: String(config.title ?? "Synthetic Pathway Demonstration"),
    disclaimer: String(
      config.disclaimer ??
        "Synthetic demonstration pathway — pending faculty academic review.",
    ),
    nodes,
    edges,
    warnings,
  };
}

export function stepPathwayIndex(current, delta, total) {
  if (!total || total <= 0) return -1;
  return (((current + delta) % total) + total) % total;
}

export function hasCycle(pathway) {
  const adj = new Map();
  pathway.nodes.forEach((n) => adj.set(n.id, []));
  pathway.edges.forEach((e) => {
    if (adj.has(e.from)) adj.get(e.from).push(e.to);
  });
  const visiting = new Set();
  const visited = new Set();
  function dfs(id) {
    if (visiting.has(id)) return true;
    if (visited.has(id)) return false;
    visiting.add(id);
    for (const nxt of adj.get(id) || []) {
      if (dfs(nxt)) return true;
    }
    visiting.delete(id);
    visited.add(id);
    return false;
  }
  return pathway.nodes.some((n) => dfs(n.id));
}

export function buildPrintableOutline(pathway) {
  return pathway.nodes.map((node, idx) => {
    const outgoing = pathway.edges
      .filter((e) => e.from === node.id)
      .map((e) => (e.label ? `${e.to} (${e.label})` : e.to));
    return {
      order: idx + 1,
      id: node.id,
      label: node.label,
      enzyme: node.enzyme,
      cofactors: node.cofactors,
      disease: node.disease,
      note: node.note,
      next: outgoing,
    };
  });
}

function truncateLabel(text, max = 16) {
  const s = String(text || "");
  return s.length > max ? `${s.slice(0, max - 1)}…` : s;
}

export function mountPathway(container, config = {}) {
  if (!container || typeof document === "undefined") return null;
  const pathway = normalizePathway(config);
  const cyclic = hasCycle(pathway);
  const state = {
    activeIndex: pathway.nodes.length ? 0 : -1,
    showOverlays: true,
  };
  const nodeMap = new Map(pathway.nodes.map((n) => [n.id, n]));
  const abort = new AbortController();
  const { signal } = abort;

  container.classList.add("medved-widget", "medved-pathway-widget");
  container.replaceChildren();

  const noteEl = document.createElement("p");
  noteEl.className = "widget-disclaimer";
  noteEl.textContent = pathway.disclaimer;

  const nav = document.createElement("div");
  nav.className = "widget-toolbar pathway-nav";
  const prevBtn = document.createElement("button");
  prevBtn.type = "button";
  prevBtn.className = "widget-btn";
  prevBtn.textContent = "← Previous step";
  const nextBtn = document.createElement("button");
  nextBtn.type = "button";
  nextBtn.className = "widget-btn";
  nextBtn.textContent = "Next step →";
  const overlayBtn = document.createElement("button");
  overlayBtn.type = "button";
  overlayBtn.className = "widget-btn";
  const resetBtn = document.createElement("button");
  resetBtn.type = "button";
  resetBtn.className = "widget-btn";
  resetBtn.textContent = "Reset";
  nav.append(prevBtn, nextBtn, overlayBtn, resetBtn);

  const stage = document.createElement("div");
  stage.className = "pathway-stage";

  const ns = "http://www.w3.org/2000/svg";
  const mkSvg = (tag, attrs = {}) => {
    const el = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, String(v)));
    return el;
  };
  const maxX = Math.max(460, ...pathway.nodes.map((n) => n.x + 110));
  const maxY = Math.max(180, ...pathway.nodes.map((n) => n.y + 90));
  const svg = mkSvg("svg", {
    viewBox: `0 0 ${maxX} ${maxY}`,
    role: "group",
    "aria-label": pathway.title,
    class: "pathway-svg",
  });
  const defs = mkSvg("defs");
  const marker = mkSvg("marker", {
    id: "medved-pw-arrow",
    viewBox: "0 0 10 10",
    refX: "8",
    refY: "5",
    markerWidth: "6",
    markerHeight: "6",
    orient: "auto-start-reverse",
  });
  marker.appendChild(mkSvg("path", { d: "M 0 0 L 10 5 L 0 10 z", fill: "#60827d" }));
  defs.appendChild(marker);
  svg.appendChild(defs);

  pathway.edges.forEach((edge) => {
    const a = nodeMap.get(edge.from);
    const b = nodeMap.get(edge.to);
    if (!a || !b) return;
    if (edge.from === edge.to) {
      svg.appendChild(
        mkSvg("path", {
          d: `M ${a.x + 20} ${a.y - 24} C ${a.x + 48} ${a.y - 58}, ${a.x - 48} ${a.y - 58}, ${a.x - 20} ${a.y - 24}`,
          fill: "none",
          stroke: "#60827d",
          "stroke-width": "2",
          "marker-end": "url(#medved-pw-arrow)",
        }),
      );
      return;
    }
    const isBackEdge = b.x < a.x;
    if (isBackEdge) {
      const midX = (a.x + b.x) / 2;
      const archY = Math.max(a.y, b.y) + 64;
      svg.appendChild(
        mkSvg("path", {
          d: `M ${a.x} ${a.y + 24} Q ${midX} ${archY} ${b.x} ${b.y + 24}`,
          fill: "none",
          stroke: "#00766a",
          "stroke-dasharray": "5,3",
          "stroke-width": "2",
          "marker-end": "url(#medved-pw-arrow)",
        }),
      );
    } else {
      svg.appendChild(
        mkSvg("line", {
          x1: a.x + 56,
          y1: a.y,
          x2: b.x - 60,
          y2: b.y,
          stroke: "#60827d",
          "stroke-width": "2",
          "marker-end": "url(#medved-pw-arrow)",
        }),
      );
    }
    if (edge.label) {
      const lbl = mkSvg("text", {
        x: (a.x + b.x) / 2,
        y: isBackEdge ? Math.max(a.y, b.y) + 54 : (a.y + b.y) / 2 - 10,
        "text-anchor": "middle",
        "font-size": "10",
        fill: "#516875",
      });
      lbl.textContent = truncateLabel(edge.label, 14);
      svg.appendChild(lbl);
    }
  });

  const nodeGroups = pathway.nodes.map((node, idx) => {
    const g = mkSvg("g", {
      tabindex: "0",
      role: "button",
      "aria-label": node.label,
      class: "pathway-node",
    });
    const rect = mkSvg("rect", {
      x: node.x - 56,
      y: node.y - 24,
      width: 112,
      height: 48,
      rx: 10,
    });
    const text = mkSvg("text", {
      x: node.x,
      y: node.y + 4,
      "text-anchor": "middle",
      "font-size": "12",
    });
    text.textContent = truncateLabel(node.label, 16);
    g.append(rect, text);
    g.addEventListener("click", () => {
      state.activeIndex = idx;
      render();
    }, { signal });
    g.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        state.activeIndex = idx;
        render();
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        state.activeIndex = stepPathwayIndex(idx, 1, pathway.nodes.length);
        nodeGroups[state.activeIndex]?.g.focus();
        render();
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        state.activeIndex = stepPathwayIndex(idx, -1, pathway.nodes.length);
        nodeGroups[state.activeIndex]?.g.focus();
        render();
      }
    }, { signal });
    svg.appendChild(g);
    return { g, rect, text };
  });

  stage.appendChild(svg);

  const panel = document.createElement("div");
  panel.className = "pathway-detail";
  panel.setAttribute("role", "region");
  panel.setAttribute("aria-live", "polite");

  const metaNote = document.createElement("p");
  metaNote.className = "widget-muted";
  if (cyclic) {
    metaNote.textContent = "Note: This pathway includes a cyclic return edge.";
  } else if (pathway.warnings.length) {
    metaNote.textContent = `Graph normalized (${pathway.warnings.length} invalid entry/entries skipped).`;
  }

  const outlineWrap = document.createElement("section");
  outlineWrap.className = "pathway-outline-wrap";
  const outlineHeading = document.createElement("h4");
  outlineHeading.textContent = "Printable step-by-step outline";
  const fallback = document.createElement("ol");
  fallback.className = "pathway-printable-outline";
  buildPrintableOutline(pathway).forEach((item) => {
    const li = document.createElement("li");
    const bits = [item.label];
    if (item.enzyme) bits.push(`enzyme: ${item.enzyme}`);
    if (item.cofactors) bits.push(`cofactors: ${item.cofactors}`);
    if (item.disease) bits.push(`clinical note: ${item.disease}`);
    if (item.next.length) bits.push(`→ ${item.next.join(", ")}`);
    li.textContent = bits.join(" · ");
    fallback.appendChild(li);
  });
  outlineWrap.append(outlineHeading, fallback);

  function render() {
    const hasNodes = pathway.nodes.length > 0;
    prevBtn.disabled = !hasNodes;
    nextBtn.disabled = !hasNodes;
    overlayBtn.textContent = state.showOverlays ? "Hide overlays" : "Show overlays";
    overlayBtn.setAttribute("aria-pressed", String(state.showOverlays));
    nodeGroups.forEach(({ g, rect, text }, idx) => {
      const active = idx === state.activeIndex;
      rect.setAttribute("fill", active ? "#00766a" : "#eef6f5");
      rect.setAttribute("stroke", active ? "#004e48" : "#00766a");
      rect.setAttribute("stroke-width", active ? "2.5" : "1.5");
      text.setAttribute("fill", active ? "#ffffff" : "#102f41");
      g.setAttribute("aria-pressed", String(active));
    });
    panel.replaceChildren();
    const current = pathway.nodes[state.activeIndex];
    if (!current) {
      panel.textContent = "No pathway steps configured.";
      return;
    }
    const h = document.createElement("h3");
    h.textContent = `${state.activeIndex + 1}. ${current.label}`;
    panel.appendChild(h);
    if (state.showOverlays) {
      if (current.enzyme) {
        const p = document.createElement("p");
        p.textContent = `Enzyme (demo): ${current.enzyme}`;
        panel.appendChild(p);
      }
      if (current.cofactors) {
        const p = document.createElement("p");
        p.textContent = `Cofactors (demo): ${current.cofactors}`;
        panel.appendChild(p);
      }
      if (current.disease) {
        const p = document.createElement("p");
        p.textContent = `Overlay note (demo): ${current.disease}`;
        panel.appendChild(p);
      }
    }
    if (current.note) {
      const p = document.createElement("p");
      p.textContent = current.note;
      panel.appendChild(p);
    }
  }

  prevBtn.addEventListener("click", () => {
    state.activeIndex = stepPathwayIndex(state.activeIndex, -1, pathway.nodes.length);
    render();
  }, { signal });
  nextBtn.addEventListener("click", () => {
    state.activeIndex = stepPathwayIndex(state.activeIndex, 1, pathway.nodes.length);
    render();
  }, { signal });
  overlayBtn.addEventListener("click", () => {
    state.showOverlays = !state.showOverlays;
    render();
  }, { signal });
  resetBtn.addEventListener("click", () => {
    state.activeIndex = pathway.nodes.length ? 0 : -1;
    state.showOverlays = true;
    render();
  }, { signal });

  container.append(noteEl, nav, stage, panel);
  if (metaNote.textContent) container.appendChild(metaNote);
  container.appendChild(outlineWrap);
  render();

  return {
    state,
    pathway,
    render,
    destroy() {
      abort.abort();
      container.replaceChildren();
    },
  };
}
