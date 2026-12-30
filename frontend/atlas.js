import { catalog, Viewer } from "./viewer.js";

const $ = (id) => document.getElementById(id);
const stage = document.querySelector(".stage");
const root = $("atlas");
const practice = document.querySelector(".practice");
const base = new URL("./", import.meta.url);
const icon = (name) =>
  '<i style="--i:url(' + base + "icons/" + name + '.svg)"></i>';
const title = (s) => s.charAt(0).toUpperCase() + s.slice(1);
function pressed(id, value) {
  $(id).setAttribute("aria-pressed", value);
}
function message(text) {
  $("status").hidden = !text;
  $("status").textContent = text;
}
let viewer, data;
function controls() {
  $("out").onclick = () => viewer.zoom(0.8);
  $("in").onclick = () => viewer.zoom(1.25);
  $("direction").onchange = (e) => {
    spin(false);
    viewer.orient(e.target.value);
  };
  $("spin").onclick = () => spin(!viewer.controls.autoRotate);
  $("reset").onclick = () => {
    spin(false);
    viewer.fit();
    $("direction").value = "Anterior";
  };
  $("expand").onclick = () => {
    const expanded = stage.classList.toggle("expanded");
    $("expand").innerHTML = icon(expanded ? "minimize" : "maximize");
    $("expand").setAttribute(
      "aria-label",
      expanded ? "Exit expanded view" : "Expand viewer",
    );
    $("expand").title = $("expand").getAttribute("aria-label");
  };
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && stage.classList.contains("expanded"))
      $("expand").click();
    if (e.target !== $("scene")) return;
    if (e.key === "+" || e.key === "=") $("in").click();
    if (e.key === "-") $("out").click();
  });
  viewer.controls.addEventListener("start", () => spin(false));
}
function spin(value) {
  viewer.toggleSpin(value);
  pressed("spin", value);
}
function panel(name) {
  root.dataset.panel = name;
  document
    .querySelectorAll("[data-panel].mobile-tab")
    .forEach((button) =>
      button.setAttribute("aria-pressed", button.dataset.panel === name),
    );
}
const landmarks = {
  body: [
    ["FJ3200", "Frontal bone"],
    ["FJ3262", "Left humerus"],
    ["FJ3152", "Right hip bone"],
    ["FJ3259", "Left femur"],
  ],
  skeletal: [
    ["FJ3200", "Frontal bone"],
    ["FJ3262", "Left humerus"],
    ["FJ3152", "Right hip bone"],
    ["FJ3259", "Left femur"],
  ],
  heart: [
    ["FJ3411", "Aortic arch"],
    ["FJ2966", "Pulmonary trunk"],
    ["FJ2439", "Right atrium wall"],
    ["FJ2428", "Ventricular wall"],
  ],
  brain: [
    ["FJ1834", "Frontal gyrus"],
    ["FJ1835", "Parietal lobule"],
    ["FJ1830", "Cerebellum"],
    ["FJ1822", "Pons"],
  ],
  skull: [
    ["FJ3200", "Frontal bone"],
    ["FJ3274", "Parietal bone"],
    ["FJ3289", "Mandible"],
  ],
  lungs: [
    ["FJ2541", "Trachea"],
    ["FJ2450", "Left bronchus"],
    ["FJ2539", "Right bronchus"],
  ],
  ribs: [
    ["FJ3178", "Sternum"],
    ["FJ3233", "Left sixth rib"],
    ["FJ3346", "Right seventh rib"],
  ],
  hand: [
    ["FJ3240", "1st metacarpal"],
    ["FJ3252", "5th metacarpal"],
    ["FJ3186", "Distal phalanx"],
  ],
  spine: [
    ["FJ3393", "Sacrum"],
    ["FJ3215", "Lumbar disc"],
  ],
};
let current,
  ids = [],
  selected,
  isolated,
  labels = true,
  saved,
  topics,
  entries,
  systems;
let tab = "structures",
  mode = "overview",
  showSaved = false,
  generation = 0;
const keyFromURL = () =>
  new URL(location.href).searchParams.get("model") || "heart";
