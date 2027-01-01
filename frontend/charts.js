import { dataTable, element, plot } from "./plot.js";
export { pointsToSvgPath } from "./plot.js";

// These schematic curves have no clinical calibration or academic approval.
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
  const safeMax = finiteClamp(
    maxX,
    safeMin + 1,
    1000,
    Math.max(100, safeMin + 1),
  );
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
    const phase = t % 1.0;
    // Synthetic schematic spike + rounded wave (not calibrated to cardiac physiology)
    const g = (center, sigma, h) =>
      h * Math.exp(-Math.pow((phase - center) / (sigma * safeWidth), 2));
    const y =
      0.25 +
      safeAmp *
        (g(0.2, 0.04, 0.16) -
          g(0.36, 0.015, 0.12) +
          g(0.39, 0.018, 0.65) -
          g(0.42, 0.015, 0.16) +
          g(0.65, 0.07, 0.22));
    points.push({
      x: Number(t.toFixed(2)),
      y: Number(finiteClamp(y, 0, 1.5, 0.25).toFixed(3)),
    });
  }
  return points;
}

export function buildAccessibleDataTableRows(points, baselinePoints = null) {
  if (!Array.isArray(points)) return [];
  return points
    .filter(
      (pt) =>
        pt && Number.isFinite(Number(pt.x)) && Number.isFinite(Number(pt.y)),
    )
    .map((pt, i) => ({
      x: Number(pt.x),
      y: Number(pt.y),
      baselineY:
        baselinePoints &&
        baselinePoints[i] &&
        Number.isFinite(Number(baselinePoints[i].y))
          ? Number(baselinePoints[i].y)
          : null,
    }));
}

const round = (n) => Number(n.toFixed(3));
const point = (x, y) => ({ x: round(x), y: round(y) });

// One schematic cycle drives both projections. Phase boundaries stay aligned
// when the volume range or pressure changes.
export function cardiacCycle({ filling = 120, pressure = 120 } = {}) {
  const end = finiteClamp(filling, 80, 150, 120);
  const peak = finiteClamp(pressure, 100, 150, 120);
  return Array.from({ length: 101 }, (_, time) => {
    let volume, ventricular;
    if (time <= 45) {
      const f = time / 45;
      volume = 50 + (end - 50) * (0.8 * (1 - (1 - f) ** 3) + 0.2 * f ** 5);
      ventricular = 5 + 6 * f ** 3;
    } else if (time <= 55) {
      volume = end;
      ventricular = 11 + (69 * (time - 45)) / 10;
    } else if (time <= 90) {
      const f = (time - 55) / 35;
      volume = end - ((end - 50) * (1 - Math.cos(Math.PI * f))) / 2;
      ventricular = 80 + 10 * f + (peak - 85) * Math.sin(Math.PI * f);
    } else {
      volume = 50;
      ventricular = 90 - (85 * (time - 90)) / 10;
    }
    const aortic =
      time <= 55
        ? 90 - (10 * time) / 55
        : time <= 90
          ? ventricular
          : 90 - 4 * Math.sin((Math.PI * (time - 90)) / 10);
    return {
      time,
      volume: round(volume),
      ventricular: round(ventricular),
      aortic: round(aortic),
    };
  });
}

export function actionPotential({ duration = 2, peak = 30 } = {}) {
  const d = finiteClamp(duration, 1, 3, 2);
  const h = finiteClamp(peak, 10, 40, 30);
  return [
    point(0, -70),
    point(0.5, -70),
    point(0.65, -55),
    point(0.65 + d * 0.25, h),
    point(0.65 + d * 0.67, -70),
    point(0.65 + d * 0.75, -80),
    point(0.65 + d, -70),
    point(4, -70),
  ];
}

