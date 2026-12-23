// Shared cast: people with hats and hair, crowds, water with an optional whirlpool, rooms, trees, signs, small props.
import * as K from './kit.js';
const {THREE,V,M,U,mesh,box,ball,cyl,grp,floor,plane,canvasTex,hash,clamp,lerp,ss,scene,Char,Crowd,Puffs,charParts,setSeg,bake,patch}=K;
export const HP=Math.PI/2;
export const MET=(c,r=.3,m=.65)=>M(c,{metalness:m,roughness:r});
export const LIT=(c,k=1.5,e=c)=>M(c,{emissive:e,emissiveIntensity:k});
export const mixMood=(a,b,k)=>{const o={...a};for(const q in a){const x=a[q],y=b[q]??x;if(typeof x==='string')o[q]='#'+new THREE.Color(x).lerp(new THREE.Color(y),k).getHexString();else if(typeof x==='number')o[q]=lerp(x,y,k);else if(Array.isArray(x))o[q]=x.map((v,i)=>lerp(v,y[i],k))}for(const[q,d]of[['stars',0],['puffs',.75],['glow',.55]])o[q]=lerp(a[q]??d,b[q]??d,k);return o};
/* ---- hats ---- */
export const hats={
 pickel(h,c='#6f7466'){const d=ball(h,c,.43,0,.62,-.02,1.02,.72,1);cyl(h,c,.5,.52,.05,0,.6,.02,24);cyl(h,c,.09,.12,.06,0,.94,-.02,12);mesh(new THREE.ConeGeometry(.045,.26,10),M(c),0,1.07,-.02,h);box(h,'#b03028',.1,.12,.02,0,.7,.42,.01)},
 peak(h,c='#7d7248',c2='#4a3a26',bd='#d8b04a'){cyl(h,c,.5,.43,.17,0,.74,-.02,24);cyl(h,c2,.425,.425,.12,0,.62,-.02,24);const b=box(h,c2,.6,.045,.26,0,.57,.42,.03);b.rotation.x=.28;ball(h,bd,.05,0,.65,.42,1,1,.5)},
 m1(h,c='#5d6440'){ball(h,c,.5,0,.63,-.03,1,.68,1.02);cyl(h,c,.515,.515,.05,0,.6,-.02,26);const n=mesh(new THREE.TorusGeometry(.47,.012,5,24),M('#3f4430'),0,.68,-.03,h);n.rotation.x=HP;for(const q of[-1,1])box(h,'#8a7a52',.025,.5,.04,q*.365,.3,.1,.005)},
 brodie(h,c='#6b6a48'){ball(h,c,.4,0,.62,0,1,.6,1);cyl(h,c,.62,.66,.04,0,.6,0,28)},
 bowler(h,c='#2a2830'){ball(h,c,.4,0,.68,-.02,1,.85,1);cyl(h,c,.56,.56,.045,0,.62,0,26);cyl(h,'#15141a',.405,.405,.08,0,.68,-.02,24)},
 top(h,c='#22212a',b='#7c2430'){cyl(h,c,.54,.54,.05,0,.64,0,26);cyl(h,c,.4,.37,.56,0,.93,0,26);cyl(h,b,.385,.385,.09,0,.72,0,26)},
 fedora(h,c='#5a5248',b='#2a2620'){cyl(h,c,.58,.6,.045,0,.63,0,26);box(h,c,.68,.3,.62,0,.78,0,.12);box(h,b,.7,.08,.64,0,.68,0,.03)},
 beret(h,c='#26262e'){const b=ball(h,c,.48,.06,.68,-.04,1,.36,1);b.rotation.z=-.12;cyl(h,c,.02,.02,.1,.08,.87,-.04,8)},
 beretM(h,c='#4a5238'){const b=ball(h,c,.46,.08,.68,-.04,1,.34,1);b.rotation.z=-.22;cyl(h,'#2c2a22',.39,.39,.07,0,.58,-.02,24);ball(h,'#d8d8d8',.05,-.14,.68,.38,1,1,.4)},
 flat(h,c='#7a6a52'){const b=ball(h,c,.46,0,.66,-.02,1,.38,1.08);const p=box(h,c,.56,.05,.24,0,.6,.4,.03);p.rotation.x=.2},
 garrison(h,c='#6a6a44'){const b=box(h,c,.3,.26,.74,0,.76,0,.08);box(h,c,.4,.14,.78,0,.68,0,.05)},
 crown(h){cyl(h,MET('#f0c040',.3,.5),.42,.4,.18,0,.72,0,24);for(let i=0;i<8;i++){const a=i/8*6.283;const c=mesh(new THREE.ConeGeometry(.08,.2,6),MET('#f0c040',.3,.5),Math.sin(a)*.38,.89,Math.cos(a)*.38,h);ball(h,i%2?'#d8304a':'#3a6ad0',.04,Math.sin(a)*.43,.73,Math.cos(a)*.43)}},
 hard(h,c='#f2b827'){ball(h,c,.44,0,.6,0,1,.75,1.04);cyl(h,c,.48,.48,.04,0,.6,.0,24);box(h,c,.5,.04,.2,0,.6,.46,.02);box(h,c,.09,.04,.8,0,.92,0,.015)},
 lamp(h,c='#f2b827'){hats.hard(h,c);ball(h,LIT('#fff6c8',2.2,'#ffe89a'),.08,0,.72,.45,1,1,.5)},
 soviet(h,c='#5b6a4a'){cyl(h,c,.62,.44,.17,0,.8,-.04,28);cyl(h,'#b02a2a',.44,.43,.13,0,.66,-.02,24);const b=box(h,'#17171a',.6,.045,.26,0,.6,.42,.03);b.rotation.x=.3;ball(h,'#e0b440',.055,0,.68,.43,1,1,.5)},
 ushanka(h,c='#5a4a3e'){box(h,c,.82,.34,.76,0,.7,-.02,.13);box(h,'#6e5c4e',.84,.22,.12,0,.68,.36,.05);for(const q of[-1,1])box(h,c,.14,.36,.36,q*.4,.42,-.04,.06)},
 boater(h,c='#e8d49a',b='#b03a3a'){cyl(h,c,.6,.6,.045,0,.63,0,28);cyl(h,c,.39,.39,.22,0,.75,0,26);cyl(h,b,.4,.4,.08,0,.69,0,26)},
 noble(h,c='#6a2436',f='#e8dcc4'){cyl(h,c,.52,.46,.24,0,.72,-.02,22);cyl(h,f,.5,.5,.14,0,.6,-.02,22)},
 ranger(h,c='#d8b878',b='#5a3a22'){cyl(h,c,.56,.58,.05,0,.7,0,28);cyl(h,b,.405,.405,.08,0,.76,0,22);cyl(h,c,.34,.4,.26,0,.86,0,22)},
 wide(h,c='#5a3a5a',b='#e8b0c0'){cyl(h,c,.74,.78,.05,0,.68,0,28);cyl(h,c,.38,.42,.2,0,.8,0,22);ball(h,b,.13,.3,.84,.24);ball(h,'#fff',.1,.16,.86,.32)},
 beanie(h,c='#c8303a',b='#f4f0e4'){ball(h,c,.44,0,.62,-.02,1,.85,1);cyl(h,b,.47,.47,.15,0,.6,-.02,24);ball(h,b,.12,0,1.0,-.02)},
 cap(h,c='#2a5aa8'){ball(h,c,.43,0,.62,-.02,1,.72,1);box(h,c,.56,.05,.4,0,.62,.44,.03)},
 band(h,c='#e8e2d2'){box(h,c,.76,.1,.66,0,.52,-.01,.03)}};
