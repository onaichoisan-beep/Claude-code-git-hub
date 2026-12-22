import {THREE,V,U,M,mesh,rbox,box,ball,cyl,grp,canvasTex,speck,stripes,Char,bake,hash,clamp,lerp,ss} from './engine.js';
export const scene=new THREE.Scene();scene.fog=new THREE.Fog('#fff',10,100);
/* sky */
const SK={top:{value:new THREE.Color()},bot:{value:new THREE.Color()},cloud:{value:new THREE.Color()},stars:{value:0},split:{value:1},t:{value:0},sun:{value:V(.4,.3,-1)},sunC:{value:new THREE.Color()}};
export const sky=new THREE.Mesh(new THREE.SphereGeometry(140,32,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:SK,
 vertexShader:`varying vec3 d;varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;d=w-cameraPosition;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
 fragmentShader:`varying vec3 d;uniform vec3 top,bot,cloud,sun,sunC;uniform float stars,split,t;
 float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
 float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
 float fb(vec2 p){float a=0.,b=.5;for(int i=0;i<5;i++){a+=b*n(p);p=p*2.03+7.1;b*=.5;}return a;}
 void main(){vec3 r=normalize(d);float e=max(r.y,0.);vec3 c=mix(bot,top,pow(smoothstep(0.,.75,e),.7));
  float sd=max(dot(r,normalize(sun)),0.);c+=sunC*(pow(sd,14.)*.45+pow(sd,350.)*1.4);
  float hy=(16.-cameraPosition.y)/max(r.y,.015);vec2 q=cameraPosition.xz+r.xz*hy;
  float f=fb(q*.055+vec2(t*.01,0.));float puff=smoothstep(.52,.72,f)*smoothstep(.02,.16,r.y);
  c=mix(c,cloud,puff*.75*(1.-stars*.8));
  if(stars>0.){vec2 g=vec2(atan(r.x,r.z)*46.,r.y*62.);vec2 id=floor(g);float s=step(.93,h(id));vec2 o=fract(g)-.5;c+=stars*s*smoothstep(.13,.0,length(o))*(.5+.5*h(id+3.));}
  float edge=q.x+ (fb(q*.12)-.5)*5.; float side=split*smoothstep(1.2,-1.6,edge); 
  float hz=smoothstep(-.02,.10,r.y); side=mix(split*smoothstep(.05,-.05,r.x),side,hz);
  vec3 st=mix(vec3(.24,.30,.39),vec3(.42,.50,.60),fb(q*.09+3.))*mix(1.,.45,stars); st=mix(vec3(.46,.54,.64)*mix(1.,.4,stars),st,smoothstep(0.,.3,r.y));
  c=mix(c,st,side); gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
 }`}));sky.renderOrder=-10;sky.frustumCulled=false;scene.add(sky);
/* lights */
export const hemi=new THREE.HemisphereLight('#fff','#888',1);scene.add(hemi);
export const sun=new THREE.DirectionalLight('#fff',3);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;scene.add(sun,sun.target);
export const rimL=new THREE.DirectionalLight('#bcd4ff',.5);scene.add(rimL,rimL.target);
export const lamp=new THREE.PointLight('#ffc070',0,14,1.4);scene.add(lamp);
const MOOD={
 eve:{top:'#5e9bdc',bot:'#ffc98a',cloud:'#fff0dc',sun:'#ffcf8c',si:3.6,hs:'#cfe2ff',hg:'#c9a07a',hi:1.25,dir:[9,9,7],fog:'#ffdcae',rf:'#6f8299',stars:0},
 day:{top:'#3f97ee',bot:'#c4e8ff',cloud:'#ffffff',sun:'#fff3d6',si:3.5,hs:'#dceeff',hg:'#a8b890',hi:1.35,dir:[7,12,8],fog:'#d8efff',rf:'#74879c',stars:0},
 dusk:{top:'#3b3f86',bot:'#ff9a72',cloud:'#ffb6a0',sun:'#ff9d62',si:2.5,hs:'#a9a6e8',hg:'#8c5f6a',hi:1.0,dir:[10,5.5,6],fog:'#ef9f86',rf:'#4e5a78',stars:.15},
 night:{top:'#0c1640',bot:'#2c3f7c',cloud:'#3b4a80',sun:'#9db8ff',si:1.25,hs:'#5a74c8',hg:'#26305a',hi:.85,dir:[6,11,7],fog:'#28386e',rf:'#1d2948',stars:1},
};
export function mood(n,focus=V(0,0,0),o={}){const m={...MOOD[n],...o};SK.top.value.set(m.top);SK.bot.value.set(m.bot);SK.cloud.value.set(m.cloud);SK.stars.value=m.stars;SK.sunC.value.set(m.sun).multiplyScalar(n==='night'?.15:.55);SK.sun.value.set(m.skySun?.[0]??5,m.skySun?.[1]??2.6,m.skySun?.[2]??-9);
 sun.color.set(m.sun);sun.intensity=m.si;hemi.color.set(m.hs);hemi.groundColor.set(m.hg);hemi.intensity=m.hi;U.uDryFog.value.set(m.fog);U.uRainFog.value.set(m.rf);
 const r=m.range??11;sun.target.position.copy(focus);sun.position.copy(focus).add(V(...m.dir).normalize().multiplyScalar(40));Object.assign(sun.shadow.camera,{left:-r,right:r,top:r,bottom:-r,near:5,far:80});sun.shadow.camera.updateProjectionMatrix();
 rimL.position.copy(focus).add(V(-6,5,-9));rimL.target.position.copy(focus);rimL.intensity=n==='night'?.7:.5;lamp.intensity=0;lamp.color.set('#ffe9cf');
 for(const w of winM)w.emissiveIntensity=n==='night'?1.5:n==='dusk'?.9:.12;lampM.emissiveIntensity=n==='night'?3:n==='dusk'?1.6:.1;}
const winM=[];const winMat=c=>{const m=M(c,{emissive:'#ffb54d',emissiveIntensity:.2,roughness:.2});if(!winM.includes(m))winM.push(m);return m};
const lampM=M('#fff2cc',{emissive:'#ffd27a',emissiveIntensity:.1});

/* ---------- street ---------- */
export const street=grp(scene);
const st=grp(street);
{const as=M('#fff',{map:speck('#6b6a70',.10,[6,44]),roughness:.8});const m=mesh(new THREE.PlaneGeometry(9,130),as,0,0,-40,st);m.rotation.x=-Math.PI/2;
 const gr=M('#fff',{map:speck('#7cb84e',.10,[14,44])});for(const q of[-1,1]){const g=mesh(new THREE.PlaneGeometry(60,130),gr,q*36,.02,-40,st);g.rotation.x=-Math.PI/2;
  for(let i=0;i<54;i++)box(st,'#cfc8bb',1.85,.18,2.34,q*5.4,.05,22-i*2.4,.03);
  box(st,'#b9b3a8',.18,.2,130,q*4.42,.06,-40,.04);
  // hills
  for(let i=0;i<9;i++)ball(st,i%2?'#6fae58':'#88bf62',14+hash(i+q)*9,q*(16+i*13),-6,-96-hash(i)*14,1.5,.95,1);
 }
 // the line: thick, repainted every year
 const yl=M('#ffc81f',{roughness:.6,emissive:'#7a4a00',emissiveIntensity:.35});for(const x of[-.11,.11]){const l=mesh(rbox(.15,.03,130,.01),yl,x,.012,-40,st);l.castShadow=false}
 for(let i=0;i<40;i++)box(st,yl,.05+hash(i)*.09,.026,.2+hash(i+.4)*.5,(hash(i+.7)>.5?1:-1)*(.2+hash(i+.9)*.03),.012,16-i*1.7,.01).castShadow=false;
}
const siding=c=>canvasTex(128,128,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);for(let i=0;i<8;i++){g.fillStyle='rgba(0,0,0,.16)';g.fillRect(0,i*16,w,2.5);g.fillStyle='rgba(255,255,255,.12)';g.fillRect(0,i*16+3,w,2)}},{rep:[1,1.6]});
const shingle=c=>canvasTex(128,128,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=-1;x<9;x++){g.fillStyle=`rgba(${hash(x*9+y)>.5?'255,255,255':'0,0,0'},${.05+.1*hash(x+y*7)})`;g.fillRect(x*16+(y%2)*8,y*16,15,15);g.fillStyle='rgba(0,0,0,.25)';g.fillRect(x*16+(y%2)*8,y*16+14,16,2)}},{rep:[.35,.5]});
export function house(p,x,z,q,o){ // q=+1 dry(faces -x), -1 rain(faces +x)
 const g=grp(p,x,0,z,q>0?-Math.PI/2:Math.PI/2);const W=o.w??6.6,D=5,H=o.h??3.3;const wall=M('#fff',{map:siding(o.wall)}),tr=M(o.trim??'#fffaf0');
 box(g,wall,W,H,D,0,H/2+.25,-D/2,.03);box(g,'#a79f95',W+.2,.35,D+.2,0,.17,-D/2,.03);
 const sh=new THREE.Shape();sh.moveTo(-W/2-.05,0);sh.lineTo(W/2+.05,0);sh.lineTo(0,2.3);const gb=mesh(new THREE.ExtrudeGeometry(sh,{depth:D,bevelEnabled:false}),wall,0,H+.25,-D,g);
 const rl=Math.hypot(W/2+.45,2.3*(W/2+.45)/(W/2)),an=Math.atan2(2.3,W/2);const rf=M('#fff',{map:shingle(o.roof)});
 for(const s of[-1,1]){const r=box(g,rf,rl,.2,D+.9,s*(W/4+.12),H+.25+1.1,-D/2,.03);r.rotation.z=-s*an;const f=box(g,tr,rl,.16,.1,s*(W/4+.12),H+.17+1.1,.42,.02);f.rotation.z=-s*an}
 box(g,'#a5563f',.7,1.6,.7,W*.26,H+2.2,-D*.6,.03);
 const win=(wx,wy,w=1.15,h=1.25)=>{box(g,tr,w+.24,h+.24,.12,wx,wy,.03,.02);box(g,winMat(o.dark?'#39434f':'#bfe0ef'),w,h,.1,wx,wy,.07,.01);box(g,tr,.07,h,.1,wx,wy,.11,.01);box(g,tr,w,.07,.1,wx,wy,.11,.01);box(g,tr,w+.4,.1,.26,wx,wy-h/2-.13,.12,.02);if(!o.dark){const fb=box(g,'#8a5a3a',w,.24,.28,wx,wy-h/2-.3,.2,.03);for(let i=0;i<6;i++)ball(g,['#ff6d6d','#ffd24d','#ff9ed2'][i%3],.095,wx-w/2+.12+i*(w-.24)/5,wy-h/2-.12+hash(i+wx)*.05,.24)}
   else{for(const s of[-1,1]){const b=box(g,'#8b7358',w+.5,.2,.06,wx,wy+s*.22,.16,.02);b.rotation.z=s*.24}}};
 win(-W*.3,1.85);win(W*.3,1.85);box(g,tr,.9,.9,.1,0,H+.95,.03,.4);box(g,winMat(o.dark?'#39434f':'#bfe0ef'),.68,.68,.1,0,H+.95,.06,.33);
 box(g,tr,1.36,2.3,.12,0,1.45,.03,.03);box(g,M(o.door,{roughness:.4}),1.1,2.1,.12,0,1.38,.07,.03);ball(g,M('#ffd35a',{roughness:.2,metalness:.6}),.06,.38,1.3,.17);
 for(const y of[0,1])box(g,M(o.door),.8,.72,.05,0,1.0+y*.88,.13,.04);
 box(g,'#c3b9ab',2.2,.26,1.1,0,.13,.55,.03);box(g,'#d2c9bb',2.6,.13,1.6,0,.06,.8,.03);
 const pr=box(g,rf,2.3,.12,1.3,0,2.85,.55,.03);pr.rotation.x=.16;for(const s of[-1,1])box(g,tr,.12,2.5,.12,s*1,1.45,1.02,.02);
 for(let i=0;i<(o.bare?0:7);i++){const xx=(i-3)*.95;if(Math.abs(xx)>1.3)ball(g,i%2?'#4d9147':'#5da552',.46,xx,.36,.45,1,.9,.8)}
 box(g,'#cfc8bb',1.2,.05,3,0,.03,2.6,.02);
 return g}
const HD={wall:'#f3e3bf',roof:'#3f8f8a',door:'#e8593b'},HB={wall:'#c9786a',roof:'#6a4b46',door:'#355e8c'},HW={wall:'#a9c3dc',roof:'#3f4f74',door:'#f0b93a'};
const oth=[{wall:'#f7c6a0',roof:'#7d5a8c',door:'#3b7a57'},{wall:'#cfe3b4',roof:'#a5563f',door:'#5c4a8c'},{wall:'#f2d06f',roof:'#4c6a8c',door:'#c0453b'},{wall:'#e6d5ea',roof:'#5b6f4f',door:'#2f6f8f'}];
house(st,8.4,0,1,HD);house(st,-8.4,0,-1,HW);house(st,-8.4,-9,-1,oth[0]);
[0,1,2,3,4].forEach(i=>{house(st,8.4,-18-i*9,1,oth[i%4]);house(st,-8.4,-18-i*9,-1,oth[(i+2)%4])});house(st,8.4,9,1,oth[1]);house(st,-8.4,9,-1,oth[3]);
export const bellHome=grp(street),bellEmpty=grp(street);house(bellHome,8.4,-9,1,HB);house(bellEmpty,8.4,-9,1,{...HB,wall:'#a08e86',roof:'#5b5250',door:'#6d6a66',trim:'#cbc3b8',dark:1,bare:1});
for(let i=0;i<40;i++)box(bellEmpty,i%2?'#8b9a4c':'#a3a058',.05,.4+hash(i)*.4,.05,6.7+hash(i+.2)*1.3,.25,-9+(hash(i+.5)-.5)*6,.02).rotation.z=(hash(i+.1)-.5)*.5;
function tree(x,z,s=1,c=['#4f9a48','#63ad50','#76bd5c']){const g=grp(st,x,0,z);g.scale.setScalar(s);cyl(g,'#7b5236',.16,.24,2.2,0,1.1,0,10);for(let i=0;i<9;i++)ball(g,c[i%3],.62+hash(i+x)*.35,(hash(i+z)-.5)*1.7,2.5+hash(i*2+x)*1.5,(hash(i*3+z)-.5)*1.7)}
for(let i=0;i<8;i++){tree(6.75,4.6-i*9,1+hash(i)*.2);tree(-6.75,4.6-i*9,1+hash(i+.5)*.2,['#3f7f5a','#4c8f63','#5b9c6b'])}
export const lampPos=[];for(let i=0;i<7;i++)for(const q of[-1,1]){const z=2.6-i*9;const g=grp(st,q*4.75,0,z);cyl(g,'#2e3644',.05,.08,3.1,0,1.55,0,10);box(g,'#2e3644',.34,.08,.34,0,3.52,0,.02);box(g,lampM,.24,.34,.24,0,3.3,0,.05);cyl(g,'#2e3644',.14,.18,.25,0,.15,0,10)}
for(const[q,c]of[[1,'#e8593b'],[-1,'#4f86c6']])for(const z of[1.9,-7,-16]){const g=grp(st,q*4.95,.1,z);box(g,'#8a6a4c',.1,.95,.1,0,.47,0,.01);box(g,c,.3,.3,.5,0,1.05,0,.1)}
for(const q of[-1,1])for(let i=0;i<26;i++){const z=4-i*.36-(i>9?1.6:0)-(i>18?2:0);box(st,'#fffdf6',.07,.72,.17,q*6.5,.4,z-1.6>-.8&&z-1.6<.9?z-60:z-1.6,.02)}
bake(st);bake(bellHome);bake(bellEmpty);
/* town clock on the line */
export const clock=grp(street,0,0,-7);cyl(clock,'#b9b3a8',.75,.85,.2,0,.1,0,24);cyl(clock,'#23303f',.09,.13,2.7,0,1.5,0,14);cyl(clock,'#23303f',.22,.3,.35,0,.35,0,14);box(clock,M('#2c3d52',{roughness:.35}),2.05,1.12,.5,0,3.3,0,.14);box(clock,'#ffc81f',2.15,.1,.56,0,3.9,0,.04);ball(clock,'#ffc81f',.12,0,4.05,0);
const flip=(txt)=>canvasTex(512,256,(g,w,h)=>{g.fillStyle='#10161f';g.fillRect(0,0,w,h);const D=(x,ch)=>{const gr=g.createLinearGradient(0,28,0,228);gr.addColorStop(0,'#394759');gr.addColorStop(.49,'#2a3645');gr.addColorStop(.5,'#202a36');gr.addColorStop(1,'#2d3947');g.fillStyle=gr;g.beginPath();g.roundRect(x,26,136,204,16);g.fill();g.fillStyle='#fff3d2';g.font='800 200px Baloo';g.textAlign='center';g.textBaseline='middle';g.fillText(ch,x+68,142);g.fillStyle='rgba(0,0,0,.6)';g.fillRect(x,126,136,5)};D(12,txt[0]);D(216,txt[1]);D(362,txt[2]);g.fillStyle='#ffc81f';for(const y of[92,164]){g.beginPath();g.arc(182,y,13,0,7);g.fill()}});
const TT={5:flip('605'),6:flip('606'),7:flip('607'),dusk:flip('742'),night:flip('940'),day:flip('815')};const T5=TT[5];
export const clockM=new THREE.MeshStandardMaterial({map:T5,emissiveMap:T5,emissive:'#ffffff',emissiveIntensity:.55,roughness:.4});
{const f=mesh(new THREE.PlaneGeometry(1.86,.93),clockM,0,3.3,.256,clock);f.castShadow=false}
export function setClock(t){const m=TT[t]??T5;clockM.map=m;clockM.emissiveMap=m}

/* puddles (rain side) */
export const pud=[];const pm=new THREE.MeshStandardMaterial({color:'#5d7994',roughness:.08,metalness:.35,transparent:true,opacity:.82});
[[-1.6,3.2,.95],[-3,.6,.8],[-.95,-.6,.55],[-2.4,-3.6,1.1],[-1.3,6.6,.9],[-3.4,5,.6],[-1.2,-6.2,.8]].forEach(([x,z,r],i)=>{const s=new THREE.Shape();for(let a=0;a<=28;a++){const an=a/28*Math.PI*2,rr=r*(1+.16*Math.sin(an*3+i)+.08*Math.sin(an*5+i*2));a?s.lineTo(Math.cos(an)*rr*1.15,Math.sin(an)*rr*.85):s.moveTo(Math.cos(an)*rr*1.15,Math.sin(an)*rr*.85)}const m=new THREE.Mesh(new THREE.ShapeGeometry(s),pm);m.rotation.x=-Math.PI/2;m.position.set(x,.012,z);m.receiveShadow=true;street.add(m);pud.push(m)});
/* env for reflections */
export function makeEnv(r){const s=new THREE.Scene();s.add(new THREE.Mesh(new THREE.SphereGeometry(10,24,16),new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){vec3 c=mix(vec3(.30,.32,.34),vec3(.75,.86,1.),smoothstep(-.1,.7,p.y));c+=vec3(2.6,2.2,1.6)*pow(max(dot(p,normalize(vec3(.6,.7,.4))),0.),30.);gl_FragColor=vec4(c,1.);}'})));const g=new THREE.PMREMGenerator(r);scene.environment=g.fromScene(s,.03).texture;scene.environmentIntensity=.35}

/* ---------- rain ---------- */
const RN=3400,RU={ph:{value:0},fz:{value:0},op:{value:1},cen:{value:V(0,0,0)},night:{value:0},uu:{value:new THREE.Vector4()}};
{const g=new THREE.InstancedBufferGeometry();const b=new THREE.SphereGeometry(1,8,6);g.index=b.index;g.attributes.position=b.attributes.position;g.attributes.normal=b.attributes.normal;const a=new Float32Array(RN*4);for(let i=0;i<RN;i++){a[i*4]=hash(i*1.3);a[i*4+1]=hash(i*2.7+.3);a[i*4+2]=hash(i*3.9+.6);a[i*4+3]=hash(i*5.1+.9)}g.setAttribute('s',new THREE.InstancedBufferAttribute(a,4));g.instanceCount=RN;
var rain=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:RU,vertexShader:`attribute vec4 s;uniform float ph,fz;uniform vec3 cen;uniform vec4 uu;varying vec3 n,v;varying float k;
 void main(){vec3 c;c.x=-.12-s.x*13.;float L=26.;c.z=cen.z-L*.5+mod(s.z*L-cen.z+L*.5,L)+0.;c.y=mod(s.y*9.-ph*(8.+3.*s.w),9.);
 float r=mix(.0085,.03+.022*s.w,fz);float l=mix(.26+.12*s.w,r*1.12,fz);vec3 p=position*vec3(r,l,r)+c;p.x-=(position.y*l)*.04*(1.-fz);
 k=smoothstep(mix(.75,1.9,fz),mix(1.8,3.3,fz),distance(cameraPosition,c)); if(uu.w>0.&&distance(c.xz,uu.xz)<uu.w&&c.y<uu.y+.2)k=0.;n=normal;v=normalize(cameraPosition-p);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:`uniform float fz,op,night;varying vec3 n,v;varying float k;void main(){float f=pow(clamp(1.-dot(normalize(n),v),0.001,1.),1.6);float h=pow(max(dot(normalize(n),normalize(vec3(.6,.75,.45)+v)),0.),24.);float a=mix(.36,.30+f*.55+h,fz)*op*k;vec3 c=mix(vec3(.80,.89,1.),mix(vec3(.55,.75,.95),vec3(.93,.98,1.),f)+h*1.4,fz);gl_FragColor=vec4(c*mix(1.,.72,night),a);
 #include <colorspace_fragment>
 }`}));rain.frustumCulled=false;rain.renderOrder=5;street.add(rain)}
