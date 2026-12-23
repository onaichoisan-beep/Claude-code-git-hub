// A shaded Earth: land, clouds, city lights, air glow, haze, and glowing cracks. skyEarth hangs it in the sky; mkEarth puts one in space.
import {THREE,V,canvasTex,scene,getCam} from './kit.js';
const LAND={na:[[-168,66],[-156,71],[-130,70],[-110,68],[-95,72],[-82,68],[-80,62],[-94,59],[-82,52],[-79,55],[-70,61],[-56,52],[-66,44],[-75,38],[-81,31],[-81,25],[-84,30],[-97,27],[-97,20],[-87,21],[-88,16],[-83,9],[-79,8],[-95,16],[-105,20],[-110,24],[-117,33],[-124,41],[-125,49],[-140,59],[-152,59],[-165,55],[-158,58],[-166,61]],sa:[[-79,8],[-60,8],[-50,0],[-35,-6],[-40,-20],[-48,-28],[-58,-35],[-65,-42],[-68,-52],[-74,-50],[-72,-30],[-70,-18],[-81,-5]],af:[[-17,15],[-10,31],[-5,36],[10,37],[20,32],[32,31],[43,12],[51,12],[40,-5],[40,-15],[32,-28],[20,-35],[12,-17],[9,4],[-8,5]],eu:[[-9,37],[-9,43],[-1,44],[-4,48],[4,52],[9,54],[11,58],[5,59],[6,62],[15,69],[28,71],[40,67],[45,68],[60,69],[70,73],[90,76],[105,78],[115,74],[140,72],[160,70],[180,68],[178,64],[162,60],[163,56],[156,51],[155,59],[142,59],[136,54],[141,48],[130,42],[127,35],[121,38],[122,31],[115,23],[108,20],[108,11],[101,13],[104,1],[98,8],[92,21],[80,13],[77,8],[73,18],[67,25],[57,26],[51,29],[57,23],[52,17],[43,13],[35,28],[36,36],[27,37],[24,38],[15,38],[18,40],[12,45],[8,44],[3,42],[-5,36]],gl:[[-55,82],[-20,82],[-22,70],[-42,60],[-54,66],[-70,77]],uk:[[-5,50],[1,51],[0,54],[-3,58],[-6,57],[-3,54]],ic:[[-24,65],[-14,66],[-15,64],[-22,63]],au:[[114,-22],[130,-12],[142,-11],[153,-27],[149,-38],[137,-35],[115,-35]]};
const poly=(g,pts,w,h)=>{g.beginPath();pts.forEach(([a,b],i)=>{const x=(a+180)/360*w,y=(90-b)/180*h;i?g.lineTo(x,y):g.moveTo(x,y)});g.closePath();g.fill()};
const map=canvasTex(2048,1024,(g,w,h)=>{g.fillStyle='#000';g.fillRect(0,0,w,h);g.filter='blur(3px)';g.fillStyle='#fff';for(const k in LAND)poly(g,LAND[k],w,h);g.fillRect(0,h*.925,w,h)});map.wrapS=THREE.RepeatWrapping;map.colorSpace=THREE.NoColorSpace;
const NZ=`float h3(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=0.,b=.5;for(int i=0;i<6;i++){a+=b*n3(p);p=p*2.07+3.1;b*=.5;}return a;}`;
const mat=()=>new THREE.ShaderMaterial({uniforms:{map:{value:map},sun:{value:V(1,.6,.6)},haze:{value:new THREE.Color('#fff')},hk:{value:0},heat:{value:0},cd:{value:V(0,-1,0)},t:{value:0},air:{value:new THREE.Color('#7fc0ff')},gain:{value:1},off:{value:V(0,0,0)},c0:{value:-.2},c1:{value:.95}},
 vertexShader:'varying vec3 o,wn,wp;void main(){o=normalize(position);wn=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:NZ+`varying vec3 o,wn,wp;uniform sampler2D map;uniform vec3 sun,haze,cd,air,off;uniform float hk,heat,t,gain,c0,c1;
 void main(){vec3 N=normalize(wn),E=normalize(cameraPosition-wp),p=normalize(o);float nv=max(dot(N,E),0.);
 vec3 q=p+(vec3(fb(p*9.),fb(p*9.+5.),fb(p*9.+9.))-.5)*.07;q=normalize(q);vec2 uv=vec2(atan(q.x,q.z)/6.28318+.5,asin(q.y)/3.14159+.5);
 float L=smoothstep(.35,.62,textureGrad(map,uv,vec2(.0004,0.),vec2(0.,.0004)).r+(fb(p*26.)-.5)*.3);
 float dry=smoothstep(.38,.62,fb(p*3.7+2.)+.22-abs(abs(p.y)-.38)*.7);float r=fb(p*14.);
 vec3 land=mix(vec3(.05,.17,.045),vec3(.46,.33,.16),dry)*(.65+r*.8);land=mix(land,vec3(.8,.86,.9),smoothstep(.86,.94,abs(p.y)+(r-.5)*.16));
 vec3 sea=mix(vec3(.008,.055,.17),vec3(.02,.16,.27),smoothstep(.0,.35,textureLod(map,uv,5.).r));vec3 c=mix(sea,land,L);
 vec3 w=p*2.6+vec3(fb(p*3.+t*.01),fb(p*3.+7.),fb(p*3.+13.))*1.5;float k=smoothstep(.5,.72,fb(w*1.7));float ks=smoothstep(.5,.72,fb((w+sun*.02)*1.7));c=mix(c*(1.-ks*.35),vec3(.86,.9,.95),k*.92);
 float d=dot(N,normalize(sun));float day=smoothstep(-.12,.55,d);float sp=pow(max(dot(reflect(-normalize(sun),N),E),0.),110.)*(1.-L)*(1.-k);
 vec3 col=c*(day*1.5+.02)+vec3(1.,.85,.6)*sp*.35*day;
 float city=step(.62,n3(p*95.))*smoothstep(.45,.7,fb(p*11.+4.))*L*(1.-k);col+=vec3(1.,.62,.25)*city*(1.-day)*1.6;
 col=mix(col,air*(.12+day*1.1),pow(1.-nv,2.6)*.95);
 if(heat>0.){float a=abs(fb(p*4.3+1.+off)-.5),b=abs(fb(p*10.+6.+off)-.5);float cr=smoothstep(.022,.0,a)+smoothstep(.02,.0,b)*.6;float near=mix(1.,smoothstep(c0,c1,dot(N,normalize(cd))),step(heat,1.));cr*=near*min(heat,1.);col=mix(col,vec3(.25,.03,.01),smoothstep(.12,.0,a)*near*min(heat,1.)*.7);col+=vec3(2.6,.62,.12)*cr*(.8+.2*sin(t*5.+p.x*9.));}
 col=mix(col*gain,haze,hk*(.75+.5*pow(1.-nv,2.)));gl_FragColor=vec4(col,smoothstep(.0,.09,nv));
 #include <colorspace_fragment>
 }`});
const halo=()=>new THREE.ShaderMaterial({uniforms:{c:{value:new THREE.Color('#7fc0ff')},k:{value:.6},sun:{value:V(1,.6,.6)}},side:THREE.BackSide,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,
 vertexShader:'varying vec3 wn,wp;void main(){wn=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
 fragmentShader:'varying vec3 wn,wp;uniform vec3 c,sun;uniform float k;void main(){vec3 N=normalize(wn),E=normalize(cameraPosition-wp);float a=max(-dot(N,E),0.);gl_FragColor=vec4(c*pow(smoothstep(0.,.62,a),2.6)*k*(.35+.8*smoothstep(-.5,.5,dot(N,normalize(sun)))),1.);}'});
const geo=new THREE.SphereGeometry(1,96,64);
export function mkEarth(){const g=new THREE.Group();g.m=new THREE.Mesh(geo,mat());g.h=new THREE.Mesh(geo,halo());g.h.scale.setScalar(1.13);g.add(g.m,g.h);g.u=g.m.material.uniforms;g.hu=g.h.material.uniforms;g.visible=false;scene.add(g);
 g.set=(o={})=>{g.u.t.value=o.t??0;g.u.sun.value.set(...(o.sun??[1,.6,.6]));g.hu.sun.value.set(...(o.sun??[1,.6,.6]));g.u.haze.value.set(o.haze??'#fff');g.u.hk.value=o.hk??0;g.u.heat.value=o.heat??0;g.u.cd.value.set(...(o.cd??[0,-1,0]));g.u.air.value.set(o.air??'#7fc0ff');g.hu.c.value.set(o.air??'#7fc0ff');g.hu.k.value=o.halo??.6;g.u.gain.value=o.gain??1;g.u.c0.value=o.c0??-.2;g.u.c1.value=o.c1??.95;g.u.off.value.set(...(o.off??[0,0,0]));g.m.rotation.set(...(o.rot??[0,0,0]));return g};return g}
const S=mkEarth();for(const m of[S.m,S.h]){m.material.depthTest=false;m.material.depthWrite=false;m.frustumCulled=false}
S.m.material.blending=THREE.CustomBlending;S.m.material.blendSrc=THREE.SrcAlphaFactor;S.m.material.blendDst=THREE.OneMinusSrcAlphaFactor;S.h.material.transparent=false;S.h.renderOrder=-9;S.m.renderOrder=-8;
export const skyE=S;
/* dir: direction from the camera, a: angular radius in radians. Call after the camera is set. */
export const skyEarth=(dir,a,o)=>{S.set(o);S.visible=true;const c=getCam();S.position.copy(c.position).add(V(...dir).normalize().multiplyScalar(100));S.scale.setScalar(100*Math.sin(a));S.updateMatrixWorld(true)};
