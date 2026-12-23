import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from audio import *
# banjo + fiddle hoedown in F, tuba, washboard; stadium brass band; saloon stop for the poison
BJ,FD,TB,WB,TPT,TBN,PNO,CLR,DR=0,1,2,3,4,5,6,7,9
for c,p,r in((BJ,105,45),(FD,110,55),(TB,58,45),(WB,115,35),(TPT,56,60),(TBN,57,55),(PNO,3,50),(CLR,71,60),(DR,0,40)):prog(c,p,r)
u=.145
F_,Bb,C7,Dm,G7=(41,(57,60,65)),(46,(58,62,65)),(36,(58,60,64)),(38,(57,62,65)),(43,(59,62,65))
def hoe(a,b,chs,uu=u,v=66,band=True):
    t=a;i=0
    while t<b-.04:
        bs,ch=chs[(i//8)%len(chs)];r=(ch[0]+12,ch[2],ch[1]+12,67,ch[0]+12,ch[2]+0,ch[1]+12,67)
        n(BJ,t,r[i%8]if i%8 not in(3,7) else ch[2]+12,uu*1.5,v+(12 if i%4==0 else -4))
        if band:
            if i%4==0:n(TB,t,bs if i%8==0 else bs+7 if bs<43 else bs-5,uu*2.6,v+8)
            if i%4==2:
                for p in ch:n(PNO,t,p,uu*1.2,v-20)
            n(DR,t,(42,42,40,42)[i%4],.05,(30,24,46,24)[i%4])
        t+=uu;i+=1
def tune(c,a,notes,uu,v,lim):
    t=a
    for p,l in notes:
        if t>lim-.05:break
        if p:n(c,t,p,min(l*uu*.9,lim-t),v)
        t+=l*uu
A=[(77,2),(81,1),(77,1),(84,2),(81,2),(82,1),(81,1),(79,1),(77,1),(74,2),(72,2),(70,1),(74,1),(77,1),(82,1),(81,2),(77,2),(79,1),(76,1),(72,1),(76,1),(77,4)]
B_=[(84,1),(86,1),(84,1),(81,1),(77,2),(81,2),(82,1),(84,1),(82,1),(79,1),(76,2),(79,2),(81,1),(82,1),(81,1),(77,1),(74,1),(77,1),(81,1),(79,1),(77,2),(76,2),(77,4)]
def march(a,b,uu=.2,v=78,mel=A):
    t=a;i=0;chs=(F_,F_,Bb,F_,C7,F_)
    while t<b-.05:
        bs,ch=chs[(i//4)%6]
        if i%2==0:n(TB,t,bs,uu,v+4);n(DR,t,36,.1,v)
        else:
            for p in ch:n(TBN,t,p,uu*.5,v-16)
            n(DR,t,38,.1,v-14)
        t+=uu;i+=1
    tune(TPT,a,mel,uu/2*1.0,v+4,b);tune(CLR,a,[(p+12 if p<82 else p,l) for p,l in mel],uu/2,v-10,b);n(DR,a,49,1.2,80)
h=w('a1','had')-.06
march(.02,h,.2);n(DR,h,49,.6,60)
hoe(h,s('a2')-.1,[F_,C7]);tune(FD,h,A,u,76,s('a2')-.1)
# heat: slow and drunk
a=s('a2')-.05;r=w('a2','road')-.06
hoe(a,r,[Dm,G7],.21,56);tune(FD,a,[(74,3),(72,1),(74,4),(69,4),(71,3),(69,1),(67,4),(74,4)],.21,62,r)
hoe(r,s('a3')-.08,[C7],.21,52)
hoe(s('a3')-.05,s('a4')-.05,[F_,Bb],.135,70);tune(CLR,s('a3')-.05,B_,.135,78,s('a4')-.05)
g=w('a4','gets')-.06;z=w('a4','and')+.06
hoe(s('a4')-.05,g,[F_],.17,60);n(TB,g,40,.5,84);n(TB,g+.02,41,.5,70)
for i in range(4):n(CLR,g+.1+i*.13,74-i,.12,66)
tune(PNO,z,[(72,2),(69,2),(65,2),(69,2),(67,2),(64,2),(65,4)],.17,54,s('a5')-.15);n(TB,z,41,.6,44);n(TB,z+.7,36,.6,44)
hoe(s('a5')-.05,s('a6')-.1,[Dm,(33,(57,61,64))],.098,78);tune(FD,s('a5')-.05,[(74,1),(76,1),(77,1),(76,1),(74,1),(73,1),(74,1),(69,1),(74,1),(76,1),(77,1),(79,1),(81,2),(80,1),(81,1),(82,1),(81,1),(79,1),(77,1),(76,1),(74,1),(73,1),(76,1),(74,4)],.098,84,s('a6')-.1)
c=w('a6','so')-.06
for i,p in enumerate((62,61,60,58)):n(TBN,s('a6')+i*.36,p,.34,66)
hoe(c,s('a7')-.1,[F_,Bb,F_,C7],.13,72);tune(FD,c,A,.13,80,s('a7')-.1)
march(s('a7')-.05,s('a8')-.1,.2,82)
x=s('a8')-.05
for i,p in enumerate((67,66,65,64)):n(TPT,x+.45+i*.2,p-5,.2 if i<3 else .6,72)
n(TB,x+1.05,36,.4,70)
# Hicks: wobbling waltz
a=s('a9')-.05;b=s('a10')-.1;t=a;i=0
while t<b-.1:
    bs,ch=(Dm,(37,(58,61,64)),F_ ,G7)[(i//3)%4]
    if i%3==0:n(TB,t,bs,.25,70)
    else:
        for p in ch:n(PNO,t,p,.12,52)
    t+=.215;i+=1
tune(CLR,a,[(74,2),(73,1),(74,2),(76,1),(77,2),(76,1),(70,3),(73,2),(74,1)],.215,64,b)
a=s('a10')-.05
for t_,p in((a,38),(w('a10','with')-.06,36),(w('a10','brandy')-.06,34)):
    n(PNO,t_,p,.8,90);n(PNO,t_,p+12,.8,84);n(PNO,t_,p+18,.8,74);n(TB,t_,p,.5,84);n(DR,t_,38,.1,76)
for i in range(3):n(PNO,a+.35+i*.16,(62,61,58)[i],.12,56)
c=w('a11','only')-.06
hoe(s('a11')-.05,c-.45,[F_],.14,66);t=c-.5
for i in range(14):n(WB,t+i*.05,60-i,.08,60);n(BJ,t+i*.05,81-i*2,.08,66)
n(TB,c+.1,29,.9,80);tune(PNO,c+.3,[(65,1),(64,1),(65,2)],.2,60,s('a12')-.1)
march(s('a12')-.05,s('a13')-.12,.18,88,B_)
q=s('a13')-.08
hoe(q,q+.62,[C7],.105,76)
E_=q+.68
for p in(41,53):n(TB,E_,p,.3,92)
for p in(57,60,65,69):n(TBN,E_,p,.3,82);n(BJ,E_,p+12,.5,88)
n(DR,E_,49,1,84);tune(BJ,E_+.42,[(72,1),(72,.5),(72,.5),(74,1),(72,1)],.12,80,D);n(BJ,D-.42,76,.15,86);n(TB,D-.2,41,.2,90);n(BJ,D-.2,77,.2,92);n(TPT,D-.2,77,.2,84)
mus=render_score();mus=gate(mus,[(s('a8')-.06,s('a8')+.34,.0),(g+.5,z-.03,.25)])
def cheers(d,g=1):
    x=tt(d);y=bp(noise(d),450,2600)*(.6+.4*np.sin(2*np.pi*1.7*x));y+=sum(fade(bp(noise(d),f,f*1.18),.05,.05)*(.5+.5*np.sin(2*np.pi*(.7+k*.37)*x+k*2))*1.4 for k,f in enumerate((620,840,1150,1500)));return y*g
def eng(d,f=30):x=tt(d);p=np.cumsum(f*(1+.08*np.sin(2*np.pi*3*x)))/SR;return lp((p%1<.22)*1.-.22,600)*(1+.6*np.sin(2*np.pi*f/4*x))
def honk(f=290):x=tt(.28);y=((x*f*(1-.12*x/.28))%1<.4)*1.-.4;return bp(y,250,2600)*np.minimum(1,x*60)*np.minimum(1,(.28-x)*30)
def bark(f=330):x=tt(.16);q=f*(1+.8*np.exp(-x*30))*(1-x*1.3);y=((np.cumsum(q)/SR)%1<.35)*1.-.35;return (bp(y,350,2400)+bp(noise(.16),500,2500)*.4)*np.minimum(1,x*120)*np.exp(-x*15)
def feet(a,b,st,g=.35):
    t=a;i=0
    while t<b:put(t,step(.09,120),g,(-1)**i*.2);put(t,fade(bp(noise(.09),500,2500),.005,.05),g*.15);t+=st;i+=1
put(0,fade(cheers(h+.1),.02,.3),.075);put(h-.05,fade(eng(s('a2')-h),.05,.1),.25);put(h+.35,honk(),.18,-.3);put(h+.62,honk(),.18,-.3)
feet(s('a2'),s('a3'),.2,.22);put(s('a2'),fade(bp(noise(s('a3')-s('a2')),300,1200),.4,.3),.025)
feet(s('a3'),s('a4')-.1,.28,.4)
for i in range(3):put(s('a4')+.12+i*.455,fade(bp(noise(.09),1800,7000),.004,.06),.4);put(s('a4')+.15+i*.455,clack(),.18)
def gurg():x=tt(.7);return np.sin(2*np.pi*np.cumsum(70+40*np.sin(2*np.pi*6*x)+25*np.sin(2*np.pi*11*x))/SR)*np.sin(np.pi*x/.7)
put(g+.05,gurg(),.4)
for i in range(2):put(z+.1+i*.75,fade(bp(noise(.5),120,700)*(np.sin(2*np.pi*24*tt(.5))>0),.15,.15),.10)
for i in range(9):put(s('a5')+.05+i*.27+R.uniform(0,.06),bark((300,420,520)[i%3]),.30,(i%3-1)*.5)
feet(s('a5'),s('a6')-.1,.196,.4)
for i in range(3):put(s('a6')+.1+i*.45,fade(bp(noise(.3),600,2600),.1,.15),.12)
c=w('a6','so')-.06
put(c-.05,fade(eng(s('a7')-c),.05,.1),.27);put(c+.2,honk(300),.18,.2);put(c+1.4,honk(300),.15,.2)
feet(s('a7'),s('a8')-.15,.262,.3);put(s('a7'),fade(cheers(1.3),.2,.1),.03);put(w('a7','crowd')-.1,fade(cheers(s('a8')-w('a7','crowd')),.15,.05),.11)
put(s('a8')-.05,thunk(80),.5);put(s('a8')+.5,fade(bp(noise(1.0),300,1300),.3,.4),.05)
feet(s('a9'),s('a10')-.1,.52,.35)
put(s('a10')-.06,thunk(110),.6);put(s('a10')-.06,clang(1300,.4),.12);y=w('a10','with')-.06;put(y+.1,thunk(170),.4,-.4);y=w('a10','brandy')-.06;put(y+.08,thunk(130),.45,.4);put(y+.08,clang(1700,.5),.12,.4)
for i in range(14):put(c-0+0,np.zeros(10),0)
o=w('a11','only')-.06
for i in range(18):put(o-.4+R.uniform(0,.75),thunk(R.uniform(70,130)),.32,R.uniform(-.7,.7))
put(s('a12')-.05,fade(cheers(s('a13')-s('a12')),.1,.05),.085);feet(s('a12'),s('a13')-.1,.24,.3)
feet(q,q+.62,.12,.55);put(E_,fade(cheers(D-E_-.1),.03,.4),.07);put(E_+.1,chime(2093,.7),.05)
finish(mus,.048,.3)