const ring=new THREE.InstancedMesh(new THREE.RingGeometry(.82,1,20),new THREE.MeshBasicMaterial({color:'#dcecff',transparent:true,opacity:.5,depthWrite:false}),150);ring.frustumCulled=false;street.add(ring);
const splash=new THREE.InstancedMesh(new THREE.SphereGeometry(1,6,5),new THREE.MeshBasicMaterial({color:'#e4f1ff',transparent:true,opacity:.75}),220);splash.frustumCulled=false;street.add(splash);
const O=new THREE.Object3D();
export function setRain(ph,fz=0,o={}){RU.ph.value=ph;RU.fz.value=fz;RU.night.value=o.night??0;RU.op.value=o.op??1;o.umb?RU.uu.value.set(...o.umb):RU.uu.value.set(0,0,0,0);const c=o.cen??V(0,0,0);RU.cen.value.copy(c);
 for(let i=0;i<150;i++){const p=(ph*1.5+hash(i))%1,cy=Math.floor(ph*1.5+hash(i));const x=-.25-hash(i*3+cy)*6,z=c.z+(hash(i*7+cy)-.5)*14;O.position.set(x,Math.abs(x)>4.5?.17:.02,z);O.rotation.set(-Math.PI/2,0,0);O.scale.setScalar((.03+p*.15)*(p<.95?1:0)*(1-fz)+1e-5);O.updateMatrix();ring.setMatrixAt(i,O.matrix);}
 ring.material.opacity=.42;ring.instanceMatrix.needsUpdate=true;
 for(let i=0;i<220;i++){const pr=(ph*3.2+hash(i+.5)),p=pr%1,cy=Math.floor(pr);const k=Math.floor(i/2);const x=-.25-hash(k*3.1+cy)*6,z=c.z+(hash(k*7.7+cy)-.5)*14,d=(i%2?1:-1);O.position.set(x+d*p*.1,(Math.abs(x)>4.5?.17:.02)+Math.sin(p*3.14)*.12,z+(hash(i)-.5)*.1);O.rotation.set(0,0,0);O.scale.setScalar(.011*(1-fz)+1e-5);O.updateMatrix();splash.setMatrixAt(i,O.matrix)}splash.instanceMatrix.needsUpdate=true}
