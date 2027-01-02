import {
  Mesh,
  MeshPhongMaterial,
  DoubleSide,
  Spherical,
  Euler,
} from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { Viewer } from "./viewer.js";

const DEG_TO_RAD = Math.PI / 180;
const DEFAULT_BASE_COLOR = 0xd5827f;
const DEFAULT_SELECTED_COLOR = 0x16a79e;
const SELECTED_EMISSIVE = 0x0b3a36;

export function parseColorHex(value, fallback) {
  if (typeof value === "number" && Number.isFinite(value)) return value;
  if (typeof value === "string") {
    const cleaned = value.trim().replace(/^#/, "").replace(/^0x/i, "");
    if (/^[0-9a-fA-F]{6}$/.test(cleaned)) return parseInt(cleaned, 16);
  }
  return fallback;
}

export function normalizeOrganConfig(raw) {
  if (!raw || typeof raw !== "object") {
    throw new Error("Missing organ study configuration.");
  }
  const url = typeof raw.url === "string" ? raw.url.trim() : "";
  if (!url) throw new Error("Organ model URL is missing.");

  const rawStructures = Array.isArray(raw.structures) ? raw.structures : [];
  if (rawStructures.length === 0) {
    throw new Error("Organ configuration lists no selectable structures.");
  }
  const seenNodes = new Set();
  const structures = [];
  for (const item of rawStructures) {
    const name = typeof item?.name === "string" ? item.name.trim() : "";
    const node = typeof item?.node === "string" ? item.node.trim() : "";
    const id = typeof item?.id === "string" ? item.id.trim() : "";
    if (!name || !node || !id) {
      throw new Error("Structure configuration entry is incomplete.");
    }
    if (seenNodes.has(node)) {
      throw new Error(`Duplicate structure node in configuration: ${node}`);
    }
    seenNodes.add(node);
    structures.push({ name, node, id });
  }

  const auxiliaryMeshes = [];
  if (Array.isArray(raw.auxiliaryMeshes)) {
    for (const m of raw.auxiliaryMeshes) {
      if (typeof m === "string" && m.trim() && !seenNodes.has(m.trim())) {
        auxiliaryMeshes.push(m.trim());
      }
    }
  }

  const rawRot = Array.isArray(raw.rotationDeg) ? raw.rotationDeg : [0, 0, 0];
  const rotationDeg = [0, 1, 2].map((i) => {
    const n = Number(rawRot[i]);
    return Number.isFinite(n) ? n : 0;
  });

  return {
    slug: typeof raw.slug === "string" ? raw.slug : "",
    title:
      typeof raw.title === "string" && raw.title.trim()
        ? raw.title.trim()
        : "Organ",
    url,
    structures,
    auxiliaryMeshes,
    rotationDeg,
    defaultColor: parseColorHex(raw.defaultColor, DEFAULT_BASE_COLOR),
    selectedColor: parseColorHex(raw.selectedColor, DEFAULT_SELECTED_COLOR),
  };
}

export function validateSceneStructureNodes(scene, config) {
  const entries = [];
  const requested = new Set(config.structures.map((s) => s.node));
  for (const aux of config.auxiliaryMeshes) requested.add(aux);
  const byNode = new Map(config.structures.map((s) => [s.node, s]));

  for (const nodeName of requested) {
    const obj = scene.getObjectByName(nodeName);
    if (!obj || !obj.isMesh || !obj.geometry) {
      throw new Error(`Structure geometry missing: ${nodeName}`);
    }
    const spec = byNode.get(nodeName);
    if (spec) {
      const actualId =
        typeof obj.userData?.ontologyid === "string"
          ? obj.userData.ontologyid.trim()
          : "";
      if (actualId !== spec.id) {
        throw new Error(
          `Structure metadata mismatch for ${nodeName}: expected ${spec.id}, got ${actualId || "none"}`,
        );
      }
    }
    entries.push({ name: nodeName, object: obj, selectable: Boolean(spec) });
  }
  return entries;
}

export function readDomOrganConfig(root) {
  if (!root) throw new Error("Organ viewer container missing.");
  const configEl = document.getElementById("organ-config");
  if (configEl?.textContent) {
    return normalizeOrganConfig(JSON.parse(configEl.textContent));
  }
  const buttons = Array.from(root.querySelectorAll(".organ-parts button"));
  return normalizeOrganConfig({
    url: root.dataset.url || "",
    structures: buttons.map((b) => ({
      name: b.dataset.title || "",
      node: b.dataset.node || "",
      id: b.dataset.id || "",
    })),
    auxiliaryMeshes: (root.dataset.auxiliary || "")
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean),
    rotationDeg: (root.dataset.rotation || "0,0,0").split(",").map(Number),
  });
}

