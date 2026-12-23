import sys,os,json;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'../../lib'))
from audio import *
# Cold-war analogue synths: 16th-note bass pulse, dark pads, heartbeat. Stops dead when "nothing comes". No jokes in this one.
PD,BA,SQ,PN,ST,TI,CH=0,1,2,3,4,5,6
for c,p,r in((PD,89,90),(BA,38,30),(SQ,80,60),(PN,0,90),(ST,48,85),(TI,47,70),(CH,52,95)):prog(c,p,r)
def chord(c,t,ps,d,v):
    for p in ps:n(c,t,p,d,v)
def pulse(a,b,seq_,v0,v1,st=.135):
    i=0;t=a
    while t<b-.05:
        k=(t-a)/(b-a);p=seq_[int(k*len(seq_))%len(seq_)] if len(seq_)>1 else seq_[0]
        n(BA,t,p+(12 if i%8 in(3,6) else 0),.1,int(v0+(v1-v0)*k)+(10 if i%4==0 else 0));i+=1;t=a+i*.135
Am,F_7,Dm,E_=(45,52,57,60,64),(41,53,57,60,64),(38,50,57,62,65),(40,52,56,59,64)
# hook
a,b=.02,s('a2')-.12
pulse(a,b,(33,33,29,28),58,78);chord(PD,a,Am,1.75,62);chord(PD,1.78,F_7,1.35,64);chord(PD,w('a1','nuclear')-.06,E_,b-w('a1','nuclear'),70)
n(TI,.02,33,.9,92);n(TI,w('a1','nuclear')-.06,28,1.0,98)
# night
a=s('a2')-.06;b=s('a3')-.1;chord(PD,a,(45,52,59,60,64),b-a,52)
for i,p in enumerate((76,72,71,69)):n(PN,a+.3+i*.85,p,1.2,48)
# desk: slow tick
a=s('a3')-.05;al=w('a3','alarm')-.1;chord(PD,a,(41,53,57,64),al-a-.05,46)
i=0;t=a
while t<al-.1:n(BA,t,33,.08,46);i+=1;t=a+i*.54
# alarm
b=s('a6')-.1;a=al
pulse(a,b,(33,33,33,29,29,28,28),66,90)
n(TI,a,33,1.0,108)
hits=[w('a4','launched')-.03]+[w('a5','another')-.03]+[ [y[1] for l in json.load(open(H+'/timing.json'))['lines'] if l['id']=='a5' for y in l['words']][5]-.0 ]
hits+=[hits[2]+.42,w('a5','five')-.02]
for i,h in enumerate(hits):n(TI,h,33-(i%2)*4,.6,96+i*3);n(SQ,h,81+i,.16,62);n(SQ,h+.18,81+i,.16,48)
chord(PD,s('a4')-.05,Am,s('a5')-s('a4'),60);chord(PD,s('a5')-.05,F_7,1.8,66);chord(PD,s('a5')+1.75,E_,b-s('a5')-1.75,72)
# the phone: heartbeat + thin string
a=s('a6')-.05;h=w('a6','his')-.06;b=s('a7')-.15
chord(ST,a,(57,64),h-a,44);chord(ST,h,(29,41,53,56,60),b-h,70);pulse(h,b,(29,28),56,92)
for i in range(6):n(SQ,h+.5+i*.2,69+i,.1,40+i*5)
# doubt
a=s('a7')-.05;q=w('a7','who')-.06;b=s('a8')-.12
chord(PD,a,(45,52,59),q-a,46);chord(PD,q,(41,48,55,60),1.7,50);chord(PD,q+1.7,(38,50,57,60,65),b-q-1.7,54)
for i,p in enumerate((69,72,71,64)):n(PN,q+.1+i*.72,p,1.0,56)
# decision
a=s('a8')-.05;b=s('a9')-.12
chord(ST,a,(45,57,60,64),1.0,62);chord(ST,w('a8','false')-.06,(41,53,57,60,65),b-w('a8','false')+.1,72);n(TI,w('a8','false')-.06,29,.9,88);n(PN,w('a8','false')-.06,53,1.2,66);n(PN,w('a8','false')-.06,72,1.2,62)
# waiting: one held note thinning out
a=s('a9')-.05;chord(ST,a,(76,),s('a10')-a-.35,38);chord(PD,a,(33,45),s('a10')-a-.35,46)
# nothing comes: silence then dawn chord
g=w('a10','comes')+.3
chord(PD,g,(41,53,60,64,69),s('a11')-g,54);chord(ST,g,(65,69,72),s('a11')-g,40);n(PN,g,77,1.4,54);n(PN,g+.5,84,1.4,46)
# satellite: bright arps
a=s('a11')-.05;b=s('a12')-.12;m=w('a11','bouncing')-.1
for i in range(int((b-a)/.2)):
    k=(60,64,67,72,76,72,67,64) if a+i*.2<m else (57,60,65,69,72,69,65,60);n(PN,a+i*.2,k[i%8]+12,.35,46+(6 if i%4==0 else 0))
