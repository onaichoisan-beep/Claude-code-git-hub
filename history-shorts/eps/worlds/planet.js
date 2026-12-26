// A planet built from blocks on a cube-sphere, split into rock plates that can crack, glow and fly apart.
import {THREE,V,fb,hash,clamp,lerp,ss,SKYG} from './vox.js';
const N=84,H=.0125,DEEP=.8;
const FACE=[[V(1,0,0),V(0,1,0),V(0,0,1)],[V(-1,0,0),V(0,0,1),V(0,1,0)],[V(0,1,0),V(0,0,1),V(1,0,0)],[V(0,-1,0),V(1,0,0),V(0,0,1)],[V(0,0,1),V(1,0,0),V(0,1,0)],[V(0,0,-1),V(0,1,0),V(1,0,0)]];
const PL=150;export const PLATES=PL;
const col=h=>new THREE.Color(h);
export function mkPlanet(S,o){
 const s=o.seed,sites=[];for(let i=0;i<PL;i++){const y=1-2*(i+.5)/PL,a=i*2.39996+hash(i,s)*1.1,r=Math.sqrt(1-y*y);sites.push(V(Math.cos(a)*r,y+(hash(i,s,2)-.5)*.1,Math.sin(a)*r).normalize())}
 const dir=(f,u,v)=>{const[a,b,c]=FACE[f],p=Math.tan((u/N*2-1)*Math.PI/4),q=Math.tan((v/N*2-1)*Math.PI/4);return V(a.x+b.x*p+c.x*q,a.y+b.y*p+c.y*q,a.z+b.z*p+c.z*q).normalize()};
 const cell=d=>{const e=fb(d.x*1.9+s,d.y*1.9,d.z*1.9,5)+.12*(fb(d.x*6+s,d.y*6,d.z*6,3)-.5);const land=e>o.sea;const h=land?1+Math.min(4,(e-o.sea)*26|0):0;const m=fb(d.x*3+9,d.y*3+s,d.z*3,3),j=.86+.28*hash(d.x*900|0,d.y*900|0,d.z*900|0);let c=!land?(e>o.sea-.035?o.c.shal:o.c.sea):h===1&&e<o.sea+.012?o.c.sand:Math.abs(d.y)>o.cap+(m-.5)*.35||h>=4?o.c.snow:m<.43?o.c.a:m<.53?o.c.b:m<.6?o.c.c:o.c.d;
  let b=-9,b2=-9,id=0;const w=.05,q=V(d.x+(fb(d.x*7,d.y*7,d.z*7+s,2)-.5)*w*3,d.y+(fb(d.x*7+4,d.y*7,d.z*7+s,2)-.5)*w*3,d.z+(fb(d.x*7+8,d.y*7,d.z*7+s,2)-.5)*w*3);for(let i=0;i<PL;i++){const t=q.dot(sites[i]);if(t>b){b2=b;b=t;id=i}else if(t>b2)b2=t}
  const city=land&&c!==o.c.snow&&fb(d.x*5+30,d.y*5,d.z*5+s,3)>.5&&hash(d.x*700|0,d.y*700|0,d.z*700+5|0)>.86?1:0;return{h,c:c.clone().multiplyScalar(j),id,ed:b-b2,city}};
 const cs=[];for(let f=0;f<6;f++){const a=[];for(let i=0;i<N;i++){a.push([]);for(let j=0;j<N;j++)a[i].push(cell(dir(f,i+.5,j+.5)))}cs.push(a)}
 const P=[],C=[],Q=[],I=[],Nn=[];let nv=0;const mag=col('#ff5a10');
 const quad=(a,b,c,d,n,cl,id,glow,ed)=>{for(const p of[a,b,c,d]){P.push(p.x,p.y,p.z);Nn.push(n.x,n.y,n.z);C.push(cl.r,cl.g,cl.b,glow);Q.push(id,ed)}I.push(nv,nv+1,nv+2,nv,nv+2,nv+3);nv+=4};
 const at=(f,i,j)=>i>=0&&j>=0&&i<N&&j<N?cs[f][i][j]:null;
 for(let f=0;f<6;f++)for(let i=0;i<N;i++)for(let j=0;j<N;j++){const k=cs[f][i][j],r=1+k.h*H,c0=dir(f,i,j),c1=dir(f,i+1,j),c2=dir(f,i+1,j+1),c3=dir(f,i,j+1),n=dir(f,i+.5,j+.5);const T=[c0,c1,c2,c3];
  quad(...T.map(q=>q.clone().multiplyScalar(r)),n,k.c,k.id,k.city?-1:0,k.ed);quad(...[c0,c3,c2,c1].map(q=>q.clone().multiplyScalar(DEEP)),n.clone().negate(),mag,k.id,1,1);
  for(const[di,dj,a,b]of[[1,0,c1,c2],[-1,0,c3,c0],[0,1,c2,c3],[0,-1,c0,c1]]){const nb=at(f,i+di,j+dj),nn=b.clone().sub(a).cross(n).normalize();let lo=null;if(!nb)lo=[1,k.c];else if(nb.id!==k.id)lo=[DEEP,k.c];else if(nb.h<k.h)lo=[1+nb.h*H,k.c];if(!lo)continue;const rock=k.c.clone().multiplyScalar(.55);
   const mid=lo[0]<.95?.965:lo[0];quad(a.clone().multiplyScalar(mid),b.clone().multiplyScalar(mid),b.clone().multiplyScalar(r),a.clone().multiplyScalar(r),nn,rock,k.id,0,k.ed);if(lo[0]<.95)quad(a.clone().multiplyScalar(DEEP),b.clone().multiplyScalar(DEEP),b.clone().multiplyScalar(mid),a.clone().multiplyScalar(mid),nn,mag,k.id,.75,1)}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(P),3));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(Nn),3));g.setAttribute('c4',new THREE.BufferAttribute(new Float32Array(C),4));g.setAttribute('q2',new THREE.BufferAttribute(new Float32Array(Q),2));g.setIndex(new THREE.BufferAttribute(new Uint32Array(I),1));
 const md=new Float32Array(PL*4*4),mt=new THREE.DataTexture(md,4,PL,THREE.RGBAFormat,THREE.FloatType);mt.needsUpdate=true;const id=new THREE.Matrix4();for(let i=0;i<PL;i++)id.toArray(md,i*16);
 const u={mt:{value:mt},sun:{value:V(1,.3,.4)},sunC:{value:col('#fff3df').multiplyScalar(1.7)},amb:{value:col('#0a1020')},air:{value:col(o.air)},hz:{value:0},heat:{value:0},cd:{value:V(1,0,0)},cr:{value:0},city:{value:1},t:{value:0},glow:{value:V(0,0,0)},gc:{value:col('#ff7a2a').multiplyScalar(0)}};
 const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:{...S,...u},side:THREE.DoubleSide,transparent:false,
  vertexShader:`attribute vec4 c4;attribute vec2 q2;uniform sampler2D mt;varying vec3 wp,wn,on;varying vec4 vc;varying float ed;
  void main(){int k=int(q2.x+.5);mat4 M=mat4(texelFetch(mt,ivec2(0,k),0),texelFetch(mt,ivec2(1,k),0),texelFetch(mt,ivec2(2,k),0),texelFetch(mt,ivec2(3,k),0));vec4 w=modelMatrix*M*vec4(position,1.);on=normalize(mat3(modelMatrix)*position);wn=normalize(mat3(modelMatrix)*mat3(M)*normal);wp=w.xyz;vc=c4;ed=q2.y;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader:`varying vec3 wp,wn,on;varying vec4 vc;varying float ed;uniform vec3 sun,sunC,amb,air,cd,glow,gc;uniform float hz,heat,cr,city,t;`+SKYG+`
  void main(){vec3 n=normalize(wn),e=normalize(cameraPosition-wp);float d=dot(n,normalize(sun)),day=smoothstep(-.08,.35,dot(normalize(on),normalize(sun)));
  vec3 c=vc.rgb*(amb+sunC*max(d,0.)*mix(1.,day,.6));vec3 gd=glow-wp;c+=vc.rgb*gc*max(dot(n,normalize(gd)),0.)/(.25+dot(gd,gd));
  float gl=max(vc.a,0.);c=mix(c,vec3(2.1,.36,.035)*(.35+1.1*hs3(floor(wp*34.))),gl);
  if(vc.a<-.5)c+=vec3(1.,.56,.2)*1.9*(1.-day)*city;
  float near=smoothstep(cr,cr-.35,1.-dot(normalize(on),cd));float w=smoothstep(.0055*heat*near+.0001,.0,ed);if(gl<.01)c=mix(c,vec3(2.6,.5,.05),w*step(.01,heat*near));
  float rim=pow(1.-max(dot(normalize(on),e),0.),3.2);c+=air*rim*(.08+.9*day)*(1.-gl)*(1.-min(cr*.3,.8));
  if(hz>0.){vec3 s=sky(normalize(wp-cameraPosition));c=s*hz+c*mix(1.,.78,hz);}gl_FragColor=vec4(c,1.);}`}));m.frustumCulled=false;
 const G=new THREE.Group();G.add(m);G.m=m;G.u=u;G.sites=sites;G.md=md;G.mt=mt;
 const hg=new THREE.Mesh(new THREE.SphereGeometry(1.1,64,48),new THREE.ShaderMaterial({uniforms:{air:u.air,sun:u.sun,k:{value:1}},side:THREE.BackSide,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:'varying vec3 n,w;void main(){n=normalize(mat3(modelMatrix)*normal);vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:'varying vec3 n,w;uniform vec3 air,sun;uniform float k;void main(){vec3 e=normalize(cameraPosition-w);float a=max(-dot(normalize(n),e),0.);gl_FragColor=vec4(air*pow(smoothstep(0.,.42,a),2.4)*k*(.3+.9*smoothstep(-.4,.6,dot(normalize(n),normalize(sun)))),1.);}'}));G.add(hg);G.halo=hg;
 G.reset=()=>{for(let i=0;i<PL;i++)id.toArray(md,i*16);mt.needsUpdate=true};return G}