/* ---- hair ---- */
export const hairs={
 short(h,c){box(h,c,.76,.24,.66,0,.58,-.04,.1);box(h,c,.76,.42,.2,0,.4,-.26,.08);for(const s of[-1,1])box(h,c,.08,.26,.36,s*.36,.46,-.08,.03);for(let i=0;i<4;i++){const b=box(h,c,.2,.13,.1,-.24+i*.16,.6,.28,.04);b.rotation.z=(i-1.5)*.12}},
 under(h,c){box(h,c,.74,.34,.22,0,.36,-.25,.08);for(const s of[-1,1])box(h,c,.07,.28,.34,s*.355,.42,-.08,.03)},
 slick(h,c){box(h,c,.76,.2,.68,0,.6,-.03,.1);box(h,c,.76,.42,.2,0,.4,-.26,.08);for(const s of[-1,1])box(h,c,.08,.3,.34,s*.36,.46,-.08,.03);const b=box(h,c,.5,.1,.2,.08,.66,.2,.05);b.rotation.z=-.1},
 bald(h,c){box(h,c,.76,.26,.2,0,.3,-.26,.07);for(const s of[-1,1])box(h,c,.08,.22,.3,s*.36,.34,-.12,.03)},
 bun(h,c){box(h,c,.8,.26,.7,0,.62,-.03,.12);box(h,c,.78,.54,.22,0,.38,-.28,.1);for(const s of[-1,1])box(h,c,.11,.4,.44,s*.37,.42,-.06,.05);ball(h,c,.2,0,.62,-.44)},
 long(h,c){box(h,c,.82,.28,.72,0,.62,-.03,.12);box(h,c,.82,.95,.24,0,.18,-.28,.1);for(const s of[-1,1])box(h,c,.13,.9,.46,s*.38,.18,-.06,.06)},
 bowl(h,c){box(h,c,.82,.34,.74,0,.56,-.03,.14);box(h,c,.8,.4,.24,0,.36,-.28,.1);for(const s of[-1,1])box(h,c,.1,.36,.5,s*.4,.38,-.06,.05)},
 none(){}};