/* burst splash for puddle jump */
const burst=new THREE.InstancedMesh(new THREE.SphereGeometry(1,8,6),new THREE.MeshPhysicalMaterial({color:'#cfe6ff',roughness:.05,transparent:true,opacity:.85}),70);burst.frustumCulled=false;scene.add(burst);
export function setBurst(p,t){burst.visible=t>=0&&t<.9;if(!burst.visible)return;for(let i=0;i<70;i++){const a=hash(i)*6.28,s=.8+hash(i+.3)*2,vy=2+hash(i+.6)*2.8;O.position.set(p.x+Math.cos(a)*s*t,p.y+vy*t-5.5*t*t,p.z+Math.sin(a)*s*t);O.scale.setScalar(O.position.y<0?1e-5:(.022+.035*hash(i+.8))*(1-t*.5));O.rotation.set(0,0,0);O.updateMatrix();burst.setMatrixAt(i,O.matrix)}burst.instanceMatrix.needsUpdate=true}
/* drops as objects */
const dropM=new THREE.MeshPhysicalMaterial({color:'#a9d6ff',roughness:.02,metalness:.1,transparent:true,opacity:.74,emissive:'#5fa8e8',emissiveIntensity:.2,envMapIntensity:3});
export const drop=new THREE.Mesh(new THREE.SphereGeometry(.05,20,16),dropM);scene.add(drop);
const HN=54;export const heart=new THREE.InstancedMesh(new THREE.SphereGeometry(1,14,10),dropM,HN);heart.frustumCulled=false;scene.add(heart);
export function setHeart(c,u,s=1,T=0){heart.visible=true;for(let i=0;i<HN;i++){const a=i/HN*Math.PI*2;const hx=16*Math.sin(a)**3/17,hy=(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/17;const e=ss(hash(i)*.45,hash(i)*.45+.55,u);
 O.position.set(c.x+lerp((hash(i+.2)-.5)*2.2,0,e)+hx*0,c.y+lerp((hash(i+.4)-.5)*2.6,hy*s,e)+Math.sin(T*2+i)*.006,c.z+lerp((hash(i+.7)-.5)*2.6,hx*s,e));O.scale.setScalar((.04+.018*hash(i+.1))*(.8+.2*s));O.rotation.set(0,0,0);O.updateMatrix();heart.setMatrixAt(i,O.matrix)}heart.instanceMatrix.needsUpdate=true}

/* ---------- props ---------- */
export function umbrella(c='#e02b34'){const g=grp(scene);const cn=new THREE.Group();g.add(cn);const N=8,R=1.02,pos=[],idx=[],H=12;for(let i=0;i<=N*4;i++)for(let j=0;j<=H;j++){const a=i/(N*4)*Math.PI*2,v=j/H,sc=1-.075*Math.abs(Math.sin(a*N/2))**.8*0-.07*(1-Math.abs(Math.cos(a*N/2)))*v;const th=v*1.22;pos.push(Math.cos(a)*Math.sin(th)*R*1.07*sc,Math.cos(th)*R*.78-.0,Math.sin(a)*Math.sin(th)*R*1.07*sc)}
 for(let i=0;i<N*4;i++)for(let j=0;j<H;j++){const a=i*(H+1)+j,b=a+H+1;idx.push(a,b,a+1,b,b+1,a+1)}const bg=new THREE.BufferGeometry();bg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));bg.setIndex(idx);bg.computeVertexNormals();
 mesh(bg,M(c,{side:THREE.DoubleSide,roughness:.5,pop:.85}),0,0,0,cn);for(let i=0;i<N;i++){const a=(i)/N*Math.PI*2;const p=[];for(let j=0;j<=6;j++){const th=j/6*1.2;p.push(V(Math.cos(a)*Math.sin(th)*R*1.0,Math.cos(th)*R*.78-.02,Math.sin(a)*Math.sin(th)*R*1.0))}mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),8,.009,5),'#caa66a',0,0,0,cn)}
 cyl(g,'#8a5a34',.022,.022,1.75,0,-.06,0,10);ball(g,'#caa66a',.04,0,.84,0);
 mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0,-.92,0),V(0,-1.02,0),V(.03,-1.1,0),V(.1,-1.13,0),V(.17,-1.09,0),V(.18,-1.02,0)]),16,.034,8),'#6d4022',0,0,0,g);
 g.tag=grp(g,.0,-.28,.03);box(g.tag,'#e9d5a5',.2,.13,.012,0,-.16,0,.01);box(g.tag,'#8b7a55',.008,.1,.008,0,-.05,0,.003);return g}
