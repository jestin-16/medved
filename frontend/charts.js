/**
 * MBBS-036 — Reusable physiology demonstration graph widget (zero-dependency ES module).
 *
 * NOTE: Curves generated here are synthetic mathematical demonstrations and are NOT
 * clinically calibrated or academically approved reference data until faculty sign-off.
 * Planned families not yet clinically validated (Wiggers, PV loop, 12-lead ECG grid)
 * are tracked separately.
 */

export const SYNTHETIC_DISCLAIMER =
  "Synthetic educational demonstration — pending faculty academic review. Not for clinical use.";

export function finiteClamp(value, min, max, fallback) {
  const num = Number(value);
  if (!Number.isFinite(num)) return fallback;
  return Math.min(max, Math.max(min, num));
}

export function computeSigmoidCurve({
  p50 = 26.8,
  hillN = 2.7,
  minX = 0,
  maxX = 100,
  steps = 25,
} = {}) {
  const safeP50 = finiteClamp(p50, 1, 200, 26.8);
  const safeN = finiteClamp(hillN, 0.5, 10, 2.7);
  const safeMin = finiteClamp(minX, 0, 1000, 0);
  const safeMax = finiteClamp(maxX, safeMin + 1, 1000, Math.max(100, safeMin + 1));
  const count = Math.floor(finiteClamp(steps, 2, 200, 25));
  const points = [];
  for (let i = 0; i <= count; i += 1) {
    const x = safeMin + ((safeMax - safeMin) * i) / count;
    const xn = Math.pow(Math.max(0, x), safeN);
    const pn = Math.pow(safeP50, safeN);
    const denom = xn + pn;
    const y = denom > 0 ? (xn / denom) * 100 : 0;
    points.push({
      x: Number(finiteClamp(x, 0, 1000, 0).toFixed(2)),
      y: Number(finiteClamp(y, 0, 100, 0).toFixed(2)),
    });
  }
  return points;
}

export function computeSpirometryCurve({
  peakFlow = 8,
  fvc = 5,
  obstructionFactor = 0,
  steps = 20,
} = {}) {
  const safeFvc = finiteClamp(fvc, 0.5, 12, 5);
  const safePeak = finiteClamp(peakFlow, 0.5, 20, 8);
  const concavity = finiteClamp(obstructionFactor, 0, 0.85, 0);
  const count = Math.floor(finiteClamp(steps, 2, 200, 20));
  const points = [];
  for (let i = 0; i <= count; i += 1) {
    const frac = i / count;
    const volume = safeFvc * frac;
    let flow;
    if (frac <= 0.15) {
      flow = safePeak * (frac / 0.15);
    } else {
      const rem = Math.max(0, (1 - frac) / 0.85);
      flow = safePeak * Math.pow(rem, 1 + concavity * 2.2);
    }
    points.push({
      x: Number(finiteClamp(volume, 0, 12, 0).toFixed(2)),
      y: Number(finiteClamp(flow, 0, 20, 0).toFixed(2)),
    });
  }
  return points;
}

/**
 * Generates an illustrative synthetic periodic waveform (schematic only — NOT a clinical ECG).
 */
export function computeSyntheticWaveform({
  cycles = 2,
  amplitude = 1.0,
  widthFactor = 1.0,
  steps = 80,
} = {}) {
  const safeCycles = finiteClamp(cycles, 1, 5, 2);
  const safeAmp = finiteClamp(amplitude, 0.2, 2.0, 1.0);
  const safeWidth = finiteClamp(widthFactor, 0.5, 2.0, 1.0);
  const count = Math.floor(finiteClamp(steps, 10, 240, 80));
  const points = [];
  const totalTime = safeCycles * 1.0;
  for (let i = 0; i <= count; i += 1) {
    const t = (totalTime * i) / count;
    const phase = (t % 1.0);
    // Synthetic schematic spike + rounded wave (not calibrated to cardiac physiology)
    const g = (center, sigma, h) => h * Math.exp(-Math.pow((phase - center) / (sigma * safeWidth), 2));
    const y = 0.25 + safeAmp * (g(0.2, 0.04, 0.16) - g(0.36, 0.015, 0.12) + g(0.39, 0.018, 0.65) - g(0.42, 0.015, 0.16) + g(0.65, 0.07, 0.22));
    points.push({
      x: Number(t.toFixed(2)),
      y: Number(finiteClamp(y, 0, 1.5, 0.25).toFixed(3)),
    });
  }
  return points;
}