/* ---- people ---- */
const pOpt=o=>({skin:o.sk??'#f0c09a',top:o.top??'#5a6a8a',pants:o.pants??'#3a3f4c',shoes:o.shoes??'#2a2220',sole:o.sole??'#15110f',bare:o.bare,scale:o.s??1,noface:o.noface,shorts:o.shorts,
 face:{browCol:o.hc??'#3a2616',browW:o.st?14:12,iris:o.iris??'#4a3a2c',mouthY:o.st?300:undefined,wrinkle:o.wr,lashes:o.la,...o.face},
 dressTorso:t=>{if(o.coat){box(t,o.coat,.88,.5,.56,0,-.14,0,.07)}if(o.skirt)box(t,o.skirt,.92,.74,.62,0,-.25,0,.1);if(o.vest){for(const s of[-1,1])box(t,o.vest,.27,.66,.05,s*.23,.38,.225,.02);box(t,o.vest,.8,.5,.05,0,.38,-.225,.02)}
  if(o.shirt){box(t,o.shirt,.26,.62,.03,0,.42,.222,.01);for(const s of[-1,1]){const l=box(t,o.lap??o.top,.14,.5,.045,s*.16,.46,.235,.01);l.rotation.z=s*.22}}if(o.tie)box(t,o.tie,.1,.46,.03,0,.42,.24,.02);if(o.bow){for(const s of[-1,1]){const b=box(t,o.bow,.12,.1,.05,s*.07,.66,.25,.02);b.rotation.z=s*.2}}
  if(o.belt){box(t,o.belt,.84,.1,.5,0,.06,0,.02);box(t,'#d9b64a',.12,.09,.03,0,.06,.26,.01)}if(o.strap){const b=box(t,o.strap,.09,.88,.02,0,.38,.232,.005);b.rotation.z=.72}if(o.btn)for(const y of[.6,.44,.28,.12])ball(t,o.btn,.03,0,y,.235,1,1,.5);if(o.pock)for(const x of[-.2,.2])box(t,o.pock,.2,.18,.03,x,.48,.23,.02);if(o.collar)box(t,o.collar,.5,.12,.44,0,.7,0,.04);if(o.apron)box(t,o.apron,.58,.86,.05,0,-.06,.3,.03);
  if(o.scarf){box(t,o.scarf,.56,.16,.48,0,.72,.01,.06);const b=box(t,o.scarf,.16,.4,.06,.14,.5,.25,.03)}if(o.sus)for(const s of[-1,1])box(t,o.sus,.07,.76,.02,s*.2,.36,.225,.005);if(o.num){const p=plane(t,new THREE.MeshStandardMaterial({map:canvasTex(128,128,g=>{g.fillStyle='#fff';g.fillRect(0,0,128,128);g.fillStyle='#1c1c24';g.font='800 92px Baloo';g.textAlign='center';g.textBaseline='middle';g.fillText(o.num,64,70)}),roughness:.8}),.4,.36,0,.38,.226)}if(o.eps)for(const s of[-1,1])box(t,o.eps,.2,.05,.3,s*.36,.735,0,.02);o.torso?.(t)},
 hair:(h,c)=>{hairs[o.hair??(o.hat?'under':'short')](h,o.hc??'#3a2616');if(o.st)for(const s of[-1,1]){const m=ball(h,o.hc??'#3a2616',.12,s*.095,.19,.33,1.25,.5,.45);m.rotation.z=-s*(o.st===2?-.35:.22)}if(o.beard){box(h,o.hc,.62,.34,.2,0,-.03,.28,.09);for(const s of[-1,1])box(h,o.hc,.1,.42,.3,s*.36,.14,.1,.05)}if(o.glasses){for(const s of[-1,1])mesh(new THREE.TorusGeometry(.12,.018,8,22),M('#2a2220'),s*.13,.37,.33,h);box(h,'#2a2220',.06,.02,.02,0,.38,.34,.005)}
  if(o.hat){const[t,...a]=[].concat(o.hat);const g=grp(h);hats[t](g,...a);if(c){c.hat=g;c.bare=grp(h);box(c.bare,o.hc??'#3a2616',.76,.24,.66,0,.6,-.04,.1);for(let i=0;i<4;i++)box(c.bare,o.hc??'#3a2616',.2,.13,.1,-.24+i*.16,.6,.28,.04);c.bare.visible=false}}o.head?.(h,c)}});
