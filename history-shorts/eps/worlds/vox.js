// Voxel terrain: 16x16 pixel textures drawn in code, a grid mesher with corner shading and lantern light, and the shared light/fog shader.
import * as THREE from 'three';
export {THREE};
export const V=(x,y,z)=>new THREE.Vector3(x,y,z),clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,u)=>a+(b-a)*u,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const hash=(a,b=0,c=0)=>{let h=Math.imul(a|0,374761393)+Math.imul(b|0,668265263)+Math.imul(c|0,1440662683);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
export const n3=(x,y,z)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z);let a=x-i,b=y-j,c=z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);const h=(p,q,r)=>hash(i+p,j+q,k+r);return lerp(lerp(lerp(h(0,0,0),h(1,0,0),a),lerp(h(0,1,0),h(1,1,0),a),b),lerp(lerp(h(0,0,1),h(1,0,1),a),lerp(h(0,1,1),h(1,1,1),a),b),c)};
export const fb=(x,y,z,o=4)=>{let s=0,w=.5,t=0;for(let i=0;i<o;i++){s+=n3(x,y,z)*w;t+=w;x=x*2.03+7.1;y=y*2.03+3.7;z=z*2.03+1.3;w*=.5}return s/t};
/* ---------- textures ---------- */
const hex=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
export const TX={},px=[];
const tex=(name,f)=>{TX[name]=px.length;const d=new Uint8Array(1024);for(let y=0;y<16;y++)for(let x=0;x<16;x++){const q=f(x,y,hash(x,y,px.length+3));const i=((15-y)*16+x)*4;const c=typeof q==='string'?hex(q):q?q:[0,0,0];d[i]=c[0];d[i+1]=c[1];d[i+2]=c[2];d[i+3]=q?255:0}px.push(d)};
const pick=(p,r)=>p[Math.min(p.length-1,r*p.length|0)],shade=(h,k)=>hex(h).map(v=>clamp(v*k,0,255));
const GR=['#5d8f3a','#6a9d42','#548334','#74a94a','#4c7a30'],DI=['#7d583c','#8a6345','#6d4b33','#94704f'],SN=['#f4f8ff','#e6eefb','#ffffff','#dce7f7'];
tex('grass',(x,y,r)=>pick(GR,r));tex('grassS',(x,y,r)=>y<3+(hash(x,9)*3|0)?pick(GR,r):pick(DI,r));tex('dirt',(x,y,r)=>pick(DI,r));
tex('stone',(x,y,r)=>pick(['#7f8088','#8b8c94','#74757e','#7f8088'],fb(x*.35,y*.7,3,2)*.8+r*.2));
const cob=(p,m)=>(x,y,r)=>{const cx=[2,8,13,4,11,1,7,14],cy=[2,3,1,8,8,13,13,12];let a=99,b=99,id=0;for(let i=0;i<8;i++)for(const ox of[-16,0,16])for(const oy of[-16,0,16]){const d=Math.hypot(x-cx[i]-ox,y-cy[i]-oy);if(d<a){b=a;a=d;id=i}else if(d<b)b=d}return b-a<1.1?m:shade(p[id%p.length],.9+r*.2)};
tex('cobble',cob(['#8d8d95','#7c7d86','#9a9aa0'],'#55565f'));
const plank=(p,e)=>(x,y,r)=>{const row=y>>2;if(y%4===3)return e;if((x+row*5)%16===0)return e;return shade(p[row%p.length],.9+.18*hash(x>>1,y,7)+(r-.5)*.08)};
tex('plank',plank(['#a98a62','#b5966d','#9c7f59'],'#6f5538'));tex('dplank',plank(['#6a5240','#755c48','#5f4a3a'],'#413227'));tex('roof',plank(['#8c3f36','#99483d','#7e372f'],'#59261f'));tex('roofB',plank(['#3f5570','#4a617e','#374a63'],'#27364a'));
tex('log',(x,y,r)=>shade(['#6a4c30','#7b5a3a','#5a3f27','#6f5134'][(x+(hash(x,y>>2)*2|0))%4],.92+r*.16));tex('logT',(x,y,r)=>{const d=Math.max(Math.abs(x-7.5),Math.abs(y-7.5));return d>6.6?'#5a3f27':(d|0)%2?'#b28a57':'#9c7748'});
tex('leaf',(x,y,r)=>r<.17?null:pick(['#3f7a35','#4b8a3e','#35692d','#589a49'],hash(x,y,5)));tex('autumn',(x,y,r)=>r<.17?null:pick(['#d9772c','#e8923a','#c25f22','#f0a94c'],hash(x,y,5)));
tex('spruce',(x,y,r)=>r<.12?null:pick(['#24523f','#2d6049','#1d4535','#37705a'],hash(x,y,5)));
tex('snow',(x,y,r)=>pick(SN,r));tex('snowS',(x,y,r)=>y<4+(hash(x,4)*3|0)?pick(SN,r):pick(DI,r));tex('snowSt',(x,y,r)=>y<6+(hash(x,4)*4|0)?pick(SN,r):pick(['#767985','#82858f','#6b6e79'],r));tex('snowSp',(x,y,r)=>y<6+(hash(x,8)*4|0)?pick(SN,r):r<.1?null:pick(['#24523f','#2d6049','#1d4535'],r));
tex('sand',(x,y,r)=>pick(['#dcc78f','#e4d19c','#d2bb82','#e9d8a8'],r));
tex('win',(x,y,r)=>x<2||x>13||y<2||y>13||x===7||x===8||y===7?'#5a3f27':shade('#ffd27a',.86+.2*r));
tex('lamp',(x,y,r)=>x<2||x>13||y<2||y>13?'#3a3a44':shade('#ffe2a0',.9+r*.15));
tex('plaster',(x,y,r)=>shade('#e9dcc4',.92+r*.1));tex('ice',(x,y,r)=>shade((x+y*2+(hash(x>>2,y>>1)*4|0))%13===0?'#d5ecff':'#8fb9de',.95+r*.08));
tex('hay',(x,y,r)=>y===3||y===12?'#b0432e':shade(x%3?'#d8ad3a':'#c1952c',.88+r*.22));tex('path',(x,y,r)=>pick(['#a58a5c','#b0966a','#98804f','#b89f74'],r));
tex('door',(x,y,r)=>x<1||x>14?'#42301f':x%5===0?'#5b3b22':shade('#8b5c34',.9+r*.15));tex('iron',(x,y,r)=>shade('#4a4c58',.85+r*.3));
const plant=(c,f)=>(x,y,r)=>{const h=hash(x,77,3);if(f&&Math.hypot(x-7.5,y-4)<2.7)return Math.hypot(x-7.5,y-4)<1.1?'#ffe28a':f;if(f)return x>=7&&x<=8&&y>5?c:(y>11&&Math.abs(x-7.5)<4&&(x+y)%3===0?c:null);return y>4+h*9&&h>.3?shade(c,.8+r*.4):null};
tex('tall',plant('#6fa648'));tex('flR',plant('#4f8538','#e5484d'));tex('flB',plant('#4f8538','#6f8cff'));tex('flY',plant('#4f8538','#ffb02e'));tex('red',(x,y,r)=>shade('#c93a35',.9+r*.2));tex('white',(x,y,r)=>shade('#f1ede4',.92+r*.1));tex('reed',plant('#b89a50'));
const ta=new THREE.DataArrayTexture(new Uint8Array(1024*px.length),16,16,px.length);px.forEach((d,i)=>ta.image.data.set(d,i*1024));ta.colorSpace=THREE.SRGBColorSpace;ta.magFilter=THREE.NearestFilter;ta.minFilter=THREE.NearestMipmapLinearFilter;ta.generateMipmaps=true;ta.wrapS=ta.wrapT=THREE.RepeatWrapping;ta.needsUpdate=true;
/* ---------- blocks: [top, side, bottom, light, see-through] ---------- */
export const B={air:0};const BD=[null];const blk=(n,t,s=t,b=t,l=0,a=0,em=0)=>{B[n]=BD.length;BD.push({t:TX[t],s:TX[s],b:TX[b],l,a,em})};
blk('grass','grass','grassS','dirt');blk('dirt','dirt');blk('stone','stone');blk('cobble','cobble');blk('plank','plank');blk('dplank','dplank');blk('roof','roof');blk('roofB','roofB');blk('log','logT','log');blk('leaf','leaf','leaf','leaf',0,1);blk('autumn','autumn','autumn','autumn',0,1);blk('spruce','spruce','spruce','spruce',0,1);blk('snow','snow','snowS','dirt');blk('snowSt','snow','snowSt','stone');blk('snowSp','snow','snowSp','spruce',0,1);blk('sand','sand');blk('win','win','win','win',12,0,1);blk('lamp','lamp','lamp','lamp',14,0,1.6);blk('plaster','plaster');blk('ice','ice');blk('hay','hay');blk('path','path','dirt');blk('door','door');blk('snowB','snow');blk('red','red');blk('white','white');blk('logX','log','log','log');
/* ---------- shared sky + light uniforms ---------- */
export const SKY=()=>({uZen:{value:new THREE.Color()},uMid:{value:new THREE.Color()},uHor:{value:new THREE.Color()},uSunC:{value:new THREE.Color()},uSunD:{value:V(1,.1,0)},uSp:{value:0},uTime:{value:0},uAur:{value:0},uFog:{value:V(60,260,1)},uBL:{value:new THREE.Color('#ff9a3c')},uLP:{value:[V(0,-99,0),V(0,-99,0)]},uLC:{value:[new THREE.Color(0,0,0),new THREE.Color(0,0,0)]},uClip:{value:-999}});
export const SKYG=`uniform vec3 uZen,uMid,uHor,uSunC,uSunD;uniform float uSp,uTime,uAur;
float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float hs3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
vec3 sky(vec3 d){float h=max(d.y,-.02);vec3 c=mix(uHor,uMid,smoothstep(-.02,.26,h));c=mix(c,uZen,smoothstep(.18,.85,h));float s=max(dot(d,normalize(uSunD)),0.);c+=uSunC*(pow(s,6.)*.35+pow(s,40.)*.5);
 return c*(1.-uSp)*(1.-uSp);}
vec3 aurora(vec3 d){if(uAur<=0.||d.y<.03)return vec3(0.);vec3 a=vec3(0.);for(int i=0;i<3;i++){float fi=float(i);vec2 p=d.xz/(d.y+.12)*(1.+fi*.12);float w=sin(p.x*1.1+vn(p*.9+fi*7.+uTime*.12)*4.5+fi*2.1);float b=pow(1.-abs(w),5.);float r=.45+.55*vn(vec2(p.x*9.+w*2.,fi+uTime*.5));a+=mix(vec3(.05,1.,.55),vec3(.45,.25,1.),clamp(d.y*1.6-.2+fi*.15,0.,1.))*b*r;}return a*uAur*smoothstep(.03,.2,d.y)*smoothstep(1.,.45,d.y)*(1.-uSp);}
vec3 stars(vec3 d){vec3 o=vec3(0.);for(int k=0;k<2;k++){vec3 q=d*(k==0?95.:170.),i=floor(q);float r=hs3(i);if(r>.985){vec3 f=q-i-.5-(vec3(hs3(i+3.),hs3(i+5.),hs3(i+9.))-.5)*.5;float b=smoothstep(.17,.03,length(f))*(.35+1.6*pow(hs3(i+1.),6.));o+=mix(vec3(.7,.8,1.),vec3(1.,.88,.72),hs3(i+2.))*b;}}return o;}`;
export function lit(m,S,o={}){m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,S,{uArr:{value:ta}});
 sh.vertexShader=sh.vertexShader.replace('#include <common>',`#include <common>\nvarying vec3 vWP,vWN;${o.arr?'attribute vec4 tl;varying vec4 vTL;varying vec2 vU;':''}`).replace('#include <project_vertex>',`#include <project_vertex>\nvec4 wq=vec4(transformed,1.);
 #ifdef USE_INSTANCING
 wq=instanceMatrix*wq;
 #endif
 vWP=(modelMatrix*wq).xyz;vWN=normalize(mat3(modelMatrix)*objectNormal);${o.arr?'vTL=tl;vU=uv;':''}`);
 if(o.arr)sh.vertexShader=sh.vertexShader.replace('#include <uv_pars_vertex>','#include <uv_pars_vertex>\nattribute vec2 uv2x;').replace('vU=uv;','vU=uv2x;');
 sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>\nprecision highp sampler2DArray;varying vec3 vWP,vWN;${o.arr?'varying vec4 vTL;varying vec2 vU;uniform sampler2DArray uArr;':''}uniform vec3 uFog,uBL,uLP[2],uLC[2];uniform float uClip;`+SKYG)
 .replace('#include <map_fragment>',(o.arr?'vec4 tx=texture(uArr,vec3(vU,floor(vTL.x+.5)));if(tx.a<.5)discard;diffuseColor.rgb*=tx.rgb;':'#include <map_fragment>\n')+'if(vWP.y<uClip)discard;')
 .replace('#include <opaque_fragment>',`vec3 N0=normalize(vWN);${o.arr?'float ao=vTL.y,bl=vTL.z,em=vTL.w;':`float ao=1.,bl=0.,em=${(o.em??0).toFixed(2)};`}
 vec3 L2=uBL*pow(bl,1.9)*1.15;for(int i=0;i<2;i++){vec3 dl=uLP[i]-vWP;float d2=dot(dl,dl);L2+=uLC[i]*(.35+.65*max(dot(N0,normalize(dl)),0.))/(1.+d2*.22);}
 outgoingLight=outgoingLight*ao+diffuseColor.rgb*L2*mix(ao,1.,.4)+diffuseColor.rgb*uBL*em*2.2;
 vec3 vd=vWP-cameraPosition;float fd=length(vd);vd/=fd;float fg=smoothstep(uFog.x,uFog.y,fd)*uFog.z;outgoingLight=mix(outgoingLight,sky(normalize(vec3(vd.x,max(vd.y,.0),vd.z))),fg);
 #include <opaque_fragment>`).replace('#include <fog_fragment>','');};
 m.customProgramCacheKey=()=>'lit'+(o.arr?1:0)+(o.em??0);return m}
