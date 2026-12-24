// Extra shelf shared by the "what if" and money shorts: starfield, coins, courtroom, penguin, paper money, speech props.
import * as S from './stock.js';
const {THREE,V,M,mesh,box,ball,cyl,grp,many,hash,mk,prop,scene,getCam,LIT,MET,sign,art,inn,land,bake,PI,sin,cos,abs}=S;
const st=many(new THREE.IcosahedronGeometry(1,0),new THREE.MeshBasicMaterial({color:'#e8eeff'}),220);
export const starsky=()=>st(i=>{const c=getCam().position,a=hash(i*1.3)*6.28,h=hash(i*2.7)*2-1,r=Math.sqrt(1-h*h);return{p:V(c.x+cos(a)*r*90,c.y+h*90,c.z-abs(sin(a)*r*90)-6),s:.09+hash(i+.5)**4*.32}});
export const SPACE={top:'#02030a',bot:'#060a1c',puffs:0,stars:0,glow:0,fog:'#02030a',far:900,hi:.5,si:2.6,range:12,dir:[-8,4,5]};
const bB=(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='#f7931a';c.beginPath();c.arc(w/2,h/2,w*.47,0,7);c.fill();c.strokeStyle='#ffd27a';c.lineWidth=w*.05;c.beginPath();c.arc(w/2,h/2,w*.4,0,7);c.stroke();c.fillStyle='#fff';c.font=`800 ${h*.58}px Baloo`;c.textAlign='center';c.textBaseline='middle';c.fillText('B',w*.51,h*.55);for(const y of[.17,.74])for(const x of[.43,.53])c.fillRect(w*x,h*y,w*.05,h*.1)};
/* bitcoin, face to +z */
export const btc=(r=.5)=>mk(g=>{const c=cyl(g,'#ffb030',r,r,r*.2,0,0,0,40);c.rotation.x=PI/2;for(const s of[1,-1]){const a=art(g,r*1.96,r*1.96,0,0,s*r*.108,bB,{a:1,em:.25});if(s<0)a.rotation.y=PI}});
export const goldN=n=>many(new THREE.CylinderGeometry(.16,.16,.045,20),M('#ffb428',{roughness:.35,metalness:.3,emissive:'#c86a00',emissiveIntensity:.35}),n);
export const billN=n=>many(new THREE.BoxGeometry(.4,.015,.2),'#7ac07a',n);
export const cashG=(n=4)=>mk(g=>{for(let i=0;i<n;i++){box(g,'#7ac07a',.62,.07,.3,(hash(i)-.5)*.05,i*.075,0,.01);box(g,'#f4f0e0',.14,.075,.31,(hash(i)-.5)*.05,i*.075,0,.005)}});
export const courtSet=(n='court')=>inn(n,{wall:'#8a6844',wains:'#5a3a22',wh:2.4,trim:'#d8b060',fc:['#6a4a34','#745240','#5e402c'],w:9,d:8,z:-2.8,add:s=>{box(s,'#5a3420',3.4,2.0,1.1,0,1.0,-1.3,.05);box(s,'#7a4a2c',3.7,.16,1.4,0,2.05,-1.3,.03);box(s,'#6a4026',2.6,1.2,.08,0,1.0,-.73,.02);cyl(s,'#d8b060',.42,.42,.06,0,1.05,-.68,28).rotation.x=PI/2;for(const x of[-1.65,1.65])cyl(s,'#d8b060',.03,.03,4,x,2.4,-2.4,8);box(s,'#2a6a4a',.7,1.6,.06,-1.98,3.3,-2.4,.02);box(s,'#8a2a3a',.7,1.6,.06,1.98,3.3,-2.4,.02)}});
export const gavel=mk(g=>{cyl(g,'#7a4424',.04,.05,.8,0,0,0,10).rotation.x=PI/2;const h=cyl(g,'#8a5230',.17,.17,.5,0,0,.42,18);h.rotation.z=PI/2;for(const s of[-1,1]){const q=cyl(g,'#d8b060',.18,.18,.05,s*.16,0,.42,18);q.rotation.z=PI/2}});
/* k: 1 up .. 0 down */
export const knock=(c,k,x=-.75,y=2.32,z=-1.0)=>{const p=V(x,y+k*.55,z);S.show(gavel,p.x,p.y,p.z,-k*.7,.25,0);c.reach('R',V(p.x-.08,p.y+.02,p.z-.36))};
export const spadeG=()=>mk(g=>{cyl(g,'#a87440',.035,.035,1.2,0,.6,0,10);box(g,'#a87440',.26,.06,.06,0,1.2,0,.02);box(g,MET('#c0c8d0'),.32,.42,.05,0,-.18,0,.03)});
export const frameG=(w,h,draw,f='#c8983a')=>mk(g=>{box(g,f,w+.2,h+.2,.08,0,0,0,.03);art(g,w,h,0,0,.045,draw)});
export const calG=(top,big)=>mk(g=>{box(g,'#fff',1.0,1.15,.06,0,0,0,.03);box(g,'#d8303c',1.0,.32,.08,0,.42,0,.03);sign(g,top,.8,.24,0,.42,.045,{bg:null,c:'#fff'});sign(g,big,.8,.66,0,-.12,.035,{bg:null,c:'#1c1c24'})});
export const mooG=()=>mk(g=>{ball(g,LIT('#fff4d0',1.15,'#ffe6a8'),1,0,0,0);for(const[x,y,r]of[[-.35,.26,.2],[.26,.38,.13],[.15,-.24,.25],[-.38,-.32,.12],[.56,.03,.12]])ball(g,LIT('#e4d4a4',.8,'#d8c488'),r,x,y,Math.sqrt(1-x*x-y*y),1,1,.12)});
/* cloud-shaped thought bubble; put things in front of it */
export const bubble=mk(g=>{const m=M('#ffffff',{emissive:'#ffffff',emissiveIntensity:.25});for(let i=0;i<9;i++){const a=i/9*2*PI;ball(g,m,.42,cos(a)*.75,sin(a)*.48,0,1,1,.3)}ball(g,m,.8,0,0,0,1.15,.8,.2);ball(g,m,.13,-.75,-.95,.02,1,1,.4);ball(g,m,.08,-.95,-1.2,.02,1,1,.4)});
export const penguin=(c,o={})=>{const g=prop(grp(scene)),b=grp(g);ball(b,'#22283a',.42,0,.62,0,1,1.35,.92);ball(b,'#f8fbff',.34,0,.55,.14,1,1.35,.85);const h=grp(b,0,1.22,.02);ball(h,'#22283a',.31,0,.05,0);const ey=[];for(const e of[-1,1]){ball(h,'#fff',.1,e*.12,.09,.22,1,1.1,.6);ey.push(ball(h,'#12141c',.05,e*.115,.09,.285,1,1.1,.5))}const k=mesh(new THREE.ConeGeometry(.08,.22,10),M('#ffa030'),0,-.02,.36,h);k.rotation.x=PI/2;if(c){const f=mesh(new THREE.TorusGeometry(.25,.085,8,22),M(c),0,1.0,.02,b);f.rotation.x=PI/2;box(b,c,.15,.42,.07,.15,.78,.38,.03).rotation.z=.12}g.w=[-1,1].map(e=>{const w=grp(b,e*.38,.9,0);box(w,'#1c2232',.09,.6,.26,e*.03,-.26,0,.04);return w});for(const e of[-1,1])box(g,'#ffa030',.24,.07,.34,e*.17,.04,.12,.03);g.b=b;g.h=h;g.go=(x,z,ry,y,T,sh=0)=>{S.show(g,x,y,z,0,ry,0);b.position.x=sin(T*46)*.018*sh;b.rotation.z=sin(T*2+x)*.04;h.rotation.set(0,sin(T*1.4+x)*.2,0);ey.forEach(q=>q.scale.y=.05*(((T+x)%2.9)<.12?.15:1.1));g.w.forEach((w,i)=>{w.rotation.set(0,0,(i?1:-1)*(.12+.1*sh*abs(sin(T*20))))});return g};return g};
/* a dog from the animal shelf */
export const dogG=(c,b,o={})=>S.critter('cat',{c,b,L:.95,W:.4,H:.42,leg:.44,nu:.2,nf:.12,hs:.46,sn:[.22,.17,.2,b],ear:'flop',cat:0,nose:'#1c1416',...o});
