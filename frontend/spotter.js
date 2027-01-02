/**
 * MBBS-035 — Reusable 2D annotated image spotter (zero-dependency ES module).
 *
 * Supports responsive normalized coordinates (0..100%), pan/zoom transform math,
 * pointer + touch + keyboard panning and traversal, hide/reveal labels,
 * accessible equivalent identification list, missing-image fallback, safe
 * unmount/remount via destroy(), and non-leaking alt text/aria-labels.
 *
 * Server-graded mode: pass `serverGraded: true` (or omit `targetId`/answers) and
 * handle selection via `onSelect(spotId)` so no answer key is sent to the client.
 */

export function clampZoom(scale, min = 1, max = 4) {
  const num = Number(scale);
  if (!Number.isFinite(num)) return min;
  return Math.min(max, Math.max(min, num));
}

export function clampPan(pan, zoom, span = 400) {
  const z = clampZoom(zoom);
  const s = Number.isFinite(Number(span)) && Number(span) > 0 ? Number(span) : 400;
  const maxOffset = ((z - 1) * s) / 2;
  const num = Number(pan);
  if (!Number.isFinite(num) || maxOffset <= 0) return 0;
  return Math.min(maxOffset, Math.max(-maxOffset, num));
}

export function normalizeHotspot(raw, index = 0) {
  const rawX = Number(raw?.x);
  const rawY = Number(raw?.y);
  const x = Number.isFinite(rawX) ? Math.min(100, Math.max(0, rawX)) : 50;
  const y = Number.isFinite(rawY) ? Math.min(100, Math.max(0, rawY)) : 50;
  return {
    id: String(raw?.id ?? `spot-${index + 1}`),
    label: String(raw?.label ?? `Structure ${index + 1}`),
    clue: String(raw?.clue ?? ""),
    hint: String(raw?.hint ?? ""),
    explanation: String(raw?.explanation ?? ""),
    x: Number(x.toFixed(2)),
    y: Number(y.toFixed(2)),
  };
}

export function nextHotspotIndex(currentIndex, delta, total) {
  if (!total || total <= 0) return -1;
  return (((currentIndex + delta) % total) + total) % total;
}

export function createSpotterState(config = {}) {
  const hotspots = Array.isArray(config.hotspots)
    ? config.hotspots.map(normalizeHotspot)
    : [];
  const mode = config.mode === "quiz" ? "quiz" : "explore";
  const serverGraded = Boolean(config.serverGraded);
  const targetIndex = hotspots.length
    ? Math.max(0, Math.min(hotspots.length - 1, Number(config.targetIndex ?? 0) || 0))
    : -1;
  return {
    mode,
    serverGraded,
    zoom: 1,
    panX: 0,
    panY: 0,
    showLabels: mode === "explore" && !serverGraded && config.showLabels !== false,
    activeIndex: hotspots.length ? 0 : -1,
    targetIndex,
    selectedId: null,
    imageFailed: false,
    attempts: [],
    hotspots,
  };
}

export function checkSpotterAnswer(state, selectedId) {
  if (state.serverGraded) {
    state.selectedId = String(selectedId);
    return {
      correct: null,
      targetId: null,
      selectedId: state.selectedId,
      message: `Selected marker ${state.selectedId}. Submit your answer for grading.`,
    };
  }
  const target = state.hotspots[state.targetIndex];
  if (!target) {
    return { correct: false, message: "No active prompt.", targetId: null };
  }
  const correct = String(selectedId) === target.id;
  state.selectedId = String(selectedId);
  const entry = {
    targetId: target.id,
    selectedId: String(selectedId),
    correct,
  };
  state.attempts.push(entry);
  return {
    correct,
    targetId: target.id,
    label: target.label,
    message: correct
      ? `Correct: ${target.label}. ${target.explanation}`.trim()
      : `Not quite. Try again.${target.hint ? ` Hint: ${target.hint}` : ""}`.trim(),
  };
}

export function resetSpotter(state) {
  state.zoom = 1;
  state.panX = 0;
  state.panY = 0;
  state.attempts = [];
  state.selectedId = null;
  state.activeIndex = state.hotspots.length ? 0 : -1;
  return state;
}

export function buildAccessibleAlt(altText, hotspotCount, mode) {
  const base = (altText || "Interactive annotated diagram").replace(/\.+$/, "").trim();
  const suffix =
    mode === "quiz"
      ? ` Contains ${hotspotCount} unlabeled interactive marker${hotspotCount === 1 ? "" : "s"} for identification practice.`
      : ` Contains ${hotspotCount} interactive marker${hotspotCount === 1 ? "" : "s"}.`;
  return `${base}.${suffix}`;
}

