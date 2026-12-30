import { Mesh, MeshPhongMaterial, DoubleSide, Spherical } from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { Viewer } from "./viewer.js";

const byId = (id) => document.getElementById(id);
const canvas = byId("organ-canvas");
const buttons = Array.from(document.querySelectorAll(".organ-parts button"));
const notes = document.querySelectorAll("[data-note]");
const notice = byId("organ-message");
const isolate = byId("isolate");
const actions = document.querySelectorAll(".organ-controls button");
let viewer,
  active = buttons[0],
  isolated = false,
  ready = false;

function select(button, reframe = false) {
  active = button;
  byId("current-name").textContent = button.dataset.title;
  for (const b of buttons) b.setAttribute("aria-pressed", b === button);
  for (const note of notes)
    note.hidden = note.dataset.note !== button.dataset.title;
  if (!ready) return;
  for (const mesh of viewer.model.children) {
    const selected = mesh.name === button.dataset.node;
    mesh.visible = !isolated || selected;
    mesh.material.color.setHex(selected ? 0x16a79e : 0xd5827f);
  }
  isolate.setAttribute("aria-pressed", isolated);
  isolate.textContent = isolated ? "Show all" : "Isolate";
  if (isolated || reframe) viewer.fit();
  viewer.draw();
}
function fallback() {
  ready = false;
  for (const action of actions) action.disabled = true;
  canvas.hidden = true;
  notice.hidden = false;
  notice.textContent =
    "3D is unavailable. Use the structure guide and linked anatomy reading, or reload to retry.";
}
for (const button of buttons) button.onclick = () => select(button);
select(active);
canvas.addEventListener("webglcontextlost", fallback);
async function start() {
  viewer = new Viewer(canvas, null, (key) => {
    const part = buttons.find((b) => b.dataset.node === key);
    if (part) select(part);
  });
  const { scene } = await new GLTFLoader().loadAsync(
    byId("organ-study").dataset.url,
  );
  scene.updateMatrixWorld();
  // This GLB has overlapping anterior/posterior shells. Use the regional
  // meshes and the narrow intervening segment instead of those shells.
  const names = new Set(buttons.map((b) => b.dataset.node));
  names.add("VH_F_lower_uterine_segment");
  for (const name of names) {
    const part = scene.getObjectByName(name);
    const button = buttons.find((b) => b.dataset.node === name);
    if (
      !part?.isMesh ||
      (button && part.userData.ontologyid !== button.dataset.id)
    )
      throw new Error("Structure metadata mismatch");
    const geometry = part.geometry.clone().applyMatrix4(part.matrixWorld);
    geometry.rotateX(-Math.PI / 3);
    geometry.computeBoundingBox();
    const mesh = new Mesh(
      geometry,
      new MeshPhongMaterial({ side: DoubleSide, shininess: 19 }),
    );
    mesh.name = name;
    viewer.model.add(mesh);
  }
  byId("smaller").onclick = () => viewer.zoom(0.8);
  byId("larger").onclick = () => viewer.zoom(1.25);
  isolate.onclick = () => {
    isolated = !isolated;
    select(active, true);
  };
  byId("restore").onclick = () => {
    isolated = false;
    select(buttons[0], true);
  };
  canvas.onkeydown = (e) => {
    const delta = {
      ArrowLeft: [-1, 0],
      ArrowRight: [1, 0],
      ArrowUp: [0, 1],
      ArrowDown: [0, -1],
    }[e.key];
    if (delta) {
      const controls = viewer.controls;
      const offset = viewer.camera.position.clone().sub(controls.target);
      const polar = new Spherical().setFromVector3(offset);
      polar.theta += delta[0] * 0.15;
      polar.phi -= delta[1] * 0.15;
      viewer.camera.position
        .setFromSpherical(polar.makeSafe())
        .add(controls.target);
      controls.update();
    } else if (e.key === "+" || e.key === "=") viewer.zoom(1.25);
    else if (e.key === "-") viewer.zoom(0.8);
    else return;
    e.preventDefault();
  };
  for (const action of actions) action.disabled = false;
  notice.hidden = true;
  ready = true;
  select(active, true);
}
start().catch(fallback);
