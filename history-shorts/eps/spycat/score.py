import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# sixties lounge-spy in A minor: bongos, bass flute, twangless organ, cimbalom-like clav; purring where the cat takes over
FL,BS,OR,CV,ST,VB=0,1,2,3,4,5
for c,p,r in((FL,75,65),(BS,33,30),(OR,16,50),(CV,7,45),(ST,48,70),(VB,11,75),(9,0,40)):prog(c,p,r)
RF='a2 r c3 a2 r e3 eb3 d3';SC='e5:2 a5 g5:2 e5 d5 eb5 | e5:3 c5 a4:4 | d5:2 f5 e5:2 d5 c5 b4 | c5:2 b4:2 a4:4'
def bon(a,b,u,v=62):
    for i in range(int((b-a)/u)):n(9,a+i*u,[60,61,60,60,61,60,61,61][i%8],.08,v+(14 if i%8 in(0,3,6) else 0)-(i%2)*8)
def lounge(a,b,u=.13,v=78,c=FL,m=SC,mv=80,ch='Am7 Am7 Dm7 E7',rf=1,tr=0):
    bon(a,b,u);chs=ch.split();t=a;i=0
    while t<b-.1:
        x=chs[i%len(chs)];d_=min(u*8,b-t);r0,q=__import__('band').ch(x)
        if rf:mel(BS,t,t+d_,RF,u,v,tr=(r0-9+6)%12-6)
        for k in(1,4,6):
            if t+k*u<b-.05:[n(OR,t+k*u,58+(z-10)%12,u*.7,46) for z in q[1:]]
        t+=u*8;i+=1
    if m:mel(c,a,b,m,u,mv,tr=tr)
lounge(.02,s('a2')-.1,.125)
b=s('a2')-.05;lounge(b,s('a3')-.1,.14,70,CV,'a4 c5 e5 c5 a4 r g#4 r | d4 f4 a4 f4 d4 r e4 r',72,'Am Dm')
c=s('a3')-.05;back(c,s('a4')-.1,'Am',.16,'tick',BS,None,60);mel(FL,c,s('a4')-.1,'e4 r g4 r a4:2 c5:2',.16,72)
d=s('a4')-.05;lounge(d,s('a5')-.1,.135,72,VB,'e5 a5 c6 e6 d6 c6 b5 g#5 | f5 a5 d6 f6 e6 d6 c6 b5',70,'Am7 Dm7 E7 Am7')
f=s('a5')-.05;k=w('a5','acoustic')-.08;back(f,k-.04,'E7',.12,'tick',BS,None,64);roll(f,k-.05,60,34,84,.06);hit(k,'Am7',(ST,OR,BS),.6,92);n(VB,k,88,.8,80);n(VB,k+.1,95,.8,74)
g=s('a6')-.05;mel(CV,g,s('a7')-.12,'a4 r g#4 r g4 r f#4 r',.13,72)
h=s('a7')-.05;n(BS,h,33,1.0,60)
i0=s('a8')-.05;b1=w('a8','bored')-.4;g1=w('a8','goes')-.08;lounge(i0,b1,.14,68,FL,'c5 d5 e5:2 g5 e5 c5:2',74,'C F');mel(CV,b1,g1-.05,'e4:3 eb4:3 d4:4',.17,62);lounge(g1,s('a9')-.1,.1,78,FL,'a5 b5 c6 d6 e6 d6 c6 a5 | f5 a5 d6 a5 g#5 b5 e6 b5',86,'Am7 Dm7')
l=s('a9')-.05;m_=w('a9','millions')-.1;back(l,m_,'Am Dm',.17,'pad',BS,ST,52);hit(m_,'E7',(ST,OR,BS),.35,88);mel(VB,m_+.3,s('a10')-.05,'e6 d6 b5 g#5 e5 d5',.09,76,loop=False)
o=s('a10')-.05;H=w('a10','hit')+.08;lounge(o,H-.7,.13,72,FL,'e5:2 a5 g5:2 e5 d5 eb5',74,'Am7')
for i in range(6):n(ST,H-.65+i*.1,60+i*2,.1,60+i*7)
p=s('a11')-.05;x=w('a11','the')-.1;back(p,x,'F G',.16,'oom',BS,OR,56,c0=60);mel(CV,p,x,'c5 a4 f4:2 d5 b4 g4:2',.16,70);back(x,s('a12')-.1,'C F G7 C',.17,'arp',BS,VB,54,c0=66);mel(FL,x,s('a12')-.1,'e5:2 g5:2 c6:3 b5 a5:2 g5:2',.17,70)
q=s('a12')-.05;y=w('a12','gave')-.1;back(q,y,'Dm E7',.17,'pad',BS,ST,54);mel(CV,q,y,'d5 c5 b4 a4 g#4 b4 e4:2',.17,66);mel(BS,y,s('a13')-.08,'e3 d3 c3 b2 a2:2',.13,80,loop=False)
r=s('a13')-.05;z=w('a13','cat')-.1;bon(r,z,.14,54);mel(BS,r,z,RF,.14,70);lounge(z,D-.65,.105,80,mv=88);hit(D-.6,'Am7',(ST,OR,BS),.55,94);n(VB,D-.6,88,.55,80)
mus=gate(render_score(),[(H+.0,p-.03,.0)])
pr=lambda d_:fade(bp(noise(d_),60,420)*(np.sin(2*np.pi*24*tt(d_))>.1),.1,.2)
put(.3,meow(1),.16);put(b,bird(2600),.07,.5);put(b+.4,vox(150,120,.3,.6,200,1500,.1),.14,-.3);put(b+.9,vox(170,130,.35,.6,200,1500,.1),.14,.3);feet(c,c+1.0,.13,.10,320);put(c+1.2,meow(1.15),.14)
put(w('a4','microphone')-.1,clack(),.4);put(w('a4','antenna')-.1,creak(.25,240),.25)
for i in range(4):put(w('a4','antenna')+.2+i*.35,tones([1400,1800],.07),.05)
put(h+.1,pr(s('a8')-h-.2),.35);put(w('a7','cat')+.25,meow(.95),.24);put(i0,rep and fade(bp(noise(.5),500,2600)*(np.sin(2*np.pi*7*tt(.5))>0),.02,.05),.22);put(b1+.2,pr(.9),.3);put(g1,vox(300,420,.35,.5,300,2400),.13);feet(g1,l-.1,.10,.18,300)
put(m_,crowd(.8),.05);rep(m_,o-.1,.2,lambda:paper(.35),.10,.6)
put(o,eng(H-o,60,95),.14);put(H-.62,honk(330,.45),.26);put(H-.45,fade(bp(noise(.5),1800,3600)*(1+.4*np.sin(2*np.pi*31*tt(.5))),.02,.08),.35);put(H+.05,thunk(75),.7)
put(x,pr(s('a12')-x),.32);put(x+.6,meow(1.05),.12);put(q,thunk(110),.4);put(y+.3,meow(.9),.14);put(r,paper(.4),.35);put(z,whoosh(.25),.25);put(D-.55,meow(1.1),.18)
finish(mus,.05,.35)
