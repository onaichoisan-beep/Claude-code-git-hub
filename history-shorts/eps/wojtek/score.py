import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# Polish village band: krakowiak (2/4, syncopated) & mazurka (3/4) in D. Original tune. Clarinet, fiddle, accordion, tuba, tapan.
CL,FD,AC,TU,PZ,GL,SN,BR,DR,ST=0,1,2,3,4,5,6,7,9,8
for c,p,r in((CL,71,50),(FD,40,55),(AC,21,45),(TU,58,40),(PZ,45,50),(GL,9,60),(SN,60,60),(BR,56,50),(DR,0,45),(ST,48,75)):prog(c,p,r)
I,IV,V7,vi=(38,(62,66,69)),(43,(62,67,71)),(45,(61,64,67)),(47,(62,66,71))
def krak(a,b,q,v=70,ch=(I,V7,I,V7,IV,I,V7,I),dr=True,ac=True,low=True):
    i=0;t=a
    while t<b-.06:                      # one step = eighth
        r,tr=ch[(i//4)%len(ch)];k=i%4
        if low and k in(0,2):n(TU,t,r if k==0 else r-5 if r>42 else r+7,q*.9,v+10)
        if ac and k in(1,3):
            for p in tr:n(AC,t,p,q*.45,v-14)
        if dr:
            if k in(0,2):n(DR,t,35,.08,v-4)
            if k in(1,3):n(DR,t,54,.05,v-22)
            if k==1:n(DR,t,38,.05,v-30)
        i+=1;t=a+i*q
def mel(c,a,nt,q,v,b,tr=0,arp=None):
    t=a
    for p,l in nt:
        if t>b-.05:break
        if p:
            n(c,t,p+tr,min(l*q*.92,b-t),v)
            if arp is not None:n(arp,t,p+tr+12,min(l*q*.5,b-t),v-20)
        t+=l*q
# krakowiak syncopation: short-long-short
A=[(69,1),(74,2),(73,1),(74,1),(78,2),(76,1),(74,1),(76,1),(73,1),(69,1),(74,3),(0,1),(71,1),(74,2),(79,1),(78,1),(76,1),(74,1),(78,1),(76,1),(73,1),(71,1),(73,1),(74,4)]
B=[(78,1),(81,2),(78,1),(79,1),(76,2),(73,1),(74,1),(78,1),(76,1),(74,1),(73,1),(76,2),(69,1),(78,1),(81,2),(83,1),(81,1),(79,1),(78,1),(76,1),(74,2),(74,2)]
Q=.2
a,b=.02,s('a2')-.1
krak(a,b,Q,72);mel(CL,a,A,Q,82,b,0,GL)
for p in(62,66,69,74):n(BR,b-.22,p,.2,84)
# Iran: curious, lullaby for the cub (3/4)
bb=w('a2','baby')-.3;a=s('a2')-.05
for i in range(int((bb-a)/.3)):n(PZ,a+i*.3,(50,57,50,56,50,57,53,56)[i%8],.2,64+i)
mel(CL,a+.6,[(62,1),(65,1),(64,1),(61,1),(62,2),(0,1),(65,1)],.3,58,bb-.05)
def lull(a,b,nt,q,v=58,c=FD):
    t=a;i=0;ch=(I,IV,V7,I)
    while t<b-.1:
        r,tr=ch[(i//3)%4]
        if i%3==0:n(PZ,t,r+12,q,v+4)
        else:
            for p in tr:n(PZ,t,p,q*.6,v-8)
        i+=1;t=a+i*q
    mel(c,a,nt,q,v+6,b,0,GL)
n(GL,bb+.02,86,.3,80);n(GL,bb+.12,90,.4,78)
g1=s('a4')-.12
lull(bb+.1,g1,[(78,2),(76,1),(74,2),(69,1),(71,1),(73,1),(74,1),(76,3),(78,2),(81,1),(79,2),(76,1),(74,1),(73,1),(76,1),(74,3)],.27)
# growing: stepwise tuba up
g=s('a4')-.05;l=w('a4','lot')-.08
for i in range(6):n(TU,g+i*.13,38+i*2,.12,72+i*4);n(CL,g+i*.13,62+i*2,.12,66+i*3)
for p in(38,50,57,62,66,69):n(BR,l,p,.45,92)
n(DR,l,49,.5,86);n(DR,l,35,.2,100)
# brawl & truck: krakowiak at full gallop
a=s('a5')-.05;rd=w('a5','rides')-.06;be=w('a5','and')-.06;b=s('a6')-.12
krak(a,be,.165,80);mel(FD,a,B,.165,88,be,0);mel(CL,a,B,.165,74,be,-3)
krak(be,b,.2,66,dr=False);mel(CL,be,[(78,1),(79,1),(78,1),(76,1),(74,2),(73,1),(74,3)],.2,74,b)
bz=w('a5','beer');n(TU,bz+.1,33,.35,88);n(BR,bz+.1,57,.3,70)
# ship: horn call; not allowed = flat stop
a=s('a6')-.05;pt=w('a6','and')-.05;nt=w('a6','not')-.05
for p,t0,d in((57,0,.3),(62,.3,.3),(66,.6,.6),(69,1.2,.5)):n(SN,a+t0,p,d,78)
for p in(38,50,57,62):n(ST,a,p,pt-a-.05,58)
for i in range(4):n(PZ,pt+i*.3,(50,49,48,47)[i],.2,70)
for p in(41,53,56,59):n(BR,nt,p,.4,82)
# enlist: snare march, stamps
a=s('a7')-.05;b=s('a8')-.12
nm=[w('a7',x)-.08 for x in('name','rank','number')]
krak(a,nm[0]-.05,.17,72);mel(CL,a,A,.17,80,nm[0]-.05)
for i,t in enumerate(nm):
    for p in((62,66,69),(62,67,71),(64,69,73))[i]:n(BR,t,p,.18,84);n(BR,t,p+12,.18,70)
    for k in range(3):n(DR,t+.22+k*.07,38,.03,46+k*8)
for p in(62,66,69,74,78):n(BR,nm[2]+.42,p,.3,80)
# Monte Cassino: minor, drums, low strings
a=s('a8')-.05;sd=w('a8','soldiers')-.05;b=s('a9')-.12
for p in(35,47,54,59):n(ST,a,p,sd-a,66)
for p in(35,47,54,59,62):n(ST,sd,p,(b-sd)/2,66)
for p in(38,50,57,62,66):n(ST,sd+(b-sd)/2,p,(b-sd)/2,72)
i=0;t=a
while t<b-.1:n(DR,t,41 if i%4 else 35,.1,(84,50,62,50)[i%4]);t+=.21;i+=1
mel(SN,sd,[(59,1),(62,1),(66,2),(64,1),(62,1),(66,1),(69,3)],(b-sd)/9.6,82,b)
# badge: krakowiak returns, brass
a=s('a9')-.05;b=s('a10')-.12
krak(a,b,Q,76);mel(BR,a,A,Q,84,b,-0);mel(CL,a,A,Q,70,b,12)
for p in(62,66,69,74):n(GL,w('a9','badge')-.05,p+12,.4,76)
# Edinburgh: slow air on fiddle over drone
a=s('a10')-.05;b=s('a12')-.12
for p in(38,45,50):n(AC,a,p,w('a11','old')-a,54)
for p in(43,50,55,59):n(ST,w('a11','old')-.05,p,(b-w('a11','old'))/2,54)
for p in(45,52,57,61):n(ST,w('a11','old')-.05+(b-w('a11','old'))/2,p,(b-w('a11','old'))/2,54)
mel(FD,a,[(69,1),(74,2),(76,1),(78,2),(81,1),(78,1),(76,1),(74,2),(71,2),(74,2),(78,1),(76,1),(74,1),(73,2),(71,1),(73,3)],(b-a)/24.5,72,b)
# corporal
a=s('a12')-.05;c_=w('a12','corporal')-.07;b=c_
krak(a,b,Q,72);mel(CL,a,A,Q,82,b,0,GL)
e=c_
for p in(38,50,57,62,66,69,74,78):n(BR if p<70 else CL,e,p,.35,88)
n(DR,e,49,.5,80);n(TU,e,38,.3,92)
for i in range(6):n(DR,e+.42+i*.05,38,.03,44+i*8)
for p in(38,50,57,62,66,69,74,78):n(BR if p<70 else CL,D-.42,p,.36,94)
n(TU,D-.42,38,.35,96);n(DR,D-.42,49,.4,86);n(DR,D-.42,35,.2,100)
mus=render_score()
def grr(d,f=70):x=tt(d);p=np.cumsum(f*(1+.12*np.sin(2*np.pi*4*x))*(1-.2*x/d))/SR;return lp(((p%1)-.5)*(.6+.4*np.sin(2*np.pi*27*x)),700)*np.sin(np.pi*x/d)**.6
def eng(d,f=36):x=tt(d);p=np.cumsum(f*(1+.05*np.sin(2*np.pi*3*x)))/SR;return lp((p%1<.3)*1.-.3,520)
def bubble():x=tt(.12);f=R.uniform(300,520);return np.sin(2*np.pi*np.cumsum(f*(1+2.2*x/.12))/SR)*np.sin(np.pi*x/.12)
def march(a,b,st,g):
    t=a;i=0
    while t<b:put(t,step(.09,130),g,(-1)**i*.3);t+=st;i+=1
march(.05,w('a1','in')-.1,.383,.5)
for i in range(6):put(s('a2')+.2+i*.3,fade(bp(noise(.13),400,1800),.03,.06),.2)
put(bb,plink(700),.35);put(bb+.15,grr(.35,190),.16)
for i in range(5):put(s('a3')+.5+i*.33,bubble(),.22)
put(g+.05,whoosh(.4),.2);put(l,boom(70,.6),.55);put(l+.02,grr(.7,62),.5)
for i in range(4):put(s('a5')+i*.33,thunk(90+i*9),.4)
put(s('a5')+.1,grr(.9,80),.22);put(rd,fade(eng(be-rd),.05,.1),.34)
put(bz-.3,plink(900),.35)
for i in range(3):put(bz-.02+i*.17,bubble(),.4)
put(s('a6')-.05,fade(sum(np.sin(2*np.pi*f*tt(1.3)) for f in(98,147,196))/3,.12,.4),.30);put(s('a6'),fade(lp(noise(pt-s('a6')+1.5),900),.3,.4),.09)
put(nt,thunk(120),.6)
for i in range(5):put(s('a7')+.15+i*.13,paper(.09),.22)
for t in nm:put(t,thunk(75),.7)
for i in range(6):put(s('a8')+.05+i*.62,boom(44+R.uniform(-6,6),.8),.5 if s('a8')+i*.62<sd else .26,R.uniform(-.6,.6))
put(s('a8')-.05,fade(lp(noise(b_:=s('a9')-s('a8')),400),.2,.3),.12)
t=sd+.1
while t<s('a9')-.25:put(t,step(.12,85),.4);put(t+.02,clang(1900,.06),.05);t+=.49
put(w('a9','badge')-.05,chime(1175,1.0),.12)
for i in range(8):put(s('a10')+.1+i*.62,bird(R.uniform(2600,3800)),.10,R.uniform(-.7,.7))
put(w('a11','talked')-.1,plink(620),.3);put(w('a11','talked')+.5,grr(.6,95),.16)
put(c_,thunk(80),.5);put(c_,chime(1175,1.1),.13)
finish(mus,.05,.35)