chord(PD,a,(36,48,55,64),m-a,52);chord(PD,m,(41,53,60,65),b-m,54)
# no medal
a=s('a12')-.05;t2=w('a12','he',) if False else s('a12')+1.2;b=s('a13')-.12
chord(PD,a,(45,52,60),1.15,48);chord(PD,t2,(43,50,59),1.5,48);chord(PD,t2+1.5,(41,48,57,60),b-t2-1.5,46)
for t,p in((a+.1,64),(a+.6,60),(t2,62),(t2+.75,59),(t2+1.55,60),(t2+2.3,57)):n(PN,t,p,.7,54)
# end: warm, slow
a=s('a13')-.05;e=w('a13','about')-.06
chord(ST,a,(41,53,57,60,64),(e-a),54);chord(ST,e,(43,55,59,62,67),1.0,60);chord(ST,e+1.0,(36,48,55,60,64,67),D-e-1.1,66);chord(CH,e+1.0,(60,64,67),D-e-1.1,50)
for i,p in enumerate((72,76,77,81,79)):n(PN,a+.05+i*.42,p,.8,58)
for i,p in enumerate((79,83,84,88)):n(PN,e+.1+i*.48,p,1.2,58)
mus=render_score()
# hand-made analogue pulse under the GM pads
def acid(a,b,f,g0,g1):
    x=tt(b-a);y=((f*x)%1-.5)+((f*1.006*x)%1-.5);env=np.exp(-((x%.135)/.135)*3.2);k=x/(b-a);lo=lp(y,220);hi=lp(y,1500);return fade((lo*(1-k)+hi*k)*env*(g0+(g1-g0)*k),.03,.08)
def heart():return np.concatenate([boom(50,.16),np.zeros(int(SR*.06)),boom(44,.22)*.8])
def siren(d,f=420):x=tt(d);return lp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.38*(.5+.5*np.sin(2*np.pi*1.43*x-1.6))))/SR))*.5,1700)
def buzz(d,f=880):x=tt(d);return np.sign(np.sin(2*np.pi*f*x))*.35
def room(d,g=1):return fade(lp(noise(d),180)*2+np.sin(2*np.pi*50*tt(d))*.12,.2,.3)*g
def amb(a,b,g):put(a,room(b-a),g)
al=al;b6=s('a6')-.1
put(.02,acid(.02,s('a2')-.12,55,.4,1),.10);put(.02,fade(siren(s('a2')-.2),.02,.2),.045)
for i in range(5):put(.5+i*.78,heart(),.42)
amb(s('a2')-.05,s('a3'),.045)
for i in range(8):put(s('a2')+.2+i*.5,fade(sum(np.sin(2*np.pi*f*tt(.12)) for f in(4100,4350))*(np.sin(2*np.pi*38*tt(.12))>0),.02,.04),.012,.5 if i%2 else -.5)
put(w('a2','secret')+.05,fade(lp(noise(1.0),300)*2,.1,.2),.24);put(w('a2','secret')+1.0,thunk(60),.6)
amb(s('a3')-.05,s('a10'),.05)
for i in range(4):put(s('a3')+.2+i*.42,fade(bp(noise(.16),2500,6500),.03,.05),.12)
put(al,thunk(55),.7);put(al,fade(siren(s('a4')-al-.1),.01,.25),.13);put(s('a4')-.12,fade(siren(b6-s('a4')),.2,.4),.04)
for i in range(int((b6-al)/.42)):put(al+.4+i*.42,buzz(.09,740),.028)
put(al,acid(al,b6,55,.5,1.2),.11)
for i,h_ in enumerate(hits):put(h_,boom(56,.6),.6);put(h_,buzz(.12,988),.10);put(h_+.16,buzz(.12,988),.07)
hh=h
for i in range(3):put(s('a6')+.15+i*.6,heart(),.6)
put(hh,acid(hh,s('a7')-.15,43.6,.5,1.3),.13);put(hh+.3,fade(rumble(s('a7')-.3-hh),.8,.1),.32)
for i in range(6):put(s('a7')+.1+i*.86,heart(),.46-.03*i)
put(s('a8')-.02,clack(),.6);put(s('a8')+.1,plink(700),.15)
for i in range(8):put(s('a9')-.03+i*.5,clack(),.42 if i<4 else .24)
for i in range(3):put(s('a9')+1.6+i*.75,heart(),.4)
for i in range(6):put(g+.1+i*.27,bird(R.uniform(2500,3700)),.10,R.uniform(-.7,.7))
put(w('a11','sunlight')-.1,chime(1567,1.4),.09);put(w('a11','off')-.1,whoosh(.5,900,5000),.10);put(w('a11','off')-.05,chime(2093,1.4),.07)
amb(s('a12')-.05,s('a13')-.1,.05)
def nag(d):
    x=tt(d);p=np.cumsum(118*(1+.22*np.sin(2*np.pi*2.3*x)))/SR;return fade(bp((p%1)-.5,420,1300)*(.4+.6*(np.sin(2*np.pi*4.6*x)>-.2)),.05,.1)
put(t2+.1,nag(.95),.12);put(w('a12','for')-.03,paper(.3),.3);put(w('a12','logbook')-.05,thunk(150),.35)
for i in range(3):put(s('a13')+.2+i*.7,clack(),.07)
put(w('a13','world')-.2,plink(1500),.05)
finish(mus,.05,.45)