export function sunflower(){const g=grp(scene);cyl(g,'#4d8f3c',.022,.028,.85,0,-.1,0,8);for(const s of[-1,1]){const l=ball(g,'#5da548',.13,s*.12,-.15+s*.07,0,1,.18,.5);l.rotation.z=s*.5}const h=grp(g,0,.36,.02);h.rotation.x=.25;for(let k=0;k<2;k++)for(let i=0;i<15;i++){const a=(i+k*.5)/15*Math.PI*2;const p=ball(h,M(k?'#ffb81c':'#ffd23d',{pop:.95}),.1,Math.cos(a)*.2,Math.sin(a)*.2,-k*.015,1.15,.42,.18);p.rotation.z=a}const c=cyl(h,M('#5b3718',{pop:.9}),.135,.135,.05,0,0,.02,20);c.rotation.x=Math.PI/2;ball(h,M('#7a4a20',{pop:.9}),.11,0,0,.03,1,1,.35);return g}
export const paperTex=(draw,w=512,h=704,bg='#fffaf0')=>canvasTex(w,h,(g)=>{g.fillStyle=bg;g.fillRect(0,0,w,h);g.fillStyle='#22315e';g.textBaseline='middle';draw(g,w,h)});
export function paper(tex,w=.42,h=.58){const g=grp(scene);const m=mesh(new THREE.BoxGeometry(w,h,.008),new THREE.MeshStandardMaterial({color:'#d9cfba',roughness:.9}),0,0,0,g);const p=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:tex,roughness:.9,color:'#d2cec4'}));p.position.z=.0055;p.receiveShadow=true;g.add(p);g.pg=p;return g}
export function plane3(){const g=grp(scene);const s=new THREE.BufferGeometry();const v=[[0,0,.42],[-.26,.03,-.3],[-.04,0,-.3],[0,0,.42],[.04,0,-.3],[.26,.03,-.3],[0,0,.42],[-.04,0,-.3],[0,-.12,-.3],[0,0,.42],[0,-.12,-.3],[.04,0,-.3]];s.setAttribute('position',new THREE.Float32BufferAttribute(v.flat(),3));s.setAttribute('uv',new THREE.Float32BufferAttribute(v.flatMap(()=>[0,0]),2));s.computeVertexNormals();mesh(s,M('#fffdf4',{side:THREE.DoubleSide,emissive:'#fff',emissiveIntensity:.15}),0,0,0,g);return g}

