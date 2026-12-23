import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# Surf rock meets Russian folk: tremolo balalaika (dulcimer) + twangy guitar in E minor, 152 bpm, 80s brass. Original tune.
GT,BL,AC,BS,BR,GL,TU,MU,DR,CH=0,1,2,3,4,5,6,7,9,8
for c,p,r in((GT,26,75),(BL,15,45),(AC,21,45),(BS,34,20),(BR,62,45),(GL,9,60),(TU,58,40),(MU,28,50),(DR,0,45),(CH,52,75)):prog(c,p,r)
q=.1975  # eighth
Em,Am,B7,G,C_=(40,(59,64,67)),(45,(60,64,69)),(47,(59,63,69)),(43,(59,62,67)),(36,(60,64,67))
def surf(a,b,ch=(Em,Em,Am,B7),v=70,ac=True,dr=True):
    i=0
    while a+i*q<b-.05:
        t=a+i*q;r,tr=ch[(i//8)%len(ch)];k=i%8
        n(BS,t,(r,r,r+7,r,r+12,r,r+7,r+7)[k],q*.85,v+(14 if k%2==0 else 4))
        if dr:
            n(DR,t,42,.04,v-20)
            if k in(0,3,4):n(DR,t,36,.08,v+14)
            if k in(2,6):n(DR,t,38,.08,v+12)
            if k==7:n(DR,t+q/2,38,.05,v-6)
        if ac and k%2==1:
            for p in tr:n(AC,t,p,q*.5,v-16)
        i+=1
def trem(c,a,nt,v,b,tr=0,u=q):
    t=a
    for p,l in nt:
        d=l*u;e=min(t+d*.94,b)
        if t>b-.04:break
        if p:
            if l>=2:
                x=t
                while x<e-.02:n(c,x,p+tr,.06,v+(6 if x==t else -8));x+=.066
            else:n(c,t,p+tr,min(d*.9,b-t),v)
        t+=d
def tune(c,a,nt,v,b,tr=0,u=q):
    t=a
    for p,l in nt:
        if t>b-.05:break
        if p:n(c,t,p+tr,min(l*u*.95,b-t),v)
        t+=l*u
A=[(64,1),(66,1),(67,1),(71,1),(69,2),(67,2),(66,1),(67,1),(69,1),(67,1),(66,2),(63,2),(64,1),(67,1),(71,1),(76,1),(74,2),(72,2),(71,1),(69,1),(67,1),(66,1),(64,4)]
B=[(76,2),(74,1),(72,1),(71,2),(67,2),(72,2),(71,1),(69,1),(67,2),(64,2),(69,1),(71,1),(72,1),(69,1),(71,2),(66,2),(67,1),(66,1),(63,1),(66,1),(64,4)]
def stab(t,ps=(52,59,64,67,71),d=.2,v=88):
    for p in ps:n(BR,t,p,d,v)
    n(BS,t,40,d,v);n(DR,t,49,.4,v-14);n(DR,t,36,.1,v)
# hook
a=.02;b=s('a2')-.12
for i in range(10):n(GT,a+i*.035,76-i*3 if i<9 else 40,.1,70)      # surf glide
surf(a+.02,b-.35,v=74);trem(BL,a+.38,A,86,b-.4);tune(GT,a+.38,A,72,b-.4,-12);stab(b-.3)
# Moscow: accordion & balalaika alone, slower
a=s('a2')-.05;tr=w('a2','tries')-.1;b=s('a3')-.1;u=.26
for i in range(int((tr-a)/u)):
    r,cc=(Em,Am,B7,Em)[(i//4)%4]
    if i%2==0:n(TU,a+i*u,r+(0 if i%4==0 else 7),u*.8,66)
    else:
        for p in cc:n(AC,a+i*u,p,u*.5,58)
trem(BL,a,A,74,tr-.05,0,u)
for i in range(8):n(GL,tr+.05+i*.06,76+i*2,.1,60+i*2)
stab(w('a2','pepsi')+.02,(55,59,62,67,71),.35,82);surf(w('a2','pepsi')+.42,b,(G,C_),68);tune(GT,w('a2','pepsi')+.42,[(71,1),(74,1),(79,2),(76,1),(74,1)],80,b)
# queue; problem
a=s('a3')-.05;o=w('a3','one')-.08;surf(a,o-.05,(Em,Am),68);trem(BL,a,B,82,o-.05)
for i,p in enumerate((59,58,57)):n(MU,o+i*.24,p,.18,78);n(TU,o+i*.24,p-12,.2,72)
# worthless money
a=s('a4')-.05;nn=w('a4','nothing')-.06;b=s('a5')-.1
for i in range(int((nn-a)/q)):n(MU,a+i*q,(52,55,57,58)[i%4],.08,70);n(DR,a+i*q,42,.04,40)
for i,p in enumerate((71,70,69,68,67,66)):n(BR,nn+i*.11,p,.12,74-i*3)
n(TU,nn+.7,40,.4,82)
# vodka, more vodka, no
a=s('a5')-.05;b=s('a6')-.08;surf(a,b,(Em,B7),74);trem(BL,a,B[8:],86,b)
a=s('a6')-.05;no=w('a6','isnt')-.05;so=w('a6','so')-.06;ws=w('a6','warships')-.08
surf(a,no,(Am,Em),66);tune(AC,a,A,74,no,0)
stab(no,(51,57,60,66),.2,80)
i=0
while no+.35+i*.18<so-.05:n(MU,no+.35+i*.18,(47,46)[i%2],.1,66);i+=1
i=0
while so+i*.14<ws-.02:n(DR,so+i*.14,41 if i%2 else 45,.1,58+i*3);n(BS,so+i*.14,35+i//2,.12,66+i*2);i+=1
for p in(40,52,59,64,67,71,76):n(BR,ws,p,.6,92)
n(DR,ws,49,.6,92);n(TU,ws,28,.6,100)
# fleet parade
a=s('a7')-.05;cr=w('a7','cruiser')-.1;b=s('a8')-.1
surf(a,cr-.05,(Em,Am),76);trem(BL,a,A,88,cr-.05);tune(GT,a,A,80,cr-.05,-12)
for i,k in enumerate(('cruiser','frigate','destroyer')):
    t=w('a7',k)-.08;stab(t,[(52,59,64,67),(55,59,62,67),(59,63,66,71)][i],.3,84)
    for j in range(3):n(DR,t+.2+j*.07,38,.03,60+j*8)
# sixth navy: pompous
a=s('a8')-.05;sx=w('a8','sixth')-.08;b=s('a9')-.1
for i,(p,l) in enumerate(((67,.38),(67,.19),(71,.38),(74,.38))):
    t=a+(0,.38,.57,.95)[i]
    for o in(0,-5,-12):n(BR,t,p+o,l*.8,80)
surf(sx,b,(G,C_),76);tune(BR,sx,[(79,2),(78,1),(76,1),(74,2),(79,2)],82,b);tune(GL,sx,[(79,2),(78,1),(76,1),(74,2),(79,2)],70,b)
# myth: record stops
my=w('a9','myth')-.07;rr=w('a9','they')-.1
n(MU,s('a9')-.03,57,.2,66);n(MU,s('a9')+.27,58,.2,66)
for i in range(9):n(BR,my+i*.045,70-i*3,.06,84-i*4)
n(TU,my+.42,29,.5,96)
b=s('a10')-.1;i=0
while rr+i*.24<b-.1:
    n(TU,rr+i*.24,(40,39,38,37,36,35,35)[min(i,6)],.16,72);n(AC,rr+i*.24+.12,(67,66,65,64,63,62,62)[min(i,6)],.09,58);i+=1
# phone call: cool walking bass
a=s('a10')-.05;wt=w('a10','white')-.12;b=s('a11')-.06
for i in range(int((wt-a)/q)):n(BS,a+i*q,(40,43,45,46,47,46,45,43)[i%8],q*.8,82);n(DR,a+i*q,42 if i%2 else 51,.04,44)
for i,(p,o) in enumerate(((67,0),(71,.15),(74,.3),(79,.45))):n(BR,wt+o,p,.14 if i<3 else .3,76);n(BR,wt+o,p-12,.14 if i<3 else .3,70)
a=b+.02;fa=w('a11','faster')-.12;en=D-.5
for i in range(int((fa-a)/q)):n(BS,a+i*q,(40,43,45,46,47,46,45,43)[i%8],q*.8,84);n(DR,a+i*q,37 if i%4==2 else 42,.04,50)
surf(fa,en-.02,(Em,B7),80);trem(BL,fa,A[12:],92,en-.02);tune(GT,fa,A[12:],86,en-.02,-12)
stab(en,(52,59,64,67,71,76),.4,96)
o=w('a3','one')-.08;mus=render_score()
def fzz(d):x=tt(d);return hp(noise(d),4200)*np.exp(-x*(3/d))
def pss():return np.concatenate([bp(noise(.05),1500,7000)*2,fzz(.7)])
def horn(d,f=92):x=tt(d);return fade(sum(np.sin(2*np.pi*f*k*x)/k for k in(1,1.5,2,3)),.08,.3)*.4
def cl(d):
    y=np.zeros(int(SR*d))
    for i in range(int(d*30)):
        j=int(R.uniform(0,d-.05)*SR);e=np.sin(2*np.pi*R.uniform(2200,4200)*tt(.05))*np.exp(-tt(.05)*70)*R.uniform(.3,1);y[j:j+len(e)]+=e
    return y
def waves(d):x=tt(d);return fade(bp(noise(d),200,1600)*(.5+.5*np.sin(2*np.pi*.45*x)),.1,.25)
def crowdy(d):
    x=tt(d);y=np.zeros(len(x))
    for i in range(8):p=np.cumsum(R.uniform(120,230)*(1+.12*np.sin(2*np.pi*R.uniform(2,4)*x+i)))/SR;y+=bp((p%1)-.5,450,1500)*(.5+.5*np.sin(2*np.pi*R.uniform(3,5)*x+i*2))
    return fade(y/4,.08,.15)
put(.02,waves(s('a2')-.1),.12);put(.3,pss(),.16);put(w('a1','17')-.1,horn(1.1),.24)
put(s('a2')-.05,crowdy(2.1),.12);put(w('a2','the')-.05,crowdy(.8),.08)
put(tr+.05,fzz(.5),.12)
for i in range(3):put(tr+.12+i*.2,np.sin(2*np.pi*np.cumsum(230*(1+1.4*tt(.1)/.1))/SR)*np.sin(np.pi*tt(.1)/.1),.24)
put(w('a2','pepsi')+.02,chime(1318,1.1),.12)
put(s('a3')-.05,crowdy(o-s('a3')),.16);put(o,thunk(110),.5)
for i in range(6):put(s('a4')+.1+i*.14,paper(.1),.24)
for i in range(6):put(nn+i*.09,paper(.16),.22)
put(nn+.7,thunk(90),.55)
put(s('a5')-.02,whoosh(.45),.18);put(s('a5')+.2,cl(.5),.16);put(s('a5')+.45,thunk(120),.5);put(s('a5')+.9,clack(),.35)
put(s('a6'),cl(.7),.08);put(no,thunk(100),.5);put(ws,horn(1.0,78),.42);put(ws-.1,waves(1.2),.12)
for i in range(17):put(s('a7')+i*.055,splash(.6),.10,R.uniform(-.7,.7))
put(s('a7'),waves(s('a8')-s('a7')),.10);put(cr,horn(.5,98),.22);put(w('a7','frigate')-.05,horn(.4,117),.2);put(w('a7','destroyer')-.05,horn(.6,88),.22)
put(sx,pop_:=plink(620),.3);put(sx+.05,chime(1567,.9),.12)
put(my,thunk(60),.95);put(my+.02,boom(60,.5),.5);put(my+.12,creak(.4,130),.3);put(my+.4,clang(300,.6),.35)
put(rr,creak(1.4,75),.3);put(w('a9','headed'),clang(240,.8),.4);put(w('a9','scrap')-.05,clang(170,1.0),.45);put(rr,waves(s('a10')-rr),.08)
put(s('a10')-.03,clack(),.45);put(wt,whoosh(.3),.12)
for i in range(4):put(wt+.15+i*.2,bird(R.uniform(2700,3600)),.08,R.uniform(-.6,.6))
put(fa,waves(D-fa),.12);put(fa+.02,pss(),.26);put(fa+.5,horn(.8,98),.2)
finish(mus,.05,.35)
