import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../lib'))
from band import *
# fifties science-fiction cha-cha in G minor: ocarina as a theremin, vibraphone, pizzicato, muted trumpet; the line slides down while you fall and climbs when you rise
TH_,VB,PZ,MT,BS,XY,ST=0,1,2,3,4,5,6
for c,p,r in((TH_,79,85),(VB,11,65),(PZ,45,45),(MT,59,40),(BS,32,30),(XY,13,45),(ST,49,70),(9,0,35)):prog(c,p,r)
def cha(a,b,chs,u=.15,v=64,dv=52):
    back(a,b,chs,u,'hab',BS,PZ,v);i=0;t=a
    while t<b-.05:
        k=i%8;n(9,t,{0:64,2:63,4:64,6:62,7:62}.get(k,70),.08,dv+(8 if k in(0,4) else 0));k%2==0 and n(9,t,56 if k==4 else 73,.05,dv-16);t+=u;i+=1
def slide(a,b,f,t_,c=TH_,v=74,st=.09):
    k=max(2,int((b-a)/st))
    for i in range(k):n(c,a+i*(b-a)/k,round(f+(t_-f)*i/(k-1)),(b-a)/k*1.15,v)
A='g5:3 bb5 a5:2 g5 d5 | eb5:3 g5 f#5:2 d5:2'
a2=s('a2')-.05;tr=w('a1','trip')-.15;cha(.02,tr,'Gm Gm Cm D7');mel(VB,.02,tr,A,.15,78);slide(tr,a2-.1,86,55,TH_,84,.045);roll(tr,a2-.1,61,40,80,.06)
o=w('a2','or')-.1;en=w('a2','ends')-.15;cha(a2,o,'Gm Eb D7 Gm',.155,58);mel(TH_,a2,o,'d5:2 eb5:2 d5:2 bb4:2 | g4:2 bb4:2 a4:2 f#4:2',.155,66)
back(o,en,'D7',.1,'tick',BS,None,70);roll(o,en,47,40,96,.05);hit(en,'Gm',(MT,ST),.25,96)
c=s('a3')-.05;f2=w('a3','and')-.1;d=s('a4')-.05
def chase(a,b,chs,u,v=78,m=None,mc=MT,mv=78,tr=0):back(a,b,chs,u,'ost',BS,ST,v-12,dr='tom',DRv=v-10);m and mel(mc,a,b,m,u,mv,.8,tr)
chase(c,f2,'Gm',.12);slide(c,f2-.03,84,70,TH_,76,.1);chase(f2,d-.04,'Gm',.1,84);slide(f2,d-.05,82,62,TH_,82,.07)
R_='g4 bb4 d5 g5 f#5 d5 a4 f#4 | eb5 d5 c5 bb4 a4 c5 f#4 a4';e4=w('a4',4)-.1;f=s('a5')-.05
chase(d,e4,'Gm Cm',.1,84,R_);chase(e4,f-.05,'Eb D7',.092,88,R_,XY,86,12)
g=s('a6')-.05;md=w('a5','18000')-.1;chase(f,md,'Gm Ab',.092,86);slide(f,md,67,91,ST,70,.09);hit(md,'A',(MT,ST),.3,94);chase(md+.35,g-.12,'Gm A',.086,90,R_,XY,84,12)
i_=w('a6','it')-.05;h=s('a7')-.05
for k,p in enumerate((67,74,79,86,91)):n(VB,g+k*.32,p,2.2,54)
n(ST,g,55,i_-g,44);n(ST,g,62,i_-g,42);mel(TH_,g+.3,i_-.05,'d6:3 eb6 d6:2 g6:4',.17,60,loop=False)
for k in range(8):n(XY,i_+k*.06,72+[0,3,7,10,12,15,19,22][k],.12,74)
cha(i_+.5,h-.08,'Eb D7',.15,56);mel(TH_,i_+.5,h-.08,'bb5 g5 eb5 g5 a5 f#5',.15,68)
j=s('a8')-.05;l=s('a9')-.05;chase(h,j-.05,'Gm Cm D7',.095,86,R_);u_=.115;t=j;pn=62
slide(j,l-.35,60,86,TH_,76,.13)
while t<l-.35:n(PZ,t,pn,.1,70);n(BS,t,pn-24,.1,72);n(9,t,63,.05,60);t+=u_;u_*=1.07;pn+=1
q=w('a9','pop')-.08;cha(l,q,'G C',.16,54);mel(PZ,l,q,'d5 r b4 r g4 r d5 r',.16,62);hit(q,'G',(MT,ST),.4,94);cha(q+.3,s('a10')-.1,'G C D7 G',.145,70);mel(MT,q+.3,s('a10')-.1,'g5:2 b5 d6 c6 a5 f#5 a5 g5:3',.145,82)
m_=s('a10')-.05;gr=w('a10','grab')-.12;n(VB,m_,91,1.4,60);n(VB,m_+.15,86,1.3,56);n(ST,m_,79,gr-m_,42);back(gr,s('a11')-.05,'D7',.1,'ost',BS,ST,78,dr='tom');roll(gr,s('a11')-.05,61,46,92,.06)
r_=s('a11')-.05;hit(r_,'Gm',(MT,),.2,86);slide(r_+.45,s('a12')-.12,91,50,TH_,86,.06);chase(r_+.45,s('a12')-.12,'Gm D7',.1,80)
z=s('a12')-.05;fo=w('a12','forever')-.15;x1=(z+fo)/2;chase(z,fo-.03,'Gm',.085,86);slide(z,x1,62,86,TH_,80,.06);slide(x1,fo-.03,86,62,TH_,80,.06)
hit(fo,'G',(MT,ST),.25,94);mel(VB,fo+.25,D-.35,'g5 r b5 a5 g5 r',.11,76,loop=False);[n(MT,D-.42,p_,.35,84) for p_ in(67,71,76,79)];n(BS,D-.42,31,.4,86)
mus=gate(render_score(),[(en+.2,c-.05,.0)])
def whis(d_,a,b_):x=tt(d_);f_=np.linspace(a,b_,len(x))*(1+.02*np.sin(2*np.pi*7*x));return fade(np.sin(2*np.pi*np.cumsum(f_)/SR),.03,.15)
put(.02,bird(2700),.08,.5);put(.7,bird(3000),.07,-.4);put(1.6,step(),.3);put(tr+.02,vox(260,420,.4,.4,300,2600),.28);put(tr+.15,whis(.6,1500,420),.13)
put(a2,wind(o-a2,300),.10);put(w('a2','air')-.1,clack(),.35);put(w('a2','heat')-.1,clack(),.35);put(o,fires(en-o),.5);put(o,vox(300,520,en-o,.4,300,2600,.08),.2);put(en+.08,boom(.9,60,5),.5);put(en+.4,clang(700,.6),.12)
put(c,wind(d-c,600),.30);put(f2,vox(420,300,.6,.4,300,2600,.06),.18);put(d,wind(f-d,800),.32);put(d,rumble(f-d,40,200),.22);put(e4,fires(f-e4),.22);put(f,wind(g-f-.05,1000),.22);put(md,whoosh(.5),.3)
put(g,tones([660,880],.35),.04);put(i_,plink(880),.25);rep(i_,i_+.5,.06,lambda:plink(S.uniform(700,1500),.1),.10,.5)
put(h,wind(j-h,900),.28);put(h+.9,whoosh(.4),.35);put(j,fade(wind(l-j,600)*np.linspace(1,.15,int((l-j)*SR)),.05,.2),.3)
put(l,fires(q-l),.10);put(l,bird(2200),.06);put(q,boom(.6,80,6),.45);put(q+.03,whis(.5,500,1500),.12);put(q+.15,gasp(.6),.35);put(q+.4,vox(330,240,.35,.5,300,2400),.12,.4)
put(gr,vox(380,560,.35,.4,300,2600,.06),.18);put(gr+.2,gasp(.5),.22);put(r_+.4,whis(1.1,1500,300),.14);put(r_+.5,vox(520,220,.8,.3,300,2600,.06),.2);put(r_+1.05,thunk(80),.4)
put(z,whoosh((fo-z)/2),.25);put(x1,whoosh((fo-z)/2),.25);put(fo,boom(.5,85,7),.35);put(fo+.3,vox(200,160,.3,.5,200,1800),.14)
finish(mus,.05,.18)
