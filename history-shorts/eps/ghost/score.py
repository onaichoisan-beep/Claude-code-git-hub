import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# 1940s big-band swing in Bb: sax section, brass stabs, walking bass, clarinet lead; muted for the secret
SX,BR,CL,BS,PN,TP,MT,ST,TB,DR=0,1,2,3,4,5,6,7,8,9
for c,p,r in((SX,65,45),(BR,61,50),(CL,71,55),(BS,32,30),(PN,0,40),(TP,56,55),(MT,59,60),(ST,48,75),(TB,57,55),(DR,0,40)):prog(c,p,r)
B=.172
sw=lambda i,u=B:(i//2)*2*u+(i%2)*u*1.32
CH=[(34,(58,62,65,67)),(43,(59,62,65,67)),(36,(58,60,63,67)),(41,(57,60,63,65))]
def band(a,b,v=70,u=B,chs=CH,br=True,sx=True,hat=True):
    i=0
    while a+sw(i,u)<b-.05:
        t=a+sw(i,u);bs,ch=chs[(i//8)%len(chs)];k=i%8
        if i%2==0:n(BS,t,(bs,bs+4,bs+7,bs+9)[k//2]+(0 if bs>35 else 0),u*1.8,v+16)
        if hat:
            if k in(0,2,3,4,6,7):n(DR,t,51 if k%4!=2 else 51,.05,v-24)
            if k in(2,6):n(DR,t,44,.05,v-14);n(DR,t,38,.05,v-26)
            if k in(0,4):n(DR,t,36,.05,v-14)
        if k in(1,4):
            for p in ch[1:]:n(PN,t,p,u*.7,v-20)
        if sx and k==0:
            for p in ch:n(SX,t,p,u*5.6,v-16)
        if br and k in(3,) and (i//8)%2==1:
            for p in ch:n(BR,t,p+12,u*.8,v+8)
            n(BR,t+u*2.9,ch[0]+12,u*.7,v+4)
        i+=1
def lead(c,a,nt,v,lim,u=B):
    i=0
    for p,l in nt:
        t=a+sw(i,u)
        if t>lim-.05:break
        if p:n(c,t,p,min(l*u*.98,lim-t),v+(5 if i%2 else 0))
        i+=l
A=[(74,1),(77,1),(79,1),(77,1),(82,2),(79,1),(77,2),(74,1),(72,1),(70,1),(72,1),(74,1),(67,3),(0,1),(75,1),(74,1),(72,1),(70,1),(67,2),(65,2)]
C_=[(82,2),(82,1),(84,1),(82,1),(79,1),(77,2),(79,1),(80,1),(81,1),(82,1),(77,2),(74,2),(75,1),(77,1),(79,1),(81,1),(82,3)]
def hit(t,ps=(58,62,65,70,74),v=92,d=.16):
    for p in ps:n(BR,t,p,d,v)
    n(BS,t,34,d,v);n(DR,t,49,.4,v-16);n(DR,t,36,.1,v)
x=w('a1',"its")-.06
band(.02,x-.05,74);lead(TP,.02,C_,84,x-.08)
for i in range(12):n(TB,x+.05+i*.06,65-i,.07,74-i*2)   # deflating trombone slide
for i in range(9):n(CL,x+.1+i*.07,82-i,.08,58)
a=s('a2')-.05;band(a,s('a3')-.08,68);lead(CL,a,A,78,s('a3')-.1)
band(s('a3')-.05,s('a4')-.1,72);lead(TP,s('a3')-.05,A,78,s('a4')-.1)
# night: hushed plunger mute & hats
a=s('a4')-.05;b=s('a5')-.05;band(a,b,54,br=False,sx=False);lead(MT,a,[(65,1),(68,1),(70,1),(71,1),(70,1),(68,1),(65,2)],70,b)
for i in range(16):n(CL,a+.35+i*.075,58+i,.08,48+i*2)
a=b;b=s('a6')-.1;band(a,b,78);lead(TB,a,[(58,1),(62,1),(65,1),(70,2),(68,1),(65,1),(62,1),(63,2),(64,2),(65,4)],82,b)
for k in range(9):hit(a+k*.688/2 if False else a+sw(k*4),(46,53,58),64,.1)
b=s('a7')-.1;band(s('a6')-.05,b,62,br=False);lead(CL,s('a6')-.05,A,74,b)
m=w('a6','and')-.1
for i in range(3):n(PN,m+i*.5+.12,82+i*3,.2,80);n(PN,m+i*.5+.12,86+i*3,.2,74)
# recon: low growl
a=s('a7')-.05;b=s('a8')-.1;t=a
while t<b:n(TB,t,(46,47)[int((t-a)/.34)%2],.3,66);n(BS,t,34,.3,76);t+=.34
q=w('a7','real')-.05
hit(q,(58,63,66,69),80,.3)
p_=w('a8','pretended')-.1;z=w('a8','30000')-.2
band(s('a8')-.05,p_,60,br=False)
for i in range(4):n(DR,p_-.35+i*.085,38,.03,50+i*8)
band(p_,z,64,sx=False);lead(MT,p_,A,72,z)
band(z,s('a9')-.08,84);lead(TP,z,C_,90,s('a9')-.1);hit(z+.65,(58,62,65,70,74,77),96,.3)
g=w('a9','and')-.05;band(s('a9')-.05,g,76);lead(SX,s('a9')-.05,A,84,g)
for i,p in enumerate((69,68,67,66)):n(MT,g+.1+i*.3,p,.28 if i<3 else .7,74)
# archive: vibey hush
a=s('a10')-.05;e=w('a10','for')-.06;k_=w('a10','secret')-.05
n(BS,a,34,.6,66);lead(MT,a,[(65,2),(64,1),(65,1)],60,k_-.05);hit(k_,(46,52,58),86,.2);n(PN,k_+.6,46,.5,70)
t=e;i=0
while t<s('a11')-.12:n(PN,t,(70,72,74,75,77,79,81,82)[min(7,int((t-e)/.18))]+(0 if i%2 else 12),.08,50+i);n(DR,t,37,.03,40);t+=.09;i+=1
# medal: warm strings & sax chorale, then swing out
a=s('a11')-.05;md=w('a11','gold')-.1
for p in(46,53,58,62,65):n(ST,a,p,md-a,58)
lead(CL,a,[(74,3),(77,3),(79,2),(77,2)],66,md)
for p in(41,53,57,60,63,67):n(ST,md,p,.75,66)
o=md+.8
for p in(46,58,62,65,70,74):n(ST,o,p,s('a12')-o,72)
for j,p in enumerate((70,74,77,82,86,89)):n(PN,o-.05+j*.05,p,.9,70)
a=s('a12')-.05;c=w('a12','see')-.05
for p in(43,55,58,62,65):n(ST,a,p,1.0,58)
for p in(39,55,58,60,63):n(ST,a+1.0,p,c-a-1.0,58)
lead(CL,a,[(74,3),(72,2),(70,3),(67,4),(70,2),(72,2)],70,c+.4,.13)
hit(D-.62,(58,62,65,70),80,.12);hit(D-.36,(58,62,65,69,72,77),92,.3)
mus=render_score()
def pfft(d):x=tt(d);return bp(noise(d),900,5200)*(.7+.3*np.sin(2*np.pi*(26-10*x/d)*x))*np.minimum(1,x*30)*(1-x/d)**.6
def blow(d):x=tt(d);return bp(noise(d),250,1500)*(.55+.45*np.sin(2*np.pi*7*x))
def tankS(d,f=38):x=tt(d);p=np.cumsum(f*(1+.05*np.sin(2*np.pi*3*x)))/SR;return lp((p%1<.3)*1.-.3,500)+bp(noise(d)*(np.sin(2*np.pi*13*x)>.3),900,3000)*.28
def prop(d,f=70):x=tt(d);return lp((np.cumsum(f*(1+.03*np.sin(2*np.pi*1.5*x)))/SR%1<.4)*1.-.4,900)
def feet(a,b,st,g):
    t=a;i=0
    while t<b:put(t,step(.09,130),g,(-1)**i*.3);t+=st;i+=1
put(.05,creak(.4),.2);put(x-.02,plink(400),.5);put(x+.05,pfft(1.0),.38)
j=w('a2','fake')-.3
for i in range(10):put(j+.1+i*.05,plink(300+i*30),.16,R.uniform(-.6,.6))
feet(s('a3')-.05,w('a3','a')-.1,.172*2,.4)
for i in range(6):put(w('a3','a')+.05+i*.2,fade(bp(noise(.12),1500,5000),.03,.05),.22)
put(s('a4')-.02,fade(blow(1.75),.05,.15),.20);put(s('a4')-.02,fade(tankS(1.75,55),.05,.1),.10)
v=s('a5')-.05;put(v,fade(tankS(s('a6')-v,34),.15,.15),.24)
for i in range(6):put(v+.3+i*.55,boom(60,.35),.14)
t=s('a6')
for ln in(1,3,1,1,0,3,1,1,3,0,1,3,1):
    if t>m-.08:break
    if ln:put(t,fade(np.sin(2*np.pi*760*tt(.045*ln)),.004,.004),.055)
    t+=.045*ln+.06
for i in range(3):put(m+i*.5+.12,thunk(140),.4);put(m+i*.5+.1,paper(.12),.25)
put(s('a7')-.05,fade(prop(b_:=s('a8')-s('a7')),.3,.25),.20)
feet(p_,z,.344,.25);
for i in range(16):put(z+.2+i*.05,plink(260+i*20),.14,R.uniform(-.7,.7))
feet(z,s('a9')-.6,.172,.22)
put(s('a9')-.05,fade(tankS(g-s('a9'),32),.1,.1),.22)
for i in range(5):put(s('a9')+.1+i*.36,splash(),.16,(-1)**i*.5)
put(s('a10')+.1,paper(.3),.35);put(k_,thunk(85),.85);put(k_+.75,clang(220,.5),.35);put(k_+.72,thunk(60),.5)
def clap(d):y=np.zeros(int(SR*d));[y.__setitem__(slice(q0,q0+len(c0)),y[q0:q0+len(c0)]+c0) for q0,c0 in((int(R.uniform(0,d-.05)*SR),bp(noise(.03),700,3500)*np.exp(-tt(.03)*130)*R.uniform(.3,1)) for _ in range(int(120*d)))];return y
put(o-.1,fade(clap(s('a12')-o+.05),.1,.25),.13);put(o,chime(1175,1.2),.12);put(D-1.0,fade(clap(.95),.15,.3),.08)
finish(mus,.05,.35)
