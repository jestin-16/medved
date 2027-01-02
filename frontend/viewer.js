import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const colors = {
  cardiac: 0xba4043,
  arterial: 0xcf3338,
  venous: 0x4c71ac,
  muscular: 0xb94641,
  skeletal: 0xe9d2af,
  respiratory: 0xe89084,
  nervous: 0xdd9489,
  urinary: 0xa73940,
  reproductive: 0xcf827b,
  digestive: 0xcd6860,
  connective: 0xdac6a8,
  sensory: 0xe9d7bf,
  integumentary: 0xd9ab92,
  endocrine: 0xe7954c,
  lymphatic: 0x993358,
};
function colorFor(id, name, system) {
  if (["FJ2924", "FJ3019", "FJ2966"].includes(id)) return 0x557db2;
  if (/pulmonary vein/i.test(name)) return 0xbf3d3a;
  if (id === "FJ2428") return 0xc94d49;
  if (/artery|arch of aorta|ascending aorta/i.test(name)) return 0xc22931;
  if (/cartilage|disk/i.test(name)) return 0xa4c3ca;
  if (/pancreas/i.test(name)) return 0xe89853;
  if (/iris/i.test(name)) return 0x52848c;
  if (/white matter/i.test(name)) return 0xf4c3a4;
  if (/cerebell/i.test(name)) return 0xc57162;
  if (/duct/i.test(name)) return 0xe5b85d;
  return colors[system];
}