export function pointsToSvgPath(points, { width = 440, height = 260, pad = 44, maxX = 100, maxY = 100 } = {}) {
  if (!Array.isArray(points) || !points.length) return "";
  const safeW = finiteClamp(width, 100, 2000, 440);
  const safeH = finiteClamp(height, 100, 2000, 260);
  const safePad = finiteClamp(pad, 10, 120, 44);
  const safeMaxX = Number.isFinite(Number(maxX)) && Number(maxX) > 0 ? Number(maxX) : 100;
  const safeMaxY = Number.isFinite(Number(maxY)) && Number(maxY) > 0 ? Number(maxY) : 100;
  const plotW = safeW - safePad * 2;
  const plotH = safeH - safePad * 2;
  const coords = points
    .filter((pt) => pt && Number.isFinite(Number(pt.x)) && Number.isFinite(Number(pt.y)))
    .map((pt, i) => {
      const px = safePad + (Math.min(safeMaxX, Math.max(0, Number(pt.x))) / safeMaxX) * plotW;
      const py = safeH - safePad - (Math.min(safeMaxY, Math.max(0, Number(pt.y))) / safeMaxY) * plotH;
      return `${i === 0 ? "M" : "L"}${px.toFixed(1)},${py.toFixed(1)}`;
    });
  return coords.join(" ");
}

export function buildAccessibleDataTableRows(points, baselinePoints = null) {
  if (!Array.isArray(points)) return [];
  return points
    .filter((pt) => pt && Number.isFinite(Number(pt.x)) && Number.isFinite(Number(pt.y)))
    .map((pt, i) => ({
      x: Number(pt.x),
      y: Number(pt.y),
      baselineY:
        baselinePoints && baselinePoints[i] && Number.isFinite(Number(baselinePoints[i].y))
          ? Number(baselinePoints[i].y)
          : null,
    }));
}

const MODES = {
  sigmoid: {
    label: "Sigmoidal curve (demo)",
    xLabel: "Partial pressure (demo units)",
    yLabel: "Saturation (%)",
    maxX: 100,
    maxY: 100,
    xTicks: [0, 25, 50, 75, 100],
    yTicks: [0, 25, 50, 75, 100],
    sliders: [
      { key: "p50", label: "Midpoint shift (P₅₀, demo)", min: 15, max: 45, step: 0.5, def: 26.8 },
      { key: "hillN", label: "Slope steepness (n, demo)", min: 1, max: 4, step: 0.1, def: 2.7 },
    ],
    compute: (s) => computeSigmoidCurve({ p50: s.p50, hillN: s.hillN, steps: 25 }),
    baseline: () => computeSigmoidCurve({ p50: 26.8, hillN: 2.7, steps: 25 }),
  },
  spirometry: {
    label: "Flow–volume curve (demo)",
    xLabel: "Volume (demo L)",
    yLabel: "Flow (demo L/s)",
    maxX: 6,
    maxY: 10,
    xTicks: [0, 2, 4, 6],
    yTicks: [0, 2.5, 5, 7.5, 10],
    sliders: [
      { key: "obstructionFactor", label: "Concavity factor (demo)", min: 0, max: 0.85, step: 0.05, def: 0 },
      { key: "peakFlow", label: "Peak height (demo L/s)", min: 3, max: 9.5, step: 0.5, def: 8 },
    ],
    compute: (s) => computeSpirometryCurve({ fvc: 5, peakFlow: s.peakFlow, obstructionFactor: s.obstructionFactor, steps: 20 }),
    baseline: () => computeSpirometryCurve({ fvc: 5, peakFlow: 8, obstructionFactor: 0, steps: 20 }),
  },
  waveform: {
    label: "Periodic waveform (demo)",
    xLabel: "Time (demo s)",
    yLabel: "Signal (demo mV)",
    maxX: 3,
    maxY: 1.2,
    xTicks: [0, 1, 2, 3],
    yTicks: [0, 0.4, 0.8, 1.2],
    sliders: [
      { key: "amplitude", label: "Amplitude (demo)", min: 0.4, max: 1.4, step: 0.1, def: 1.0 },
      { key: "widthFactor", label: "Complex width (demo)", min: 0.6, max: 1.8, step: 0.1, def: 1.0 },
    ],
    compute: (s) => computeSyntheticWaveform({ cycles: 3, amplitude: s.amplitude, widthFactor: s.widthFactor, steps: 90 }),
    baseline: () => computeSyntheticWaveform({ cycles: 3, amplitude: 1.0, widthFactor: 1.0, steps: 90 }),
  },
};