/* ---------- interior sets ---------- */
export const room=grp(scene,200,0,0);{const wall=M('#fff',{map:stripes('#8fc3c0','#99cdc8',7,true)}),fl=M('#fff',{map:canvasTex(256,256,(g,w,h)=>{for(let i=0;i<6;i++){g.fillStyle=['#b87d4b','#c08652','#ad7444'][i%3];g.fillRect(0,i*43,w,43);g.fillStyle='rgba(60,25,5,.4)';g.fillRect(0,i*43,w,2);g.fillRect(hash(i)*w,i*43,2,43)}},{rep:[2,2]})});
 const f=mesh(new THREE.PlaneGeometry(9,8),fl,0,0,0,room);f.rotation.x=-Math.PI/2;
 // back wall with window hole
 box(room,wall,3.1,8,.2,-2.95,4,-2.6,.01);box(room,wall,3.1,8,.2,2.95,4,-2.6,.01);box(room,wall,2.8,1.35,.2,0,.675,-2.6,.01);box(room,wall,2.8,4.8,.2,0,5.6,-2.6,.01);
 const tr='#fffaf0';box(room,tr,3,.12,.34,0,1.35,-2.52,.02);box(room,tr,3,.12,.28,0,3.2,-2.55,.02);for(const x of[-1.42,0,1.42])box(room,tr,.11,1.9,.22,x,2.28,-2.57,.02);box(room,tr,2.8,.08,.18,0,2.3,-2.57,.02);
 for(const s of[-1,1])for(let i=0;i<4;i++)box(room,i%2?'#f2994a':'#f5a85f',.18,2.4,.12,s*(1.62+i*.15),2.2,-2.38,.06);
 box(room,'#fffaf0',9,.22,.08,0,.11,-2.47,.02);
 // desk
 box(room,'#8f5a34',2.6,.12,1.15,0,1.0,-1.75,.03);for(const x of[-1.15,1.15])for(const z of[-2.2,-1.3])box(room,'#7c4c2a',.12,1,.12,x,.5,z,.02);
 cyl(room,'#e8593b',.18,.2,.06,-.95,1.09,-2,20);cyl(room,'#e8593b',.025,.025,.5,-.95,1.33,-2,8);const sh=cyl(room,M('#ffd98c',{emissive:'#ffb347',emissiveIntensity:.8,side:THREE.DoubleSide}),.12,.25,.26,-.95,1.66,-2,20);
 const mug=cyl(room,'#4f86c6',.09,.08,.2,.95,1.16,-2.05,14);for(let i=0;i<4;i++){const p=cyl(room,['#ffc81f','#e8593b','#5da552','#333'][i],.012,.012,.3,.92+i*.025,1.33,-2.05+hash(i)*.05,6);p.rotation.z=(i-1.5)*.13}
 // bed
 const b=grp(room,-2.9,0,.6);box(b,'#8f5a34',1.7,.9,.14,0,.5,-1.6,.05);box(b,'#8f5a34',1.7,.35,3,0,.25,0,.04);box(b,'#fff',1.6,.25,2.9,0,.5,0,.1);box(b,'#fff',1,.2,.55,0,.68,-1.15,.09);
 box(room,'#f5cf62',2.2,.03,1.6,1.6,.015,.7,.01);bake(room)}
