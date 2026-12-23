import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# swamp blues in E: slide guitar, harp, upright bass, shuffle -> the lake drains into swirling strings
GT,SL,HP_,BS,OG,ST,CB,LO,TM,DR=0,1,2,3,4,5,6,7,8,9
for c,p,r in((GT,25,40),(SL,29,65),(HP_,22,60),(BS,32,35),(OG,18,50),(ST,48,80),(CB,44,70),(LO,42,60),(TM,47,60),(DR,0,40)):prog(c,p,r)
T3=.142
def shuf(a,b,v=62,root=40,pat=(0,0,4,0,5,0,4,0),drum=True,harm=True):
    t=a;i=0
    while t<b-.05:
        k=i%12
        if k%3==0:n(BS,t,root-12+(0,0,7,9,10,9,7,4)[(i//3)%8],T3*2.4,v+22)
        if k%3 in(0,2):
            x=(0,2,4,2)[(i//6)%4]if harm else 0;n(GT,t,root,T3*.9,v-4);n(GT,t,root+7+x,T3*.9,v-6)
        if drum:
            if k%3!=1:n(DR,t,42 if k!=11 else 46,.05,v-24+(8 if k%3==0 else 0))
            if k%6==0:n(DR,t,36,.1,v+4)
            if k%6==3:n(DR,t,38,.1,v+2)
        t+=T3;i+=1
def lick(c,a,nt,v,lim,u=T3):
    t=a
    for p,l in nt:
        if t>=lim-.05:break
        if p:n(c,t,p,min(l*u*1.02,lim-t),v)
        t+=l*u
def swirl(a,b,base=52,v=60,up=1,step_=.075):
    t=a;i=0;sc=(0,2,3,5,7,8,11,12,11,8,7,5,3,2)
    while t<b-.03:
        f=(t-a)/(b-a);n(ST,t,int(base+f*7*up)+sc[i%14]+12,step_*1.5,v+12*f);n(CB,t,int(base+f*7*up)+sc[(i+7)%14],step_*1.5,v+8*f)
        t+=step_;i+=1
    t=a
    while t<b-.1:n(LO,t,int(base-16+((t-a)/(b-a))*7*up),.42,v+14);t+=.42
K=s('a2')-.08
swirl(.02,K-.1,52,62,1);n(TM,.02,28,1.4,86);n(TM,w('a1','sucked')-.06,28,1.4,90)
e=s('a4')-.05;shuf(K,s('a3')-.08)
lick(SL,K,[(64,2),(67,1),(69,2),(70,1),(71,4),(0,2),(69,1),(67,2),(64,4),(0,2)],62,s('a3')-.1)
shuf(s('a3')-.05,e,56,40,drum=False);lick(HP_,s('a3')-.05,[(76,4),(74,2),(71,5),(0,1),(70,1),(71,2),(69,1),(67,2),(64,5)],56,e)
r=w('a4','rig')-.18;st=w('a4','stuck')-.05
shuf(e,st,66,40);n(SL,st,58,.7,78);n(SL,st,59,.7,74);n(LO,st,35,.9,76)
t=r
while t<s('a5')-.2:f=(t-r)/(s('a5')-r);n(LO,t,40+int(f*5),.16,64+20*f);n(ST,t,64+int(f*5)+(1 if int((t-r)/.142)%2 else 0),.16,46+18*f);n(DR,t,41,.1,40+26*f);t+=.142
swirl(s('a5')-.1,s('a6')-.1,48,50,.8,.105)
swirl(s('a6')-.05,s('a7')-.12,50,64,1.2,.07)
for w_ in('swallows','11','trucks','parking'):
    x=w('a6',w_)-.05;n(TM,x,28,1.2,94);n(LO,x,28,.9,86);n(DR,x,36,.2,92)
for p,q in(('swallows',(64,67,71)),('11',(65,69,72)),('trucks',(66,70,73)),('parking',(67,71,74))):
    for z in q:n(OG,w('a6',p)-.05,z,.5,58)
a=s('a7')-.05;b=s('a8')-.12
nt=[(71,1),(69,1),(67,1),(66,1),(64,1),(62,1),(60,1),(59,1)];lick(HP_,a,nt*3,58,b,.118);shuf(a,b,60,40)
a=s('a8')-.05;b=s('a9')-.12;t=a;i=0
while t<b:
    f=(t-a)/(b-a);n(LO,t,(40,40,43,40,46,40,45,43)[i%8]+int(f*3),.12,72+16*f);n(CB,t,(64,63,64,67)[i%4]+int(f*3),.12,54+20*f)
    if i%2==0:n(DR,t,36,.1,66)
    n(DR,t,42,.05,40);t+=.125;i+=1
a=s('a9')-.06
for p in(56,59,64,68):n(OG,a,p,s('a10')-a-.25,64);n(ST,a,p+12,s('a10')-a-.25,62)
n(TM,a,40,1,80);shuf(a,s('a10')-.12,72,40)
lick(SL,a+.3,[(71,2),(73,1),(76,5)],70,s('a10')-.12)
a=s('a10')-.05;t0=s('a10')+.45-.04;t1=w('a10','like')+.25-.04;shuf(a,t0,58,40,drum=False)
for i,p in enumerate((64,66,68,69,71,73,75,76,80)):
    x=t0+(t1-t0)*i/8;n(GT,x,p+12,.2,84);n(ST,x,p+12,.16,66);n(BS,x,28+(i%2)*7,.2,86);n(DR,x,36 if i%2==0 else 38,.1,70)
shuf(s('a11')-.05,s('a12')-.08,56,40,drum=False);lick(HP_,s('a11')-.05,[(71,2),(74,1),(76,4),(0,2),(74,1),(71,2),(69,1),(67,1)],56,s('a12')-.1)
a=s('a12')-.05
for i in range(17):n(ST,a+i*.1,76-i*2,.2,58);n(LO,a+i*.1,52-i,.2,66)
n(TM,w('a12','two')-.06,28,2,92)
for p in(28,40,47,52,55):n(OG if p>40 else BS,w('a12','two')-.06,p,1.2,66)
mus=render_score();mus=gate(mus,[(s('a5')-.2,s('a5')-.02,.05)])
def water(d,f=1.0):x=tt(d);return bp(noise(d),180,1500)*(.7+.3*np.sin(2*np.pi*.8*x))*f+lp(noise(d),140)*1.4*f
def bubble(f=300):x=tt(.13);return np.sin(2*np.pi*np.cumsum(f*(1+3*x/.13))/SR)*np.sin(np.pi*x/.13)
def creakm(d):x=tt(d);return bp(noise(d)*np.maximum(0,np.sin(2*np.pi*(19+9*x)*x)),260,1300)*np.sin(np.pi*x/d)
def motor(d,f=46):x=tt(d);p=np.cumsum(f*(1+.03*np.sin(2*np.pi*5*x)))/SR;return lp((p%1<.3)*1.-.3,900)
def feet(a,b,st,g):
    t=a;i=0
    while t<b:put(t,step(.09,120),g,(-1)**i*.3);put(t,fade(bp(noise(.13),700,3500),.004,.09),g*.5,(-1)**i*.3);t+=st;i+=1
put(0,fade(water(K),.02,.3),.14);put(w('a1','sucked')-.1,rumble(1.4),.4)
put(K,fade(water(e-K),.3,.2),.022);put(s('a2')+.2,fade(motor(e-K-.3,30),.2,.2),.05)
put(e,fade(motor(st-e,44),.02,.02),.16);put(st,clang(420,.9),.4);put(st,thunk(70),.7)
for i in range(3):put(st+.12+i*.16,creakm(.14),.35)
put(r,creakm(1.3),.75);put(r+.2,rumble(1.6),.5);put(r+.9,clang(300,.8),.25,-.4)
x=w('a4','crew')-.15;put(x,fade(motor(s('a5')-x,70),.05,.1),.13);put(x,fade(water(s('a5')-x),.05,.1),.10)
put(s('a5')-.05,fade(water(s('a6')-s('a5')),.4,.02),.09);put(s('a6')-.05,fade(water(s('a7')-s('a6')),.05,.12),.15)
for q in('swallows','11','trucks','parking'):y=w('a6',q)-.05;put(y,boom(50,.8),.42);put(y+.12,splash(),.35,R.uniform(-.5,.5));put(y+.1,creakm(.5),.3)
put(s('a7')-.05,fade(water(s('a8')-s('a7')),.05,.1),.10)
for i in range(6):put(s('a7')+.15+i*.42,splash(),.12,(-1)**i*.5)
feet(s('a8')-.05,s('a9')-.15,.224,.4);feet(s('a8')+.06,s('a9')-.15,.21,.2)
def siren(d):x=tt(d);return bp(np.sin(2*np.pi*np.cumsum(np.where((x*1.6)%1<.5,760,570))/SR),400,1600)
put(s('a8')+.1,fade(siren(3.3),.1,.2),.035)
def yay(d):x=tt(d);y=bp(noise(d),450,2600)*(.6+.4*np.sin(2*np.pi*1.7*x));return y+sum(bp(noise(d),f,f*1.18)*(.5+.5*np.sin(2*np.pi*(.7+k*.37)*x+k*2))*1.4 for k,f in enumerate((620,840,1150,1500)))
put(s('a9')-.02,fade(yay(1.9),.08,.4),.085)
for i in range(9):
    x=t0+(t1-t0)*i/8;put(x,bubble(260+i*45),.55,(-1)**i*.35);put(x+.03,splash(),.32,(-1)**i*.35)
for i in range(7):put(s('a11')+.1+i*.25,bubble(420+R.uniform(0,300)),.12,R.uniform(-.6,.6))
put(s('a12'),fade(lp(noise(D-s('a12')),300),.5,.3),.22)
for i in range(16):put(s('a12')+.1+i*.14,bubble(380-i*14),.16,R.uniform(-.6,.6))
put(w('a12','two')-.06,boom(40,1.6),.5)
finish(mus,.048,.4)
