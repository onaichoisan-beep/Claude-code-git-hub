import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# doo-wop ballad in C on an old record: triplet piano, vocal oohs, sax, brushed kit; it wears down to a music-hall organ, then comes back as a TV theme
PN,OO,SX,BS,OG,GT,AH=0,1,2,3,4,5,6
for c,p,r in((PN,0,45),(OO,53,65),(SX,66,50),(BS,32,25),(OG,18,55),(GT,26,50),(AH,52,75),(9,0,35)):prog(c,p,r)
U=.155
CH='C Am F G7'
def doo(a,b,ch=CH,u=U,v=62,oo=1,dr=1):
    i=0;t=a;cs=ch.split()
    while t<b-.05:
        x=cs[(i//6)%len(cs)];p=voic(x,64);r=bass(x)
        [n(PN,t,q,u*.8,v+(8 if i%3==0 else -8)) for q in p]
        if i%3==0:n(BS,t,(r,r+7 if r<43 else r-5)[(i//3)%2],u*2.6,v+12)
        if oo and i%6==0:[n(OO,t,q,min(u*5.8,b-t),v-10) for q in p]
        if dr:
            if i%6==0:n(9,t,36,.1,v+8)
            if i%6==3:n(9,t,38,.1,v+4)
            n(9,t,42,.05,v-22)
        t+=u;i+=1
M1='g5:4 e5:2 c5:3 e5:3 | a5:4 g5:2 e5:3 d5:3'
M2='c6:3 b5:3 a5:3 g5:3 | a5:2 g5:2 f5:2 d5:3 g5:3'
a1=.02;va=w('a1','vanished')+.17;yo=w('a1','your')-.1
doo(a1,va,'C',.13,72);mel(SX,a1,va,'g5:3 e5 g5 c6:3',.13,80,loop=False)
n(PN,yo,72,1.4,46);n(PN,yo+.35,76,1.1,42);n(PN,yo+.7,79,.9,42)
b=s('a2')-.05;l=w('a2','lights')-.1;doo(b,l+.3,'C Am',.15,58);mel(OO,l+.3,s('a3')-.1,'e5:3 d5:3 c5:3 b4:3 a4:3',.17,56,1,loop=False);back(l+.3,s('a3')-.1,'Am F',.2,'pad',BS,AH,48,per=6)
c=s('a3')-.05;be=w('a3','because')-.1;doo(c,be,'F',.16,56);back(be,s('a4')-.1,'Fm C',.19,'pad',BS,OO,54,per=6);mel(SX,be,s('a4')-.1,'c5:3 ab4:3 g4:2 a4 g4:4',.16,62,loop=False)
d=s('a4')-.05;to=w('a4','and')-.1;doo(d,to,'C',.12,68);mel(PN,d,to,'c6 e6 g6 e6 c6 e6',.12,72);back(to,s('a5')-.1,'Am',.16,'walk',BS,GT,72);mel(SX,to,s('a5')-.1,'a4:2 c5 d5:2 eb5 e5:2 c5 a4:3',.15,84,.8)
for q in range(int((s('a5')-.1-to)/.32)):n(9,to+q*.32,39,.08,74)
e=s('a5')-.05;tr=w('a5','then')-.1;doo(e,tr,'F G7',.14,60);mel(GT,e,tr,'c5 f5 a5 c6 a5 f5 d5 g5 b5',.14,66);doo(tr,s('a6')-.1,'C G7',.14,66);mel(OO,tr,s('a6')-.1,'e6:3 g6:3 f6:3',.14,68)
f=s('a6')-.05;br=w('a6','bridges')-.12;doo(f,br,'F Fm',.15,60);roll(br-.5,br,47,30,84,.07);n(BS,br,29,1.2,96);mel(OO,br,s('a7')-.1,'g5 f5 e5 d5 c5 b4 a4 g4',.1,70,1,loop=False)
g=s('a7')-.05;fo=w('a7','forest')-.1;doo(g,fo,'C Am F G7',.15,60);mel(SX,g,fo,M1,.15,72);back(fo,s('a8')-.05,'C',.14,'arp',BS,GT,60);
h=s('a8')-.05;p1=w('a8','plastic')-.08;bz=w('a8','bronze')-.08;back(h,p1,'Dm G7',.17,'pad',BS,OG,54,per=4);mel(OG,h,p1,'f5:2 d5 r g5:2 f5 r',.15,62);hit(p1,'C',(PN,OG),.2,82,cr=False);hit(bz,'F',(AH,OG),.9,80,cr=False)
k=s('a9')-.05;st=w('a9','still')-.1;doo(k,st,'C Am',.13,66);mel(SX,k,st,M2,.13,78);back(st,s('a10')-.1,'F Fm C',.2,'pad',BS,AH,56,per=5);mel(PN,st,s('a10')-.1,'a6:2 c7 ab6:2 c7 g6:2 e6:3',.17,56)
z=s('a10')-.05;re=w('a10','rerun')-.08;doo(z,re,'C Am F G7',.14,68);mel(SX,z,re,M2,.14,78);hit(re,'C',(PN,OG),.2,92);mel(OG,re,D-.1,'c6 g5 g5 a5 g5 r b5 c6:3',.1,92,.8,loop=False)
mus=render_score()
def crk(d):
    y=np.zeros(int(d*SR));
    for _ in range(int(d*16)):i=S.integers(0,max(1,len(y)-90)) if hasattr(S,'integers') else S.randint(0,max(1,len(y)-90));y[i:i+60]+=S.uniform(-1,1)*np.exp(-np.arange(60)/9)
    return y
put(a1,crk(D-.2),.05);put(a1,crowd(va-a1),.24);put(a1+.2,laugh(.7),.2);put(va,fade(bp(noise(.4),900,6000),.005,.35),.4);put(va,plink(1500),.3);put(yo,fade(bp(noise(1.3),2500,6000),.2,.5),.03)
for i in range(6):put(l+.05+i*.28,clack(),.4);put(l+.05+i*.28,thunk(90),.35)
put(l+1.6,fade(lp(noise(.5),300),.01,.4),.2);put(b,wind(s('a3')-b,280),.10);put(c+.4,lp(waves(s('a4')-c-.5,.6),1200),.4);rep(c+.3,s('a4')-.2,.4,lambda:splash(.55),.07,.6);put(w('a3','pumps')-.1,fade(lp(noise(.5),200)*np.sin(2*np.pi*9*tt(.5)),.01,.4),.3)
def woof(f_=300):return vox(f_,f_*.6,.13,.7,200,2200)
o=w('a4','get')-.1;put(o,thunk(150),.6)
for i,(q,f_) in enumerate(((.15,420),(.35,300),(.6,520),(.75,330))):put(o+q,woof(f_),.4,(-1)**i*.3)
put(to+.5,growl(.9),.35);put(w('a4','pack')+.1,woof(230),.4)
cr_=w('a5','crack')-.35
for i in range(9):put(cr_+i*.12,clack(),.22);put(cr_+i*.12,plink(500+i*60),.10)
for i in range(6):put(tr+.05+i*.13,thunk(120+i*10),.45)
put(f,waves(br-f,.3),.14);put(br,fade(vox(90,45,.8,.7,50,900,.05),.02,.4),.5)
for i in range(5):put(br+.55+i*.12,splash(.7),.22,(i-2)*.3);put(br+i*.1,clang(180+i*40,.6),.16)
rep(g,h-.1,.33,lambda:tones([S.uniform(2200,3400),S.uniform(2200,3400)],.05,.02),.05,.7);put(p1,squeak(1300),.22);put(p1+.12,squeak(1000),.18);put(bz,clang(420,1.4),.22);put(bz+.5,gullc(),.10)
put(k,fade(bp(noise(.4),800,6000),.01,.2),.16);put(k+.3,laugh(.9),.16);put(st,fade(np.sin(2*np.pi*np.cumsum(700+300*np.sin(2*np.pi*3*tt(1.8)))/SR),.3,.6),.03)
put(z,fade(bp(noise(D-z-.2),1500,5000),.1,.3),.012);rep(z,re-.2,.3,lambda:paper(.06),.14,.3);put(re+.05,laugh(1.0),.38);put(re+.3,vox(210,130,.55,.4,300,1500),.2)
finish(mus,.05,.4)
