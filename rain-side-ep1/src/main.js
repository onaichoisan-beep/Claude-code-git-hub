import {THREE,V} from './engine.js';import {scene,makeEnv} from './world.js';import {pose,DUR,lines,shots,FZ} from './shots.js';
const Q=new URLSearchParams(location.search);const Wd=+(Q.get('w')??1080),H=Math.round(Wd*16/9);
const r=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(Wd,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;makeEnv(r);
const cam=new THREE.PerspectiveCamera(40,9/16,.05,300);
const rt=new THREE.WebGLRenderTarget(Wd,H,{type:THREE.HalfFloatType,samples:4});const bw=Wd>>3,bh=H>>3;const b1=new THREE.WebGLRenderTarget(bw,bh,{type:THREE.HalfFloatType}),b2=b1.clone();
const fs=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),ss=new THREE.Scene();ss.add(fs);const oc=new THREE.Camera();const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mk=(u,f)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:'varying vec2 v;'+f,depthTest:false});
const down=mk({t:{value:null}},'uniform sampler2D t;void main(){vec3 c=texture2D(t,v).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(min(c,vec3(3.))*smoothstep(.85,1.5,l),1.);}');
const blur=mk({t:{value:null},d:{value:new THREE.Vector2()}},'uniform sampler2D t;uniform vec2 d;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-7;i<=7;i++){float k=exp(-float(i*i)/22.);c+=texture2D(t,v+d*float(i)).rgb*k;w+=k;}gl_FragColor=vec4(c/w,1.);}');
const fin=mk({t:{value:null},b:{value:null},sepia:{value:0},s:{value:0}},`uniform sampler2D t,b;uniform float sepia,s;float h(vec2 p){return fract(sin(dot(p,vec2(12.99,78.23)))*43758.5);}
void main(){vec3 c=texture2D(t,v).rgb+texture2D(b,v).rgb*.45;c*=.98;c=mix(c,vec3(1.)-exp(-(c-.62)/.38)*.38,step(.62,c));float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.1);c=max(c,0.);
c=mix(c,vec3(l)*vec3(1.16,.92,.66)+.015,sepia*.85);vec2 q=v-.5;c*=1.-dot(q,q)*(.42+sepia*.6);c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));c+=(h(v*900.+s)-.5)*.014;gl_FragColor=vec4(c,1.);}`);
const pass=(m,o)=>{fs.material=m;r.setRenderTarget(o);r.render(ss,oc)};
const out=document.getElementById('c');out.width=Wd;out.height=H;const g=out.getContext('2d');
/* captions: up to 3 words, spoken word lit */
const groups=[];for(const l of lines){let c=[];const push=()=>{if(c.length)groups.push(c);c=[]};l.words.forEach(([w,t],i)=>{const n=l.words[i+1]?.[1]??l.end;c.push({w:w.replace(/[.,]$/,''),t,e:n});const len=c.reduce((a,x)=>a+x.w.length+1,0),nx=l.words[i+1]?.[0].length??0;if(/[.,!?]$/.test(w)||c.length===3||len+nx>15)push()});push()}
groups.forEach((x,i)=>{x.s=x[0].t;x.e=Math.min(x.at(-1).e+.05,groups[i+1]?.[0].t??1e9)});
function caps(T){const k=groups.find(x=>T>=x.s&&T<x.e);if(!k)return;const f=Wd/1080,sz=84*f;g.font=`800 ${sz}px Baloo`;g.textBaseline='middle';g.lineJoin='round';const ws=k.map(x=>g.measureText(x.w).width),sp=22*f,tot=ws.reduce((a,b)=>a+b,0)+sp*(k.length-1);const p=Math.min(1,(T-k.s)/.09),sc=.86+.14*(1-(1-p)**2);g.save();g.translate(Wd/2,H*.715);g.scale(sc,sc);let x=-tot/2;k.forEach((w,i)=>{g.lineWidth=20*f;g.strokeStyle='rgba(18,22,44,.96)';g.strokeText(w.w,x,0);x+=ws[i]+sp});x=-tot/2;k.forEach((w,i)=>{const on=T>=w.t&&T<(k[i+1]?.t??1e9);g.fillStyle=on?'#ffd21f':'#fff';g.fillText(w.w,x,0);x+=ws[i]+sp});g.restore()}
window.frame=(T,q=.93)=>{const o=pose(T,cam);r.setRenderTarget(rt);r.clear();r.render(scene,cam);down.uniforms.t.value=rt.texture;pass(down,b1);blur.uniforms.t.value=b1.texture;blur.uniforms.d.value.set(1.3/bw,0);pass(blur,b2);blur.uniforms.t.value=b2.texture;blur.uniforms.d.value.set(0,1.3/bh);pass(blur,b1);fin.uniforms.t.value=rt.texture;fin.uniforms.b.value=b1.texture;fin.uniforms.sepia.value=o.sepia;fin.uniforms.s.value=T%7;pass(fin,null);
 g.drawImage(r.domElement,0,0);if(!Q.has('nocap'))caps(T);
 return q?out.toDataURL('image/jpeg',q):o.i};
window.info={DUR,shots:shots.map(s=>s[0]),FZ};window.ready=1;