export function syntheticLeads({ gain = 1, widthFactor = 1 } = {}) {
  const scale = finiteClamp(gain, 0.5, 1.5, 1);
  const width = finiteClamp(widthFactor, 0.6, 1.8, 1);
  const leads = Object.fromEntries(
    [
      "I",
      "aVR",
      "V1",
      "V4",
      "II",
      "aVL",
      "V2",
      "V5",
      "III",
      "aVF",
      "V3",
      "V6",
    ].map((k) => [k, []]),
  );
  for (let i = 0; i <= 200; i++) {
    const t = i / 200;
    const pulse = (center, spread) => Math.exp(-(((t - center) / spread) ** 2));
    const broad = 0.12 * pulse(0.18, 0.035) + 0.2 * pulse(0.64, 0.075);
    const r =
      pulse(0.39, 0.014 * width) -
      0.13 * pulse(0.39 - 0.03 * width, 0.01 * width);
    const s = pulse(0.39 + 0.035 * width, 0.014 * width);
    const I = 0.7 * (broad + r) - 0.15 * s,
      II = broad + r - 0.24 * s;
    const values = {
      I,
      II,
      III: II - I,
      aVR: -(I + II) / 2,
      aVL: I - II / 2,
      aVF: II - I / 2,
    };
    [0.15, 0.35, 0.6, 0.95, 0.85, 0.7].forEach((a, j) => {
      values["V" + (j + 1)] =
        broad + a * r - [0.9, 0.85, 0.6, 0.35, 0.2, 0.1][j] * s;
    });
    for (const key of Object.keys(leads))
      leads[key].push(point(t, values[key] * scale));
  }
  return leads;
}

const cycleSliders = [
  {
    key: "filling",
    label: "End filling volume (demo mL)",
    min: 80,
    max: 150,
    step: 5,
    def: 120,
  },
  {
    key: "pressure",
    label: "Pressure scale (demo)",
    min: 100,
    max: 150,
    step: 5,
    def: 120,
  },
];
const cycleAxis = { xLabel: "Cycle (%)", xTicks: [0, 25, 50, 75, 100] };
const pressureAxis = {
  yLabel: "Pressure (demo mmHg)",
  yTicks: [0, 40, 80, 120, 160],
};
const extraModes = {
  pv: {
    label: "Pressure–volume loop",
    sliders: cycleSliders,
    panels: (s) => [
      {
        ...pressureAxis,
        title: "Left ventricle",
        xLabel: "Volume (demo mL)",
        xTicks: [0, 40, 80, 120, 160],
        points: cardiacCycle(s).map((p) => point(p.volume, p.ventricular)),
      },
    ],
  },
  wiggers: {
    label: "Wiggers diagram",
    sliders: cycleSliders,
    panels(s) {
      const cycle = cardiacCycle(s);
      const panels = [
        ["ventricular", "Ventricular pressure"],
        ["aortic", "Aortic pressure"],
        ["volume", "Ventricular volume"],
      ].map(([key, title]) => ({
        ...cycleAxis,
        ...pressureAxis,
        title,
        ...(key === "volume" ? { yLabel: "Volume (demo mL)" } : {}),
        points: cycle.map((p) => point(p.time, p[key])),
      }));
      // A schematic electrical trace on the same time axis. Its spike precedes contraction.
      panels.unshift({
        ...cycleAxis,
        title: "Electrical activity",
        yLabel: "Signal (demo mV)",
        yTicks: [-0.5, 0, 0.5, 1],
        points: syntheticLeads().II.map(({ x, y }) => point(100 * x, y)),
      });
      return panels;
    },
  },
  action: {
    label: "Action potential",
    sliders: [
      {
        key: "duration",
        label: "Duration (demo ms)",
        min: 1,
        max: 3,
        step: 0.1,
        def: 2,
      },
      {
        key: "peak",
        label: "Peak (demo mV)",
        min: 10,
        max: 40,
        step: 5,
        def: 30,
      },
    ],
    panels: (s) => [
      {
        title: "Neuronal action potential",
        xLabel: "Time (demo ms)",
        yLabel: "Potential (demo mV)",
        xTicks: [0, 1, 2, 3, 4],
        yTicks: [-90, -60, -30, 0, 30, 60],
        points: actionPotential(s),
      },
    ],
  },
  ecg: {
    label: "12-lead ECG",
    sliders: [
      { key: "gain", label: "Gain", min: 0.5, max: 1.5, step: 0.1, def: 1 },
      {
        key: "widthFactor",
        label: "Complex width",
        min: 0.6,
        max: 1.8,
        step: 0.1,
        def: 1,
      },
    ],
    panels: (s) =>
      Object.entries(syntheticLeads(s)).map(([lead, points]) => ({
        title: "Lead " + lead,
        xLabel: "Time (demo s)",
        yLabel: "Signal (demo mV)",
        grid: true,
        xTicks: [0, 0.2, 0.4, 0.6, 0.8, 1],
        yTicks: [-1.5, -1, -0.5, 0, 0.5, 1, 1.5],
        points,
      })),
  },
};

