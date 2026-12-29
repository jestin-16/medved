import * as THREE from "three";
import { Viewer } from "./viewer.js";

// Surface coordinates keep the fine structure fixed to the organ as it rotates.
const vertexShader = `
varying vec3 surface, n;
varying float occlusion;
uniform vec3 pivot;
uniform float scaleFactor, contraction;
void main() {
  n=normalize(normalMatrix*normal);
  surface=(position-pivot)*scaleFactor;
  occlusion=color.g;
  // Contraction tapers off at the great vessels, which stay stationary.
  float mask=1.-smoothstep(-.24,.04,surface.y);
  vec3 offset=vec3(-surface.x,.045-surface.y,-surface.z)*mask*contraction;
  gl_Position=projectionMatrix*modelViewMatrix*vec4(position+offset/scaleFactor,1.);
}`;
const fragmentShader = `
varying vec3 surface, n;
varying float occlusion;
uniform vec3 middle, high, shadow;
uniform sampler3D grain;
float noiseAt(vec3 p) { return texture(grain,p).r - 0.5; }
void main(){
  vec3 v=normalize(n);
  if(!gl_FrontFacing) v=-v;
  float grain1=noiseAt(surface*.38);
  float grain2=noiseAt(surface*1.4);
  float grain3=noiseAt(surface*5.2);
  float tissue = grain1*.105+grain2*.085+grain3*.08;
  vec3 normal=normalize(v+vec3(grain2+grain3,grain2-grain3,grain1)*.09);
  float rim=pow(1.-clamp(normal.z,0.,1.),2.3);
  float key=dot(normal,normalize(vec3(-.55,.9,.54)));
  float edge=dot(normal,normalize(vec3(.9,.38,-.5)));
  float back=dot(normal,normalize(vec3(-.8,-.4,-.34)));
  float diffuse=clamp(key*.58+.42+tissue,0.,1.);
  vec3 col=mix(shadow,middle,smoothstep(.0,.75,diffuse));
  col=mix(col,high,pow(max(.0,diffuse),3.)*.88);
  col+=high*pow(max(.0,dot(normal,normalize(vec3(-.32,.55,1.)))),16.)*.15;
  col+=vec3(.75,.95,1.)*pow(max(.0,dot(normal,normalize(vec3(-.32,.55,1.)))),78.)*.25;
  col+=vec3(.29,.54,.72)*pow(max(0.,edge),2.)*.85;
  col+=vec3(.12,.32,.39)*pow(max(0.,back),2.);
  col+=rim*mix(vec3(.15,.52,.66),vec3(.48,.94,1.),max(0.,normal.x))*.34;
  col+=tissue*.62;
  gl_FragColor=vec4(col*(.31+.69*pow(occlusion,.72)),1.);
}`;

const palettes = {
  heart: [0x741125, 0xc53141, 0xff886f],
  arterial: [0x65041a, 0xf03232, 0xffad74],
  venous: [0x19274a, 0x285699, 0x60abd4],
  brain: [0x4e2737, 0xad646a, 0xf2ae94],
  skull: [0x534d49, 0xc5a98c, 0xf7e7c9],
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
  const angles = { heart: -0.17, brain: -0.68, skull: -0.48 };
  const position = new THREE.Spherical();
  let current,
    start,
    yaw = 0,
    tilt = 0,
    clock = 0;
  // The preview canvas is square and has no overlaid zoom toolbar.
  viewer.resize = () => {
    const side = canvas.clientWidth;
    if (!side) return;
    viewer.renderer.setSize(side, side, false);
    const r = viewer.span * 0.43;
    Object.assign(camera, { left: -r, right: r, top: r, bottom: -r });
    camera.updateProjectionMatrix();
    viewer.draw();
  };
  viewer.onDraw = () => onDraw((id) => viewer.point(id));
  function draw(t = clock) {
    if (!current) return;
    clock = t;
    const phase = (t % 1.15) / 1.15;
    // Small, illustrative double beat with a longer resting phase.
    contraction.value =
      current === "heart"
        ? 0.057 * Math.exp(-(((phase - 0.18) / 0.09) ** 2)) +
          0.016 * Math.exp(-(((phase - 0.39) / 0.08) ** 2))
        : 0;
    canvas.parentElement.classList.toggle(
      "turned",
      Math.abs(yaw) > 0.38 || Math.abs(tilt) > 0.35,
    );
    position.set(
      4,
      Math.PI / 2 - 0.12 + tilt + 0.035 * Math.sin(t * 0.65),
      angles[current] + yaw + 0.19 * Math.sin(t * 0.49),
    );
    camera.position.setFromSpherical(position).add(controls.target);
    camera.lookAt(controls.target);
    viewer.draw();
  }
  canvas.addEventListener("pointerdown", (e) => {
    if (e.button !== 0) return;
    canvas.setPointerCapture(e.pointerId);
    start = { x: e.clientX, y: e.clientY, yaw, tilt };
  });
  canvas.addEventListener("pointermove", (e) => {
    if (!start || !canvas.hasPointerCapture(e.pointerId)) return;
    yaw = start.yaw - (e.clientX - start.x) * 0.009;
    tilt = THREE.MathUtils.clamp(
      start.tilt + (e.clientY - start.y) * 0.007,
      -1.2,
      1.2,
    );
    draw();
  });
  canvas.addEventListener("lostpointercapture", () => {
    start = null;
  });
  canvas.addEventListener("keydown", (e) => {
    if (
      !["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home"].includes(
        e.key,
      )
    )
      return;
    e.preventDefault();
    if (e.key === "Home") {
      yaw = 0;
      tilt = 0;
    }
    if (e.key === "ArrowLeft") yaw += 0.2;
    if (e.key === "ArrowRight") yaw -= 0.2;
    if (e.key === "ArrowUp") tilt = Math.max(-1.2, tilt - 0.18);
    if (e.key === "ArrowDown") tilt = Math.min(1.2, tilt + 0.18);
    draw();
  });
  async function show(key) {
    if (!(await viewer.show(data.studies[key]))) return false;
    // Target visible surfaces in the initial view instead of bounding-box centres.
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
      const anchor = new THREE.Vector3(),
        target = new THREE.Vector3(...xyz),
        p = new THREE.Vector3();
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
    draw();
    return true;
  }
  return { show, draw };
}
