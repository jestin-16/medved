import * as THREE from "three";
import { Viewer } from "./viewer.js";

// Surface coordinates keep the fine tissue grain anchored to the organ as it rotates.
const vertexShader = `
varying vec3 surface, n;
varying float occlusion;
uniform vec3 pivot;
uniform float scaleFactor, contraction;
void main() {
  n = normalize(normalMatrix * normal);
  surface = (position - pivot) * scaleFactor;
  occlusion = color.g;
  // Contraction tapers off at the great vessels, which remain stationary.
  float mask = 1.0 - smoothstep(-0.24, 0.04, surface.y);
  vec3 offset = vec3(-surface.x, 0.045 - surface.y, -surface.z) * mask * contraction;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(position + offset / scaleFactor, 1.0);
}`;

const fragmentShader = `
varying vec3 surface, n;
varying float occlusion;
uniform vec3 middle, high, shadow;
uniform sampler3D grain;
float noiseAt(vec3 p) { return texture(grain, p).r - 0.5; }
void main() {
  vec3 v = normalize(n);
  if (!gl_FrontFacing) v = -v;
  float grain1 = noiseAt(surface * 0.38);
  float grain2 = noiseAt(surface * 1.4);
  float grain3 = noiseAt(surface * 5.2);
  float tissue = grain1 * 0.095 + grain2 * 0.075 + grain3 * 0.065;
  vec3 normal = normalize(v + vec3(grain2 + grain3, grain2 - grain3, grain1) * 0.08);
  float rim = pow(1.0 - clamp(normal.z, 0.0, 1.0), 2.5);
  float key = dot(normal, normalize(vec3(-0.52, 0.88, 0.58)));
  float fill = dot(normal, normalize(vec3(0.85, 0.25, 0.35)));
  float edge = dot(normal, normalize(vec3(0.88, 0.42, -0.45)));
  float back = dot(normal, normalize(vec3(-0.75, -0.35, -0.35)));
  float diffuse = clamp(key * 0.56 + 0.44 + tissue, 0.0, 1.0);
  vec3 col = mix(shadow, middle, smoothstep(0.0, 0.76, diffuse));
  col = mix(col, high, pow(max(0.0, diffuse), 2.8) * 0.86);
  // Soft studio key specular and cool alabaster fill for light backgrounds.
  col += high * pow(max(0.0, dot(normal, normalize(vec3(-0.30, 0.52, 1.0)))), 14.0) * 0.14;
  col += vec3(0.96, 0.99, 1.0) * pow(max(0.0, dot(normal, normalize(vec3(-0.30, 0.52, 1.0)))), 68.0) * 0.24;
  col += vec3(0.82, 0.92, 0.94) * max(0.0, fill) * 0.09;
  col += vec3(0.32, 0.58, 0.68) * pow(max(0.0, edge), 2.2) * 0.42;
  col += vec3(0.18, 0.34, 0.38) * pow(max(0.0, back), 2.2) * 0.55;
  // Subtle medical-teal studio rim bounce instead of saturated neon cyan.
  col += rim * mix(vec3(0.28, 0.60, 0.64), vec3(0.76, 0.96, 0.94), max(0.0, normal.x)) * 0.20;
  col += tissue * 0.52;
  gl_FragColor = vec4(col * (0.34 + 0.66 * pow(occlusion, 0.70)), 1.0);
}`;

const palettes = {
  heart: [0x761527, 0xc93a47, 0xff927a],
  arterial: [0x6b0b1d, 0xe83b39, 0xffb384],
  venous: [0x1b2e52, 0x2f609e, 0x6cb0d6],
  brain: [0x542c3c, 0xb56d72, 0xf3b8a0],
  skull: [0x5c554e, 0xccb498, 0xf8ecda],
};

function noiseVolume() {
  const bytes = new Uint8Array(64 ** 3);
  for (let i = 0; i < bytes.length; i++) bytes[i] = Math.random() * 256;
  const texture = new THREE.Data3DTexture(bytes, 64, 64, 64);
  texture.format = THREE.RedFormat;
  texture.minFilter = texture.magFilter = THREE.LinearFilter;
  texture.wrapR = texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
  texture.needsUpdate = true;
  return texture;
}