export function mountSpotter(container, config = {}) {
  if (!container || typeof document === "undefined") return null;
  const state = createSpotterState(config);
  const onSelect = typeof config.onSelect === "function" ? config.onSelect : null;
  const alt = buildAccessibleAlt(config.alt, state.hotspots.length, state.mode);
  const abort = new AbortController();
  const { signal } = abort;

  container.classList.add("medved-widget", "medved-spotter");
  container.replaceChildren();

  const header = document.createElement("div");
  header.className = "widget-head";
  if (config.title) {
    const h = document.createElement("h3");
    h.className = "widget-title";
    h.textContent = config.title;
    header.appendChild(h);
  }
  if (config.prompt) {
    const p = document.createElement("p");
    p.className = "widget-objective";
    p.textContent = config.prompt;
    header.appendChild(p);
  }

  const toolbar = document.createElement("div");
  toolbar.className = "widget-toolbar spotter-toolbar";
  toolbar.setAttribute("role", "toolbar");
  toolbar.setAttribute("aria-label", "Image viewer controls");

  const mkBtn = (label, ariaLabel) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "widget-btn";
    b.textContent = label;
    if (ariaLabel) b.setAttribute("aria-label", ariaLabel);
    return b;
  };

  const zoomOutBtn = mkBtn("Zoom −", "Zoom out");
  const zoomReadout = document.createElement("span");
  zoomReadout.className = "widget-readout";
  zoomReadout.setAttribute("aria-live", "polite");
  const zoomInBtn = mkBtn("Zoom +", "Zoom in");
  const panLeftBtn = mkBtn("←", "Pan left");
  const panRightBtn = mkBtn("→", "Pan right");
  const panUpBtn = mkBtn("↑", "Pan up");
  const panDownBtn = mkBtn("↓", "Pan down");
  const toggleLabelsBtn = mkBtn(state.showLabels ? "Hide labels" : "Reveal labels");
  toggleLabelsBtn.hidden = state.serverGraded || state.mode === "quiz";
  const resetBtn = mkBtn("Reset", "Reset zoom, pan, and attempts");

  toolbar.append(
    zoomOutBtn,
    zoomReadout,
    zoomInBtn,
    panLeftBtn,
    panRightBtn,
    panUpBtn,
    panDownBtn,
    toggleLabelsBtn,
    resetBtn,
  );

  const stage = document.createElement("div");
  stage.className = "spotter-stage";
  stage.setAttribute("tabindex", "0");
  stage.setAttribute("aria-label", "Interactive image stage. Use toolbar buttons or drag to pan when zoomed.");

  const canvas = document.createElement("div");
  canvas.className = "spotter-canvas";

  const img = document.createElement("img");
  img.alt = alt;
  img.draggable = false;

  const missingNotice = document.createElement("div");
  missingNotice.className = "widget-alert";
  missingNotice.setAttribute("role", "alert");
  missingNotice.hidden = true;
  missingNotice.textContent =
    config.missingMessage ||
    "Diagram image could not be loaded. Use the accessible marker list below to continue this activity.";

  const feedback = document.createElement("div");
  feedback.setAttribute("role", "status");
  feedback.setAttribute("aria-live", "polite");
  feedback.className = "widget-feedback spotter-feedback";

  // Accessible equivalent identification list (works with keyboard / screen readers / missing image)
  const altListWrap = document.createElement("fieldset");
  altListWrap.className = "spotter-alt-list";
  const altLegend = document.createElement("legend");
  altLegend.textContent =
    state.mode === "quiz"
      ? "Text-accessible marker selection"
      : "Structure index";
  altListWrap.appendChild(altLegend);
  const altList = document.createElement("div");
  altList.className = "spotter-alt-buttons";
  altListWrap.appendChild(altList);

  const selectSpot = (spotId, { notify = true } = {}) => {
    const idx = state.hotspots.findIndex((s) => s.id === String(spotId));
    if (idx === -1) return false;
    const spot = state.hotspots[idx];
    state.activeIndex = idx;
    if (notify && onSelect) onSelect(spot.id, spot);
    if (state.mode === "quiz") {
      const res = checkSpotterAnswer(state, spot.id);
      feedback.textContent = res.message;
      feedback.dataset.state = res.correct === true ? "correct" : res.correct === false ? "wrong" : "selected";
    } else {
      state.selectedId = spot.id;
      feedback.textContent = `${idx + 1}. ${spot.label}${spot.explanation ? ` — ${spot.explanation}` : spot.hint ? ` — ${spot.hint}` : ""}`;
      feedback.dataset.state = "info";
    }
    render();
    return true;
  };

  const handleSelect = (idx, spot) => {
    selectSpot(spot.id, { notify: true });
  };

  const pinButtons = [];
  const listButtons = [];

  if (!state.hotspots.length) {
    const empty = document.createElement("p");
    empty.className = "widget-muted";
    empty.textContent = "No markers are configured for this image.";
    altList.appendChild(empty);
  }

  state.hotspots.forEach((spot, idx) => {
    const numLabel = `Marker ${idx + 1}`;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "spotter-pin";
    btn.dataset.spotId = spot.id;
    btn.style.left = `${spot.x}%`;
    btn.style.top = `${spot.y}%`;
    btn.setAttribute(
      "aria-label",
      state.mode === "quiz" || state.serverGraded
        ? `${numLabel}${spot.clue ? ` (${spot.clue})` : ""}`
        : `${idx + 1}. ${spot.label}`,
    );
    btn.addEventListener("click", () => handleSelect(idx, spot), { signal });
    btn.addEventListener(
      "keydown",
      (e) => {
        if (e.key === "ArrowRight" || e.key === "ArrowDown") {
          e.preventDefault();
          pinButtons[nextHotspotIndex(idx, 1, pinButtons.length)]?.focus();
        } else if (e.key === "ArrowLeft" || e.key === "ArrowUp") {
          e.preventDefault();
          pinButtons[nextHotspotIndex(idx, -1, pinButtons.length)]?.focus();
        }
      },
      { signal },
    );
    canvas.appendChild(btn);
    pinButtons.push(btn);

    const listBtn = document.createElement("button");
    listBtn.type = "button";
    listBtn.className = "widget-chip";
    listBtn.dataset.spotId = spot.id;
    listBtn.addEventListener("click", () => handleSelect(idx, spot), { signal });
    altList.appendChild(listBtn);
    listButtons.push(listBtn);
  });

  const stageRectSpan = () => {
    const rect = stage.getBoundingClientRect();
    return { w: rect.width || 400, h: rect.height || 300 };
  };

  function render() {
    const { w, h } = stageRectSpan();
    state.panX = clampPan(state.panX, state.zoom, w);
    state.panY = clampPan(state.panY, state.zoom, h);
    canvas.style.transform = `translate(${state.panX.toFixed(1)}px, ${state.panY.toFixed(1)}px) scale(${state.zoom})`;
    zoomReadout.textContent = `${Math.round(state.zoom * 100)}%`;
    zoomOutBtn.disabled = state.zoom <= 1;
    zoomInBtn.disabled = state.zoom >= 4;
    const canPan = state.zoom > 1;
    panLeftBtn.disabled = !canPan;
    panRightBtn.disabled = !canPan;
    panUpBtn.disabled = !canPan;
    panDownBtn.disabled = !canPan;
    toggleLabelsBtn.textContent = state.showLabels ? "Hide labels" : "Reveal labels";
    toggleLabelsBtn.setAttribute("aria-pressed", String(state.showLabels));
    pinButtons.forEach((btn, idx) => {
      const spot = state.hotspots[idx];
      const showText = state.showLabels && state.mode !== "quiz" && !state.serverGraded;
      btn.textContent = showText ? `${idx + 1}. ${spot.label}` : String(idx + 1);
      btn.classList.toggle("is-active", state.selectedId === spot.id);
      btn.setAttribute("aria-pressed", String(state.selectedId === spot.id));
    });
    listButtons.forEach((btn, idx) => {
      const spot = state.hotspots[idx];
      const showText = state.mode !== "quiz" && !state.serverGraded && state.showLabels;
      btn.textContent = showText
        ? `${idx + 1}. ${spot.label}`
        : `Marker ${idx + 1}${spot.clue ? ` — ${spot.clue}` : ` (${Math.round(spot.x)}%, ${Math.round(spot.y)}%)`}`;
      btn.classList.toggle("is-active", state.selectedId === spot.id);
      btn.setAttribute("aria-pressed", String(state.selectedId === spot.id));
    });
  }

  // Missing/invalid image handling
  img.addEventListener(
    "error",
    () => {
      state.imageFailed = true;
      img.hidden = true;
      missingNotice.hidden = false;
      pinButtons.forEach((b) => {
        b.hidden = true;
      });
    },
    { signal },
  );
  img.addEventListener(
    "load",
    () => {
      state.imageFailed = false;
      img.hidden = false;
      missingNotice.hidden = true;
      pinButtons.forEach((b) => {
        b.hidden = false;
      });
    },
    { signal },
  );
  if (!config.imageUrl) {
    state.imageFailed = true;
    img.hidden = true;
    missingNotice.hidden = false;
    pinButtons.forEach((b) => {
      b.hidden = true;
    });
  } else {
    img.src = config.imageUrl;
  }

  // Pointer drag panning when zoomed (mouse & touch)
  let dragging = null;
  stage.addEventListener(
    "pointerdown",
    (e) => {
      if (state.zoom <= 1 || e.target.closest?.("button")) return;
      dragging = { id: e.pointerId, startX: e.clientX, startY: e.clientY, origX: state.panX, origY: state.panY };
      stage.setPointerCapture?.(e.pointerId);
      stage.classList.add("is-dragging");
    },
    { signal },
  );
  stage.addEventListener(
    "pointermove",
    (e) => {
      if (!dragging || dragging.id !== e.pointerId) return;
      state.panX = dragging.origX + (e.clientX - dragging.startX);
      state.panY = dragging.origY + (e.clientY - dragging.startY);
      render();
    },
    { signal },
  );
  const endDrag = (e) => {
    if (!dragging || (e && dragging.id !== e.pointerId)) return;
    dragging = null;
    stage.classList.remove("is-dragging");
  };
  stage.addEventListener("pointerup", endDrag, { signal });
  stage.addEventListener("pointercancel", endDrag, { signal });

  zoomInBtn.addEventListener("click", () => {
    state.zoom = clampZoom(state.zoom + 0.5);
    render();
  }, { signal });
  zoomOutBtn.addEventListener("click", () => {
    state.zoom = clampZoom(state.zoom - 0.5);
    render();
  }, { signal });
  const panStep = (dx, dy) => {
    state.panX += dx;
    state.panY += dy;
    render();
  };
  panLeftBtn.addEventListener("click", () => panStep(48, 0), { signal });
  panRightBtn.addEventListener("click", () => panStep(-48, 0), { signal });
  panUpBtn.addEventListener("click", () => panStep(0, 48), { signal });
  panDownBtn.addEventListener("click", () => panStep(0, -48), { signal });
  toggleLabelsBtn.addEventListener("click", () => {
    state.showLabels = !state.showLabels;
    render();
  }, { signal });
  resetBtn.addEventListener("click", () => {
    resetSpotter(state);
    feedback.textContent = "";
    delete feedback.dataset.state;
    render();
  }, { signal });

  window.addEventListener("resize", () => render(), { signal });

  canvas.prepend(img);
  stage.append(canvas, missingNotice);
  container.append(header, toolbar, stage, feedback, altListWrap);
  render();

  return {
    state,
    render,
    select: selectSpot,
    destroy() {
      abort.abort();
      container.replaceChildren();
    },
  };
}

