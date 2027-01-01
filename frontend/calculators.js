import { dataTable, element, plot } from "./plot.js";

const ratio = (a, b) => (b === 0 ? null : a / b);
export function cohortMeasures(a, b, c, d) {
  if (![a, b, c, d].every((n) => Number.isInteger(n) && n >= 0 && n <= 1000000))
    throw RangeError("Enter whole counts from 0 to 1,000,000.");
  const exposed = ratio(a, a + b),
    unexposed = ratio(c, c + d);
  return {
    exposed,
    unexposed,
    riskRatio:
      exposed === null || unexposed === null ? null : ratio(exposed, unexposed),
    oddsRatio: ratio(a * d, b * c),
  };
}

export function parklandExercise(kg, regions) {
  if (
    !Number.isFinite(kg) ||
    kg <= 0 ||
    kg > 300 ||
    !Array.isArray(regions) ||
    !regions.length ||
    !regions.every((x) => Number.isFinite(x) && x >= 0)
  )
    throw RangeError("Check the exercise mass and areas.");
  const area = regions.reduce((total, x) => total + x, 0);
  if (area <= 0 || area > 100)
    throw RangeError("The combined area must be above 0% and at most 100%.");
  const total = 4 * kg * area;
  return { area, total, half: total / 2 };
}

const format = (n) => (n === null ? "Undefined" : String(Number(n.toFixed(4))));
const exercises = {
  cohort: {
    title: "2 × 2 cohort",
    help: "Change the counts to compare two fictional groups. Ratios with a zero denominator are undefined.",
    columns: ["Outcome", "No outcome"],
    rows: ["Exposed", "Unexposed"],
    initial: [
      [20, 80],
      [10, 90],
    ],
    min: 0,
    max: 1000000,
    step: 1,
    render(values) {
      const m = cohortMeasures(...values.flat());
      return dataTable(
        ["Measure", "Result"],
        [
          ["Exposed risk", format(m.exposed)],
          ["Unexposed risk", format(m.unexposed)],
          ["Risk ratio", format(m.riskRatio)],
          ["Odds ratio", format(m.oddsRatio)],
        ],
        "Cohort comparison",
      );
    },
  },
  burn: {
    title: "Burn arithmetic",
    help: "Practise the historical Parkland equation with a fixed fictional 60 kg example. Enter two non-overlapping areas. This exercise gives no treatment guidance.",
    columns: ["Area A (%)", "Area B (%)"],
    rows: ["Example"],
    initial: [[9, 18]],
    min: 0,
    max: 100,
    step: 0.5,
    render(values) {
      const { area, total, half } = parklandExercise(60, values[0]);
      return dataTable(
        ["Step", "Result"],
        [
          ["Combined area", format(area) + "%"],
          ["4 × 60 × area (%)", format(total) + " mL"],
          ["Half the total", format(half) + " mL"],
        ],
        "Formula practice",
      );
    },
  },
  partograph: {
    title: "Partograph",
    help: "Plot fictional observations over six hours. No alert or intervention thresholds are provided.",
    columns: ["Dilatation (cm)"],
    rows: [0, 1, 2, 3, 4, 5, 6],
    initial: [[5], [5.5], [6], [7], [8], [8.5], [10]],
    min: 0,
    max: 10,
    step: 0.5,
    xLabel: "Elapsed hours",
    yLabel: "Dilatation (cm)",
    yTicks: [0, 2, 4, 6, 8, 10],
  },
  audiogram: {
    title: "Audiogram",
    help: "Each step across doubles the frequency. Higher hearing levels appear lower on this chart. The dashed line represents the left ear.",
    columns: ["Right", "Left"],
    rows: [250, 500, 1000, 2000, 4000, 8000],
    initial: [
      [10, 20],
      [10, 15],
      [15, 25],
      [20, 35],
      [25, 35],
      [20, 30],
    ],
    min: -10,
    max: 120,
    step: 5,
    xLabel: "Frequency (Hz)",
    yLabel: "Level (dB HL)",
    yTicks: [-10, 0, 20, 40, 60, 80, 100, 120],
    reverseY: true,
  },
};