function createErrorPanel(notice, message, onRetry) {
  if (!notice) return;
  notice.hidden = false;
  notice.replaceChildren();
  const text = document.createElement("p");
  text.className = "organ-fallback-text";
  text.textContent = message;
  notice.appendChild(text);
  if (onRetry) {
    const retryBtn = document.createElement("button");
    retryBtn.type = "button";
    retryBtn.className = "organ-retry";
    retryBtn.textContent = "Retry 3D view";
    retryBtn.addEventListener("click", onRetry);
    notice.appendChild(retryBtn);
  }
}

export function mountOrganViewer(root, initialConfig = null) {
  const canvas =
    root.querySelector("#organ-canvas") || root.querySelector("canvas");
  const badgeName = root.querySelector("#current-name");
  const badgeSwatch = root.querySelector(".organ-badge span");
  const notice = root.querySelector("#organ-message");
  const partsHost = root.querySelector(".organ-parts");
  const controls = root.querySelectorAll(".organ-controls button");
  const zoomOutBtn = root.querySelector("#smaller");
  const zoomInBtn = root.querySelector("#larger");
  const isolateBtn = root.querySelector("#isolate");
  const restoreBtn = root.querySelector("#restore");
  const notes = Array.from(root.querySelectorAll("[data-note]"));

  let viewer = null;
  let config = null;
  let buttons = Array.from(root.querySelectorAll(".organ-parts button"));
  let active = buttons[0] || null;
  let isolated = false;
  let ready = false;
  let destroyed = false;
  let loadTicket = 0;

  function setControlsDisabled(disabled) {
    for (const btn of controls) btn.disabled = disabled;
  }

  function updateNotesAndBadge(button) {
    if (!button) return;
    if (badgeName) badgeName.textContent = button.dataset.title || "";
    if (badgeSwatch && config) {
      badgeSwatch.style.background = `#${config.selectedColor.toString(16).padStart(6, "0")}`;
    }
    for (const b of buttons) b.setAttribute("aria-pressed", String(b === button));
    for (const note of notes) {
      note.hidden = note.dataset.note !== button.dataset.title;
    }
  }

  function applySelection(button, reframe = false) {
    if (!button) return;
    active = button;
    updateNotesAndBadge(button);
    if (!ready || !viewer || !config) return;
    for (const mesh of viewer.model.children) {
      const selected = mesh.name === button.dataset.node;
      mesh.visible = !isolated || selected;
      mesh.material.color.setHex(
        selected ? config.selectedColor : config.defaultColor,
      );
      mesh.material.emissive.setHex(selected ? SELECTED_EMISSIVE : 0x000000);
    }
    if (isolateBtn) {
      isolateBtn.setAttribute("aria-pressed", String(isolated));
      isolateBtn.textContent = isolated ? "Show all" : "Isolate";
    }
    if (isolated || reframe) viewer.fit();
    viewer.draw();
  }

  function renderStructureButtons(nextConfig) {
    if (!partsHost) return;
    const matchesExisting =
      buttons.length === nextConfig.structures.length &&
      buttons.every(
        (b, i) =>
          b.dataset.node === nextConfig.structures[i].node &&
          b.dataset.id === nextConfig.structures[i].id &&
          b.dataset.title === nextConfig.structures[i].name,
      );
    if (matchesExisting) return;

    partsHost.replaceChildren();
    buttons = nextConfig.structures.map((s, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.dataset.node = s.node;
      btn.dataset.id = s.id;
      btn.dataset.title = s.name;
      btn.setAttribute("aria-pressed", String(idx === 0));

      const num = document.createElement("span");
      num.textContent = String(idx + 1).padStart(2, "0");

      const body = document.createElement("span");
      body.textContent = s.name;
      const small = document.createElement("small");
      small.textContent = s.id;
      body.appendChild(small);

      btn.append(num, body);
      partsHost.appendChild(btn);
      return btn;
    });
  }

  function wirePartButtons() {
    for (const btn of buttons) {
      btn.onclick = () => applySelection(btn);
    }
  }

  function disposeViewer() {
    ready = false;
    if (viewer) {
      try {
        viewer.dispose();
      } catch {}
      viewer = null;
    }
  }

  function showFallback(reason, canRetry = true) {
    if (destroyed) return;
    ready = false;
    setControlsDisabled(true);
    disposeViewer();
    if (canvas) canvas.hidden = true;
    root.dataset.state = "fallback";
    const msg =
      reason ||
      "3D is unavailable. Use the structure guide and linked anatomy reading, or retry.";
    createErrorPanel(
      notice,
      msg,
      canRetry && config ? () => load(config) : null,
    );
  }

  const onContextLost = (e) => {
    e?.preventDefault?.();
    showFallback(
      "3D graphics context was lost. Use the structure guide below or retry.",
      true,
    );
  };

  const onKeyDown = (e) => {
    if (!ready || !viewer) return;
    const delta = {
      ArrowLeft: [-1, 0],
      ArrowRight: [1, 0],
      ArrowUp: [0, 1],
      ArrowDown: [0, -1],
    }[e.key];
    if (delta) {
      const controlsObj = viewer.controls;
      const offset = viewer.camera.position.clone().sub(controlsObj.target);
      const polar = new Spherical().setFromVector3(offset);
      polar.theta += delta[0] * 0.15;
      polar.phi -= delta[1] * 0.15;
      viewer.camera.position
        .setFromSpherical(polar.makeSafe())
        .add(controlsObj.target);
      controlsObj.update();
      e.preventDefault();
      return;
    }
    if (e.key === "+" || e.key === "=") {
      viewer.zoom(1.25);
      e.preventDefault();
    } else if (e.key === "-" || e.key === "_") {
      viewer.zoom(0.8);
      e.preventDefault();
    } else if (e.key === "i" || e.key === "I") {
      isolated = !isolated;
      applySelection(active, true);
      e.preventDefault();
    } else if (e.key === "r" || e.key === "R") {
      isolated = false;
      applySelection(buttons[0], true);
      e.preventDefault();
    } else if (e.key === "[" || e.key === "]") {
      const curIdx = Math.max(0, buttons.indexOf(active));
      const nextIdx =
        (curIdx + (e.key === "]" ? 1 : -1) + buttons.length) % buttons.length;
      applySelection(buttons[nextIdx]);
      e.preventDefault();
    }
  };

  if (canvas) {
    canvas.addEventListener("webglcontextlost", onContextLost);
    canvas.addEventListener("keydown", onKeyDown);
  }

  if (zoomOutBtn) zoomOutBtn.onclick = () => ready && viewer?.zoom(0.8);
  if (zoomInBtn) zoomInBtn.onclick = () => ready && viewer?.zoom(1.25);
  if (isolateBtn) {
    isolateBtn.onclick = () => {
      if (!ready) return;
      isolated = !isolated;
      applySelection(active, true);
    };
  }
  if (restoreBtn) {
    restoreBtn.onclick = () => {
      if (!ready) return;
      isolated = false;
      applySelection(buttons[0], true);
    };
  }

  async function load(rawConfig) {
    const ticket = ++loadTicket;
    isolated = false;
    ready = false;
    setControlsDisabled(true);
    disposeViewer();
    root.dataset.state = "loading";

    let parsed;
    try {
      parsed = normalizeOrganConfig(rawConfig);
    } catch (err) {
      config = null;
      showFallback(
        "This organ study configuration is incomplete. Use the available reading links below.",
        false,
      );
      return { ok: false, error: err.message };
    }

    config = parsed;
    renderStructureButtons(parsed);
    wirePartButtons();
    active = buttons[0];
    updateNotesAndBadge(active);

    if (canvas) {
      canvas.hidden = false;
      canvas.setAttribute(
        "aria-label",
        `${parsed.title}. Use arrow keys to rotate, plus or minus to zoom, I to isolate, and R to reset.`,
      );
    }
    if (notice) {
      notice.hidden = false;
      notice.textContent = "Loading 3D model…";
    }

    let nextViewer;
    try {
      if (!canvas) throw new Error("Canvas element unavailable.");
      const gl =
        canvas.getContext("webgl2", { antialias: true, alpha: true }) ||
        canvas.getContext("webgl", { antialias: true, alpha: true });
      if (!gl) throw new Error("WebGL is not supported by this browser.");

      nextViewer = new Viewer(canvas, null, (key) => {
        const part = buttons.find((b) => b.dataset.node === key);
        if (part) applySelection(part);
      });
    } catch (err) {
      if (ticket !== loadTicket || destroyed) {
        return { ok: false, cancelled: true };
      }
      showFallback(
        "3D view is unavailable in this browser. Use the structure guide and reading links below.",
        true,
      );
      return { ok: false, error: err.message };
    }

    try {
      const startedAt = performance.now();
      const { scene } = await new GLTFLoader().loadAsync(parsed.url);
      if (ticket !== loadTicket || destroyed) {
        nextViewer.dispose();
        return { ok: false, cancelled: true };
      }

      scene.updateMatrixWorld(true);
      const entries = validateSceneStructureNodes(scene, parsed);
      const [rx, ry, rz] = parsed.rotationDeg;
      const hasRotation = rx !== 0 || ry !== 0 || rz !== 0;
      const euler = hasRotation
        ? new Euler(rx * DEG_TO_RAD, ry * DEG_TO_RAD, rz * DEG_TO_RAD, "XYZ")
        : null;

      for (const entry of entries) {
        const geometry = entry.object.geometry
          .clone()
          .applyMatrix4(entry.object.matrixWorld);
        if (euler) {
          geometry.rotateX(euler.x);
          geometry.rotateY(euler.y);
          geometry.rotateZ(euler.z);
        }
        geometry.computeBoundingBox();
        const mesh = new Mesh(
          geometry,
          new MeshPhongMaterial({
            color: parsed.defaultColor,
            side: DoubleSide,
            shininess: 19,
          }),
        );
        mesh.name = entry.name;
        nextViewer.model.add(mesh);
      }

      viewer = nextViewer;
      ready = true;
      setControlsDisabled(false);
      if (notice) notice.hidden = true;
      root.dataset.state = "ready";
      const elapsedMs = Math.round(performance.now() - startedAt);
      root.dataset.loadMs = String(elapsedMs);
      applySelection(buttons[0], true);
      return { ok: true, loadMs: elapsedMs, meshCount: entries.length };
    } catch (err) {
      nextViewer.dispose();
      if (ticket !== loadTicket || destroyed) {
        return { ok: false, cancelled: true };
      }
      const isMismatch = /mismatch|missing/i.test(String(err?.message || ""));
      showFallback(
        isMismatch
          ? "Model metadata did not match the structure guide. 3D view was paused to prevent incorrect labels."
          : "3D model could not be loaded. Use the structure guide and linked anatomy reading, or retry.",
        true,
      );
      return { ok: false, error: String(err?.message || err) };
    }
  }

  function destroy() {
    destroyed = true;
    loadTicket++;
    disposeViewer();
    if (canvas) {
      canvas.removeEventListener("webglcontextlost", onContextLost);
      canvas.removeEventListener("keydown", onKeyDown);
    }
    if (zoomOutBtn) zoomOutBtn.onclick = null;
    if (zoomInBtn) zoomInBtn.onclick = null;
    if (isolateBtn) isolateBtn.onclick = null;
    if (restoreBtn) restoreBtn.onclick = null;
    for (const btn of buttons) btn.onclick = null;
  }

  wirePartButtons();
  const initialPromise = load(
    initialConfig ??
      (() => {
        try {
          return readDomOrganConfig(root);
        } catch {
          return null;
        }
      })(),
  );

  return {
    ready: initialPromise,
    loadStudy: load,
    selectNode: (nodeName) => {
      const btn = buttons.find((b) => b.dataset.node === nodeName);
      if (btn) applySelection(btn);
    },
    setIsolated: (value) => {
      if (!ready) return;
      isolated = Boolean(value);
      applySelection(active, true);
    },
    reset: () => {
      if (!ready) return;
      isolated = false;
      applySelection(buttons[0], true);
    },
    getState: () => ({
      ready,
      isolated,
      state: root.dataset.state || "",
      activeNode: active?.dataset.node || null,
      activeTitle: active?.dataset.title || null,
      slug: config?.slug || "",
      meshCount: viewer?.model?.children?.length || 0,
      loadMs: root.dataset.loadMs ? Number(root.dataset.loadMs) : null,
    }),
    destroy,
  };
}

if (typeof document !== "undefined") {
  const autoRoot = document.getElementById("organ-study");
  if (autoRoot && !autoRoot.dataset.manualMount) {
    window.__medvedOrganViewer = mountOrganViewer(autoRoot);
  }
}