function createIndex() {
  topics = JSON.parse($("topics").textContent);
  saved = new Set(JSON.parse($("bookmarks").textContent));
  systems = {};
  entries = new Map();
  for (const [key, topic] of Object.entries(topics))
    entries.set(key, { ...topic, ids: data.studies[key] });
  for (const [id, [name, system]] of Object.entries(data.parts)) {
    (systems[system] ??= []).push(id);
    entries.set(id, { title: title(name), system: title(system), ids: [id] });
  }
  systems.body = [
    ...systems.skeletal,
    ...systems.cardiac,
    ...systems.arterial,
    ...systems.venous,
  ];
  for (const [key, list] of Object.entries(systems))
    entries.set(key, {
      title: title(key) + " system",
      system: title(key),
      ids: list,
    });
  entries.set("body", {
    title: "Full body",
    system: "Multiple",
    ids: systems.body,
  });
  for (const c of Object.values(data.concepts)) {
    const counts = {};
    for (const id of c.elements) {
      const system = data.parts[id][1];
      counts[system] = (counts[system] || 0) + 1;
    }
    const system = Object.keys(counts).sort((a, b) => counts[b] - counts[a])[0];
    entries.set(c.id, {
      title: title(c.name),
      system: title(system),
      ids: c.elements,
    });
  }
}
function search() {
  const query = $("search").value.trim().toLowerCase();
  const list = $("models");
  const keys = showSaved
    ? [...saved]
    : query
      ? [...entries.keys()]
      : tab === "systems"
        ? [
            "body",
            ...Object.keys(systems)
              .filter((k) => k !== "body")
              .sort(),
          ]
        : Object.keys(topics);
  const results = keys.filter(
    (key) =>
      entries.has(key) &&
      (entries.get(key).title.toLowerCase().includes(query) ||
        key.toLowerCase().includes(query)),
  );
  if (query)
    results.sort(
      (a, b) => entries.get(a).title.length - entries.get(b).title.length,
    );
  list.replaceChildren();
  if (!results.length)
    list.textContent = showSaved
      ? "No matching bookmarks. Save a model using the bookmark in Details."
      : "No results. Try a body part or an FMA number.";
  let page = 0;
  function append() {
    for (const key of results.slice(page, page + 60)) {
      const entry = entries.get(key);
      const a = document.createElement("a");
      a.className = "model";
      a.dataset.key = key;
      a.href = "?model=" + key;
      if (key === current) a.setAttribute("aria-current", "true");
      const subtitle = systems[key]
        ? entry.ids.length + " parts"
        : entry.system + (key.startsWith("F") ? " · " + key : "");
      a.innerHTML =
        (topics[key]
          ? '<img src="' + base + "thumbs/" + key + '.webp" alt="">'
          : icon(systems[key] ? "layers" : "box")) +
        "<span></span>" +
        icon("chevron-right");
      a.querySelector("span").textContent = entry.title;
      const small = document.createElement("small");
      small.textContent = subtitle;
      a.querySelector("span").append(small);
      list.append(a);
    }
    page += 60;
    if (page < results.length) {
      const next = document.createElement("button");
      next.textContent = "More results";
      next.onclick = () => {
        next.remove();
        append();
      };
      list.append(next);
    }
  }
  append();
  list.scrollTop = 0;
}
function tabs(next) {
  tab = next;
  showSaved = next === "saved";
  for (const k of ["structures", "systems", "saved"]) pressed(k, tab === k);
  $("search").value = "";
  search();
}
function renderInfo() {
  const entry = entries.get(current),
    item = topics[current];
  $("name").textContent = entry.title;
  $("mobile-title").textContent = entry.title;
  $("category").textContent = systems[current]
    ? "Body system"
    : "Structure details";
  $("system").textContent =
    current === "body" ? "Combined systems" : entry.system + " system";
  $("parts").textContent = "Parts (" + ids.length + ")";
  bookmarkIcon();
  const desc = $("description");
  desc.innerHTML = item
    ? "<p>" +
      item.overview +
      '</p><div class="loc">' +
      icon("map-pin") +
      "<b>Location</b><span>" +
      item.location +
      '</span></div><div class="tip"><b>' +
      icon("lightbulb") +
      "Study tip</b><p>" +
      item.tip +
      '</p></div><a class="reading" target="_blank" rel="noopener" href="' +
      item.source +
      '">Read in OpenStax ' +
      icon("external-link") +
      "</a>"
    : "<p>" +
      ids.length +
      " selectable part" +
      (ids.length === 1 ? "" : "s") +
      " in this BodyParts3D view. " +
      (ids.length > 1
        ? "Choose a part on the model or open Parts to isolate it."
        : "Rotate to inspect its shape from different angles.") +
      "</p>";
  if (!item && !systems[current]) {
    const code = document.createElement("p");
    code.textContent =
      current + (data.parts[current] ? " · " + data.parts[current][6] : "");
    desc.prepend(code);
  }
  if (systems[current]) {
    const h = document.createElement("h3");
    h.textContent = "Combine systems";
    desc.append(h);
    const layers = document.createElement("div");
    layers.className = "layerList";
    for (const key of Object.keys(systems)
      .filter((k) => k !== "body")
      .sort()) {
      const row = document.createElement("label");
      row.innerHTML =
        '<input type="checkbox" value="' + key + '">' + title(key);
      row.firstChild.checked =
        key === current ||
        (current === "body" &&
          ["skeletal", "cardiac", "arterial", "venous"].includes(key));
      row.firstChild.disabled = key === current;
      layers.append(row);
    }
    layers.onchange = (event) => {
      if (!layers.querySelector(":checked")) {
        event.target.checked = true;
        return;
      }
      ids = [...layers.querySelectorAll(":checked")].flatMap(
        (box) => systems[box.value],
      );
      $("parts").textContent = "Parts (" + ids.length + ")";
      load();
    };
    desc.append(layers);
  }
  if (item || systems[current] || current.startsWith("FMA")) {
    const resBox = document.createElement("div");
    resBox.className = "atlas-resources";
    desc.append(resBox);
    const topicKey = current;
    fetch("/api/atlas/resources/?topic=" + encodeURIComponent(topicKey))
      .then((r) => (r.ok ? r.json() : null))
      .then((payload) => {
        if (!payload || topicKey !== current || !resBox.isConnected) return;
        const studies = payload.studies || [];
        const fragment = document.createDocumentFragment();
        for (const study of studies) {
          const link = document.createElement("a");
          link.className = "study-jump";
          link.href = study.url;
          const caption = document.createElement("small");
          caption.textContent = "ANAT 105 · Unit " + study.number;
          link.append(caption, study.title + " →");
          fragment.append(link);
        }
        desc.insertBefore(fragment, desc.querySelector(".reading") || resBox);
        const items = [
          ...(payload.lessons || [])
            .filter((l) => !studies.some((s) => s.id === l.id))
            .map((l) => ({
              title: l.title,
              meta: "Lesson · " + l.course,
              url: l.url,
              external: false,
            })),
          ...(payload.resources || []).map((r) => ({
            title: r.title,
            meta: r.type,
            url: r.url,
            external: r.external,
          })),
        ];
        if (!items.length) {
          resBox.remove();
          return;
        }
        const h = document.createElement("h3");
        h.textContent = "Educational resources";
        resBox.append(h);
        for (const it of items) {
          const link = document.createElement("a");
          link.className = "reading resource-link";
          link.href = it.url;
          if (it.external) {
            link.target = "_blank";
            link.rel = "noopener";
          }
          link.textContent = it.title + " (" + it.meta + ") ";
          link.insertAdjacentHTML(
            "beforeend",
            icon(it.external ? "external-link" : "chevron-right"),
          );
          resBox.append(link);
        }
      })
      .catch(() => {});
  }
  switchInfo("overview");
}
function switchInfo(next) {
  mode = next;
  for (const k of ["overview", "parts"]) pressed(k, k === mode);
  $("description").hidden = mode !== "overview";
  $("components").hidden = mode !== "parts";
  if (mode === "parts") {
    $("components").innerHTML =
      '<div class="search"><input id="filter" type="search" placeholder="Filter parts…" aria-label="Filter parts"></div><div id="partList"></div>';
    $("filter").oninput = partsList;
    partsList();
  }
  document.querySelector(".details").scrollTop = 0;
}
function partsList() {
  const list = $("partList"),
    q = $("filter").value.toLowerCase();
  list.replaceChildren();
  for (const id of ids
    .filter(
      (i) =>
        data.parts[i][0].toLowerCase().includes(q) ||
        i.toLowerCase().includes(q),
    )
    .sort((a, b) => data.parts[a][0].localeCompare(data.parts[b][0]))) {
    const btn = document.createElement("button");
    btn.className = "part";
    btn.textContent = data.parts[id][0];
    btn.onclick = () => {
      if (!viewer || !$("status").hidden) {
        location.search = "?model=" + id;
        return;
      }
      pick(id);
      isolate(true);
      panel("model");
    };
    list.append(btn);
  }
  if (!list.children.length) list.textContent = "No matching parts.";
}
function isolate(value) {
  isolated = value;
  for (const mesh of viewer.model.children)
    mesh.visible = !value || mesh.name === selected;
  viewer.highlight(value ? null : selected);
  $("reset").click();
  makeLabels();
  if ($("isolate")) $("isolate").textContent = value ? "Show all" : "Isolate";
}
function pick(id) {
  if (!root || !viewer || !$("status").hidden) return;
  if (isolated) isolate(false);
  selected = id;
  viewer?.highlight(id);
  const box = $("picked");
  box.hidden = !id;
  if (!id) {
    makeLabels();
    return;
  }
  box.innerHTML =
    '<button class="ic" aria-label="Clear selection">' +
    icon("x") +
    '</button><small></small><h3></h3><button id="isolate">Isolate</button> <a>Open part →</a>';
  box.querySelector(".ic").onclick = () => pick(null);
  box.querySelector("small").textContent =
    title(data.parts[id][1]) + " · " + data.parts[id][6];
  box.querySelector("h3").textContent = title(data.parts[id][0]);
  box.querySelector("a").href = "?model=" + id;
  $("isolate").onclick = () => isolate(!isolated);
  if (ids.length === 1) $("isolate").hidden = true;
  box.parentNode.scrollTop = 0;
  makeLabels();
}
function makeLabels() {
  const container = $("annotations");
  container.replaceChildren();
  if (!labels || !viewer) return;
  const preset = landmarks[current]?.filter(([id]) => ids.includes(id));
  const marks = selected
    ? [[selected, data.parts[selected][0]]]
    : preset?.length
      ? preset
      : [...ids]
          .sort((a, b) => data.parts[b][4] - data.parts[a][4])
          .slice(0, 4)
          .map((id) => [id, data.parts[id][0]]);
  for (const [id, label] of marks) {
    const btn = document.createElement("button");
    btn.className = "annotation";
    btn.dataset.id = id;
    btn.innerHTML = "<span></span><b></b>";
    btn.firstChild.textContent = label;
    btn.title = data.parts[id][0];
    btn.onclick = () => {
      if (selected === id) {
        if (isolated) pick(null);
        else isolate(true);
      } else pick(id);
    };
    container.append(btn);
  }
  positionLabels();
}
function positionLabels() {
  const w = stage.clientWidth,
    h = stage.clientHeight;
  const sides = [[], []];
  for (const el of $("annotations").children) {
    const point = viewer.point(el.dataset.id);
    el.hidden =
      !point || point[0] < 0 || point[0] > w || point[1] < 0 || point[1] > h;
    if (el.hidden) continue;
    sides[
      current === "heart" &&
      el.dataset.id === "FJ3411" &&
      !selected &&
      Math.abs(point[0] - w / 2) < w * 0.08
        ? 0
        : point[0] > w / 2
          ? 1
          : 0
    ].push({ el, x: point[0], y: point[1] });
  }
  sides.forEach((items, right) => {
    items.sort((a, b) => a.y - b.y);
    let last = 40;
    items.forEach(({ el, x, y }, i) => {
      const cy = Math.min(
        h - 105 - (items.length - 1 - i) * 53,
        Math.max(last + 53, y + (y < h / 2 ? -46 : 42)),
      );
      last = cy;
      const cx = right ? w - el.offsetWidth - 16 : 16;
      const from = right ? 0 : el.offsetWidth;
      const dx = x - cx - from,
        dy = y - cy;
      el.style.cssText = "left:" + cx + "px;top:" + cy + "px";
      el.lastChild.style.cssText =
        "left:" +
        from +
        "px;width:" +
        Math.hypot(dx, dy) +
        "px;transform:rotate(" +
        Math.atan2(dy, dx) +
        "rad)";
    });
  });
}
function bookmarkIcon() {
  pressed("save", saved.has(current));
  $("save").title = saved.has(current) ? "Remove bookmark" : "Save model";
  $("save").setAttribute("aria-label", $("save").title);
}
async function bookmark() {
  const key = current,
    save = !saved.has(key);
  $("save").disabled = true;
  try {
    const response = await fetch(root.dataset.bookmark, {
      method: "POST",
      body: new URLSearchParams({
        key,
        save: save ? "1" : "0",
        csrfmiddlewaretoken: document.querySelector(
          "[name=csrfmiddlewaretoken]",
        ).value,
      }),
    });
    if (!response.ok) throw Error();
    (await response.json()).saved ? saved.add(key) : saved.delete(key);
    bookmarkIcon();
    if (showSaved) search();
  } catch {
    $("notice").textContent = "Could not save. Refresh and try again.";
  } finally {
    $("save").disabled = false;
  }
}
function fallback() {
  $("scene").style.background = "none";
  if (topics?.[current]) {
    $("scene").style.background =
      "center / 65% auto no-repeat url(" +
      base +
      "thumbs/" +
      current +
      ".webp)";
  }
  message("3D unavailable. Enable WebGL 2 or reload the page.");
  stage.classList.add("fallback");
}
async function load() {
  if (!viewer) return fallback();
  const ticket = ++generation;
  if (!practice) message("Loading model…");
  spin(false);
  $("annotations").replaceChildren();
  selected = null;
  isolated = false;
  if (root) $("picked").hidden = true;
  try {
    if (!(await viewer.show(ids))) return;
    if (practice) {
      // Keep the server-rendered preview until the first frame is painted.
      await new Promise(requestAnimationFrame);
      if (viewer.renderer.getContext().isContextLost()) return;
      stage.classList.remove("fallback");
      $("practice-prompt").textContent = "Rotate the model and choose the best match.";
    }
    message("");
    $("direction").value = "Anterior";
    if (root) makeLabels();
  } catch (error) {
    if (ticket === generation) {
      console.error(error);
      if (!practice) message("Unable to open this model. Reload to retry.");
    }
  }
}
function openModel(key) {
  current = entries.has(key) ? key : "heart";
  ids = entries.get(current).ids;
  for (const a of $("models").querySelectorAll(".model"))
    a.setAttribute("aria-current", a.dataset.key === current);
  renderInfo();
  panel("model");
  load();
}
async function init() {
  data = await catalog();
  try {
    viewer = new Viewer($("scene"), data, root ? pick : null);
    controls();
  } catch (error) {
    console.error(error);
  }
  if (practice) {
    if (!viewer) return;
    current = practice.dataset.key;
    ids = data.studies[current];
    await load();
    return;
  }
  createIndex();
  if (viewer) viewer.onDraw = positionLabels;
  document.querySelectorAll(".mobile-tabs button").forEach((button) => {
    button.classList.add("mobile-tab");
    button.onclick = () => panel(button.dataset.panel);
  });
  $("search").oninput = search;
  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && e.target.tagName !== "INPUT") {
      e.preventDefault();
      panel("explore");
      $("search").focus();
    }
  });
  $("models").onclick = (e) => {
    const link = e.target.closest("a");
    if (!link || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    history.pushState({}, "", link.href);
    openModel(link.dataset.key);
  };
  window.onpopstate = () => openModel(keyFromURL());
  $("overview").onclick = () => switchInfo("overview");
  $("parts").onclick = () => switchInfo("parts");
  $("save").onclick = bookmark;
  $("labels").onclick = () => {
    labels = !labels;
    pressed("labels", labels);
    makeLabels();
  };
  $("structures").onclick = () => tabs("structures");
  $("systems").onclick = () => tabs("systems");
  $("saved").onclick = () => tabs(showSaved ? "structures" : "saved");
  tabs(systems[keyFromURL()] ? "systems" : "structures");
  openModel(keyFromURL());
}
init().catch((error) => {
  console.error(error);
  if (!practice) message("Atlas unavailable. Refresh to try again.");
});
