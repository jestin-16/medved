import{E as N,K as q,b as B,c as O,i as X,l as W,qa as G,sa as Z,t as E,w as p,z as _}from"./viewer.shared-3MOIG5LS.js";var oe=`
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
}`,re=`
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
}`,ae={heart:[7738663,13187655,16749178],arterial:[7015197,15219513,16757636],venous:[1781330,3104926,7123158],brain:[5516348,11890034,15972512],skull:[6051150,13415576,16313562]};function ne(){let o=new Uint8Array(262144);for(let w=0;w<o.length;w++)o[w]=Math.random()*256;let a=new _(o,64,64,64);return a.format=W,a.minFilter=a.magFilter=X,a.wrapR=a.wrapS=a.wrapT=O,a.needsUpdate=!0,a}function ce(o,a,w){let s=new Z(o,a),{controls:c,model:k,camera:h}=s;c.enablePan=!1,c.enableZoom=!1,c.enableRotate=!1,c.disconnect();let K=ne(),L={value:0},Q={heart:-.18,brain:-.66,skull:-.46},j=new G,P=new p,U=new p,z=new p,b=null,u=null,y=!1,m=0,i=0,T=0,A=0,D=0,R=0,F=0,d=0,M=0;s.resize=()=>{let e=o.clientWidth;if(!e)return;s.renderer.setSize(e,e,!1);let t=s.span*.44;Object.assign(h,{left:-t,right:t,top:t,bottom:-t}),h.updateProjectionMatrix(),s.draw()};function $(e){let t=k.getObjectByName(e);if(!t?.visible||!t.userData.anchor)return null;let l=t.userData.anchor;z.copy(l).project(h);let n=(1+z.x)/2,f=(1-z.y)/2;P.subVectors(h.position,c.target).normalize(),U.subVectors(l,c.target).normalize();let r=P.dot(U);return[n,f,r]}s.onDraw=()=>w($,y);function ee(e=0,t=0){A=E.clamp(e,-1,1),D=E.clamp(t,-1,1)}function C(){m=0,i=0,T=0,R=F=A=D=0,v(d)}function v(e=d){if(!b)return;let t=M?Math.min(Math.max(e-M,0),.1):0;M=e,d=e;let l=1-Math.exp(-t*5.2);R+=(A-R)*l,F+=(D-F)*l,!y&&t>0&&(T+=t*.42);let n=e%1.18/1.18;L.value=b==="heart"?.052*Math.exp(-(((n-.18)/.088)**2))+.015*Math.exp(-(((n-.39)/.075)**2)):0,o.parentElement?.classList.toggle("turned",Math.abs(m)>.48||Math.abs(i)>.42);let f=.18*Math.sin(T),r=E.clamp(Math.PI/2-.11+i+F*.09+.025*Math.sin(e*.62),.35,Math.PI-.35),g=Q[b]+m+R*.11+f;j.set(4,r,g),h.position.setFromSpherical(j).add(c.target),h.lookAt(c.target),s.draw()}o.addEventListener("pointerdown",e=>{e.button!==0&&e.pointerType==="mouse"||(y=!0,o.setPointerCapture(e.pointerId),u={x:e.clientX,y:e.clientY,yaw:m,tilt:i})}),o.addEventListener("pointermove",e=>{!u||!o.hasPointerCapture(e.pointerId)||(m=u.yaw-(e.clientX-u.x)*.0085,i=E.clamp(u.tilt+(e.clientY-u.y)*.0065,-1.15,1.15),v(d))});let J=()=>{y=!1,u=null};o.addEventListener("lostpointercapture",J),o.addEventListener("pointerup",J),o.addEventListener("pointercancel",J),o.addEventListener("keydown",e=>{if(["ArrowLeft","ArrowRight","ArrowUp","ArrowDown","Home"].includes(e.key)){if(e.preventDefault(),e.key==="Home"){C();return}e.key==="ArrowLeft"&&(m+=.22),e.key==="ArrowRight"&&(m-=.22),e.key==="ArrowUp"&&(i=Math.max(-1.15,i-.18)),e.key==="ArrowDown"&&(i=Math.min(1.15,i+.18)),v(d)}});async function te(e){if(!await s.show(a.studies[e]))return!1;let t={FJ3289:[0,1.508,.066],FJ3380:[-.062,1.667,-.05],FJ3200:[-.01,1.667,.067],FJ1836:[-.029,1.677,-.072],FJ1788:[-.035,1.675,.04],FJ1830:[-.045,1.582,-.06],FJ3411:[.01,1.384,.03],FJ2966:[.03,1.35,.05],FJ2428:[.047,1.279,.055]};for(let[n,f]of Object.entries(t)){let r=k.getObjectByName(n);if(!r)continue;let g=new p,S=new p(...f),x=new p,H=r.geometry.attributes.position,I=1/0;for(let V=0;V<H.count;V++){x.fromBufferAttribute(H,V);let Y=x.distanceToSquared(S);Y<I&&(I=Y,g.copy(x))}r.userData.anchor=g}b=e,m=0,i=0,T=0,M=d;let l=new Map;for(let n of k.children){let f=a.parts[n.name][1],r=e;if(e==="heart"&&(["FJ2924","FJ3019","FJ2966","FJ3645"].includes(n.name)?r="venous":(f==="arterial"||f==="venous")&&(r=f)),!l.has(r)){let[g,S,x]=ae[r].map(H=>new N(H).convertLinearToSRGB());l.set(r,new q({vertexColors:!0,side:B,vertexShader:oe,fragmentShader:re,uniforms:{shadow:{value:g},middle:{value:S},high:{value:x},contraction:L,grain:{value:K},pivot:{value:c.target},scaleFactor:{value:1/s.span}}}))}n.material.dispose(),n.material=l.get(r)}return v(d),!0}return{show:te,draw:v,setPointerTilt:ee,resetView:C}}export{ce as createSpecimen};
