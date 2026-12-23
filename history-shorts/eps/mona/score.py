import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# sneaky Paris heist jazz in D minor: walking bass, vibes, muted trumpet, brushes, finger snaps, accordion for the queue
BS,VB,MT,GT,PN,AC,CL,ST,TI,DR=0,1,2,3,4,5,6,7,8,9
for c,p,r in((BS,32,30),(VB,11,65),(MT,59,60),(GT,26,45),(PN,0,45),(AC,21,55),(CL,71,60),(ST,45,60),(TI,47,60),(DR,40,45)):prog(c,p,r)
B=.235  # eighth, swung
def sw(i,u=B):return (i//2)*2*u+(i%2)*u*1.33
WK=[38,41,43,44,45,43,41,40, 38,36,34,33,31,33,34,37]
def walk(a,b,v=74,u=B,tr=0,snap=True,ride=True,ch=True):
    i=0
    while a+sw(i,u)<b-.06:
        t=a+sw(i,u)
        if i%2==0:n(BS,t,WK[(i//2)%16]+tr,u*1.8,v)
        elif i%8==7:n(BS,t,WK[(i//2+1)%16]+tr-1,u*.6,v-14)
        if snap and i%4==2:n(DR,t,37,.05,v-22)
        if ride and (i%4==0 or i%4==2 or i%4==3):n(DR,t,51,.1,v-38);
        if i%4==2:n(DR,t,44,.05,v-26)
        if ch and i%8 in(3,6):
            for p in((53,57,60,64),(52,55,58,62))[(i//16)%2]:n(GT,t,p+tr,u*.6,v-26)
        i+=1
def line(c,a,nt,v,lim,u=B):
    i=0
    for p,l in nt:
        t=a+sw(i,u)
        if t>lim-.05:break
        if p:n(c,t,p,min(l*u*1.0,lim-t),v+(6 if i%2 else 0))
        i+=l
TH=[(62,1),(65,1),(69,2),(68,1),(69,1),(65,2),(0,1),(62,1),(64,1),(65,1),(61,4)]
T2=[(74,1),(72,1),(69,1),(65,1),(68,2),(67,1),(65,1),(62,2),(0,2),(60,1),(61,1),(62,4)]
p_=w('a1','partly')-.06
# modern museum: bright vibes then sneaky
for i,x in enumerate((62,69,74,77,81,77,74,69,74,77,81,86)):
    if .02+i*.13<p_-.1:n(VB,.02+i*.13,x,.5,64);
n(PN,.02,38,1.6,70);n(PN,.02,57,1.6,54);n(PN,.02,65,1.6,54)
for q in(37,38,50):n(TI if q<40 else PN,p_,q,.4,84)
line(MT,p_+.05,[(62,1),(65,1),(68,1),(69,1),(74,2)],70,s('a2')-.1,.19)
walk(s('a2')-.05,s('a3')-.08,70);line(VB,s('a2')-.05,TH,66,s('a3')-.1)
k=w('a3','takes')-.12
walk(s('a3')-.05,k,72,snap=True);line(MT,s('a3')-.05,TH,66,k-.05)
for i in range(12):n(ST,k+i*.09,62+i,.12,50+i*3)
n(TI,k,38,1.0,56);x=w('a3','wall')+.05
for q in(62,65,68,73):n(VB,x,q,.8,70)
walk(s('a4')-.05,s('a5')-.1,68,ch=False);line(ST,s('a4')-.05,[(62,1),(0,1),(65,1),(0,1),(68,1),(0,1),(69,1),(0,1),(70,1),(0,1),(69,1),(0,1),(65,1),(0,1),(61,1),(62,1)],66,s('a5')-.15,.165)
y=w('a4','under')-.08;n(CL,y,57,.1,66);n(CL,y+.1,69,.1,70)
a=s('a5')-.05;i=0
while a+i*.12<s('a6')-.1:n(VB,a+i*.12,(74,69,72,68)[i%4],.2,56);n(DR,a+i*.12,76 if i%2 else 77,.04,46);i+=1
line(CL,a,[(62,2),(61,2),(62,2),(65,2),(64,2),(62,2)],58,s('a6')-.1,.17)
walk(s('a6')-.05,s('a7')-.1,68,ride=False);line(CL,s('a6')-.05,[(74,1),(73,1),(74,1),(69,2),(68,1),(69,1),(65,1)],64,s('a7')-.1,.2)
a=s('a7')-.05;q=w('a7','police')-.06
for c,ps in((MT,(62,68,74)),(PN,(38,50,56)),(GT,(65,69,74))):
    for z in ps:n(c,a+.5,z,.5,92);n(c,a+.95,z+1,.3,84)
n(DR,a+.5,49,.8,86);line(ST,a,[(74,1),(75,1),(76,1),(77,1)],80,a+.5,.11)
i=0
while q+i*.34<s('a8')-.15:n(BS,q+i*.34,(38,38,44,43)[i%4],.3,80);n(DR,q+i*.34,37,.05,44);i+=1
line(MT,q+.1,[(74,2),(73,1),(74,1),(68,4)],70,s('a8')-.1,.2)
# queue: musette waltz
a=s('a8')-.05;b=s('a9')-.12;i=0
while a+i*.19<b:
    t=a+i*.19;g=((38,(57,62,65)),(45,(57,61,64)),(43,(58,62,67)),(45,(57,61,67)))[(i//3)%4]
    if i%3==0:n(BS,t,g[0],.3,78)
    else:
        for z in g[1]:n(AC,t,z,.09,44)
    i+=1
line(AC,a,[(74,1),(77,1),(81,1),(79,2),(77,1),(76,1),(73,1),(76,1),(74,3),(70,1),(74,1),(79,1)],72,b,.143)
a=s('a9')-.05;tk=w('a9','trunk')-.1;fy=w('a9','for')-.06
walk(a,tk,60,ch=False,ride=False)
for i,z in enumerate((62,65,69,73,76,81,85)):n(VB,tk+i*.07,z,.8,58+i*3)
walk(tk+.5,fy,70)
line(MT,tk+.55,[(69,1),(65,1),(68,1),(62,2)],70,fy-.05,.2)
for i in range(3):n(PN,fy+.05+i*.36,(57,61,64)[i],.3,74);n(PN,fy+.05+i*.36,(45,49,52)[i],.3,70)
g=w('a10','gets')-.12;walk(s('a10')-.05,g,72);line(CL,s('a10')-.05,TH,64,g-.05,.19)
n(TI,g,33,1,92);n(DR,g,49,.8,84)
for z in(50,56,62,68,74):n(MT if z>60 else PN,g,z,.5,90)
line(ST,g+.1,[(81,1),(80,1),(79,1),(78,1),(77,1),(76,1),(75,1),(74,1)],72,s('a11')-.1,.09)
walk(s('a11')-.05,s('a12')-.1,62,ride=False,ch=False);line(VB,s('a11')-.05,TH,62,s('a12')-.1,.2)
a=s('a12')-.05;walk(a,D-.55,82,u=.2);line(MT,a,T2[:6]+[(69,1),(73,1)],84,D-.55,.17);line(CL,a,[(86,1),(84,1),(81,1),(77,1),(80,2),(79,1),(77,1)],70,D-.55,.17)
e=D-.48
for c,z in((BS,38),(PN,50),(PN,57),(PN,60),(PN,65),(PN,68),(VB,74),(VB,83),(MT,74)):n(c,e,z,.35,88)
n(DR,e,49,.6,70)
mus=render_score();mus=gate(mus,[(q-.14,q-.02,.1)])
def murm(d):x=tt(d);return sum(bp(noise(d),f,f*1.3)*(.5+.5*np.sin(2*np.pi*(2.3+k*.9)*x+k*2)) for k,f in enumerate((260,420,640,980)))
def shutter():return np.concatenate([fade(bp(noise(.025),1800,8000),.001,.015),np.zeros(1500),fade(bp(noise(.03),1200,6000),.001,.02)])
def steps(a,b,st,g=.35,f=140):
    t=a;i=0
    while t<b:put(t,step(.08,f),g,(-1)**i*.2);t+=st;i+=1
put(0,fade(murm(p_),.05,.2),.12)
for t in np.arange(.15,p_-.1,.31):put(t+R.uniform(-.08,.08),shutter(),.24,R.uniform(-.6,.6))
steps(p_,s('a2')-.1,.2,.5);put(p_,whoosh(.35),.25)
put(s('a2'),fade(murm(2.4),.3,.4),.04);put(w('a2','closed')-.1,thunk(120),.45);put(w('a2','closed')-.02,clack(),.25);steps(s('a2')+.1,w('a2','the'),.45,.25)
steps(s('a3'),k,.45,.3);put(k+.55,creak(.4),.4);put(k+.85,clang(900,.25),.14)
put(y,whoosh(.25),.35);put(y+.12,fade(bp(noise(.3),400,2200),.03,.2),.3)
z=w('a4','walks')-.35;steps(z,s('a5')-.1,.3,.35);put(z,creak(.5),.35)
for i in range(1):put(z+.1,fade(bp(noise(.6),120,650)*(np.sin(2*np.pi*23*tt(.6))>0),.2,.2),.12,-.4)
for i in range(20):put(s('a5')+i*.12,clack(),.10,(-1)**i*.2)
put(s('a5')+1.0,chime(784,1.0),.10);put(s('a5')+1.45,chime(659,1.2),.10)
put(w('a6','being')-.4,plink(990),.2);put(w('a6','photographed')+.1,shutter(),.5)
put(s('a7')-.05,whoosh(.5),.4);put(s('a7')+.48,thunk(90),.6)
put(q,clang(700,.4),.12);put(w('a7','picasso')-.05,thunk(100),.55)
put(s('a8'),fade(murm(b-s('a8')),.2,.2),.09)
put(tk+.02,creak(.5),.55);put(tk+.4,thunk(100),.4)
for i in range(3):put(fy+.05+i*.36,paper(.2),.45)
put(s('a10')+.2,fade(murm(1.6),.2,.3),.02);put(g-.02,thunk(75),.7);steps(g,g+.6,.11,.5)
def whistle(d=.6):x=tt(d);return np.sin(2*np.pi*np.cumsum(2350+120*np.sign(np.sin(2*np.pi*28*x)))/SR)*np.minimum(1,x*40)*np.minimum(1,(d-x)*14)
put(g+.15,whistle(),.055,.3);put(w('a10','caught')+.02,clang(520,.5),.3)
put(s('a12')-.05,fade(murm(D-s('a12')),.05,.4),.14)
for t in np.arange(s('a12'),D-.35,.11):put(t+R.uniform(-.04,.04),shutter(),.22,R.uniform(-.7,.7))
finish(mus,.05,.35)
