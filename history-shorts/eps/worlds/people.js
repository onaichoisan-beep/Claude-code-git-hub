// Pixel people: boxes at one shared pixel size, with elbows, knees, layered hair, coats and a hand lantern.
import {THREE,V,lit,hash,clamp,lerp} from './vox.js';
const U=.058;
const pt=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');for(let y=0;y<h;y++)for(let x=0;x<w;x++){g.fillStyle=f(x,y);g.fillRect(x,y,1,1)}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.magFilter=t.minFilter=THREE.NearestFilter;t.generateMipmaps=false;return t};
let sd=1;const tone=(h,k)=>{const c=new THREE.Color(h);const q=c.getHSL({});c.setHSL(q.h,q.s,clamp(q.l*k));return '#'+c.getHexString()};
export function rig(S){
 /* px box: w,h,d in pixels; paint(face,x,y,w,h)-> colour or null; faces r l u d f b */
 const bx=(p,w,h,d,x,y,z,col,paint,o={})=>{const s=sd++;const F=[[d,h,'r'],[d,h,'l'],[w,d,'u'],[w,d,'d'],[w,h,'f'],[w,h,'b']];const ms=F.map(([a,b,f])=>{a=Math.max(1,Math.round(a));b=Math.max(1,Math.round(b));return lit(new THREE.MeshLambertMaterial({map:pt(a,b,(i,j)=>{const c=paint?.(f,i,j,a,b)??col;return tone(c,.93+.14*hash(i+s*7,j,f.charCodeAt(0)))})}),S,{em:o.em})});const m=new THREE.Mesh(new THREE.BoxGeometry(w*U,h*U,d*U),ms);m.position.set(x*U,y*U,z*U);m.castShadow=m.receiveShadow=true;p.add(m);return m};
 const G=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x*U,y*U,z*U);p.add(g);return g};
 return{bx,G,
 person(o){const root=new THREE.Group(),hip=G(root,0,12,0),tor=G(hip,0,0,0),P={root,hip,tor,o};
  bx(tor,8,12,4,0,6,0,o.top,o.topPaint);
  const head=P.head=G(tor,0,12,0);bx(head,8,8,8,0,4,0,o.skin,(f,x,y)=>{if(f!=='f')return null;if((y===4||y===3)&&(x===1||x===6))return'#ffffff';if((y===4||y===3)&&(x===2||x===5))return y===3?'#231a22':o.iris;if(y===5&&(x===1||x===6))return tone(o.blush,1);if(y===6&&(x===3||x===4))return tone(o.blush,.82);return null});
  P.eyes=bx(head,6,2.1,.3,0,3.95,4.05,o.skin,(f,x,y)=>f==='f'&&y===1&&(x===0||x===1||x===4||x===5)?'#4a2c28':null);P.eyes.visible=false;
  for(const[k,q]of[['L',1],['R',-1]]){const l=G(hip,q*2,0,0);bx(l,3.9,6.2,3.9,0,-3,0,o.legs);const kn=G(l,0,-6,0);bx(kn,3.8,6,3.8,0,-3,0,o.legs,(f,x,y,w,h)=>y>=h-3?o.boots:null);bx(kn,4.2,2.6,5,0,-4.8,.5,o.boots);
   const a=G(tor,q*5.6,11,0);bx(a,3.4,6.6,3.9,0,-2.4,0,o.top);const el=G(a,0,-5.4,0);bx(el,3.3,5.6,3.8,0,-2.4,0,o.top,(f,x,y,w,h)=>y>=h-1?o.cuff??o.top:null);bx(el,3,1.9,3.4,0,-5.6,0,o.glove??o.skin);const h=G(el,0,-6.4,0);
   P['l'+k]=l;P['k'+k]=kn;P['a'+k]=a;P['e'+k]=el;P['h'+k]=h}
  o.dress?.(P,bx,G);
  P.pose=(q)=>{for(const k in q){const v=q[k];if(P[k]?.rotation)P[k].rotation.set(...v)}return P};
  P.walk=(ph,a=.55,carry)=>{const s=Math.sin(ph);P.lL.rotation.x=-s*a;P.lR.rotation.x=s*a;P.kL.rotation.x=Math.max(0,Math.cos(ph))*a*1.3;P.kR.rotation.x=Math.max(0,-Math.cos(ph))*a*1.3;P.aL.rotation.x=s*a*.8;P.eL.rotation.x=-.25*a/.55;if(!carry){P.aR.rotation.x=-s*a*.8;P.eR.rotation.x=-.25*a/.55}P.hip.position.y=12*U-(1-Math.abs(Math.cos(ph)))*.035*a/.55;P.tor.rotation.y=s*.07*a};
  return P},
 lantern(col,frame='#2e3040'){const g=new THREE.Group();bx(g,3.4,.8,3.4,0,-6.2,0,frame);bx(g,3.4,.8,3.4,0,-2,0,frame);bx(g,1.8,.7,1.8,0,-1.3,0,frame);const c=lit(new THREE.MeshLambertMaterial({color:'#000'}),S,{em:0});const m=new THREE.Mesh(new THREE.BoxGeometry(2.5*U,3.4*U,2.5*U),new THREE.MeshBasicMaterial({color:new THREE.Color(col).multiplyScalar(5)}));m.position.y=-4.1*U;g.add(m);g.core=m;for(const x of[-1,1])for(const z of[-1,1])bx(g,.5,3.6,.5,x*1.4,-4.1,z*1.4,frame);bx(g,.4,1.4,.4,-.9,-.5,0,frame);bx(g,.4,1.4,.4,.9,-.5,0,frame);bx(g,2.2,.4,.4,0,.1,0,frame);g.scale.setScalar(1.25);return g},
 beast(o){const root=new THREE.Group(),b=G(root,0,o.leg,0),P={root,b};bx(b,o.w,o.h,o.len,0,o.h/2,0,o.col,o.paint);const n=P.head=G(b,0,o.h*.9,o.len/2-.3);bx(n,o.hw,o.hw*.85,o.hw*.85,0,o.hw*.35,o.hw*.3,o.col,(f,x,y)=>f==='f'&&y===1&&(x===0||x===Math.round(o.hw)-1)?o.eye:null);bx(n,o.hw*.45,o.hw*.35,o.sn,0,o.hw*.18,o.hw*.72+o.sn/2,o.muz);bx(n,1,.7,.4,0,o.hw*.3,o.hw*.75+o.sn,'#2a1c1c');for(const q of[-1,1])bx(n,1.3,1.8,.8,q*o.hw*.32,o.hw*.95,o.hw*.2,o.ear);P.legs=[];for(const x of[-1,1])for(const z of[-1,1]){const l=G(b,x*(o.w/2-.7),.4,z*(o.len/2-1));bx(l,1.3,o.leg+.4,1.3,0,-o.leg/2,0,o.sock);P.legs.push(l)}
  P.tail=G(b,0,o.h*.8,-o.len/2+.3);let t=P.tail;P.t=[];for(let i=0;i<o.tn;i++){bx(t,o.tw*(o.fluf?(1+Math.sin((i+.6)/o.tn*3)*.7):1),o.tw*(o.fluf?(1+Math.sin((i+.6)/o.tn*3)*.7):1),2.2,0,0,-1,i>=o.tn-1?o.tip:o.col);t=G(t,0,0,-1.9);P.t.push(t)}return P}}}
export {U};
