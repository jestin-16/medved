import{a as H,b as z,c as J,d as S,e as D,f as x,g as L,h as C,i as P,j as V,l as j}from"./viewer.shared.js";var O=`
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
}`,_=`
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
}`,W={heart:[7606565,12923201,16746607],arterial:[6620186,15741490,16756084],venous:[1648458,2643609,6335444],brain:[5121847,11363434,15904404],skull:[5459273,12953996,16246729]};function X(){let t=new Uint8Array(262144);for(let m=0;m<t.length;m++)t[m]=Math.random()*256;let o=new L(t,64,64,64);return o.format=S,o.minFilter=o.magFilter=J,o.wrapR=o.wrapS=o.wrapT=z,o.needsUpdate=!0,o}function G(t,o,m){let r=new j(t,o),{controls:c,model:b,camera:p}=r;c.enablePan=!1,c.enableZoom=!1,c.enableRotate=!1,c.disconnect();let U=X(),R={value:0},I={heart:-.17,brain:-.68,skull:-.48},M=new V,h,l,s=0,a=0,T=0;r.resize=()=>{let e=t.clientWidth;if(!e)return;r.renderer.setSize(e,e,!1);let i=r.span*.43;Object.assign(p,{left:-i,right:i,top:i,bottom:-i}),p.updateProjectionMatrix(),r.draw()},r.onDraw=()=>m(e=>r.point(e));function g(e=T){if(!h)return;T=e;let i=e%1.15/1.15;R.value=h==="heart"?.057*Math.exp(-(((i-.18)/.09)**2))+.016*Math.exp(-(((i-.39)/.08)**2)):0,t.parentElement.classList.toggle("turned",Math.abs(s)>.38||Math.abs(a)>.35),M.set(4,Math.PI/2-.12+a+.035*Math.sin(e*.65),I[h]+s+.19*Math.sin(e*.49)),p.position.setFromSpherical(M).add(c.target),p.lookAt(c.target),r.draw()}t.addEventListener("pointerdown",e=>{e.button===0&&(t.setPointerCapture(e.pointerId),l={x:e.clientX,y:e.clientY,yaw:s,tilt:a})}),t.addEventListener("pointermove",e=>{!l||!t.hasPointerCapture(e.pointerId)||(s=l.yaw-(e.clientX-l.x)*.009,a=D.clamp(l.tilt+(e.clientY-l.y)*.007,-1.2,1.2),g())}),t.addEventListener("lostpointercapture",()=>{l=null}),t.addEventListener("keydown",e=>{["ArrowLeft","ArrowRight","ArrowUp","ArrowDown","Home"].includes(e.key)&&(e.preventDefault(),e.key==="Home"&&(s=0,a=0),e.key==="ArrowLeft"&&(s+=.2),e.key==="ArrowRight"&&(s-=.2),e.key==="ArrowUp"&&(a=Math.max(-1.2,a-.18)),e.key==="ArrowDown"&&(a=Math.min(1.2,a+.18)),g())});async function B(e){if(!await r.show(o.studies[e]))return!1;let i={FJ3289:[0,1.508,.066],FJ3380:[-.062,1.667,-.05],FJ3200:[-.01,1.667,.067],FJ1836:[-.029,1.677,-.072],FJ1788:[-.035,1.675,.04],FJ1830:[-.045,1.582,-.06],FJ3411:[.01,1.384,.03],FJ2966:[.03,1.35,.05],FJ2428:[.047,1.279,.055]};for(let[f,u]of Object.entries(i)){let n=b.getObjectByName(f);if(!n)continue;let v=new x,y=new x(...u),d=new x,w=n.geometry.attributes.position,k=1/0;for(let F=0;F<w.count;F++){d.fromBufferAttribute(w,F);let A=d.distanceToSquared(y);A<k&&(k=A,v.copy(d))}n.userData.anchor=v}h=e,s=0,a=0;let E=new Map;for(let f of b.children){let u=o.parts[f.name][1],n=e;if(e==="heart"&&(["FJ2924","FJ3019","FJ2966","FJ3645"].includes(f.name)?n="venous":(u==="arterial"||u==="venous")&&(n=u)),!E.has(n)){let[v,y,d]=W[n].map(w=>new C(w).convertLinearToSRGB());E.set(n,new P({vertexColors:!0,side:H,vertexShader:O,fragmentShader:_,uniforms:{shadow:{value:v},middle:{value:y},high:{value:d},contraction:R,grain:{value:U},pivot:{value:c.target},scaleFactor:{value:1/r.span}}}))}f.material.dispose(),f.material=E.get(n)}return g(),!0}return{show:B,draw:g}}export{G as createSpecimen};
