import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# tango in G minor: bandoneon (accordion), violin, piano marcato, bass; con-man swagger
AC,VN,PN,BS,SP,TR,CL,ST,TI,DR=0,1,2,3,4,5,6,7,8,9
for c,p,r in((AC,21,55),(VN,40,65),(PN,0,45),(BS,43,35),(SP,45,60),(TR,57,55),(CL,70,55),(ST,48,75),(TI,47,60),(DR,0,45)):prog(c,p,r)
G=(43,(58,62,67));Cm=(36,(60,63,67));D7=(38,(57,60,66));Eb=(39,(58,63,67));A7=(45,(55,61,64))
Q=.29
def marc(a,b,chs,u=Q,v=68,snare=True):
    t=a;i=0
    while t<b-.06:
        bs,ch=chs[(i//4)%len(chs)];k=i%4
        n(BS,t,bs if k in(0,2) else bs+7,u*.55,v+8-(k%2)*8);n(PN,t,bs+12 if k%2==0 else bs+19,u*.45,v-6)
        for p in ch:n(PN,t,p,u*.4,v-(6 if k==0 else 14));n(AC,t,p+0,u*.35,v-22)
        if k==3:
            n(BS,t+u*.5,bs+11 if bs<42 else bs-1,u*.4,v)
            if snare:
                for j in range(4):n(DR,t+j*u*.25,38,.03,v-36+j*7)
        t+=u;i+=1
def mel(c,a,nt,v,lim,u=Q):
    t=a
    for p,l in nt:
        if t>lim-.06:break
        if p:n(c,t,p,min(l*u*.98,lim-t),v)
        t+=l*u
TH=[(74,.5),(73,.5),(74,.5),(79,1.5),(77,.5),(75,.5),(74,1),(72,.5),(70,.5),(69,2),(72,.5),(71,.5),(72,.5),(75,1.5),(74,.5),(72,.5),(70,1),(69,.5),(66,.5),(67,2)]
T2=[(79,1),(78,.25),(79,.25),(81,.5),(82,1.5),(81,.5),(79,1),(77,.5),(75,.5),(74,2),(75,.75),(74,.25),(72,.5),(70,.5),(69,.5),(70,.5),(66,1),(67,2)]
def stab(t,ps,v=92,d=.25):
    for p in ps:n(PN,t,p,d,v);n(AC,t,p,d,v-8)
    n(BS,t,min(ps),d,v)
# hook
x=w('a1','it')-.05;marc(.02,x-.05,[G,D7],.26,72);mel(AC,.02,TH,82,x-.06,.26)
stab(x,(43,55,58,61,67),88,.5);mel(SP,x+.35,[(67,1),(66,1),(63,1),(62,2)],72,s('a2')-.05,.12)
r=w('a2','the')-.08;marc(s('a2')-.05,r,[G,Cm],.27,60);mel(VN,s('a2')-.05,T2,74,r,.27)
q=w('a2','and')-.06;mel(CL,r,[(62,1),(61,1),(60,1),(59,1),(58,1)],62,q,.24)
for i in range(7):n(PN,q+.1+i*.1,60+i*2,.1,62)
marc(q+.1,s('a3')-.1,[Cm,D7],.27,56,False)
i_=w('a3','idea')-.4;marc(s('a3')-.05,i_-.05,[G,Eb,Cm],.29,58,False);mel(VN,s('a3')-.05,TH,70,i_-.05)
for j,p in enumerate((67,71,74,79,83,86,91)):n(PN,i_+j*.05,p,.7,70+j*2);
f=w('a4','fake')-.06;h=w('a4','and')-.06
mel(SP,s('a4')-.05,[(55,1),(58,1),(62,1),(61,1)],66,f-.02,.09);stab(f,(38,54,57,60),84);mel(SP,f+.25,[(62,1),(61,1),(62,1),(66,1)],62,f+.73,.11);stab(f+.75,(38,54,57,60,66),90)
marc(h,s('a5')-.05,[G,D7,Eb,D7],.27,66);mel(AC,h,TH,80,s('a5')-.1,.27)
b=w('a5','but')-.08;marc(s('a5')-.05,b,[Cm,G],.27,60);mel(VN,s('a5')-.05,T2,72,b,.27)
for i in range(4):n(SP,b+.05+i*.27,(43,42,43,38)[i],.12,66);n(SP,b+.05+i*.27,(55,54,55,50)[i],.12,60)
e=w('a6','he')-.06;marc(s('a6')-.05,e,[Eb,D7],.25,70);mel(TR,s('a6')-.05,[(75,1),(74,.5),(75,.5),(79,1.5),(77,.5),(75,1),(74,1),(72,1)],62,e,.25)
marc(e,s('a7')-.1,[Cm,D7],.27,54,False);mel(CL,e,[(60,1),(63,1),(62,1),(66,2)],66,s('a7')-.1,.27)
marc(s('a7')-.05,s('a8')-.1,[G,Cm,D7,G],.215,76);mel(AC,s('a7')-.05,T2,86,s('a8')-.1,.215);mel(VN,s('a7')-.05,[(p+12,l) for p,l in TH],66,s('a8')-.1,.215)
# Poisson: sad solo violin
a=s('a8')-.05;z=s('a9')-.12
for i,(bs,ch) in enumerate((G,Cm,D7,G)):
    t=a+i*.8
    if t<z-.2:
        n(BS,t,bs,.75,54)
        for p in ch:n(ST,t,p,.8,48)
mel(VN,a,[(79,1.5),(78,.5),(74,2),(75,1.5),(74,.5),(70,2),(69,1),(67,2)],80,z,.3)
marc(s('a9')-.05,s('a10')-.1,[G,D7],.26,70);mel(AC,s('a9')-.05,TH,82,s('a10')-.1,.26)
y=w('a10','somebody')-.06;stab(y,(38,49,55,58,64),86,.4);t=y+.45
while t<s('a11')-.12:n(ST,t,62,.08,56);n(ST,t,63,.08,52);n(TI,t,38,.1,60);t+=.1
c=w('a11','but')-.06;marc(s('a11')-.05,c,[G,D7],.16,80);mel(VN,s('a11')-.05,TH,84,c,.16)
m=w('a11','landed')-.06;marc(c,m,[Eb,Cm],.24,66);mel(AC,c,T2,78,m,.24)
n(TI,m,31,1.4,90)
for p in(43,49,55,58,61):n(ST,m,p,D*0+1.0,64)
k=w('a11','alcatraz')+.36;stab(k,(31,43,50,55,58),96,.6);n(TI,k,31,.8,88)
a=s('a12')-.05;marc(a,D-.62,[G,D7],.24,70);mel(AC,a,[(74,.5),(73,.5),(74,.5),(79,1),(78,.5),(79,.5),(81,.5)],86,D-.62,.24)
stab(D-.56,(38,54,57,60,66),88,.16);stab(D-.3,(43,55,58,62,67),96,.24)
mus=render_score();mus=gate(mus,[(b+.02-.1,b+.02,.3)])
def murm(d):x=tt(d);return sum(bp(noise(d),f,f*1.3)*(.5+.5*np.sin(2*np.pi*(2.3+k*.9)*x+k*2)) for k,f in enumerate((260,420,640,980)))
def steps(a,b,st,g=.35,f=140):
    t=a;i=0
    while t<b:put(t,step(.08,f),g,(-1)**i*.2);t+=st;i+=1
put(.02,thunk(110),.4);put(0,fade(bird(3),.05,.3),.05) if False else None
put(s('a2'),whoosh(.7),.22);i=0
for i in range(5):put(r+.1+i*.22,fade(bp(noise(.16),1500,6000),.02,.09),.35,.3);put(r+.12+i*.22,clang(1500,.12),.06,.3)
for i in range(3):put(q+.15+i*.1,thunk(90),.45,.3);put(q+.2+i*.1,chime(2300+i*200,.25),.09,.3)
put(s('a3')+.05,paper(.4),.35);put(i_,chime(1568,.9),.18);put(i_-.3,paper(.25),.3)
for z_ in(f,f+.75):put(z_,thunk(85),.85);put(z_,clack(),.3)
put(h,fade(murm(s('a5')-h),.2,.2),.07);put(b+.3,fade(hp(noise(.8),3500),.12,.35),.10)
put(e+.25,paper(.4),.5);put(e+.75,paper(.25),.4)
def choo():x=tt(.2);return bp(noise(.2),200,1800)*np.exp(-x*16)
t=s('a7')-.05;i=0
while t<s('a8')-.15:put(t,choo(),.45 if i%4==0 else .26,.2);put(t,thunk(60),.16);t+=.1075;i+=1
def whis(d):x=tt(d);return sum(np.sin(2*np.pi*f*x) for f in(622,740,932))*np.minimum(1,x*18)*np.minimum(1,(d-x)*8)*.3+hp(noise(d),2500)*.12*np.minimum(1,x*18)*np.minimum(1,(d-x)*8)
put(s('a7')+.9,whis(.75),.10)
put(s('a8')+.15,paper(.4),.4);steps(s('a9'),w('a9','tries')-.1,.45,.35)
def ring(d=.7):x=tt(d);return (np.sin(2*np.pi*1180*x)+np.sin(2*np.pi*1480*x))*(np.sin(2*np.pi*22*x)>0)*np.minimum(1,x*60)*np.minimum(1,(d-x)*30)
put(s('a10')+.0,ring(.55),.045);put(y-.05,clack(),.5)
steps(s('a11')-.05,c,.115,.5);put(s('a11')+.05,whoosh(.4),.3)
t=c
while t<m-.05:put(t,clack(),.22,.3);put(t+.06,paper(.1),.16,.3);t+=.15
put(m,fade(lp(noise(1.4),500),.2,.3),.25);put(m+.1,boom(45,1.2),.4)
put(k,clang(210,1.4),.9);put(k,thunk(60),.8);put(k+.05,boom(50,.8),.4)
put(s('a12'),thunk(120),.4)
finish(mus,.05,.35)