const MODES = {
  sigmoid: {
    label: "O₂–Hb dissociation",
    xLabel: "Partial pressure (demo units)",
    yLabel: "Saturation (%)",
    xTicks: [0, 25, 50, 75, 100],
    yTicks: [0, 25, 50, 75, 100],
    sliders: [
      {
        key: "p50",
        label: "Midpoint shift (P₅₀, demo)",
        min: 15,
        max: 45,
        step: 0.1,
        def: 26.8,
      },
      {
        key: "hillN",
        label: "Slope steepness (n, demo)",
        min: 1,
        max: 4,
        step: 0.1,
        def: 2.7,
      },
    ],
    compute: (s) =>
      computeSigmoidCurve({ p50: s.p50, hillN: s.hillN, steps: 25 }),
  },
  spirometry: {
    label: "Flow–volume loop",
    xLabel: "Volume (demo L)",
    yLabel: "Flow (demo L/s)",
    xTicks: [0, 2, 4, 6],
    yTicks: [-5, -2.5, 0, 2.5, 5, 7.5, 10],
    sliders: [
      {
        key: "obstructionFactor",
        label: "Concavity factor (demo)",
        min: 0,
        max: 0.85,
        step: 0.05,
        def: 0,
      },
      {
        key: "peakFlow",
        label: "Peak height (demo L/s)",
        min: 3,
        max: 9.5,
        step: 0.5,
        def: 8,
      },
    ],
    compute: (s) => {
      const expiration = computeSpirometryCurve(s);
      const inspiration = expiration
        .slice(0, -1)
        .reverse()
        .map(({ x }) =>
          point(x, -4 * Math.sqrt(Math.max(0, 1 - (x / 2.5 - 1) ** 2))),
        );
      return expiration.concat(inspiration);
    },
  },
  waveform: {
    label: "Waveform",
    xLabel: "Time (demo s)",
    yLabel: "Signal (demo mV)",
    xTicks: [0, 1, 2, 3],
    yTicks: [0, 0.4, 0.8, 1.2],
    sliders: [
      {
        key: "amplitude",
        label: "Amplitude (demo)",
        min: 0.4,
        max: 1.4,
        step: 0.1,
        def: 1.0,
      },
      {
        key: "widthFactor",
        label: "Complex width (demo)",
        min: 0.6,
        max: 1.8,
        step: 0.1,
        def: 1.0,
      },
    ],
    compute: (s) =>
      computeSyntheticWaveform({
        cycles: 3,
        amplitude: s.amplitude,
        widthFactor: s.widthFactor,
        steps: 90,
      }),
  },
  ...extraModes,
};
function panelsFor(spec, values) {
  if (spec.panels) return spec.panels(values);
  return [{ ...spec, title: spec.label, points: spec.compute(values) }];
}