export const quilt=grp(scene,200-2.9,0,.6);box(quilt,M('#fff',{map:canvasTex(256,256,(g)=>{const c=['#3f8f8a','#f2c14e','#e8593b','#f3e3bf'];for(let i=0;i<5;i++)for(let j=0;j<5;j++){g.fillStyle=c[(i*2+j)%4];g.fillRect(i*52,j*52,51,51)}})}),1.72,.42,1.95,0,.72,.48,.14);
export const hall=grp(scene,260,0,0);{const wall=M('#fff',{map:canvasTex(256,256,(g,w,h)=>{g.fillStyle='#55719a';g.fillRect(0,0,w,h);g.fillStyle='#6884ad';for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.save();g.translate(32+i*64+(j%2)*32,32+j*64);for(let k=0;k<5;k++){g.rotate(1.257);g.beginPath();g.ellipse(0,9,5,9,0,0,7);g.fill()}g.restore()}},{rep:[2.4,1.6]})});
 box(hall,wall,9,8,.2,0,4,-1.6,.01);box(hall,'#e9e2d3',7,1.1,.12,0,.55,-1.48,.02);for(let i=0;i<9;i++)box(hall,'#dcd3c0',.05,.95,.04,-3.2+i*.8,.55,-1.4,.01);box(hall,'#fffaf0',7,.1,.2,0,1.14,-1.46,.02);
 const f=mesh(new THREE.PlaneGeometry(7,6),M('#8a5f3f'),0,0,1,hall);f.rotation.x=-Math.PI/2;
 box(hall,'#fffaf0',1.5,2.75,.16,-1.75,1.37,-1.44,.02);box(hall,M('#f0b93a',{roughness:.4}),1.24,2.55,.16,-1.75,1.28,-1.4,.03);for(const y of[.7,1.8])box(hall,'#dca52c',.9,.9,.06,-1.75,y,-1.31,.05);ball(hall,M('#fff',{metalness:.7,roughness:.2}),.07,-1.3,1.2,-1.27);
 box(hall,'#7c4c2a',2.1,.24,.1,.75,2.35,-1.44,.03);
 for(const x of[.05,.75,1.45]){cyl(hall,M('#d9a94a',{metalness:.7,roughness:.25}),.05,.05,.05,x,2.35,-1.37,14).rotation.x=Math.PI/2;const c=new THREE.CatmullRomCurve3([V(x,2.35,-1.36),V(x,2.33,-1.22),V(x,2.22,-1.17),V(x,2.18,-1.08),V(x,2.24,-1.02)]);mesh(new THREE.TubeGeometry(c,14,.026,8),M('#d9a94a',{metalness:.7,roughness:.25}),0,0,0,hall)}
 // coat + scarf on outer hooks; the middle one stays empty
 box(hall,'#7a5a9a',.62,1.15,.2,1.45,1.62,-1.18,.09);box(hall,'#6b4d8a',.2,.95,.18,1.14,1.68,-1.16,.07);box(hall,'#6b4d8a',.2,.95,.18,1.76,1.68,-1.16,.07);
 box(hall,'#4f86c6',.16,1.0,.08,.0,1.75,-1.12,.04);box(hall,'#5b93d4',.16,.8,.08,.14,1.85,-1.09,.04);
 const card=paperTex((g,w,h)=>{g.textAlign='center';g.font='92px Hand';g.fillText('DO NOT',w/2,h/2-50);g.fillText('USE',w/2,h/2+50)},420,260,'#f7e7b8');const c=mesh(new THREE.PlaneGeometry(.42,.26),new THREE.MeshStandardMaterial({map:card}),.75,2.02,-1.36,hall);c.rotation.z=-.05;c.userData.live=1;
 box(hall,'#a33b3b',2.4,.03,1.4,.6,.015,.2,.01);bake(hall)}