/* ---------- grid ---------- */
const DIR=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
const FC=[[[1,0,1],[1,0,0],[1,1,0],[1,1,1]],[[0,0,0],[0,0,1],[0,1,1],[0,1,0]],[[0,1,1],[1,1,1],[1,1,0],[0,1,0]],[[0,0,0],[1,0,0],[1,0,1],[0,0,1]],[[0,0,1],[1,0,1],[1,1,1],[0,1,1]],[[1,0,0],[0,0,0],[0,1,0],[1,1,0]]],UV=[[0,0],[1,0],[1,1],[0,1]];
export class Grid{
 constructor(X,Y,Z,ox,oz){Object.assign(this,{X,Y,Z,ox,oz});this.d=new Uint8Array(X*Y*Z);this.l=new Uint8Array(X*Y*Z);this.mini=[];this.crosses=[];this.lights=[]}
 i(x,y,z){x-=this.ox;z-=this.oz;return x<0||z<0||y<0||x>=this.X||y>=this.Y||z>=this.Z?-1:(y*this.Z+z)*this.X+x}
 get(x,y,z){const i=this.i(x,y,z);return i<0?0:this.d[i]}
 set(x,y,z,b){const i=this.i(x|0,y|0,z|0);if(i>=0)this.d[i]=b}
 fill(x0,y0,z0,x1,y1,z1,b){for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++)for(let x=x0;x<=x1;x++)this.set(x,y,z,b)}
 top(x,z){for(let y=this.Y-1;y>=0;y--){const b=this.get(x,y,z);if(b&&!BD[b].a)return y}return -1}
 box(x,y,z,w,h,d,t,em=0){this.mini.push([x,y,z,w,h,d,TX[t],em])}
 cross(x,y,z,t,s=1){this.crosses.push([x,y,z,TX[t],s])}
 lamp(x,y,z,l=14){this.lights.push([Math.floor(x),Math.floor(y),Math.floor(z),l])}
 flood(){const q=[];const{X,Y,Z,d,l}=this;for(let i=0;i<d.length;i++){const b=d[i];if(b&&BD[b].l){l[i]=BD[b].l;q.push(i)}}for(const[x,y,z,v]of this.lights){const i=this.i(x,y,z);if(i>=0){l[i]=v;q.push(i)}}
  const st=[1,-1,X,-X,X*Z,-X*Z];for(let k=0;k<q.length;k++){const i=q[k],v=l[i]-1;if(v<=0)continue;for(const s of st){const j=i+s;if(j<0||j>=d.length)continue;const b=d[j];if((!b||BD[b].a)&&l[j]<v){l[j]=v;q.push(j)}}}}
 build(S,keep=()=>true){this.flood();const P=[],N=[],T=[],C=[],I=[];let nv=0;const op=(x,y,z)=>{const b=this.get(x,y,z);return b&&!BD[b].a?1:b?.5:0},li=(x,y,z)=>{const i=this.i(x,y,z);return i<0?0:this.l[i]};
  for(let yy=0;yy<this.Y;yy++)for(let zz=0;zz<this.Z;zz++)for(let xx=0;xx<this.X;xx++){const b=this.d[(yy*this.Z+zz)*this.X+xx];if(!b)continue;const D=BD[b],x=xx+this.ox,y=yy,z=zz+this.oz;
   for(let f=0;f<6;f++){const[a,c,e]=DIR[f],nb=this.get(x+a,y+c,z+e);if(nb&&(!BD[nb].a||(nb===b&&D.a)))continue;if(y===0&&f!==2)continue;if(!keep(x,y,z,f))continue;const ly=f===2?D.t:f===3?D.b:D.s;const ao=[];
    for(let k=0;k<4;k++){const q=FC[f][k];P.push(x+q[0],y+q[1],z+q[2]);N.push(a,c,e);T.push(...UV[k]);const s=[q[0]*2-1,q[1]*2-1,q[2]*2-1];const u=f<2?[0,s[1],0]:[s[0],0,0],v=f<4&&f>1?[0,0,s[2]]:f<2?[0,0,s[2]]:[0,s[1],0];const bx=x+a,by=y+c,bz=z+e;const o1=op(bx+u[0],by+u[1],bz+u[2]),o2=op(bx+v[0],by+v[1],bz+v[2]),o3=op(bx+u[0]+v[0],by+u[1]+v[1],bz+u[2]+v[2]);const oc=o1>=1&&o2>=1?3:o1+o2+o3;ao[k]=1-oc*.21;
     const L=(li(bx,by,bz)+li(bx+u[0],by+u[1],bz+u[2])+li(bx+v[0],by+v[1],bz+v[2])+(o1>=1&&o2>=1?0:li(bx+u[0]+v[0],by+u[1]+v[1],bz+u[2]+v[2])))/60;C.push(ly,ao[k],D.em?1:L,D.em)}
    ao[0]+ao[2]>ao[1]+ao[3]?I.push(nv,nv+1,nv+2,nv,nv+2,nv+3):I.push(nv+1,nv+2,nv+3,nv+1,nv+3,nv);nv+=4}}
  for(const[x,y,z,w,h,d,ly,em]of this.mini)for(let f=0;f<6;f++){const L=em?1:li(Math.floor(x),Math.floor(y+h/2+.3),Math.floor(z))/15;const sz=f<2?[d,h]:f<4?[w,d]:[w,h];for(let k=0;k<4;k++){const q=FC[f][k];P.push(x+(q[0]-.5)*w,y+q[1]*h,z+(q[2]-.5)*d);N.push(...DIR[f]);T.push(UV[k][0]*sz[0],UV[k][1]*sz[1]);C.push(ly,.95,L,em)}I.push(nv,nv+1,nv+2,nv,nv+2,nv+3);nv+=4}
  for(const[x,y,z,ly,s]of this.crosses)for(const g of[.785,-.785])for(const sd of[0]){const cx=Math.cos(g)*.6*s,cz=Math.sin(g)*.6*s,L=li(Math.floor(x),Math.floor(y),Math.floor(z))/15;[[-1,0],[1,0],[1,1],[-1,1]].forEach(([u,v],k)=>{P.push(x+u*cx,y+v*s*.95,z+u*cz);N.push(0,1,0);T.push(...UV[k]);C.push(ly,v?.98:.7,L,0)});I.push(nv,nv+1,nv+2,nv,nv+2,nv+3,nv+2,nv+1,nv,nv+3,nv+2,nv);nv+=4}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));g.setAttribute('normal',new THREE.BufferAttribute(new Int8Array(N),3));g.setAttribute('uv2x',new THREE.BufferAttribute(new Float32Array(T),2));g.setAttribute('tl',new THREE.BufferAttribute(new Float32Array(C),4));g.setIndex(new THREE.BufferAttribute(new Uint32Array(I),1));
  const m=new THREE.Mesh(g,lit(new THREE.MeshLambertMaterial({color:'#fff'}),S,{arr:1}));m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.customDepthMaterial=undefined;this.quads=nv/4;return m}
}
/* ---------- sky dome, voxel clouds ---------- */
export const dome=(S,st)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),new THREE.ShaderMaterial({uniforms:{...S,uSt:st},side:THREE.BackSide,depthWrite:false,depthTest:false,vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position*10.,1.);gl_Position=p;}',fragmentShader:'varying vec3 d;uniform float uSt;'+SKYG+'void main(){vec3 q=normalize(d);gl_FragColor=vec4(sky(q)+aurora(q)+stars(q)*uSt,1.);}'}));m.frustumCulled=false;m.renderOrder=-20;return m};