const assets = new URL("models/", import.meta.url);
const packets = new Map();
function loadPacket(key) {
  if (!packets.has(key))
    packets.set(
      key,
      (async () => {
        const response = await fetch(new URL(key + ".bin.gz", assets));
        if (!response.ok) throw new Error("Missing model " + key);
        const data = await response.arrayBuffer();
        if (new DataView(data).getUint16(0) !== 0x1f8b) return data;
        const stream = new Blob([data])
          .stream()
          .pipeThrough(new DecompressionStream("gzip"));
        return new Response(stream).arrayBuffer();
      })().catch((error) => {
        packets.delete(key);
        throw error;
      }),
    );
  return packets.get(key);
}
export async function catalog() {
  return (await fetch(new URL("atlas.json", assets))).json();
}
const directions = {
  Anterior: [0, 0, 1],
  Posterior: [0, 0, -1],
  Left: [1, 0, 0],
  Right: [-1, 0, 0],
  Superior: [0, 1, 0.0001],
  Inferior: [0, -1, 0.0001],
};
export class Viewer {
  constructor(canvas, data, picked) {
    this.data = data;
    this.canvas = canvas;
    this.scene = new THREE.Scene();
    this.model = new THREE.Group();
    this.scene.add(this.model);
    this.camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.001, 20);
    this.renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: true,
      preserveDrawingBuffer: false,
    });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    const controls = (this.controls = new OrbitControls(this.camera, canvas));
    controls.addEventListener("change", () => this.draw());
    controls.enablePan = true;
    controls.zoomSpeed = 0.68;
    controls.minZoom = 0.25;
    controls.maxZoom = 14;
    this.camera.add(new THREE.HemisphereLight(0xfff5ef, 0xdec6d0, 0.88));
    this.scene.add(this.camera);
    for (const [x, y, z, intensity, color] of [
      [-3, 4, 4, 2.5, 0xfff5ec],
      [3, 1, 0, 0.75, 0xddeeff],
      [2, 3, -4, 3, 0xffefe0],
    ]) {
      const light = new THREE.DirectionalLight(color, intensity);
      light.position.set(x, y, z);
      this.camera.add(light);
      this.camera.add(light.target);
    }
    this.span = 2;
    this.direction = "Anterior";
    this.version = 0;
    this.disposed = false;
    this.resizeObserver = new ResizeObserver(() => this.resize());
    this.resizeObserver.observe(canvas);
    this.resize();
    let start;
    this._onPointerDown = (e) => {
      start = [e.clientX, e.clientY];
    };
    this._onPointerUp = (e) => {
      if (
        this.disposed ||
        !start ||
        !picked ||
        e.button ||
        Math.hypot(e.clientX - start[0], e.clientY - start[1]) > 5
      )
        return;
      const box = canvas.getBoundingClientRect();
      const ray = new THREE.Raycaster();
      ray.setFromCamera(
        {
          x: ((e.clientX - box.left) / box.width) * 2 - 1,
          y: 1 - ((e.clientY - box.top) / box.height) * 2,
        },
        this.camera,
      );
      const hit = ray
        .intersectObjects(this.model.children)
        .find((h) => h.object.visible);
      picked(hit?.object.name);
    };
    canvas.addEventListener("pointerdown", this._onPointerDown);
    canvas.addEventListener("pointerup", this._onPointerUp);
  }
  dispose() {
    if (this.disposed) return;
    this.disposed = true;
    this.version++;
    if (this.frame) {
      cancelAnimationFrame(this.frame);
      this.frame = null;
    }
    this.resizeObserver?.disconnect();
    this.canvas.removeEventListener("pointerdown", this._onPointerDown);
    this.canvas.removeEventListener("pointerup", this._onPointerUp);
    this.renderer.setAnimationLoop(null);
    this.controls.dispose();
    for (const mesh of this.model.children) {
      mesh.geometry?.dispose();
      mesh.material?.dispose();
    }
    this.model.clear();
    this.renderer.dispose();
  }
  draw() {
    if (this.frame) return;
    this.frame = requestAnimationFrame(() => {
      this.frame = null;
      this.renderer.render(this.scene, this.camera);
      this.onDraw?.();
    });
  }
  resize() {
    const w = this.canvas.clientWidth,
      h = this.canvas.clientHeight;
    if (!w || !h) return;
    this.renderer.setSize(w, h, false);
    const aspect = w / h;
    const r =
      (this.span / 2) *
      Math.max(1, 1 / aspect, (0.735 * h) / Math.max(110, h - 204));
    Object.assign(this.camera, {
      left: -r * aspect,
      right: r * aspect,
      top: r,
      bottom: -r,
    });
    this.camera.updateProjectionMatrix();
    this.draw();
  }
  orient(direction = "Anterior") {
    this.direction = direction;
    this.camera.position
      .copy(this.controls.target)
      .addScaledVector(new THREE.Vector3(...directions[direction]), 4);
    this.controls.update();
    this.draw();
  }
  zoom(multiplier) {
    this.camera.zoom = THREE.MathUtils.clamp(
      this.camera.zoom * multiplier,
      0.25,
      14,
    );
    this.camera.updateProjectionMatrix();
    this.draw();
  }
  fit() {
    const box = new THREE.Box3();
    for (const mesh of this.model.children)
      if (mesh.visible) box.union(mesh.geometry.boundingBox);
    if (box.isEmpty()) return;
    this.span = Math.max(...box.getSize(new THREE.Vector3()).toArray()) * 1.36;
    box.getCenter(this.controls.target);
    this.camera.zoom = 1;
    this.orient();
    this.resize();
  }
  toggleSpin(on) {
    this.controls.autoRotate = on;
    this.controls.autoRotateSpeed = 2.5;
    this.renderer.setAnimationLoop(on ? () => this.controls.update() : null);
  }
  async show(ids) {
    const ticket = ++this.version;
    const keys = [...new Set(ids.map((id) => this.data.parts[id][2]))];
    const study = Object.keys(this.data.studies).find(
      (key) => this.data.studies[key] === ids,
    );
    const shade = study
      ? new Uint8Array(
          await (await fetch(new URL(study + ".ao", assets))).arrayBuffer(),
        )
      : null;
    let cursor = 0;
    const buffers = new Map(
      await Promise.all(keys.map(async (key) => [key, await loadPacket(key)])),
    );
    if (ticket !== this.version) return false;
    for (const mesh of this.model.children) {
      mesh.geometry.dispose();
      mesh.material.dispose();
    }
    this.model.clear();
    for (const id of ids) {
      const [name, system, key, start, nv, ni] = this.data.parts[id],
        buffer = buffers.get(key);
      const geometry = new THREE.BufferGeometry();
      geometry.setAttribute(
        "position",
        new THREE.BufferAttribute(new Float32Array(buffer, start, nv * 3), 3),
      );
      geometry.setAttribute(
        "normal",
        new THREE.BufferAttribute(
          new Int16Array(buffer, start + nv * 12, nv * 3),
          3,
          true,
        ),
      );
      geometry.setIndex(
        new THREE.BufferAttribute(
          new Uint32Array(buffer, start + Math.ceil((nv * 18) / 4) * 4, ni),
          1,
        ),
      );
      geometry.computeBoundingBox();
      const shaded = shade && key === study;
      if (shaded) {
        const colors = new Uint8Array(nv * 3);
        for (let i = 0; i < nv; i++) {
          const v = shade[cursor++];
          colors[3 * i] = Math.min(255, v * 1.1);
          colors[3 * i + 1] = v;
          colors[3 * i + 2] = v;
        }
        geometry.setAttribute(
          "color",
          new THREE.BufferAttribute(colors, 3, true),
        );
      }
      const material = new THREE.MeshPhongMaterial({
        vertexColors: !!shaded,
        color: colorFor(id, name, system),
        shininess: 32,
        specular: 0x423e3e,
        side: THREE.DoubleSide,
      });
      const mesh = new THREE.Mesh(geometry, material);
      mesh.name = id;
      this.model.add(mesh);
    }
    this.fit();
    return true;
  }
  highlight(id) {
    for (const mesh of this.model.children)
      mesh.material.emissive.setHex(id === mesh.name ? 0x006958 : 0);
    this.draw();
  }
  point(id) {
    const mesh = this.model.getObjectByName(id);
    if (!mesh?.visible) return;
    // Anchor labels on the mesh, even for concave parts like the aortic arch.
    if (!mesh.userData.anchor) {
      const center = mesh.geometry.boundingBox.getCenter(new THREE.Vector3());
      const positions = mesh.geometry.attributes.position;
      const v = new THREE.Vector3();
      let dist = Infinity;
      const anchor = new THREE.Vector3();
      for (let i = 0; i < positions.count; i++) {
        v.fromBufferAttribute(positions, i);
        const d = v.distanceToSquared(center);
        if (d < dist) {
          anchor.copy(v);
          dist = d;
        }
      }
      mesh.userData.anchor = anchor;
    }
    const p = mesh.userData.anchor.clone().project(this.camera);
    return [
      ((1 + p.x) * this.canvas.clientWidth) / 2,
      ((1 - p.y) * this.canvas.clientHeight) / 2,
    ];
  }
}