/* ---------- cast ---------- */
const curls=(h,c)=>{for(let i=0;i<46;i++){const a=hash(i*1.7)*6.28,e=hash(i*2.9+.2);const y=.44+e*.3,r=.36*(1-e*.55)+.03;const x=Math.cos(a)*r,z=Math.sin(a)*r*.92-.03;if(z>.2&&y<.56)continue;ball(h,c[i%c.length],.105+hash(i+.5)*.045,x,y,z)}for(let i=0;i<34;i++){const x=(hash(i*3.3)-.5)*.7;ball(h,c[i%c.length],.11+hash(i)*.03,x,.14+hash(i*1.9)*.42,-.27-.04*hash(i+2))}for(const s of[-1,1])for(let i=0;i<6;i++)ball(h,c[i%c.length],.1,s*.34,.36+hash(i+s)*.26,-.06-i*.045);for(let i=0;i<7;i++)ball(h,c[i%c.length],.1,-.3+i*.1,.61+.03*Math.sin(i*2),.27)};
export const eli=new Char(scene,{skin:'#f3c19c',topMap:stripes('#2f9a97','#fff3dc',4),pants:'#46587e',shorts:1,shoes:'#e8593b',sole:'#ffe9cf',face:{freckles:1,iris:'#3f7d4e',browCol:'#9a4a1c'},hair:h=>curls(h,['#d9682a','#e67a35','#c75a20'])});
const wrenHair=(h)=>{const c='#2a1c22',d='#3a2730';box(h,c,.78,.24,.66,0,.63,-.03,.11);box(h,c,.78,.66,.22,0,.36,-.27,.09);for(const s of[-1,1]){box(h,c,.13,.6,.5,s*.365,.33,-.07,.06);box(h,d,.1,.34,.1,s*.35,.3,.24,.04)}for(let i=0;i<6;i++){const b=box(h,i%2?c:d,.135,.2,.1,-.29+i*.116,.585,.285,.045);b.rotation.z=(i-2.5)*-.05}};
export const wren=new Char(scene,{skin:'#b97a50',top:'#ffc91f',topR:.35,pants:'#4a5a86',coat:1,scale:.97,boots:{L:'#2f9e57',R:'#e23333'},face:{iris:'#4a2c18',lashes:1,browCol:'#2a1c22'},hair:(h,ch)=>{wrenHair(h);const y=M('#ffc91f',{roughness:.35,pop:.93}),hd=ch.hood=grp(h);box(hd,y,.94,.2,.82,0,.79,-.06,.1);box(hd,y,.94,.9,.18,0,.4,-.41,.09);for(const s of[-1,1])box(hd,y,.13,.86,.72,s*.445,.4,-.1,.06);box(hd,M('#f0b30c',{pop:.9}),.96,.09,.08,0,.76,.33,.04);const dn=ch.hoodDown=grp(h);box(dn,y,.8,.26,.3,0,.0,-.32,.11)}});
export const bell=new Char(scene,{skin:'#eab795',top:'#8a6242',pants:'#5c5a57',shoes:'#4a3426',sole:'#2d2019',scale:1.07,face:{wrinkle:1,browCol:'#f4f1ea',browW:17,iris:'#4a6f96',mouthY:300},dressTorso:t=>{box(t,'#fff6e6',.26,.6,.03,0,.42,.222,.01);box(t,'#c0392b',.1,.42,.03,0,.42,.24,.02)},hair:h=>{const w='#f4f1ea';for(const s of[-1,1]){box(h,w,.1,.26,.34,s*.355,.4,-.08,.05);const m=ball(h,w,.12,s*.095,.185,.33,1.15,.55,.5);m.rotation.z=-s*.3}box(h,w,.7,.3,.12,0,.36,-.29,.05);box(h,'#7d6a55',.8,.17,.74,0,.68,-.01,.08);box(h,'#6e5c49',.6,.06,.3,0,.62,.36,.03)}});
export const rose=new Char(scene,{skin:'#d9a27c',top:'#5b77b8',pants:'#5b77b8',shoes:'#6b3f4c',sole:'#4a2a34',scale:1.0,face:{wrinkle:1,lashes:1,browCol:'#c9c6cf',iris:'#5a3a22'},dressTorso:t=>{box(t,'#5b77b8',.84,.62,.56,0,-.2,0,.1);box(t,'#b35b8a',.88,.3,.52,0,.6,0,.1);const a=box(t,'#a34f7c',.5,.2,.08,-.12,.42,.24,.04);a.rotation.z=.5;const b=box(t,'#b35b8a',.5,.2,.08,.12,.42,.25,.04);b.rotation.z=-.5},hair:h=>{const w='#d8d6de',w2='#c6c4cf';box(h,w,.78,.26,.68,0,.65,-.03,.12);box(h,w,.76,.5,.2,0,.42,-.27,.09);for(const s of[-1,1])box(h,w2,.1,.36,.42,s*.36,.46,-.06,.05);ball(h,w2,.2,0,.86,-.18);ball(h,w,.13,0,.96,-.2);for(let i=0;i<5;i++)box(h,i%2?w:w2,.16,.13,.08,-.27+i*.135,.62,.29,.04);
 for(const s of[-1,1]){const t=mesh(new THREE.TorusGeometry(.1,.011,8,24),M('#c99a3b',{metalness:.6,roughness:.3}),s*.127,.365,.335,h);t.castShadow=false}box(h,'#c99a3b',.06,.014,.014,0,.375,.34,.005)}});
