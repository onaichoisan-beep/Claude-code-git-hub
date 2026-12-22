import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# D dorian estampie: shawm, recorder, hurdy drone, frame drum. Speeds up with the crowd; cut dead on 'It got worse'.
REC,SHM,DRN,LUT,TOM,BEL,CHO,DR=0,1,2,3,4,5,6,9
for c,p,r in((REC,74,70),(SHM,111,60),(DRN,109,60),(LUT,24,60),(TOM,116,55),(BEL,14,90),(CHO,52,100),(DR,0,40)):prog(c,p,r)
T1=[(74,1),(77,.5),(76,.5),(74,1),(72,1),(74,.5),(76,.5),(77,1),(81,2),(79,1),(77,.5),(76,.5),(74,1),(76,1),(72,.5),(71,.5),(72,1),(74,2),(81,1),(83,.5),(81,.5),(79,1),(77,1),(79,.5),(77,.5),(76,1),(74,2),(77,1),(76,.5),(74,.5),(72,1),(69,1),(71,.5),(72,.5),(76,1),(74,2)]
def beat(a,b,u0,u1=None,lv=1,drone=True,mel=(REC,),v=76,pull=0):
    """6/8-ish drum + tune; the beat length goes from u0 to u1"""
    u1=u1 or u0;t=a;i=0;grid=[]
    while t<b-.03:
        k=(t-a)/(b-a);u=u0+(u1-u0)*k;grid.append((t,u));
        n(TOM,t,(45,57,52,57)[i%4],.2,(96,58,80,62)[i%4]*lv)
        if lv>.6:n(TOM,t+u/2,60,.1,46*lv);n(DR,t+u/2,54,.1,34*lv)
        if i%2==0:n(LUT,t,38 if i%8<6 else 36,u*1.6,62*lv);n(LUT,t+u/2,45 if i%8<6 else 43,u,48*lv)
        t+=u;i+=1
    if drone:
        n(DRN,a,50,b-a,46*lv);n(DRN,a,57,b-a,40*lv)
    bt=0.0
    def at(x):
        j=int(x)
        if j>=len(grid):return None
        return grid[j][0]+(x-j)*grid[j][1],grid[j][1]
    j=pull
    while True:
        p,l=T1[j%len(T1)];q=at(bt)
        if q is None:break
        for m in mel:n(m,q[0],p-(12 if m==SHM else 0),min(l*q[1]*.86,b-q[0]),v if m==REC else v-10)
        bt+=l;j+=1
