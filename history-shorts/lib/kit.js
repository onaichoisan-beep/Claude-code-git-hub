// Shared stage: sky, lights, camera, crowds, dust, timing lookups.
import {THREE,V,U,M,mesh,rbox,box,ball,cyl,grp,canvasTex,hash,clamp,lerp,ss,mixV} from './engine.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export * from './engine.js';
export const scene=new THREE.Scene();scene.fog=new THREE.Fog('#fff',10,100);
const SK={top:{value:new THREE.Color()},bot:{value:new THREE.Color()},cloud:{value:new THREE.Color()},stars:{value:0},t:{value:0},puffs:{value:.75},sun:{value:V(.4,.3,-1)},sunC:{value:new THREE.Color()},disc:{value:0},discC:{value:new THREE.Color()}};
export const sky=new THREE.Mesh(new THREE.SphereGeometry(140,32,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:SK,
 vertexShader:`varying vec3 d;void main(){vec3 w=(modelMatrix*vec4(position,1.)).xyz;d=w-cameraPosition;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
 fragmentShader:`varying vec3 d;uniform vec3 top,bot,cloud,sun,sunC,discC;uniform float stars,t,puffs,disc;
 float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
 float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
 float fb(vec2 p){float a=0.,b=.5;for(int i=0;i<5;i++){a+=b*n(p);p=p*2.03+7.1;b*=.5;}return a;}
 void main(){vec3 r=normalize(d);float e=max(r.y,0.);vec3 c=mix(bot,top,pow(smoothstep(0.,.75,e),.7));
  float sd=max(dot(r,normalize(sun)),0.);c+=sunC*(pow(sd,14.)*.45+pow(sd,350.)*1.4);
  if(disc>0.)c=mix(c,discC,smoothstep(cos(disc),cos(disc*.985),sd));
  float hy=16./max(r.y,.015);vec2 q=cameraPosition.xz*.3+r.xz*hy;
  float f=fb(q*.055+vec2(t*.012,0.));c=mix(c,cloud,smoothstep(.52,.72,f)*smoothstep(.02,.16,r.y)*puffs*(1.-stars*.8));
  if(stars>0.){vec2 g=vec2(atan(r.x,r.z)*46.,r.y*62.);vec2 id=floor(g);float s=step(.93,h(id));vec2 o=fract(g)-.5;c+=stars*s*smoothstep(.13,.0,length(o))*(.5+.5*h(id+3.))*smoothstep(.02,.15,r.y);}
  gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
 }`}));sky.renderOrder=-10;sky.frustumCulled=false;scene.add(sky);
export const hemi=new THREE.HemisphereLight('#fff','#888',1);scene.add(hemi);
export const sun=new THREE.DirectionalLight('#fff',3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;scene.add(sun,sun.target);
export const rim=new THREE.DirectionalLight('#bcd4ff',.5);scene.add(rim,rim.target);
export const lamp=new THREE.PointLight('#ffc070',0,16,1.4);scene.add(lamp);
const DEF={top:'#3f97ee',bot:'#c4e8ff',cloud:'#fff',sun:'#fff3d6',si:3.5,hs:'#dceeff',hg:'#a8b890',hi:1.35,dir:[7,12,8],fog:'#d8efff',far:85,stars:0,puffs:.75,skySun:[5,2.6,-9],glow:.55,rimI:.5,rimC:'#bcd4ff',rimD:[-6,5,-9],range:11,disc:0,discC:'#fff'};
export function mood(o,focus=V(0,0,0),x={}){const m={...DEF,...o,...x};SK.top.value.set(m.top);SK.bot.value.set(m.bot);SK.cloud.value.set(m.cloud);SK.stars.value=m.stars;SK.puffs.value=m.puffs;SK.sunC.value.set(m.sun).multiplyScalar(m.glow);SK.sun.value.set(...m.skySun);SK.disc.value=m.disc;SK.discC.value.set(m.discC);
 sun.color.set(m.sun);sun.intensity=m.si;hemi.color.set(m.hs);hemi.groundColor.set(m.hg);hemi.intensity=m.hi;U.uDryFog.value.set(m.fog);U.uFogFar.value=m.far;
 const r=m.range;sun.target.position.copy(focus);sun.position.copy(focus).add(V(...m.dir).normalize().multiplyScalar(60));Object.assign(sun.shadow.camera,{left:-r,right:r,top:r,bottom:-r,near:5,far:130});sun.shadow.camera.updateProjectionMatrix();
 rim.position.copy(focus).add(V(...m.rimD));rim.target.position.copy(focus);rim.intensity=m.rimI;rim.color.set(m.rimC);lamp.intensity=0}
export function makeEnv(r){const s=new THREE.Scene();s.add(new THREE.Mesh(new THREE.SphereGeometry(10,24,16),new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){vec3 c=mix(vec3(.30,.32,.34),vec3(.75,.86,1.),smoothstep(-.1,.7,p.y));c+=vec3(2.6,2.2,1.6)*pow(max(dot(p,normalize(vec3(.6,.7,.4))),0.),30.);gl_FragColor=vec4(c,1.);}'})));const g=new THREE.PMREMGenerator(r);scene.environment=g.fromScene(s,.03).texture;scene.environmentIntensity=.35}
/* camera */
let cam;export const setCam=c=>cam=c;export const getCam=()=>cam;
export const view=(p,t,f=40,roll=0)=>{cam.position.copy(p);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.lookAt(t);cam.fov=f*1.13;cam.updateProjectionMatrix()};
export const dolly=(p0,p1,t0,t1,u,f0=40,f1=f0,roll=0)=>{const k=ss(-.15,1.15,u);view(mixV(p0,p1,k),mixV(t0,t1,k),lerp(f0,f1,k),roll)};
export const shake=(a,T,s=1)=>{cam.position.x+=Math.sin(T*1.7*s)*a;cam.position.y+=Math.sin(T*2.3*s+1)*a*.7;cam.position.z+=Math.sin(T*2.9*s+2)*a*.4};
/* script timing */
export function timing(T){const L=Object.fromEntries(T.lines.map(l=>[l.id,l]));return{S:id=>L[id].start,E:id=>L[id].end,W:(id,n)=>{const w=L[id].words.find(([x],i)=>typeof n==='number'?i===n:x.toLowerCase().replace(/[^a-z0-9]/g,'')===n);if(!w)throw Error(id+' '+n);return w[1]},DUR:T.duration,lines:T.lines,env:t=>T.env[Math.floor(t*30)]??0}}
/* flatten a group into one vertex-coloured geometry (for instancing) */
export function vc(g,skip=[]){g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),out=[];
 (function rec(o){if(skip.includes(o))return;if(o.isMesh&&o.visible){let q=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();for(const n of Object.keys(q.attributes))if(!['position','normal'].includes(n))q.deleteAttribute(n);q.applyMatrix4(inv.clone().multiply(o.matrixWorld));const c=o.material.color,n=q.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=c.r;a[i*3+1]=c.g;a[i*3+2]=c.b}q.setAttribute('color',new THREE.BufferAttribute(a,3));out.push(q)}o.children.forEach(rec)})(g);return mergeGeometries(out)}
const vcM=M('#ffffff',{vertexColors:true,roughness:.8});
const O=new THREE.Object3D(),mA=new THREE.Matrix4(),mB=new THREE.Matrix4(),eul=new THREE.Euler(),qt=new THREE.Quaternion(),one=V(1,1,1);
const all=[];export const hidePuffs=()=>all.forEach(p=>p.show(false));
/* crowd: parts {name:{geo,at:Vector3}}; set(i,{p,ry,s,y,rot:{name:[x,y,z]},body:[x,y,z]}) */
export class Crowd{constructor(parts,n,mat=vcM){this.n=n;this.p=Object.entries(parts).map(([k,v])=>{const m=new THREE.InstancedMesh(v.geo,mat,n);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;scene.add(m);return{k,at:v.at??V(0,0,0),m}});all.push(this)}
 show(v){for(const q of this.p)q.m.visible=v}
 set(i,o){O.position.copy(o.p);O.rotation.set(o.body?.[0]??0,o.ry??0,o.body?.[2]??0,'YXZ');O.scale.setScalar(o.s??1);O.updateMatrix();for(const q of this.p){const r=o.rot?.[q.k];if(r)qt.setFromEuler(eul.set(...r));else qt.identity();mA.compose(q.at,qt,one);q.m.setMatrixAt(i,mB.multiplyMatrices(O.matrix,mA))}}
 count(n){for(const q of this.p)q.m.count=Math.min(n,this.n)}
 done(){this.show(true);for(const q of this.p)q.m.instanceMatrix.needsUpdate=true}}
/* crowd parts from a Char in its rest pose */
export function charParts(c){c.reset();c.arms.L.rotation.set(0,0,0);c.arms.R.rotation.set(0,0,0);c.root.visible=true;c.root.position.set(0,0,0);c.root.rotation.set(0,0,0);c.root.updateMatrixWorld(true);const wp=o=>o.getWorldPosition(V(0,0,0)),s=c.root.scale.x;
 for(const q of[-1,1])ball(c.head,'#241a1c',.05,q*.13,.36,.305,.8,1.25,.3);c.fp.visible=false;
 const g=(o,sk)=>{const k=vc(o,sk);k.scale(s,s,s);return k};
 const P={torso:{geo:g(c.torso,[c.head,c.arms.L,c.arms.R]),at:wp(c.torso)},head:{geo:g(c.head),at:wp(c.head)},aL:{geo:g(c.arms.L),at:wp(c.arms.L)},aR:{geo:g(c.arms.R),at:wp(c.arms.R)},lL:{geo:g(c.legs.L),at:wp(c.legs.L)},lR:{geo:g(c.legs.R),at:wp(c.legs.R)}};c.root.removeFromParent();return P}
/* round puffs: dust, smoke, foam, embers. fn(i)->{p,s} or null */
export class Puffs{constructor(n,color,o={}){this.n=n;this.m=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,o.d??1),o.basic?new THREE.MeshBasicMaterial({color,transparent:true,opacity:o.a??1,depthWrite:o.a==null}):new THREE.MeshStandardMaterial({color,roughness:1,transparent:o.a!=null,opacity:o.a??1,depthWrite:o.a==null,...o.m}),n);this.m.frustumCulled=false;this.m.castShadow=!!o.shadow;this.m.visible=false;scene.add(this.m);all.push(this)}
 show(v){this.m.visible=v}
 set(fn){this.m.visible=true;for(let i=0;i<this.n;i++){const r=fn(i);O.rotation.set(i,i*2,0);if(r&&(typeof r.s!=='number'||r.s>0)){O.position.copy(r.p);typeof r.s==='number'?O.scale.setScalar(r.s):O.scale.copy(r.s)}else{O.position.set(0,-50,0);O.scale.setScalar(1e-5)}O.updateMatrix();this.m.setMatrixAt(i,O.matrix)}this.m.instanceMatrix.needsUpdate=true}
}
export const plane=(p,m,w,h,x=0,y=0,z=0)=>mesh(new THREE.PlaneGeometry(w,h),m,x,y,z,p);
export const floor=(p,m,w,h,x=0,y=0,z=0)=>{const o=plane(p,m,w,h,x,y,z);o.rotation.x=-Math.PI/2;return o};
export const skyT=t=>{SK.t.value=t};
/* standard pose loop: shots [[start,setName,fn(u,t,T,len)]], sets {name:group}, chars, props */
export function director({shots,DUR,sets,chars=[],props=[],before}){return{DUR,shots,pose(T,camera){setCam(camera);let i=shots.findIndex((s,k)=>T>=s[0]&&(k===shots.length-1||T<shots[k+1][0]));if(i<0)i=0;const a=shots[i][0],b=shots[i+1]?.[0]??DUR;
 for(const c of chars)c.reset();for(const p of props)p.visible=false;hidePuffs();before?.(T);for(const k in sets)sets[k].visible=k===shots[i][1];
 const t=T-a;const o=shots[i][2](clamp(t/(b-a)),t,T,b-a)??{};shake(.006,T);sky.position.copy(camera.position);skyT(T);for(const c of chars)c.flush();camera.updateMatrixWorld();return{i,...o}}}}
