import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export {THREE};
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,u)=>a+(b-a)*u;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const hash=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
export const mixV=(a,b,u)=>a.clone().lerp(b,u);

/* ---------- shared uniforms + split-world shading ---------- */
export const U={uRainFog:{value:new THREE.Color('#6f8299')},uDryFog:{value:new THREE.Color('#ffdcae')},uWet:{value:0},uFogFar:{value:85}};
export function patch(sh,pop=0){
  Object.assign(sh.uniforms,U,{uPop:{value:pop}});
  sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;')
   .replace('#include <project_vertex>',`#include <project_vertex>
   vec4 wpq=vec4(transformed,1.);
   #ifdef USE_INSTANCING
   wpq=instanceMatrix*wpq;
   #endif
   vWP=(modelMatrix*wpq).xyz;`);
  sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
   varying vec3 vWP; uniform vec3 uRainFog,uDryFog; uniform float uWet,uFogFar,uPop;`)
   .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
   float rs=smoothstep(.06,-.06,vWP.x)*uWet; roughnessFactor*=mix(1.,.55,rs);`)
   .replace('#include <opaque_fragment>',`
   float rs2=smoothstep(.06,-.06,vWP.x)*uWet;
   float lm=dot(outgoingLight,vec3(.3,.59,.11));
   outgoingLight=mix(outgoingLight,mix(vec3(lm),outgoingLight,.8)*vec3(.50,.64,.86)+vec3(.012,.02,.035),rs2*(1.-uPop));
   #include <opaque_fragment>`)
   .replace('#include <fog_fragment>',`
   float fd=distance(cameraPosition,vWP); float fa=smoothstep(uFogFar*.22,uFogFar,fd)*.9;
   if(vWP.x<120.) gl_FragColor.rgb=mix(gl_FragColor.rgb,mix(uDryFog,uRainFog,smoothstep(3.,-3.,vWP.x)*uWet),fa);`);
}
const mcache={};
export function M(color,o={}){
  const pop=o.pop??0;
  const key=color+JSON.stringify({...o,map:o.map?.uuid});
  if(mcache[key])return mcache[key];
  const {pop:_,...oo}=o;const m=new THREE.MeshStandardMaterial({color,roughness:.78,metalness:0,...oo});
  m.onBeforeCompile=sh=>patch(sh,pop); m.customProgramCacheKey=()=>'split'; return mcache[key]=m;
}
let POP=0;export const setPop=v=>POP=v;
const gcache={};let SEG=3,SPH;export const setSeg=s=>{SEG=s;SPH=s<3?new THREE.SphereGeometry(1,8,6):null};
export function rbox(w,h,d,r=.05,s=SEG){const k=[w,h,d,r,s].join();r=Math.min(r,w/2.01,h/2.01,d/2.01);return gcache[k]??=new RoundedBoxGeometry(w,h,d,s,r)}
export function mesh(g,m,x=0,y=0,z=0,p){const o=new THREE.Mesh(g,typeof m==='string'?M(m,POP?{pop:POP}:{}):m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p?.add(o);return o}
export const box=(p,m,w,h,d,x,y,z,r=.04)=>mesh(rbox(w,h,d,r),m,x,y,z,p);
const sph=new THREE.SphereGeometry(1,18,14);
export const ball=(p,m,r,x,y,z,sx=1,sy=1,sz=1)=>{const o=mesh(SPH??sph,m,x,y,z,p);o.scale.set(r*sx,r*sy,r*sz);return o};
export const cyl=(p,m,r1,r2,h,x,y,z,n=18)=>mesh(gcache['c'+[r1,r2,h,n]]??=new THREE.CylinderGeometry(r1,r2,h,n),m,x,y,z,p);
export const grp=(p,x=0,y=0,z=0,ry=0)=>{const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;p?.add(g);return g};

export function canvasTex(w,h,draw,o={}){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;Object.assign(t,o);if(o.rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...o.rep)}return t}
export const speck=(base,amt,rep,n=5000)=>canvasTex(256,256,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){const v=hash(i)>.5?255:0;g.fillStyle=`rgba(${v},${v},${v},${amt*hash(i+.3)})`;g.fillRect(hash(i+.1)*w,hash(i+.2)*h,1+hash(i+.4)*3,1+hash(i+.5)*3)}},{rep});
export const stripes=(a,b,n,vert=false)=>canvasTex(128,128,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);g.fillStyle=b;for(let i=0;i<n;i++)vert?g.fillRect((i+.5)*w/n,0,w/n/2,h):g.fillRect(0,(i+.5)*h/n,w,h/n/2)});