export function mountSpotterFields(root = document) {
  if (!root || typeof document === "undefined") return [];
  const controllers = [];
  root.querySelectorAll(".quiz-hotspot-widget").forEach((el) => {
    if (el.dataset.spotterMounted === "1") return;
    el.dataset.spotterMounted = "1";
    let parsed = { spots: [] };
    try {
      parsed = JSON.parse(el.dataset.spots || "{}");
    } catch {}
    const fieldName = el.dataset.fieldName || "";
    const scope = el.closest("fieldset, form") || document;
    const escapedField =
      typeof CSS !== "undefined" && typeof CSS.escape === "function"
        ? CSS.escape(fieldName)
        : fieldName.replace(/"/g, '\\"');
    const getRadios = () =>
      Array.from(scope.querySelectorAll(`input[type="radio"][name="${escapedField}"]`));
    const ctrl = mountSpotter(el, {
      imageUrl: el.dataset.imageUrl,
      alt: el.dataset.alt,
      mode: "quiz",
      serverGraded: true,
      hotspots: parsed.spots || [],
      missingMessage: el.dataset.missingMessage || undefined,
      onSelect(spotId) {
        const match = getRadios().find((r) => r.value === String(spotId));
        if (match) match.checked = true;
      },
    });
    if (!ctrl) return;
    const checked = getRadios().find((r) => r.checked);
    if (checked) ctrl.select(checked.value, { notify: false });
    scope.addEventListener("change", (event) => {
      const target = event.target;
      if (
        target &&
        target.matches?.(`input[type="radio"][name="${escapedField}"]`) &&
        target.checked
      ) {
        ctrl.select(target.value, { notify: false });
      }
    });
    controllers.push(ctrl);
  });
  return controllers;
}