export function createSpecimen(canvas, data, onDraw) {
  const viewer = new Viewer(canvas, data);
  const { controls, model, camera } = viewer;
  controls.enablePan = false;
  controls.enableZoom = false;
  controls.enableRotate = false;
  controls.disconnect();

  const grain = noiseVolume();
  const contraction = { value: 0 };
  const angles = { heart: -0.18, brain: -0.66, skull: -0.46 };
  const position = new THREE.Spherical();
  const camDir = new THREE.Vector3();
  const targetDir = new THREE.Vector3();
  const projected = new THREE.Vector3();

  let current = null;
  let start = null;
  let dragging = false;
  let yaw = 0;
  let tilt = 0;
  let autoYaw = 0;
  let pointerTargetX = 0;
  let pointerTargetY = 0;
  let pointerX = 0;
  let pointerY = 0;
  let clock = 0;
  let lastT = 0;

  viewer.resize = () => {
    const side = canvas.clientWidth;
    if (!side) return;
    viewer.renderer.setSize(side, side, false);
    const r = viewer.span * 0.44;
    Object.assign(camera, { left: -r, right: r, top: r, bottom: -r });
    camera.updateProjectionMatrix();
    viewer.draw();
  };

  function projectWithDepth(id) {
    const mesh = model.getObjectByName(id);
    if (!mesh?.visible || !mesh.userData.anchor) return null;
    const worldPos = mesh.userData.anchor;
    projected.copy(worldPos).project(camera);
    // Normalized coordinates keep label placement independent of CSS size.
    const x = (1 + projected.x) / 2;
    const y = (1 - projected.y) / 2;
    // Compare anchor direction from model center with camera direction for subtle depth fading.
    camDir.subVectors(camera.position, controls.target).normalize();
    targetDir.subVectors(worldPos, controls.target).normalize();
    const facing = camDir.dot(targetDir);
    return [x, y, facing];
  }

  viewer.onDraw = () => onDraw(projectWithDepth, dragging);

  function setPointerTilt(nx = 0, ny = 0) {
    pointerTargetX = THREE.MathUtils.clamp(nx, -1, 1);
    pointerTargetY = THREE.MathUtils.clamp(ny, -1, 1);
  }

  function resetView() {
    yaw = 0;
    tilt = 0;
    autoYaw = 0;
    pointerX = pointerY = pointerTargetX = pointerTargetY = 0;
    draw(clock);
  }

  function draw(t = clock) {
    if (!current) return;
    const dt = lastT ? Math.min(Math.max(t - lastT, 0), 0.1) : 0;
    lastT = t;
    clock = t;

    // Gentle damped follow for mouse-responsive tilt.
    const smooth = 1 - Math.exp(-dt * 5.2);
    pointerX += (pointerTargetX - pointerX) * smooth;
    pointerY += (pointerTargetY - pointerY) * smooth;

    // Keep the landmarks in view during autoplay. Dragging still allows a full orbit.
    if (!dragging && dt > 0) {
      autoYaw += dt * 0.42;
    }

    const phase = (t % 1.18) / 1.18;
    // Gentle, illustrative physiological double-beat (lub-dub) with calm resting phase.
    contraction.value =
      current === "heart"
        ? 0.052 * Math.exp(-(((phase - 0.18) / 0.088) ** 2)) +
          0.015 * Math.exp(-(((phase - 0.39) / 0.075) ** 2))
        : 0;

    canvas.parentElement?.classList.toggle(
      "turned",
      Math.abs(yaw) > 0.48 || Math.abs(tilt) > 0.42,
    );

    const sway = 0.18 * Math.sin(autoYaw);
    const phi = THREE.MathUtils.clamp(
      Math.PI / 2 - 0.11 + tilt + pointerY * 0.09 + 0.025 * Math.sin(t * 0.62),
      0.35,
      Math.PI - 0.35,
    );
    const theta = angles[current] + yaw + pointerX * 0.11 + sway;

    position.set(4, phi, theta);
    camera.position.setFromSpherical(position).add(controls.target);
    camera.lookAt(controls.target);
    viewer.draw();
  }

  canvas.addEventListener("pointerdown", (e) => {
    if (e.button !== 0 && e.pointerType === "mouse") return;
    dragging = true;
    canvas.setPointerCapture(e.pointerId);
    start = { x: e.clientX, y: e.clientY, yaw, tilt };
  });

  canvas.addEventListener("pointermove", (e) => {
    if (!start || !canvas.hasPointerCapture(e.pointerId)) return;
    yaw = start.yaw - (e.clientX - start.x) * 0.0085;
    tilt = THREE.MathUtils.clamp(
      start.tilt + (e.clientY - start.y) * 0.0065,
      -1.15,
      1.15,
    );
    draw(clock);
  });

  const endDrag = () => {
    dragging = false;
    start = null;
  };
  canvas.addEventListener("lostpointercapture", endDrag);
  canvas.addEventListener("pointerup", endDrag);
  canvas.addEventListener("pointercancel", endDrag);

  canvas.addEventListener("keydown", (e) => {
    if (
      !["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home"].includes(
        e.key,
      )
    )
      return;
    e.preventDefault();
    if (e.key === "Home") {
      resetView();
      return;
    }
    if (e.key === "ArrowLeft") yaw += 0.22;
    if (e.key === "ArrowRight") yaw -= 0.22;
    if (e.key === "ArrowUp") tilt = Math.max(-1.15, tilt - 0.18);
    if (e.key === "ArrowDown") tilt = Math.min(1.15, tilt + 0.18);
    draw(clock);
  });

  async function show(key) {
    if (!(await viewer.show(data.studies[key]))) return false;

    const landmarks = {
      FJ3289: [0, 1.508, 0.066],
      FJ3380: [-0.062, 1.667, -0.05],
      FJ3200: [-0.01, 1.667, 0.067],
      FJ1836: [-0.029, 1.677, -0.072],
      FJ1788: [-0.035, 1.675, 0.04],
      FJ1830: [-0.045, 1.582, -0.06],
      FJ3411: [0.01, 1.384, 0.03],
      FJ2966: [0.03, 1.35, 0.05],
      FJ2428: [0.047, 1.279, 0.055],
    };

    for (const [id, xyz] of Object.entries(landmarks)) {
      const mesh = model.getObjectByName(id);
      if (!mesh) continue;
      const anchor = new THREE.Vector3();
      const target = new THREE.Vector3(...xyz);
      const p = new THREE.Vector3();
      const points = mesh.geometry.attributes.position;
      let best = Infinity;
      for (let i = 0; i < points.count; i++) {
        p.fromBufferAttribute(points, i);
        const d = p.distanceToSquared(target);
        if (d < best) {
          best = d;
          anchor.copy(p);
        }
      }
      mesh.userData.anchor = anchor;
    }

    current = key;
    yaw = 0;
    tilt = 0;
    autoYaw = 0;
    lastT = clock;

    const materials = new Map();
    for (const mesh of model.children) {
      const system = data.parts[mesh.name][1];
      let tone = key;
      if (key === "heart") {
        if (["FJ2924", "FJ3019", "FJ2966", "FJ3645"].includes(mesh.name))
          tone = "venous";
        else if (system === "arterial" || system === "venous") tone = system;
      }
      if (!materials.has(tone)) {
        const [shadow, middle, high] = palettes[tone].map((hex) =>
          new THREE.Color(hex).convertLinearToSRGB(),
        );
        materials.set(
          tone,
          new THREE.ShaderMaterial({
            vertexColors: true,
            side: THREE.DoubleSide,
            vertexShader,
            fragmentShader,
            uniforms: {
              shadow: { value: shadow },
              middle: { value: middle },
              high: { value: high },
              contraction,
              grain: { value: grain },
              pivot: { value: controls.target },
              scaleFactor: { value: 1 / viewer.span },
            },
          }),
        );
      }
      mesh.material.dispose();
      mesh.material = materials.get(tone);
    }
    draw(clock);
    return true;
  }

  return { show, draw, setPointerTilt, resetView };
}