/* ---------- face ---------- */
class Face{
  constructor(opt){this.o=opt;this.c=document.createElement('canvas');this.c.width=this.c.height=384;this.g=this.c.getContext('2d');this.t=new THREE.CanvasTexture(this.c);this.t.colorSpace=THREE.SRGBColorSpace;this.k=''}
  draw(s){
    const k=JSON.stringify(s);if(k===this.k)return;this.k=k;const g=this.g,o=this.o;g.clearRect(0,0,384,384);g.lineCap=g.lineJoin='round';
    const ink='#241a1c',ex=74,ey=176,[lx,ly]=s.look;
    // blush + freckles
    g.fillStyle=`rgba(235,80,70,${o.blush??.22})`;for(const q of[-1,1]){g.beginPath();g.ellipse(192+q*118,238,30,18,0,0,7);g.fill()}
    if(o.freckles){g.fillStyle='rgba(150,75,40,.55)';for(const q of[-1,1])for(const[a,b]of[[92,222],[112,212],[128,228],[106,236]]){g.beginPath();g.arc(192+q*a,b,4,0,7);g.fill()}}
    for(const q of[-1,1]){const x=192+q*ex,y=ey;
      g.strokeStyle=ink;g.lineWidth=11;
      if(s.eyes==='closed'){g.beginPath();g.arc(x,y-12,26,.5,Math.PI-.5);g.stroke()}
      else if(s.eyes==='happy'){g.beginPath();g.arc(x,y+16,27,Math.PI+.45,-.45);g.stroke()}
      else{const r=s.eyes==='wide'?1.18:1,h=s.eyes==='sad'||s.eyes==='soft'?.86:1;
        g.fillStyle='#fff';g.beginPath();g.ellipse(x,y,33*r,41*r*h,0,0,7);g.fill();
        g.save();g.clip();const px=x+lx*15,py=y+ly*15;
        g.fillStyle=o.iris??'#5a3a22';g.beginPath();g.arc(px,py,25/(s.eyes==='wide'?1.25:1),0,7);g.fill();
        g.fillStyle='#140d10';g.beginPath();g.arc(px,py,15/(s.eyes==='wide'?1.25:1),0,7);g.fill();
        g.fillStyle='#fff';g.beginPath();g.arc(px-8,py-10,7.5,0,7);g.arc(px+9,py+8,3.5,0,7);g.fill();g.restore();
        g.lineWidth=9;g.beginPath();g.ellipse(x,y,33*r,41*r*h,0,Math.PI*1.08,Math.PI*1.92);g.stroke();
        if(o.lashes){g.lineWidth=7;g.beginPath();g.moveTo(x+q*30,y-20);g.lineTo(x+q*44,y-32);g.stroke()}
        if(s.eyes==='sad'||s.tear){g.fillStyle='rgba(150,215,255,.75)';g.beginPath();g.ellipse(x,y+34*h,22,6,0,0,7);g.fill()}
      }
      if(s.tear){g.fillStyle='rgba(140,210,255,.95)';const ty=y+46+s.tear*70;g.beginPath();g.ellipse(x+q*8,ty,8,13,0,0,7);g.fill()}
      // brows
      const b=s.brow;g.strokeStyle=o.browCol??ink;g.lineWidth=o.browW??11;const yb=y-62-(b==='up'?14:0)+(b==='angry'?6:0),sl=b==='sad'?13:b==='angry'?-12:2;
      g.beginPath();g.moveTo(x-q*24,yb-sl);g.quadraticCurveTo(x,yb-8,x+q*26,yb+sl);g.stroke();
      if(o.wrinkle){g.strokeStyle='rgba(120,60,50,.35)';g.lineWidth=5;g.beginPath();g.moveTo(x+q*42,y+6);g.lineTo(x+q*56,y-2);g.moveTo(x+q*42,y+16);g.lineTo(x+q*56,y+18);g.stroke();g.beginPath();g.arc(x,y+28,30,.7,Math.PI-.7);g.stroke()}
    }
    const mx=192,my=o.mouthY??276;g.strokeStyle=ink;g.lineWidth=10;const open=(w,h)=>{g.fillStyle='#5d1522';g.beginPath();g.moveTo(mx-w,my-4);g.quadraticCurveTo(mx,my-10,mx+w,my-4);g.bezierCurveTo(mx+w,my+h,mx-w,my+h,mx-w,my-4);g.fill();g.save();g.clip();g.fillStyle='#fff';g.fillRect(mx-w*.75,my-12,w*1.5,13);g.fillStyle='#e8727a';g.beginPath();g.ellipse(mx,my+h*.78,w*.6,h*.3,0,0,7);g.fill();g.restore()};
    switch(s.mouth){
      case'smile':g.beginPath();g.arc(mx,my-34,44,.6,Math.PI-.6);g.stroke();break;
      case'small':g.beginPath();g.arc(mx,my-18,26,.7,Math.PI-.7);g.stroke();break;
      case'grin':open(46,50);break;case'talk1':open(27,20);break;case'talk2':open(34,40);break;
      case'yell':g.fillStyle='#5d1522';g.beginPath();g.ellipse(mx,my+6,40,46,0,0,7);g.fill();g.fillStyle='#e8727a';g.beginPath();g.ellipse(mx,my+34,24,14,0,0,7);g.fill();break;
      case'o':g.fillStyle='#5d1522';g.beginPath();g.ellipse(mx,my,15,19,0,0,7);g.fill();break;
      case'sad':g.beginPath();g.arc(mx,my+30,34,Math.PI+.7,-.7);g.stroke();break;
      default:g.beginPath();g.moveTo(mx-22,my);g.lineTo(mx+22,my);g.stroke();
    }
    this.t.needsUpdate=true;
  }
}
/* ---------- character ---------- */
const tmpQ=new THREE.Quaternion(),DN=V(0,-1,0);
export class Char{
  constructor(scene,o){
    setPop(.6);this.o=o;this.root=grp(scene);this.body=grp(this.root);const s=o.scale??1;this.root.scale.setScalar(s);
    const skin=M(o.skin,{roughness:.65,pop:.6}),top=o.topMap?M('#fff',{map:o.topMap,pop:.6}):M(o.top,{roughness:o.topR??.78,pop:o.coat?.93:.6}),pants=M(o.pants,{pop:.6});
    const longCoat=o.coat;
    this.hip=grp(this.body,0,.74,0);
    this.torso=grp(this.hip);box(this.torso,top,.78,.74,.44,0,.36,0,.09);
    if(longCoat){box(this.torso,top,.86,.36,.52,0,.02,0,.08);box(this.torso,M('#fff6d8'),.02,.8,.02,0,.28,.235,.008);for(const y of[.55,.36,.17])ball(this.torso,M('#c98a10'),.028,.06,y,.235)}
    o.dressTorso?.(this.torso);
    this.legs={};this.arms={};
    for(const[k,q]of[['L',1],['R',-1]]){
      const l=grp(this.hip,q*.2,.02,0),bt=o.boots?.[k];
      if(bt){box(l,pants,.3,.3,.32,0,-.17,0);const bm=M(bt,{roughness:.25,pop:.8});box(l,bm,.35,.42,.37,0,-.5,0,.06);box(l,bm,.35,.2,.5,0,-.645,.07,.07);box(l,M(k==='L'?'#237a45':'#b32222',{pop:.8}),.37,.05,.52,0,-.74,.07,.02)}
      else{box(l,pants,.34,o.shorts?.42:.6,.36,0,o.shorts?-.2:-.3,0,.05);if(o.shorts)box(l,skin,.27,.3,.28,0,-.48,0,.05);const nb=o.bare&&k==='L',sh=nb?skin:M(o.shoes??'#e8e2d8');box(l,sh,.33,.17,.5,0,-.65,.06,.06);box(l,nb?skin:M(o.sole??'#fff'),.35,.055,.52,0,-.735,.06,.02)}
      this.legs[k]=l;
      const a=grp(this.torso,q*.515,.64,0);box(a,top,.26,.6,.29,0,-.24,0,.07);box(a,skin,.235,.22,.26,0,-.62,0,.07);if(longCoat)box(a,top,.29,.09,.32,0,-.5,0,.03);
      a.hand=grp(a,0,-.7,0);this.arms[k]=a;
    }
    this.head=grp(this.torso,0,.76,0);
    box(this.head,skin,.28,.14,.26,0,-.01,0,.05);
    box(this.head,skin,.7,.64,.6,0,.34,0,.15);
    ball(this.head,skin,.045,0,.29,.31,1.1,1,1);
    this.face=new Face(o.face??{});
    const fp=new THREE.Mesh(new THREE.PlaneGeometry(.66,.66),new THREE.MeshStandardMaterial({map:this.face.t,transparent:true,roughness:.6,polygonOffset:true,polygonOffsetFactor:-2}));fp.material.onBeforeCompile=sh=>patch(sh,.6);fp.material.customProgramCacheKey=()=>'split';
    fp.position.set(0,.34,.3035);if(o.noface)fp.visible=false;this.fp=fp;fp.receiveShadow=false;this.head.add(fp);
    o.hair?.(this.head,this);
    setPop(0);this.reset();
  }
  reset(){this.root.visible=false;this.body.position.set(0,0,0);this.body.rotation.set(0,0,0);this.hip.position.set(0,.74,0);this.hip.rotation.set(0,0,0);this.torso.rotation.set(0,0,0);this.torso.scale.set(1,1,1);this.head.rotation.set(0,0,0);for(const k of['L','R']){this.legs[k].rotation.set(0,0,0);this.arms[k].rotation.set(0,0,k==='L'?.07:-.07);this.arms[k].scale.set(1,1,1)}
    this.f={eyes:'open',look:[0,0],mouth:'smile',brow:'',tear:0};return this}
  at(x,z,ry=0,y=0){this.root.visible=true;this.root.position.set(x,y,z);this.root.rotation.y=ry;this.root.updateMatrixWorld(true);return this}
  idle(T,seed=0){const b=Math.sin(T*2.1+seed*3);this.torso.scale.y=1+b*.008;this.head.rotation.z+=Math.sin(T*.9+seed)*.025;this.arms.L.rotation.x+=b*.03;this.arms.R.rotation.x-=b*.03;
    const p=((T+seed*1.37)%3.1);if(p<.12&&['open','soft','sad','wide'].includes(this.f.eyes)&&!this.f.nob)this.f.eyes='closed';return this}
  walk(ph,a=.6){const s=Math.sin(ph);this.legs.L.rotation.x=s*a;this.legs.R.rotation.x=-s*a;this.arms.L.rotation.x=-s*a*.8;this.arms.R.rotation.x=s*a*.8;this.body.position.y=Math.abs(Math.cos(ph))*.05*a/.6;this.torso.rotation.z=s*.03;return this}
  sit(lean=0){this.hip.position.y=.17;this.legs.L.rotation.x=this.legs.R.rotation.x=-1.5;this.legs.L.rotation.z=.08;this.legs.R.rotation.z=-.08;this.torso.rotation.x=lean;return this}
  arm(k,rx,rz=0,ry=0){this.arms[k].rotation.set(rx,ry,(k==='L'?1:-1)*rz);return this}
  reach(k,p,st=1){const a=this.arms[k];this.root.updateMatrixWorld(true);const l=a.parent.worldToLocal(p.clone()).sub(a.position);const d=l.length();a.quaternion.setFromUnitVectors(DN,l.normalize());a.scale.y=clamp(d/.7,.85,1.22)*st;return this}
  look(p,w=.8){this.root.updateMatrixWorld(true);const l=this.torso.worldToLocal(p.clone()).sub(this.head.position).sub(V(0,.34,0));const y=Math.atan2(l.x,l.z),pt=-Math.atan2(l.y,Math.hypot(l.x,l.z));const cy=clamp(y,-1.25,1.25),cp=clamp(pt,-.6,.6);this.head.rotation.y=cy*w;this.head.rotation.x=cp*w;
    this.f.look=[clamp((cy*(1-w)*2.2),-1,1).toFixed(2)*1,clamp(cp*(1-w)*2.2,-1,1).toFixed(2)*1];return this}
  fc(o){Object.assign(this.f,o);return this}
  talk(e){if(e>.075)this.f.mouth='talk2';else if(e>.025)this.f.mouth='talk1';else this.f.mouth='small';return this}
  hand(k){this.root.updateMatrixWorld(true);return this.arms[k].hand.getWorldPosition(V(0,0,0))}
  hold(k,o){this.arms[k].hand.add(o);o.visible=true;return o}
  flush(){if(this.root.visible){const{nob,...f}=this.f;this.face.draw(f)}}
}
/* ---------- merge static meshes per material for speed ---------- */
export function bake(g){
  g.updateMatrixWorld(true);const by=new Map(),inv=g.matrixWorld.clone().invert();
  g.traverse(o=>{if(o.isMesh&&!o.isInstancedMesh&&!o.userData.live){const k=o.material.uuid+(o.castShadow?1:0);if(!by.has(k))by.set(k,[]);by.get(k).push(o)}});
  const out=grp();
  for(const l of by.values()){const gs=l.map(o=>{let q=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();for(const n of Object.keys(q.attributes))if(!['position','normal','uv'].includes(n))q.deleteAttribute(n);q.applyMatrix4(inv.clone().multiply(o.matrixWorld));return q});
    const m=new THREE.Mesh(mergeGeometries(gs),l[0].material);m.castShadow=l[0].castShadow;m.receiveShadow=true;out.add(m);l.forEach(o=>o.removeFromParent())}
  g.add(out);return g;
}
