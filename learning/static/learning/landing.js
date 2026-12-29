// All essential navigation works without WebGL. Load only the selected study.
const hero = document.querySelector(".hero");
const field = document.querySelector("#field");
const ctx = field.getContext("2d");
const pause = document.querySelector("#motion");
const display = document.querySelector(".display");
const canvas = document.querySelector("#organ");
const poster = document.querySelector("#poster");
const controls = document.querySelectorAll(".models a");
const media = matchMedia("(prefers-reduced-motion: reduce)");
const lines = document.querySelector(".pointers");
const landmarks = document.querySelector(".landmarks");
const markers = {
  heart: [
    ["FJ3411", "Aortic arch", "left", 0.2],
    ["FJ2966", "Pulmonary trunk", "right", 0.28],
    ["FJ2428", "Ventricular wall", "left", 0.81],
  ],
  brain: [
    ["FJ1788", "Frontal gyrus", "right", 0.17],
    ["FJ1836", "Parietal lobule", "left", 0.28],
    ["FJ1830", "Cerebellum", "left", 0.84],
  ],
  skull: [
    ["FJ3200", "Frontal bone", "right", 0.19],
    ["FJ3380", "Parietal bone", "left", 0.27],
    ["FJ3289", "Mandible", "right", 0.81],
  ],
};
let key = "heart",
  playing = !media.matches,
  active = false,
  frame,
  last,
  elapsed = 0,
  scene,
  loading,
  anchors = [];