function growthExercise(reference) {
  const ages = [0, 3, 6, 9, 12, 15, 18, 21, 24];
  const initial = [3, 5, 7, 8, 9, 10, 11, 12, 12.5];
  const spec = {
    title: "Growth plotting",
    columns: ["Weight (kg)"],
    rows: ages,
    initial: initial.map((n) => [n]),
    min: 0.1,
    max: 25,
    step: 0.1,
    xLabel: "Age (months)",
    yLabel: "Weight (kg)",
    yTicks: [0, 5, 10, 15, 20, 25],
    help: "Plot synthetic weight by age. No WHO or IAP reference data are bundled.",
  };
  if (!reference) return spec;
  const { source, weights } = reference;
  if (
    typeof source !== "string" ||
    !source.trim() ||
    !Array.isArray(weights) ||
    weights.length !== ages.length ||
    !ages.every(
      (_, i) =>
        Number.isFinite(weights[i]) && weights[i] > 0 && weights[i] <= 25,
    )
  ) {
    throw RangeError(
      "Supply a named weight reference with nine values in kg at three-month intervals.",
    );
  }
  spec.reference = [...weights];
  spec.help = "Dashed reference in kg: " + source;
  return spec;
}

function plotExercise(spec, values) {
  // All three exercises use evenly spaced columns (octaves for the audiogram).
  const series = spec.columns.map((_, i) => values.map((row) => row[i]));
  if (spec.reference) series.push(spec.reference);
  const traces = series.map((ys, i) => ({
    color: i ? "#864588" : "#00766a",
    dashed: i > 0,
    points: ys.map((y, x) => ({ x, y })),
  }));
  return plot({
    ...spec,
    xTicks: spec.rows.map((_, i) => i),
    xFormat: (i) => spec.rows[i],
    traces,
  });
}

export function mountCalculators(container, { growthReference } = {}) {
  const specs = { ...exercises, growth: growthExercise(growthReference) };
  const abort = new AbortController();
  const { signal } = abort;
  const note = element(
    "p",
    "widget-disclaimer",
    "Synthetic exercises only. Use fictional values. No clinical use or certification.",
  );
  const modes = element("div", "widget-toolbar");
  modes.setAttribute("role", "group");
  modes.setAttribute("aria-label", "Choose an exercise");
  const help = element("p", "widget-objective");
  const editor = element("div", "exercise-editor");
  const result = element("div", "exercise-result");
  result.setAttribute("aria-live", "polite");
  const reset = element("button", "widget-btn", "Reset example");
  reset.type = "button";
  let active;
  function update() {
    const spec = specs[active];
    const fields = [...editor.querySelectorAll("input")];
    const invalid = fields.find((input) => !input.validity.valid);
    if (invalid) {
      result.textContent =
        invalid.getAttribute("aria-label") + " — " + invalid.validationMessage;
      return;
    }
    const values = spec.rows.map((_, i) =>
      spec.columns.map(
        (_, j) => fields[i * spec.columns.length + j].valueAsNumber,
      ),
    );
    try {
      result.replaceChildren(
        spec.render ? spec.render(values) : plotExercise(spec, values),
      );
    } catch (e) {
      if (!(e instanceof RangeError)) throw e;
      result.textContent = e.message;
    }
  }
  function choose(key) {
    active = key;
    const spec = specs[key];
    for (const b of modes.children) {
      b.setAttribute("aria-pressed", String(b.dataset.exercise === key));
      b.classList.toggle("is-active", b.dataset.exercise === key);
    }
    help.textContent = spec.help;
    const headers = [spec.xLabel || "Group", ...spec.columns];
    if (spec.reference) headers.push("Reference (kg)");
    const table = dataTable(headers, [], spec.yLabel || spec.title);
    spec.rows.forEach((name, i) => {
      const row = table.tBodies[0].insertRow();
      const th = element("th", "", String(name));
      th.scope = "row";
      row.append(th);
      spec.columns.forEach((col, j) => {
        const input = element("input");
        Object.assign(input, {
          type: "number",
          min: spec.min,
          max: spec.max,
          step: spec.step,
          value: spec.initial[i][j],
          required: true,
        });
        input.setAttribute(
          "aria-label",
          [spec.xLabel, name, col, spec.yLabel]
            .filter((v) => v !== undefined)
            .join(" "),
        );
        row.insertCell().append(input);
      });
      if (spec.reference) row.insertCell().textContent = spec.reference[i];
    });
    editor.replaceChildren(table);
    update();
  }
  for (const [key, spec] of Object.entries(specs)) {
    const b = element("button", "widget-chip", spec.title);
    b.type = "button";
    b.dataset.exercise = key;
    b.addEventListener("click", () => choose(key), { signal });
    modes.append(b);
  }
  editor.addEventListener("input", update, { signal });
  reset.addEventListener("click", () => choose(active), { signal });
  const body = element("div", "exercise-body");
  body.append(editor, result);
  container.classList.add("medved-widget");
  container.replaceChildren(note, modes, help, body, reset);
  choose("cohort");
  return {
    destroy() {
      abort.abort();
      container.replaceChildren();
    },
  };
}