cut=s('a8')-.05
beat(.02,s('a2')-.1,.29,.27,.9)
beat(s('a2')-.1,s('a3')-.05,.26,.22,.95,mel=(REC,),pull=9)
# a3: no music at all
a=s('a4')+.06
for i in range(int((w('a4','joined')-.1-a)/.37)+1):n(TOM,a+i*.37,45,.2,70)
beat(w('a4','joined')-.06,s('a5')-.1,.25,.24,.8)
beat(s('a5')-.1,s('a6')-.12,.24,.19,1,mel=(REC,SHM),v=80,pull=17)
# councillors: lute + bassy plod
a=s('a6')-.05;m=w('a6','more')-.06;seq(LUT,a,[(50,1),(57,.5),(53,.5),(55,1),(52,1),(50,1),(48,1),(50,2)],.27,66,1.1)
for i in range(3):n(BEL,m+i*.11,(74,81,86)[i],.6,60)
g=s('a7')-.08
z=g+.42
for i in range(5):n(TOM,w('a7','hired')-.62+i*.1,57,.1,50+i*9)
beat(w('a7','hired')-.06,cut,.185,.15,1,mel=(REC,SHM),v=86,pull=0)
# a8: silence, a9: bell and low choir
b=s('a9')-.1;e=s('a10')-.12
for p in(38,45,50,53):n(CHO,b,p,e-b,58)
n(BEL,b+.1,50,2.4,64);n(BEL,w('a9','danced')-.05,49,2.4,64)
a=s('a10')-.05;t=a;i=0
while t<s('a11')-.2:n(LUT,t,(62,65,64,60,62,57,59,60)[i%8],.2,62);n(LUT,t,(50,45)[i//2%2],.3,48) if i%2==0 else None;t+=.2;i+=1
a=s('a11')-.08;e=s('a12')-.12;q=(e-a)/4
for i,ch in enumerate(((50,57,62,65),(48,55,64,67),(53,57,60,65),(50,57,62,66))):
    for p in ch:n(CHO,a+i*q,p,q*1.1,60)
seq(REC,a,[(69,2),(72,1),(74,2),(72,1),(69,2),(67,1),(66,3)],(e-a)/12,54)
a=s('a12')-.05;seq(REC,a,[(74,1),(77,.5),(76,.5),(74,1),(72,1),(74,2)],.3,48)
y=w('a12','why')-.06
t=y+.16
for i in range(3):n(TOM,t+.1+i*.39,45,.2,66+i*8)
beat(y+.72+.42,D-.05,.2,.18,1,mel=(REC,SHM),v=84)
mus=render_score();mus=gate(mus,[(s('a3')-.04,s('a4')+.04,.0),(m+.75,g+.0,.25),(cut,b-.02,.0)])
def crowdf(d,r,lv=1):
    y=np.zeros(int(d*SR)+1);t=0
    while t<d-.15:q=step(.1,R.uniform(80,150));i=int(t*SR);y[i:i+len(q)]+=q*R.uniform(.3,1);t+=1/r*R.uniform(.6,1.4)
    return y
def feet2(a,b,f=2.2,g=.55):
    t=a;k=0
    while t<b-.1:put(t,step(.1,120+20*(k%2)),g,(-1)**k*.12);t+=1/f;k+=1
def pant(d=.32,g=1):return fade(bp(noise(d),500,2600),d*.35,d*.5)*g
feet2(.1,F0:=w('a1','a')-.06);
for i in range(int((w('a1','started')-w('a1','a'))/.33)):put(w('a1','a')+i*.33,step(.09,150),.4,-.4+i*.08)
feet2(w('a1','started')-.06,s('a3')-.08);
for i in range(3):put(s('a2')-.08+(i/2.75+.12)*(s('a3')-s('a2')),whoosh(.5,300,1500),.07)
# no music: only wind, her steps, her breath
put(s('a3')-.06,fade(bp(noise(s('a4')-s('a3')+.05),250,900),.1,.1),.035);feet2(s('a3')-.05,s('a4')-.1,2.2,.45)
for i in range(6):put(s('a3')+.1+i*.42,pant(),.09)
put(s('a3')+.35,bird(),.10,.5)
a=s('a4')+.06
for i in range(3):put(a+i*.37,step(.1,140),.7)
put(w('a4','joined')-.06,crowdf(s('a5')-w('a4','joined'),14),.25);put(s('a5')-.1,fade(crowdf(s('a6')-s('a5'),46),.6,.05),.30);put(s('a5')-.1,fade(rumble(s('a6')-s('a5'),40,140),1.0,.1),.07)
put(s('a6')-.05,thunk(220),.5);put(s('a6')+.8,fade(bp(noise(.3),400,1200),.1,.15),.05);put(m-.02,chime(1760,.8),.05)
put(g,whoosh(.45,150,900),.2);put(z,thunk(70),1.0);put(z,boom(.8,55,4),.5)
for i in range(4):put(z+.12+i*.12,thunk(260+i*15),.5,(-1)**i*.3)
put(w('a7','hired'),crowdf(cut-w('a7','hired'),26),.2)
put(cut,fade(crowdf(b-cut+.1,60),.01,.12),.42);put(cut,fade(rumble(b-cut+.1,30,120),.02,.1),.16)
for i in range(5):put(cut+.1+i*.22,pant(.4,1),.08,R.uniform(-.7,.7))
feet2(b,w('a9','danced')-.1,1.25,.45);put(b,fade(crowdf(e0:=s('a10')-s('a9'),12),.1,.4),.12)
for i in range(6):put(b+.2+i*.55,pant(.5),.08,(-1)**i*.3)
put(s('a10')-.06,paper(.3),.3)
for i in range(3):put(s('a10')+.25+i*.55,thunk(170+30*(i%2)),.35,(-1)**i*.4)
put(s('a11')-.05,fade(crowdf(w('a11','shrine')-s('a11'),12),.1,.2),.13);put(w('a11','shrine')-.2,chime(523,2.2),.07)
put(s('a12'),fade(bp(noise(D-s('a12')),200,1000),.2,.1),.012);put(s('a12')+.2,bird(2700),.12,-.4)
for i in range(int((w('a12','sure')-s('a12'))/.2)):put(s('a12')+i*.2,step(.08,170),.3,.4-i*.05)
for i in range(3):put(t+.1+i*.39,step(.1,150),.8)
feet2(y+1.14,D-.05,2.4,.6)
finish(mus,.05,.3)
