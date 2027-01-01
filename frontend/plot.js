// All numeric chart panels share the same transform for axes and traces.
export function pointsToSvgPath(
  points,
  {
    width = 440,
    height = 260,
    pad = 44,
    minX = 0,
    maxX = 100,
    minY = 0,
    maxY = 100,
    reverseY = false,
  } = {},
) {
  if (
    !Array.isArray(points) ||
    ![width, height, pad, minX, maxX, minY, maxY].every(Number.isFinite) ||
    maxX <= minX ||
    maxY <= minY ||
    Math.min(width, height) <= 2 * pad
  )
    return "";
  const unit = (v) => Math.min(1, Math.max(0, v));
  return points
    .filter((p) => p && Number.isFinite(p.x) && Number.isFinite(p.y))
    .map(({ x, y }, i) => {
      const px = pad + unit((x - minX) / (maxX - minX)) * (width - 2 * pad);
      const fraction = unit((y - minY) / (maxY - minY));
      const py =
        pad + (reverseY ? fraction : 1 - fraction) * (height - 2 * pad);
      return `${i ? "L" : "M"}${px.toFixed(1)},${py.toFixed(1)}`;
    })
    .join(" ");
}

export function element(tag, className = "", text = "") {
  const el = document.createElement(tag);
  if (className) el.className = className;
  if (text) el.textContent = text;
  return el;
}

function svgElement(tag, attrs, text) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
  if (text !== undefined) el.textContent = text;
  return el;
}

export function dataTable(headers, rows, caption) {
  const table = element("table", "chart-data-table");
  table.createCaption().textContent = caption;
  const head = table.createTHead().insertRow();
  for (const text of headers) {
    const th = element("th", "", text);
    th.scope = "col";
    head.append(th);
  }
  const body = table.createTBody();
  for (const values of rows) {
    const row = body.insertRow();
    for (const value of values) row.insertCell().textContent = value;
  }
  return table;
}

export function plot({
  title,
  xLabel,
  yLabel,
  xTicks,
  yTicks,
  reverseY = false,
  traces,
  grid = false,
  xFormat = String,
}) {
  const width = 440,
    height = 246,
    pad = 46;
  const minX = xTicks[0],
    maxX = xTicks.at(-1),
    minY = yTicks[0],
    maxY = yTicks.at(-1);
  const svg = svgElement("svg", {
    viewBox: `0 0 ${width} ${height}`,
    role: "img",
    class: "chart-svg",
    "aria-label": `${title}. ${yLabel} by ${xLabel}. Values in data table.`,
  });
  const label = (x, y, text, attrs = {}) =>
    svg.append(
      svgElement(
        "text",
        {
          x,
          y,
          "text-anchor": "middle",
          "font-size": 14,
          fill: "#29485a",
          ...attrs,
        },
        text,
      ),
    );
  function gridLine(x1, y1, x2, y2, minor = false) {
    svg.append(
      svgElement("line", {
        x1,
        y1,
        x2,
        y2,
        stroke: grid ? (minor ? "#f8e4e5" : "#e9bec2") : "#d4e2e2",
      }),
    );
  }
  const right = width - pad,
    bottom = height - pad;
  for (const [i, t] of xTicks.entries()) {
    const x = pad + ((t - minX) / (maxX - minX)) * (right - pad);
    gridLine(x, pad, x, bottom);
    if (grid && i)
      for (let j = 1; j < 5; j++) {
        const sub =
          x - (((j / 5) * (t - xTicks[i - 1])) / (maxX - minX)) * (right - pad);
        gridLine(sub, pad, sub, bottom, true);
      }
    label(x, bottom + 18, xFormat(t));
  }
  for (const [i, t] of yTicks.entries()) {
    const ratio = (t - minY) / (maxY - minY);
    const y = pad + (reverseY ? ratio : 1 - ratio) * (bottom - pad);
    gridLine(pad, y, right, y);
    if (grid && i)
      for (let j = 1; j < 5; j++) {
        const sub =
          y +
          (((j / 5) * (t - yTicks[i - 1])) / (maxY - minY)) * (bottom - pad);
        gridLine(pad, sub, right, sub, true);
      }
    label(pad - 6, y + 5, t, { "text-anchor": "end" });
  }
  label(width / 2, height - 4, xLabel);
  label(pad, 24, yLabel, { "text-anchor": "start", "font-weight": 600 });
  for (const { points, color = "#00766a", dashed } of traces) {
    svg.append(
      svgElement("path", {
        d: pointsToSvgPath(points, {
          width,
          height,
          pad,
          minX,
          maxX,
          minY,
          maxY,
          reverseY,
        }),
        fill: "none",
        stroke: color,
        "stroke-dasharray": dashed ? "5 4" : "none",
        "stroke-width": dashed ? 2 : 3,
        "stroke-linejoin": "round",
      }),
    );
  }
  return svg;
}