export const hatOff=(c,v=true)=>{c.hat.visible=!v;c.bare.visible=v;return c};
export const person=o=>new Char(scene,pOpt(o));
/* crowd of simple people: list of looks, n each */
export function crowdOf(list,n){setSeg(1);const P=list.map(o=>charParts(new Char(scene,pOpt({...o,noface:1}))));setSeg(3);const cs=P.map(p=>new Crowd(p,n)),k=list.length;
 return{cs,/* fn(i)->{p,ry,s,rot,body}|null */set(N,fn){const c=Array(k).fill(0);for(let i=0;i<N;i++){const a=i%k;if(c[a]>=n)continue;const q=fn(i);if(!q)continue;cs[a].set(c[a]++,q)}cs.forEach((q,a)=>{q.count(c[a]);q.done()})}}}
export const walkRot=(ph,a=.6)=>{const s=Math.sin(ph);return{lL:[s*a,0,0],lR:[-s*a,0,0],aL:[-s*a*.8,0,.07],aR:[s*a*.8,0,-.07]}};
export const cheer=(T,s)=>({aL:[-2.6+Math.sin(T*11+s)*.3,0,.35],aR:[-2.6-Math.sin(T*11+s)*.3,0,-.35]});
/* ---- water ---- */
const SU={t:{value:0},amp:{value:.12},vor:{value:new THREE.Vector4(0,0,8,0)},cut:{value:0}};
const seaM=new THREE.MeshStandardMaterial({color:'#1f6f9a',roughness:.16,metalness:.1,envMapIntensity:2});
seaM.onBeforeCompile=sh=>{patch(sh,0);Object.assign(sh.uniforms,{st:SU.t,amp:SU.amp,vor:SU.vor});const f=`uniform float st,amp;uniform vec4 vor;
 float VR(vec2 p){return length(p-vor.xy);}
 vec2 TW(vec2 p){if(vor.w<=0.)return p;vec2 d=p-vor.xy;float r=length(d);float a=st*2.2/(1.+r*.22)*min(1.,vor.w);float c=cos(a),s=sin(a);return vor.xy+mat2(c,-s,s,c)*d;}
 float H(vec2 p){return sin(p.x*.35+st*1.1)*.9+sin(p.y*.5-st*1.3+p.x*.2)*.7+sin(p.x*.9+p.y*.7+st*1.9)*.35+sin(p.y*1.6-p.x*.8-st*2.4)*.2;}
 float R(vec2 p){return sin(p.x*2.7+p.y*1.3+st*3.1)*.09+sin(p.y*4.1-p.x*2.2-st*3.7)*.06+sin(p.x*6.3+p.y*5.1+st*5.)*.03;}
 float SP(vec2 p){vec2 d=p-vor.xy;float r=length(d);return sin(atan(d.y,d.x)*3.+log(r+.4)*7.+st*5.);}
 float VH(vec2 p){if(vor.w<=0.)return 0.;float r=VR(p)/vor.z;return -vor.w/(1.+r*r*2.2+r*r*r*.8)+SP(p)*.16*min(1.,vor.w*.3)*exp(-r*.9);}`;
 sh.vertexShader=sh.vertexShader.replace('#include <common>',f+'\n#include <common>').replace('#include <begin_vertex>','#include <begin_vertex>\n vec4 q0=modelMatrix*vec4(position,1.);transformed.y+=H(q0.xz)*amp+VH(q0.xz);');
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>',f+'\n#include <common>').replace('#include <normal_fragment_begin>',`#include <normal_fragment_begin>
 {vec2 p=vWP.xz;float e=.05;float dk=1./(1.+distance(cameraPosition,vWP)*.045);float a=amp*7.;
 #define G(q) (H(q)*amp+VH(q)+R(TW(q))*a*dk*.45)
 float h0=G(p);vec3 nn=normalize(vec3(-(G(p+vec2(e,0.))-h0)/e,1.,-(G(p+vec2(0.,e))-h0)/e));normal=normalize((viewMatrix*vec4(nn,0.)).xyz);}`).replace('#include <color_fragment>',`#include <color_fragment>
 float cr=smoothstep(.9,1.9,H(vWP.xz)+R(vWP.xz)*4.);diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*1.6+vec3(.02,.09,.1),cr*.7);
 if(vor.w>0.){float r=VR(vWP.xz)/vor.z;float k=min(1.,vor.w*.35);float sp=smoothstep(.55,.95,SP(vWP.xz)+R(TW(vWP.xz))*3.);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.82,.9,.88),sp*k*smoothstep(3.4,.5,r)*.75);diffuseColor.rgb*=mix(1.,smoothstep(-.1,.75,r),k*.85);}`)};
const sg=new THREE.PlaneGeometry(300,300,220,220);sg.rotateX(-HP);export const sea=new THREE.Mesh(sg,seaM);sea.receiveShadow=true;sea.frustumCulled=false;sea.visible=false;scene.add(sea);
export const seaAt=(T,amp=.12,c='#1f6f9a',y=0,vor=[0,0,8,0])=>{sea.visible=true;SU.t.value=T;SU.amp.value=amp;seaM.color.set(c);sea.position.set(0,y,0);SU.vor.value.set(...vor)};
export const vorH=(x,z,[a,b,R,D])=>{const r=Math.hypot(x-a,z-b)/R;return -D/(1+r*r*2.2+r*r*r*.8)};
/* ---- scenery ---- */
export const sign=(p,txt,w,h,x,y,z,o={})=>{const k=o.k??180,W=Math.round(w*k),H=Math.round(h*k);const L=[].concat(txt);const t=canvasTex(W,H,g=>{if(o.bg!==null){g.fillStyle=o.bg??'#f4ead0';g.fillRect(0,0,W,H)}g.fillStyle=o.c??'#2a2220';g.textAlign='center';g.textBaseline='middle';const s0=o.fs?o.fs*k:H/L.length*.72;L.forEach((q,i)=>{let s=s0;g.font=`800 ${s}px ${o.font??'Baloo'}`;const m=g.measureText(q).width;if(m>W*.9){s*=W*.9/m;g.font=`800 ${s}px ${o.font??'Baloo'}`}g.fillText(q,W/2,H*(i+.5)/L.length+s*.06)});o.draw?.(g,W,H)});
 const m=plane(p,new THREE.MeshStandardMaterial({map:t,roughness:o.r??.85,transparent:o.bg===null,...(o.em?{emissive:'#fff',emissiveMap:t,emissiveIntensity:o.em}:{})}),w,h,x,y,z);m.castShadow=false;m.userData.live=1;return m};
export const art=(p,w,h,x,y,z,draw,o={})=>{const k=o.k??180;const t=canvasTex(Math.round(w*k),Math.round(h*k),draw);const m=plane(p,new THREE.MeshStandardMaterial({map:t,roughness:.85,transparent:!!o.a,...(o.em?{emissive:'#fff',emissiveMap:t,emissiveIntensity:o.em}:{})}),w,h,x,y,z);m.castShadow=false;m.userData.live=1;return m};
export const planks=(cs,rep,seam='rgba(50,28,12,.5)')=>canvasTex(256,256,(g,w,h)=>{for(let i=0;i<8;i++){g.fillStyle=cs[i%cs.length];g.fillRect(i*32,0,32,h);g.fillStyle='rgba(255,255,255,.05)';for(let k=0;k<6;k++)g.fillRect(i*32+hash(i*9+k)*28,0,1.5,h);g.fillStyle=seam;g.fillRect(i*32,0,2.5,h);g.fillRect(i*32,hash(i)*h,32,2.5)}},{rep});
export const bricks=(a,b,rep)=>canvasTex(256,256,(g,w,h)=>{g.fillStyle=b;g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=-1;x<5;x++){g.fillStyle=a;g.fillRect((x+(y%2)*.5)*56+2,y*32+2,52,28);g.fillStyle=`rgba(${hash(x*3+y*11)>.5?'255,240,220':'0,0,0'},${hash(x+y*7)*.16})`;g.fillRect((x+(y%2)*.5)*56+2,y*32+2,52,28)}},{rep});
export const tree=(p,x,z,s=1,c=['#5f8a3f','#7a9a48','#4f7a38'],y=0)=>{const g=grp(p,x,y,z,hash(x*3+z)*6);g.scale.setScalar(s);cyl(g,'#6b4a2e',.13,.22,1.7,0,.8,0,8);for(let i=0;i<6;i++)ball(g,c[i%c.length],.75+hash(i+x)*.35,(hash(i+x)-.5)*1.5,2.2+hash(i+.4+z)*1.0,(hash(i+.8+x)-.5)*1.3,1,.9,1);return g};
export const pine=(p,x,z,s=1,c='#2f5a3c',snow)=>{const g=grp(p,x,0,z);g.scale.setScalar(s);cyl(g,'#5a3a24',.08,.12,.6,0,.25,0,8);for(let i=0;i<4;i++){mesh(new THREE.ConeGeometry(.75-i*.16,.75,9),M(c),0,.7+i*.42,0,g);if(snow)mesh(new THREE.ConeGeometry(.5-i*.11,.36,9),M('#f4f8ff'),0,.93+i*.42,0,g)}return g};
export const crate=(p,w,h,d,x,y,z,c='#a9793f',r=0)=>{const g=grp(p,x,y,z,r);box(g,c,w,h,d,0,h/2,0,.02);const e='#7d5528';for(const s of[-1,1])for(const f of[-1,1]){box(g,e,.09,h+.02,.05,s*(w/2-.05),h/2,f*(d/2),.01);box(g,e,w+.02,.09,.05,0,h/2+f*(h/2-.05),s*(d/2),.01)}return g};
export const barrel=(p,x,z,r=.42,c='#8a5a34',y=0)=>{cyl(p,c,r,r*.88,r*2.2,x,y+r*1.1,z,18);for(const q of[.4,1.1,1.8])cyl(p,'#4a3a30',r*1.03,r*1.03,.07,x,y+r*q,z,18)};
export const table=(p,w,d,h,x,z,c='#7a4e2c',y=0)=>{const g=grp(p,x,y,z);box(g,c,w,.12,d,0,h,0,.03);for(const a of[-1,1])for(const b of[-1,1])box(g,c,.13,h,.13,a*(w/2-.14),h/2,b*(d/2-.14),.02);return g};
export const chair=(p,x,z,ry,c='#6b4226',y=0)=>{const g=grp(p,x,y,z,ry);box(g,c,.8,.1,.7,0,.55,0,.03);box(g,c,.8,.9,.1,0,1.05,-.32,.04);for(const a of[-1,1])for(const b of[-1,1])box(g,c,.1,.55,.1,a*.33,.27,b*.28,.02);return g};
export const room=(o)=>{const g=grp(scene);const w=o.w??14,h=o.h??7,d=o.d??9,z=o.z??-3.4;floor(g,o.fm??M('#fff',{map:planks(o.fc??['#8a5f3e','#956846','#805638'],[w/3,d/3])}),w*2,d*2,0,0,z+d);box(g,o.wm??o.wall??'#a07850',w*2,h,.3,0,h/2,z-.15,.01);if(o.wains){box(g,o.wains,w*2,o.wh??1.5,.1,0,(o.wh??1.5)/2,z+.05,.01);box(g,o.trim??o.wains,w*2,.12,.18,0,o.wh??1.5,z+.06,.02)}if(o.trim){box(g,o.trim,w*2,.22,.24,0,.1,z+.08,.02);box(g,o.trim,w*2,.3,.36,0,h-.2,z+.12,.03)}return g};
export const winA=(p,w,h,x,y,z,c='#6a4a30',g=LIT('#cfe8ff',.7,'#a8d0f8'),nx=2,ny=3)=>{box(p,c,w+.26,h+.26,.18,x,y,z,.03);box(p,g,w,h,.2,x,y,z+.01,.01);for(let i=1;i<nx;i++)box(p,c,.05,h,.24,x-w/2+w*i/nx,y,z+.01,.005);for(let i=1;i<ny;i++)box(p,c,w,.05,.24,x,y-h/2+h*i/ny,z+.01,.005)};
export const show=(o,x,y,z,rx=0,ry=0,rz=0)=>{o.visible=true;o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.updateMatrixWorld(true);return o};
/* put prop between / in a character's hands */
export const inHand=(o,c,k,dx=0,dy=0,dz=0,ry)=>{const h=c.hand(k);o.visible=true;const a=c.root.rotation.y;o.position.set(h.x+Math.cos(a)*dx+Math.sin(a)*dz,h.y+dy,h.z-Math.sin(a)*dx+Math.cos(a)*dz);o.rotation.set(0,ry??a,0);o.updateMatrixWorld(true);return o};
/* both hands hold a point in front of the chest */
export const carry=(o,c,y=.18,z=.62,w=.3)=>{c.root.updateMatrixWorld(true);const p=c.torso.localToWorld(V(0,y,z));o.visible=true;o.position.copy(p);o.rotation.set(0,c.root.rotation.y,0);o.updateMatrixWorld(true);c.reach('L',o.localToWorld(V(w,0,-.05))).reach('R',o.localToWorld(V(-w,0,-.05)));return o};
export const F_=(S,W)=>(id,n)=>n==null?S(id)-.08:W(id,n)-.06;
export const pop=(t,k,d=.22)=>{const x=clamp((t-k)/d);return x<=0?0:x>=1?1:x+Math.sin(x*Math.PI)*.35};
export const car1900=(c='#8c2430',c2='#e0b450')=>{const g=grp(scene);box(g,c,1.5,.5,3.0,0,.85,0,.1);box(g,c,1.3,.55,.9,0,1.15,1.2,.12);box(g,'#3a2a20',1.5,.14,3.2,0,.58,0,.03);for(const z of[-.25,-1.2]){box(g,'#5a2a20',1.3,.2,.6,0,1.18,z,.08);box(g,'#5a2a20',1.3,.62,.16,0,1.5,z-.32,.07)}for(const s of[-1,1]){const l=cyl(g,MET(c2),.15,.13,.2,s*.55,1.3,1.72,16);l.rotation.x=HP;ball(g,LIT('#fff4cf',.6,'#ffe08a'),.12,s*.55,1.3,1.82,1,1,.4)}g.wh=[];for(const s of[-1,1])for(const z of[1.15,-1.1]){const w=grp(g,s*.86,.5,z);const t=mesh(new THREE.TorusGeometry(.44,.075,10,28),M('#26231f'),0,0,0,w);t.rotation.y=HP;for(let i=0;i<5;i++){const b=box(w,c2,.05,.84,.05,0,0,0,.01);b.rotation.x=i*Math.PI/5}g.wh.push(w);const f=box(g,'#2a2220',.3,.05,1.1,s*.86,1.02,z,.03)}const st=grp(g,.32,1.45,.45);st.rotation.x=-.7;const r=mesh(new THREE.TorusGeometry(.24,.03,8,24),M('#2a2220'),0,0,0,st);r.rotation.x=HP;cyl(st,'#2a2220',.025,.025,.5,0,-.24,0,8);g.visible=false;return g};