function buildLabels() {
  landmarks.replaceChildren();
  lines.replaceChildren();
  anchors = markers[key].map(([id, name, side, fraction]) => {
    const label = document.createElement("span");
    label.textContent = name;
    label.className = side;
    label.style.top = fraction * 100 + "%";
    landmarks.append(label);
    const group = document.createElementNS("http://www.w3.org/2000/svg", "g");
    group.innerHTML = '<path/><circle r="9"/><circle r="4"/>';
    lines.append(group);
    return { id, label, side, fraction, group };
  });
}
function updateLabels(project) {
  const w = landmarks.clientWidth,
    h = landmarks.clientHeight;
  const x0 = (w - canvas.clientWidth) / 2,
    y0 = (h - canvas.clientHeight) / 2;
  for (const { id, label, side, fraction, group } of anchors) {
    const pos = project(id);
    if (!pos) continue;
    const x = x0 + pos[0],
      y = y0 + pos[1],
      top = h * fraction;
    const start = side === "left" ? 0 : w;
    const elbow =
      side === "left" ? label.offsetWidth + 8 : w - label.offsetWidth - 8;
    group.firstChild.setAttribute("d", `M${start} ${top}H${elbow}L${x} ${y}`);
    for (const circle of group.querySelectorAll("circle")) {
      circle.setAttribute("cx", x);
      circle.setAttribute("cy", y);
    }
  }
}
// The wave field spans the hero, independently of the model viewport.
const motes = Array.from({ length: 110 }, () => [
  Math.random(),
  Math.random(),
  Math.random(),
]);
function drawField(t) {
  const width = field.clientWidth,
    height = field.clientHeight;
  if (!ctx || !width) return;
  const density = Math.min(2, devicePixelRatio);
  if (
    field.width !== Math.round(width * density) ||
    field.height !== Math.round(height * density)
  ) {
    field.width = Math.round(width * density);
    field.height = Math.round(height * density);
    ctx.setTransform(density, 0, 0, density, 0, 0);
  }
  ctx.clearRect(0, 0, width, height);
  const grad = ctx.createLinearGradient(0, 0, width, 0);
  grad.addColorStop(0, "#1eaaa841");
  grad.addColorStop(0.24, "#7dcfe012");
  grad.addColorStop(0.62, "#3296d124");
  grad.addColorStop(1, "#26b5b458");
  ctx.strokeStyle = grad;
  ctx.lineWidth = 0.7;
  for (let row = 0; row < 25; row++) {
    const r = row / 24;
    ctx.beginPath();
    for (let i = 0; i <= 100; i++) {
      const x = i / 100;
      const y =
        0.87 -
        0.19 * Math.cos(5.75 * x - 0.35 + r * 0.7 + t * 0.13) -
        0.08 * Math.cos(x * 10 + r * 2.2 + t * 0.25) +
        0.11 * r -
        0.23 * x;
      ctx.lineTo(x * width, y * height);
    }
    ctx.stroke();
  }
  for (const [x, y, v] of motes) {
    ctx.fillStyle = `rgba(20,151,180,${0.1 + v * 0.33})`;
    ctx.beginPath();
    ctx.arc(
      (0.45 + 0.55 * x) * width + 10 * Math.cos(t * 0.3 + y * 20),
      height * y + 12 * Math.sin(t * 0.4 + x * 38),
      0.6 + v * 1.45,
      0,
      2 * Math.PI,
    );
    ctx.fill();
  }
}
function tick(time) {
  if (!last) last = time;
  if (time - last > 32) {
    elapsed += Math.min(time - last, 100) / 1000;
    last = time;
    drawField(elapsed);
    scene?.draw(elapsed);
  }
  frame = requestAnimationFrame(tick);
}
function sync() {
  cancelAnimationFrame(frame);
  last = 0;
  const moving = active && playing && !document.hidden;
  hero.classList.toggle("paused", !moving);
  pause.title = playing ? "Pause animation" : "Play animation";
  pause.setAttribute("aria-label", pause.title);
  pause.dataset.playing = playing;
  if (moving) frame = requestAnimationFrame(tick);
}
async function loadModel() {
  const requested = key;
  try {
    loading ??= import("./specimen.bundle.js").then(({ createSpecimen }) =>
      createSpecimen(
        canvas,
        JSON.parse(document.querySelector("#preview-manifest").textContent),
        updateLabels,
      ),
    );
    scene = await loading;
    if (
      requested !== key ||
      !(await scene.show(requested)) ||
      requested !== key
    )
      return;
    buildLabels();
    display.classList.add("live");
    canvas.tabIndex = 0;
  } catch (error) {
    // Keep the matching poster in place on low-capability devices or network errors.
    if (requested === key) {
      display.classList.remove("live");
      canvas.tabIndex = -1;
    }
  }
}
function select(tab) {
  key = tab.dataset.key;
  for (const other of controls) {
    if (tab === other) other.setAttribute("aria-current", "true");
    else other.removeAttribute("aria-current");
  }
  display.classList.remove("live");
  display.dataset.model = key;
  landmarks.replaceChildren();
  lines.replaceChildren();
  anchors = [];
  poster.src = tab.dataset.image;
  poster.alt = tab.dataset.title + " anatomy preview";
  canvas.setAttribute(
    "aria-label",
    "Interactive " +
      key +
      ". Drag or use arrow keys to rotate. Home resets the view.",
  );
  document.querySelector("#open-atlas").href = tab.href;
  document.querySelector("#announcement").textContent =
    tab.dataset.title + " selected";
  loadModel();
}
for (const tab of controls)
  tab.addEventListener("click", (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    if (tab.dataset.key !== key) select(tab);
  });
pause.hidden = false;
pause.onclick = () => {
  playing = !playing;
  sync();
};
media.addEventListener("change", () => {
  playing = !media.matches;
  sync();
});
document.addEventListener("visibilitychange", sync);
new ResizeObserver(() => drawField(elapsed)).observe(hero);
new IntersectionObserver(([entry]) => {
  active = entry.isIntersecting;
  sync();
}).observe(hero);
if (!navigator.connection?.saveData) loadModel();
canvas.addEventListener("webglcontextlost", () => {
  display.classList.remove("live");
  canvas.tabIndex = -1;
  landmarks.replaceChildren();
  lines.replaceChildren();
  anchors = [];
});
canvas.addEventListener("webglcontextrestored", loadModel);