export function mountPhysiologyChart(container, config = {}) {
  if (!container || typeof document === "undefined") return null;
  const abort = new AbortController();
  const { signal } = abort;
  const initialMode = Object.hasOwn(MODES, config.mode)
    ? config.mode
    : "sigmoid";
  const state = { mode: initialMode, showBaseline: true };
  const defaults = {};
  for (const { sliders } of Object.values(MODES)) {
    for (const { key, min, max, def } of sliders) {
      defaults[key] = def;
      state[key] = finiteClamp(config[key] ?? def, min, max, def);
    }
  }
  container.classList.add("medved-widget", "medved-chart-widget");
  const note = element(
    "p",
    "widget-disclaimer",
    config.disclaimer || SYNTHETIC_DISCLAIMER,
  );
  const modes = element("div", "widget-toolbar");
  modes.setAttribute("role", "group");
  modes.setAttribute("aria-label", "Chart demonstration mode");
  const sliders = element("div", "chart-sliders");
  const actions = element("div", "widget-toolbar");
  const legend = element("div", "chart-legend");
  const panels = element("div", "chart-panels");
  const question = element("div", "widget-question");

  function button(parent, text, handler, style = "widget-chip") {
    const b = element("button", style, text);
    b.type = "button";
    b.addEventListener("click", handler, { signal });
    parent.append(b);
    return b;
  }
  for (const [key, spec] of Object.entries(MODES)) {
    const b = button(modes, spec.label, () => {
      state.mode = key;
      rebuild();
    });
    b.dataset.mode = key;
  }
  const toggle = button(
    actions,
    "",
    () => {
      state.showBaseline = !state.showBaseline;
      render();
    },
    "widget-btn",
  );
  button(
    actions,
    "Reset",
    () => {
      Object.assign(state, defaults, { showBaseline: true });
      rebuild();
    },
    "widget-btn",
  );

  const feedback = element("div", "widget-feedback");
  feedback.setAttribute("role", "status");
  if (Array.isArray(config.question?.options)) {
    const answers = element("div", "widget-toolbar");
    question.append(
      element(
        "p",
        "widget-objective",
        config.question.prompt || "Check your understanding",
      ),
      answers,
      feedback,
    );
    config.question.options.forEach((opt, i) =>
      button(answers, opt.label ?? "Option " + (i + 1), () => {
        feedback.textContent =
          opt.feedback ||
          (opt.correct ? "Correct." : "Try adjusting the curve and retry.");
        feedback.dataset.state = opt.correct ? "correct" : "wrong";
      }),
    );
  }

  let baseline, current;
  function rebuild() {
    const spec = MODES[state.mode];
    baseline = panelsFor(spec, defaults);
    panels.dataset.mode = state.mode;
    panels.replaceChildren();
    sliders.replaceChildren();
    question.hidden = state.mode !== initialMode || !question.childElementCount;
    feedback.textContent = "";
    for (const b of modes.children) {
      const active = b.dataset.mode === state.mode;
      b.classList.toggle("is-active", active);
      b.setAttribute("aria-pressed", String(active));
    }
    for (const s of spec.sliders) {
      const row = element("label", "chart-slider-row");
      const input = element("input");
      Object.assign(input, {
        type: "range",
        min: s.min,
        max: s.max,
        step: s.step,
      });
      input.dataset.param = s.key;
      input.setAttribute("aria-label", s.label);
      row.append(element("span", "", s.label), input, element("output"));
      sliders.append(row);
    }
    for (const [i, panel] of baseline.entries()) {
      const wrap = element("section", "chart-panel");
      const details = element("details", "chart-table-wrap");
      details.append(element("summary", "", "Data table · " + panel.title));
      details.ontoggle = () => fillTable(details, i);
      wrap.append(
        element("h3", "widget-title", panel.title),
        element("div"),
        details,
      );
      panels.append(wrap);
    }
    render();
  }
  function fillTable(details, i) {
    details.querySelector("table")?.remove();
    if (!details.open) return;
    const { points, xLabel, yLabel, title } = current[i];
    const headers = [xLabel, yLabel];
    if (state.showBaseline) headers.push("Base " + xLabel, "Base " + yLabel);
    const rows = points.map(({ x, y }, index) => {
      const base = baseline[i].points[index];
      return state.showBaseline ? [x, y, base.x, base.y] : [x, y];
    });
    details.append(dataTable(headers, rows, title));
  }
  sliders.addEventListener(
    "input",
    ({ target }) => {
      if (!target.matches("input[type=range]")) return;
      state[target.dataset.param] = target.valueAsNumber;
      render();
    },
    { signal, capture: true },
  );
  function render() {
    for (const input of sliders.querySelectorAll("input")) {
      const key = input.dataset.param;
      input.value = state[key];
      state[key] = input.valueAsNumber;
      input.nextElementSibling.value = input.value;
    }
    current = panelsFor(MODES[state.mode], state);
    legend.replaceChildren(
      element("span", "legend-item legend-current", "Current curve"),
    );
    if (state.showBaseline)
      legend.append(
        element("span", "legend-item legend-baseline", "Baseline (dashed)"),
      );
    toggle.textContent = state.showBaseline ? "Hide baseline" : "Show baseline";
    current.forEach((panel, i) => {
      const wrap = panels.children[i];
      const traces = [{ points: panel.points }];
      if (state.showBaseline)
        traces.unshift({
          points: baseline[i].points,
          color: "#657787",
          dashed: true,
        });
      wrap.querySelector("div").replaceChildren(plot({ ...panel, traces }));
      fillTable(wrap.querySelector("details"), i);
    });
  }
  container.replaceChildren(
    note,
    modes,
    sliders,
    actions,
    legend,
    panels,
    question,
  );
  rebuild();
  return {
    state,
    render,
    destroy() {
      abort.abort();
      container.replaceChildren();
    },
  };
}