export function mountPhysiologyChart(container, config = {}) {
  if (!container || typeof document === "undefined") return null;
  const width = 480;
  const height = 270;
  const pad = 48;
  const abort = new AbortController();
  const { signal } = abort;

  const initialMode = MODES[config.mode] ? config.mode : "sigmoid";
  const state = {
    mode: initialMode,
    p50: finiteClamp(config.p50 ?? 26.8, 15, 45, 26.8),
    hillN: finiteClamp(config.hillN ?? 2.7, 1, 4, 2.7),
    obstructionFactor: finiteClamp(config.obstructionFactor ?? 0, 0, 0.85, 0),
    peakFlow: finiteClamp(config.peakFlow ?? 8, 3, 9.5, 8),
    amplitude: finiteClamp(config.amplitude ?? 1.0, 0.4, 1.4, 1.0),
    widthFactor: finiteClamp(config.widthFactor ?? 1.0, 0.6, 1.8, 1.0),
    showBaseline: true,
    selectedAnswer: null,
  };

  container.classList.add("medved-widget", "medved-chart-widget");
  container.replaceChildren();

  const note = document.createElement("p");
  note.className = "widget-disclaimer";
  note.textContent = config.disclaimer || SYNTHETIC_DISCLAIMER;

  const modeBar = document.createElement("div");
  modeBar.className = "widget-toolbar";
  modeBar.setAttribute("role", "tablist");
  modeBar.setAttribute("aria-label", "Chart demonstration mode");
  const modeButtons = Object.entries(MODES).map(([key, spec]) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "widget-chip";
    b.setAttribute("role", "tab");
    b.dataset.mode = key;
    b.textContent = spec.label;
    b.addEventListener("click", () => {
      state.mode = key;
      rebuildSliders();
      render();
    }, { signal });
    modeBar.appendChild(b);
    return b;
  });

  const controls = document.createElement("div");
  controls.className = "chart-controls";
  const slidersWrap = document.createElement("div");
  slidersWrap.className = "chart-sliders";

  const actionRow = document.createElement("div");
  actionRow.className = "widget-toolbar";
  const cmpBtn = document.createElement("button");
  cmpBtn.type = "button";
  cmpBtn.className = "widget-btn";
  const resetBtn = document.createElement("button");
  resetBtn.type = "button";
  resetBtn.className = "widget-btn";
  resetBtn.textContent = "Reset";
  actionRow.append(cmpBtn, resetBtn);
  controls.append(slidersWrap, actionRow);

  const legend = document.createElement("div");
  legend.className = "chart-legend";
  const curSwatch = document.createElement("span");
  curSwatch.className = "legend-item legend-current";
  curSwatch.textContent = "Current curve";
  const baseSwatch = document.createElement("span");
  baseSwatch.className = "legend-item legend-baseline";
  baseSwatch.textContent = "Reference baseline (dashed)";
  legend.append(curSwatch, baseSwatch);

  const ns = "http://www.w3.org/2000/svg";
  const mkSvg = (tag, attrs = {}) => {
    const el = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, String(v)));
    return el;
  };
  const svg = mkSvg("svg", {
    viewBox: `0 0 ${width} ${height}`,
    role: "img",
    class: "chart-svg",
  });
  const gridGroup = mkSvg("g", { class: "chart-grid" });
  const baselinePath = mkSvg("path", {
    fill: "none",
    stroke: "#7b8794",
    "stroke-dasharray": "5,4",
    "stroke-width": "2",
  });
  const curvePath = mkSvg("path", {
    fill: "none",
    stroke: "#00766a",
    "stroke-width": "3",
  });
  svg.append(gridGroup, baselinePath, curvePath);

  const tableDetails = document.createElement("details");
  tableDetails.className = "chart-table-wrap";
  const tableSummary = document.createElement("summary");
  tableSummary.textContent = "Accessible data table";
  const table = document.createElement("table");
  table.className = "chart-data-table";
  const thead = document.createElement("thead");
  const headRow = document.createElement("tr");
  const thX = document.createElement("th");
  const thY = document.createElement("th");
  const thB = document.createElement("th");
  headRow.append(thX, thY, thB);
  thead.appendChild(headRow);
  const tbody = document.createElement("tbody");
  table.append(thead, tbody);
  tableDetails.append(tableSummary, table);

  let sliderRefs = [];
  function rebuildSliders() {
    slidersWrap.replaceChildren();
    sliderRefs = [];
    const spec = MODES[state.mode];
    spec.sliders.forEach((s) => {
      const wrap = document.createElement("label");
      wrap.className = "chart-slider-row";
      const title = document.createElement("span");
      title.textContent = s.label;
      const input = document.createElement("input");
      input.type = "range";
      input.min = String(s.min);
      input.max = String(s.max);
      input.step = String(s.step);
      input.value = String(state[s.key]);
      input.dataset.param = s.key;
      const readout = document.createElement("output");
      readout.textContent = String(state[s.key]);
      input.addEventListener("input", () => {
        state[s.key] = finiteClamp(input.value, s.min, s.max, s.def);
        render();
      }, { signal });
      wrap.append(title, input, readout);
      slidersWrap.appendChild(wrap);
      sliderRefs.push({ spec: s, input, readout });
    });
  }

  function drawAxes(spec) {
    gridGroup.replaceChildren();
    const plotW = width - pad * 2;
    const plotH = height - pad * 2;
    // Axes
    gridGroup.appendChild(mkSvg("line", { x1: pad, y1: height - pad, x2: width - pad, y2: height - pad, stroke: "currentColor" }));
    gridGroup.appendChild(mkSvg("line", { x1: pad, y1: pad, x2: pad, y2: height - pad, stroke: "currentColor" }));
    spec.xTicks.forEach((t) => {
      const tx = pad + (t / spec.maxX) * plotW;
      gridGroup.appendChild(mkSvg("line", { x1: tx, y1: pad, x2: tx, y2: height - pad, stroke: "#d4e2e2", "stroke-width": "1" }));
      const lbl = mkSvg("text", { x: tx, y: height - pad + 16, "text-anchor": "middle", "font-size": "11", fill: "#516875" });
      lbl.textContent = String(t);
      gridGroup.appendChild(lbl);
    });
    spec.yTicks.forEach((t) => {
      const ty = height - pad - (t / spec.maxY) * plotH;
      gridGroup.appendChild(mkSvg("line", { x1: pad, y1: ty, x2: width - pad, y2: ty, stroke: "#d4e2e2", "stroke-width": "1" }));
      const lbl = mkSvg("text", { x: pad - 8, y: ty + 4, "text-anchor": "end", "font-size": "11", fill: "#516875" });
      lbl.textContent = String(t);
      gridGroup.appendChild(lbl);
    });
    const xLbl = mkSvg("text", { x: width / 2, y: height - 8, "text-anchor": "middle", "font-size": "12", fill: "#102f41" });
    xLbl.textContent = spec.xLabel;
    const yLbl = mkSvg("text", {
      x: 14,
      y: height / 2,
      "text-anchor": "middle",
      "font-size": "12",
      fill: "#102f41",
      transform: `rotate(-90 14 ${height / 2})`,
    });
    yLbl.textContent = spec.yLabel;
    gridGroup.append(xLbl, yLbl);
  }

  function render() {
    const spec = MODES[state.mode];
    modeButtons.forEach((b) => {
      const active = b.dataset.mode === state.mode;
      b.classList.toggle("is-active", active);
      b.setAttribute("aria-selected", String(active));
    });
    sliderRefs.forEach(({ spec: s, input, readout }) => {
      input.value = String(state[s.key]);
      readout.textContent = Number(state[s.key]).toFixed(s.step < 1 ? 1 : 0);
    });
    svg.setAttribute("aria-label", config.title || spec.label);
    drawAxes(spec);
    const pts = spec.compute(state);
    const basePts = spec.baseline();
    baselinePath.setAttribute("d", pointsToSvgPath(basePts, { width, height, pad, maxX: spec.maxX, maxY: spec.maxY }));
    curvePath.setAttribute("d", pointsToSvgPath(pts, { width, height, pad, maxX: spec.maxX, maxY: spec.maxY }));
    baselinePath.style.display = state.showBaseline ? "" : "none";
    baseSwatch.style.opacity = state.showBaseline ? "1" : "0.45";
    cmpBtn.textContent = state.showBaseline ? "Hide baseline" : "Show baseline";
    cmpBtn.setAttribute("aria-pressed", String(state.showBaseline));

    thX.textContent = spec.xLabel;
    thY.textContent = `Current (${spec.yLabel})`;
    thB.textContent = `Baseline (${spec.yLabel})`;
    tbody.replaceChildren();
    const rows = buildAccessibleDataTableRows(pts, basePts);
    const stride = Math.max(1, Math.floor(rows.length / 6));
    rows.filter((_, idx) => idx % stride === 0 || idx === rows.length - 1).forEach((row) => {
      const tr = document.createElement("tr");
      [row.x, row.y, row.baselineY ?? "—"].forEach((val) => {
        const td = document.createElement("td");
        td.textContent = String(val);
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
  }

  cmpBtn.addEventListener("click", () => {
    state.showBaseline = !state.showBaseline;
    render();
  }, { signal });
  resetBtn.addEventListener("click", () => {
    state.p50 = 26.8;
    state.hillN = 2.7;
    state.obstructionFactor = 0;
    state.peakFlow = 8;
    state.amplitude = 1.0;
    state.widthFactor = 1.0;
    state.showBaseline = true;
    render();
  }, { signal });

  // Optional formative question mode
  const qWrap = document.createElement("div");
  if (config.question && Array.isArray(config.question.options)) {
    qWrap.className = "widget-question";
    const qp = document.createElement("p");
    qp.className = "widget-objective";
    qp.textContent = String(config.question.prompt || "Check your understanding");
    const qBtns = document.createElement("div");
    qBtns.className = "widget-toolbar";
    const qFeedback = document.createElement("div");
    qFeedback.className = "widget-feedback";
    qFeedback.setAttribute("role", "status");
    qFeedback.setAttribute("aria-live", "polite");
    config.question.options.forEach((opt, idx) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "widget-chip";
      b.textContent = String(opt.label ?? `Option ${idx + 1}`);
      b.addEventListener("click", () => {
        const ok = Boolean(opt.correct);
        qFeedback.textContent = String(opt.feedback || (ok ? "Correct." : "Try adjusting the curve and retry."));
        qFeedback.dataset.state = ok ? "correct" : "wrong";
      }, { signal });
      qBtns.appendChild(b);
    });
    qWrap.append(qp, qBtns, qFeedback);
  }

  container.append(note, modeBar, controls, legend, svg, qWrap, tableDetails);
  rebuildSliders();
  render();

  return {
    state,
    render,
    destroy() {
      abort.abort();
      container.replaceChildren();
    },
  };
}
