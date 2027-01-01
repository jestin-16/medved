/**
 * MBBS-037 — Virtual microscopy viewer (zero-dependency ES module).
 *
 * Reuses spotter.js coordinate/zoom/pan helpers. Supports progressive loading
 * (low-res preview first; high-res loaded only on zoom >= 1.5x or manual request),
 * anchored pins, toggleable labels, missing-asset feedback, side-by-side slide
 * comparison with a keyboard-accessible alternative, and safe destroy() cleanup.
 */

import { clampPan, clampZoom, nextHotspotIndex, normalizeHotspot } from "./spotter.js";

export function shouldLoadHighRes(zoom, threshold = 1.5) {
  return clampZoom(zoom) >= Number(threshold || 1.5);
}

export function mountMicroscopy(container, config = {}) {
  if (!container || typeof document === "undefined") return null;
  const primary = config.primarySlide || {};
  const comparison = config.comparisonSlide || null;
  const abort = new AbortController();
  const { signal } = abort;
  const threshold = Number(config.highResThreshold ?? 1.5);

  const normalizeSlide = (s) => ({
    title: String(s.title ?? "Slide specimen"),
    lowResUrl: String(s.lowResUrl ?? ""),
    highResUrl: String(s.highResUrl ?? ""),
    alt: String(s.alt ?? "Synthetic microscopy pattern"),
    hotspots: Array.isArray(s.hotspots) ? s.hotspots.map(normalizeHotspot) : [],
    summary: String(s.summary ?? ""),
  });

  const slideA = normalizeSlide(primary);
  const slideB = comparison ? normalizeSlide(comparison) : null;

  const state = {
    zoom: 1,
    panX: 0,
    panY: 0,
    showLabels: true,
    compareMode: false,
    highResLoaded: { A: false, B: false },
    highResRequested: { A: false, B: false },
    activePin: null,
  };

  container.classList.add("medved-widget", "medved-microscopy");
  container.replaceChildren();

  const note = document.createElement("p");
  note.className = "widget-disclaimer";
  note.textContent =
    config.disclaimer ||
    "Synthetic slide pattern demonstration — pending faculty academic review. Not real histology/pathology.";

  const toolbar = document.createElement("div");
  toolbar.className = "widget-toolbar";
  toolbar.setAttribute("role", "toolbar");
  toolbar.setAttribute("aria-label", "Microscopy viewer controls");

  const mkBtn = (label, aria) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "widget-btn";
    b.textContent = label;
    if (aria) b.setAttribute("aria-label", aria);
    return b;
  };
  const zoomOutBtn = mkBtn("Zoom −", "Zoom out");
  const zoomReadout = document.createElement("span");
  zoomReadout.className = "widget-readout";
  const zoomInBtn = mkBtn("Zoom +", "Zoom in");
  const loadHiBtn = mkBtn("Load high-res", "Load full-resolution slide image");
  const toggleLabelsBtn = mkBtn("Hide labels");
  const compareBtn = mkBtn("Compare side-by-side");
  compareBtn.hidden = !slideB;
  const resetBtn = mkBtn("Reset");
  toolbar.append(zoomOutBtn, zoomReadout, zoomInBtn, loadHiBtn, toggleLabelsBtn, compareBtn, resetBtn);

  const status = document.createElement("div");
  status.className = "widget-feedback";
  status.setAttribute("role", "status");
  status.setAttribute("aria-live", "polite");

  const grid = document.createElement("div");
  grid.className = "microscopy-grid";

  const activeLoaders = [];

  function buildPane(key, slide) {
    const wrap = document.createElement("section");
    wrap.className = "microscopy-pane";
    wrap.setAttribute("aria-label", slide.title);
    const titleEl = document.createElement("h4");
    titleEl.textContent = slide.title;
    const resBadge = document.createElement("span");
    resBadge.className = "widget-badge";
    resBadge.textContent = "Preview resolution";
    titleEl.append(" ", resBadge);

    const stage = document.createElement("div");
    stage.className = "spotter-stage microscopy-stage";
    stage.setAttribute("tabindex", "0");

    const canvas = document.createElement("div");
    canvas.className = "spotter-canvas";

    const img = document.createElement("img");
    img.alt = slide.alt;
    img.draggable = false;

    const alertEl = document.createElement("div");
    alertEl.className = "widget-alert";
    alertEl.setAttribute("role", "alert");
    alertEl.hidden = true;
    alertEl.textContent = `Slide image for "${slide.title}" could not be loaded.`;

    img.addEventListener("error", () => {
      img.hidden = true;
      alertEl.hidden = false;
      resBadge.textContent = "Asset unavailable";
    }, { signal });
    img.addEventListener("load", () => {
      img.hidden = false;
      alertEl.hidden = true;
    }, { signal });

    if (slide.lowResUrl) {
      img.src = slide.lowResUrl;
    } else {
      img.hidden = true;
      alertEl.hidden = false;
      resBadge.textContent = "Asset unavailable";
    }

    const pins = slide.hotspots.map((spot, idx) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "spotter-pin";
      b.style.left = `${spot.x}%`;
      b.style.top = `${spot.y}%`;
      b.setAttribute("aria-label", `${slide.title}: ${spot.label}`);
      b.addEventListener("click", () => {
        state.activePin = `${key}:${spot.id}`;
        status.textContent = `${slide.title} — ${spot.label}${spot.explanation ? `: ${spot.explanation}` : ""}`;
        render();
      }, { signal });
      b.addEventListener("keydown", (e) => {
        if (e.key === "ArrowRight" || e.key === "ArrowDown") {
          e.preventDefault();
          pins[nextHotspotIndex(idx, 1, pins.length)]?.focus();
        } else if (e.key === "ArrowLeft" || e.key === "ArrowUp") {
          e.preventDefault();
          pins[nextHotspotIndex(idx, -1, pins.length)]?.focus();
        }
      }, { signal });
      canvas.appendChild(b);
      return b;
    });

    canvas.prepend(img);
    stage.append(canvas, alertEl);
    wrap.append(titleEl, stage);

    let dragging = null;
    stage.addEventListener("pointerdown", (e) => {
      if (state.zoom <= 1 || e.target.closest?.("button")) return;
      dragging = { id: e.pointerId, startX: e.clientX, startY: e.clientY, origX: state.panX, origY: state.panY };
      stage.setPointerCapture?.(e.pointerId);
    }, { signal });
    stage.addEventListener("pointermove", (e) => {
      if (!dragging || dragging.id !== e.pointerId) return;
      state.panX = dragging.origX + (e.clientX - dragging.startX);
      state.panY = dragging.origY + (e.clientY - dragging.startY);
      render();
    }, { signal });
    stage.addEventListener("pointerup", () => { dragging = null; }, { signal });
    stage.addEventListener("pointercancel", () => { dragging = null; }, { signal });

    function loadHighRes() {
      if (!slide.highResUrl || state.highResLoaded[key] || state.highResRequested[key]) return;
      state.highResRequested[key] = true;
      resBadge.textContent = "Loading high-res…";
      const loader = new Image();
      activeLoaders.push(loader);
      loader.onload = () => {
        if (signal.aborted) return;
        img.src = slide.highResUrl;
        state.highResLoaded[key] = true;
        resBadge.textContent = "High resolution";
        status.textContent = `Loaded high-resolution image for ${slide.title}.`;
      };
      loader.onerror = () => {
        if (signal.aborted) return;
        state.highResRequested[key] = false;
        resBadge.textContent = "Preview only (high-res missing)";
      };
      loader.src = slide.highResUrl;
    }

    return { key, slide, wrap, stage, canvas, pins, loadHighRes };
  }

  const paneA = buildPane("A", slideA);
  const paneB = slideB ? buildPane("B", slideB) : null;
  grid.appendChild(paneA.wrap);
  if (paneB) grid.appendChild(paneB.wrap);

  // Keyboard-accessible comparison summary
  const summaryTable = document.createElement("table");
  summaryTable.className = "chart-data-table microscopy-summary";
  const stHead = document.createElement("thead");
  const stHeadRow = document.createElement("tr");
  ["Slide", "Markers", "Notes"].forEach((t) => {
    const th = document.createElement("th");
    th.textContent = t;
    stHeadRow.appendChild(th);
  });
  stHead.appendChild(stHeadRow);
  const stBody = document.createElement("tbody");
  [slideA, ...(slideB ? [slideB] : [])].forEach((s) => {
    const tr = document.createElement("tr");
    [s.title, s.hotspots.map((h) => h.label).join(", ") || "None", s.summary || s.alt].forEach((val) => {
      const td = document.createElement("td");
      td.textContent = val;
      tr.appendChild(td);
    });
    stBody.appendChild(tr);
  });
  summaryTable.append(stHead, stBody);

  function render() {
    const rect = paneA.stage.getBoundingClientRect();
    state.panX = clampPan(state.panX, state.zoom, rect.width || 400);
    state.panY = clampPan(state.panY, state.zoom, rect.height || 260);
    zoomReadout.textContent = `${Math.round(state.zoom * 100)}%`;
    zoomOutBtn.disabled = state.zoom <= 1;
    zoomInBtn.disabled = state.zoom >= 4;
    toggleLabelsBtn.textContent = state.showLabels ? "Hide labels" : "Reveal labels";
    toggleLabelsBtn.setAttribute("aria-pressed", String(state.showLabels));
    compareBtn.textContent = state.compareMode ? "Single slide view" : "Compare side-by-side";
    compareBtn.setAttribute("aria-pressed", String(state.compareMode));
    grid.classList.toggle("is-comparing", Boolean(paneB && state.compareMode));
    if (paneB) paneB.wrap.hidden = !state.compareMode;

    [paneA, ...(paneB ? [paneB] : [])].forEach((p) => {
      p.canvas.style.transform = `translate(${state.panX.toFixed(1)}px, ${state.panY.toFixed(1)}px) scale(${state.zoom})`;
      p.pins.forEach((btn, idx) => {
        const spot = p.slide.hotspots[idx];
        btn.textContent = state.showLabels ? `${idx + 1}. ${spot.label}` : String(idx + 1);
        btn.classList.toggle("is-active", state.activePin === `${p.key}:${spot.id}`);
        btn.setAttribute("aria-pressed", String(state.activePin === `${p.key}:${spot.id}`));
      });
    });

    if (shouldLoadHighRes(state.zoom, threshold)) {
      paneA.loadHighRes();
      if (paneB && state.compareMode) paneB.loadHighRes();
    }
  }

  zoomInBtn.addEventListener("click", () => {
    state.zoom = clampZoom(state.zoom + 0.5);
    render();
  }, { signal });
  zoomOutBtn.addEventListener("click", () => {
    state.zoom = clampZoom(state.zoom - 0.5);
    render();
  }, { signal });
  loadHiBtn.addEventListener("click", () => {
    paneA.loadHighRes();
    if (paneB && state.compareMode) paneB.loadHighRes();
  }, { signal });
  toggleLabelsBtn.addEventListener("click", () => {
    state.showLabels = !state.showLabels;
    render();
  }, { signal });
  compareBtn.addEventListener("click", () => {
    state.compareMode = !state.compareMode;
    render();
  }, { signal });
  resetBtn.addEventListener("click", () => {
    state.zoom = 1;
    state.panX = 0;
    state.panY = 0;
    state.activePin = null;
    status.textContent = "";
    render();
  }, { signal });

  container.append(note, toolbar, grid, status, summaryTable);
  render();

  return {
    state,
    render,
    destroy() {
      abort.abort();
      activeLoaders.forEach((loader) => {
        loader.onload = null;
        loader.onerror = null;
        loader.src = "";
      });
      activeLoaders.length = 0;
      container.replaceChildren();
    },
  };
}