export const mom=new Char(scene,{skin:'#f0bb96',top:'#e98f6a',pants:'#6b7f9c',shoes:'#fff',scale:1.09,face:{lashes:1,freckles:1,iris:'#3f7d4e',browCol:'#8c431b'},hair:h=>{const c='#c25a24';box(h,c,.78,.28,.68,0,.65,-.03,.13);box(h,c,.78,.8,.24,0,.24,-.28,.1);for(const s of[-1,1])box(h,c,.12,.74,.42,s*.36,.28,-.08,.06);for(let i=0;i<4;i++)box(h,'#d0662c',.2,.16,.09,-.24+i*.16,.61,.29,.05)}});
export const young=new Char(scene,{skin:'#eab795',top:'#8a6242',pants:'#4f5a6b',shoes:'#4a3426',scale:1.05,face:{browCol:'#4a2d1c',iris:'#4a6f96'},dressTorso:t=>{box(t,'#fff6e6',.26,.6,.03,0,.42,.222,.01);box(t,'#c0392b',.1,.42,.03,0,.42,.24,.02)},hair:h=>{const c='#4a2d1c';box(h,c,.76,.24,.66,0,.66,-.03,.1);box(h,c,.74,.4,.18,0,.45,-.27,.08);for(let i=0;i<5;i++)box(h,c,.18,.16,.12,-.26+i*.13,.68,.27,.05)}});
export const cast=[eli,wren,bell,rose,mom,young];
export {SK};
