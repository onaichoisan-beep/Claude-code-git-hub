"""Sculpts the characters as signed-distance fields and writes meshes (assets/mesh/*.json + .bin)."""
import numpy as np, json, os, sys
from skimage.measure import marching_cubes
OUT=os.path.join(os.path.dirname(__file__),'..','assets','mesh'); os.makedirs(OUT,exist_ok=True)
A=lambda *v:np.array(v,float)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(p,c,r):
    q=(p-A(*c)); r=A(*r); k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1)
    return k0*(k0-1)/np.maximum(k1,1e-6)
def sph(p,c,r): return np.linalg.norm(p-A(*c),axis=-1)-r
def cap(p,a,b,ra,rb=None):
    rb=ra if rb is None else rb; a=A(*a);b=A(*b); ba=b-a
    h=np.clip(((p-a)@ba)/(ba@ba),0,1); return np.linalg.norm(p-a-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def plane(p,n,d): n=A(*n); n=n/np.linalg.norm(n); return p@n-d
def sym(p): q=p.copy(); q[...,0]=np.abs(q[...,0]); return q
def grid(lo,hi,h):
    ax=[np.arange(l,u,h) for l,u in zip(lo,hi)]
    return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def save(name,f,lo,hi,h,color):
    v,F,n,_=marching_cubes(f(grid(lo,hi,h)),0,spacing=(h,)*3); v=v+A(*lo)
    c=np.clip(color(v),0,1)
    open(f'{OUT}/{name}.bin','wb').write(v.astype('<f4').tobytes()+c.astype('<f4').tobytes()+F.astype('<u4').tobytes())
    json.dump({'v':len(v),'f':len(F)},open(f'{OUT}/{name}.json','w')); print(name,len(v),len(F))

def head(kind,mouth):
    """mouth: open 0..1, smile -1..1"""
    op,sm=mouth; client=kind=='client'
    def f(p):
        s=sym(p)
        d=ell(s,(0,.38,-.15),(.74,.84,.9))
        d=smin(d,ell(s,(0,-.22,.16),(.56,.82,.62)),.18)
        jx,jw=(.52,.15) if client else (.47,.13)
        d=smin(d,cap(s,(jx,-.5,.06),(.14,-1.0-.05*op,.5),jw,.15),.16)
        d=smin(d,ell(s,(0,-1.0-.05*op,.56),(.2,.15,.16)),.12)
        d=smin(d,sph(s,(.42,-.12,.5),.2),.12)
        d=smin(d,cap(s,(.08,.24,.74),(.46,.25,.56),.1,.09),.1)
        d=smax(d,-ell(s,(.29,.07,.92),(.2,.13,.2)),.08)
        d=smax(d,-sph(s,(.72,-.52,.62),.26),.16)
        # chisel planes: flat painted facets
        d=smax(d,plane(s,(1,-.12,.55),.79),.03)
        d=smax(d,plane(s,(.75,.35,1),1.0),.05)
        # nose
        nl=1.08 if client else 1.02
        n=cap(s,(0,.16,.76),(0,-.26,nl),.06,.1)
        n=smin(n,sph(s,(.1,-.3,.88),.075),.06)
        d=smin(d,n,.07)
        d=smax(d,-sph(s,(.055,-.37,.95),.035),.03)
        # mouth area
        yo=sm*(s[...,0]**2)*1.6
        q=s.copy(); q[...,1]-=yo
        d=smin(d,ell(q,(0,-.6,.62),(.3,.2,.2)),.1)
        d=smin(d,ell(q,(0,-.555+.02*op,.8),(.2,.045,.07)),.035)
        d=smin(d,ell(q,(0,-.665-.1*op,.78),(.17,.055,.075)),.035)
        d=smax(d,-ell(q,(0,-.605-.03*op,.86),(.215+.03*abs(sm)-.05*op,.012+.068*op,.2)),.02)
        # ears
        e=ell(s,(.8,.02,-.06),(.07,.27,.19)); e=smax(e,-ell(s,(.89,.04,-.0),(.07,.17,.11)),.04)
        d=smin(d,e,.05)
        # neck
        d=smin(d,cap(s,(0,-.75,-.12),(0,-2.0,-.32),.36,.42),.12)
        d=smin(d,sph(s,(0,-1.18,.27),.06),.1)
        return d
    base=A(.82,.55,.40) if not client else A(.80,.62,.52)
    def col(v):
        s=sym(v); x,y,z=s[:,0],s[:,1],s[:,2]
        c=np.tile(base,(len(v),1))
        def mix(m,t,k=1): 
            nonlocal c; m=np.clip(m,0,1)[:,None]*k; c=c*(1-m)+A(*t)*m
        g=lambda ctr,r:np.exp(-(((s-A(*ctr))/A(*r))**2).sum(1))
        mix(g((0,-.28,1.0),(.17,.15,.2)),(.85,.30,.22),.6)
        mix((x>.76)*1.,(.86,.28,.2),.65)
        mix(g((.4,-.2,.62),(.2,.16,.3)),(.85,.36,.27),.35)
        if not client:
            mix(g((.29,-.09,.7),(.19,.07,.3)),(.34,.16,.26),.85)   # sleepless eye bags
            beard=((y<-.38)&(y>-1.25)&(z>-.05))*np.clip((-.3-y-.18*np.clip(z-.6,0,1))*4,0,1)
            mix(beard,(.22,.17,.16),.55)
        else: mix(((y<-.4)&(y>-1.25)&(z>-.05))*1.,(.45,.4,.38),.25)
        yy=y-sm*x*x*1.6
        mix(((abs(yy+.61+.05*op)<.09+.09*op)&(x<.2)&(z>.75))*1.,(.55,.2,.18),.7)
        mh=.012+.072*op; my=yy+.605+.03*op; ins=((x/.215)**2+(my/mh)**2<1)&(z<.84)&(z>.3)
        mix(ins*1.,(.13,.03,.04),1)
        if op>.2: mix((ins&(my>mh*.30)&(x<.17))*1.,(.86,.80,.66),1)
        return c
    save(f'{kind}_o{op}_s{sm}',f,(-1.05,-2.05,-1.15),(1.05,1.35,1.3),.022,col)

rng=np.random.default_rng(4)
def hair_editor():
    cl=[]
    for i in range(80):
        th=rng.uniform(-np.pi,np.pi); ph=rng.uniform(.15,1.45)
        n=A(np.sin(th)*np.sin(ph),np.cos(ph),np.cos(th)*np.sin(ph))
        if n[2]>.35 and n[1]<.62: continue
        a=A(0,.4,-.15)+n*A(.72,.82,.86)
        t=n*.5+A(rng.uniform(-.35,.35)+.25,rng.uniform(-.1,.45),rng.uniform(.0,.5)); b=a+t/np.linalg.norm(t)*rng.uniform(.25,.46)
        cl.append((a,b,rng.uniform(.12,.17)))
    for x in np.linspace(-.5,.5,8):  # fringe falling over the forehead
        cl.append((A(x,1.02,.45),A(x+.16+rng.uniform(-.05,.1),.55+rng.uniform(-.08,.16),.80-.45*x*x),.15))
    def f(p):
        d=smax(ell(p,(0,.42,-.2),(.80,.88,.92)),-plane(p,(0,1,-.75),.38)*1.0,.05)
        for a,b,r in cl: d=smin(d,cap(p,a,b,r,.012),.035)
        return d
    save('editor_hair',f,(-1.35,-.6,-1.45),(1.45,1.85,1.35),.026,lambda v:np.tile(A(.10,.075,.09),(len(v),1)))
def hair_client():
    def f(p):
        d=ell(p,(0,.44,-.2),(.80,.86,.93)); d=smax(d,-plane(p,(0,1,-.62),.40),.03)
        d=smin(d,ell(p,(.1,1.05,.2),(.6,.24,.5)),.12)
        return d+.018*np.sin(p[...,0]*34+p[...,1]*6)
    save('client_hair',f,(-1.0,-.7,-1.3),(1.0,1.5,1.0),.024,lambda v:np.tile(A(.17,.17,.18),(len(v),1)))
def fold(p): return .022*np.sin(p[...,0]*7+p[...,1]*5+2*np.sin(p[...,1]*3))+.018*np.sin(p[...,1]*11-p[...,2]*6)
def body_editor():
    def f(p):
        s=sym(p)
        d=ell(s,(0,-3.1,-.35),(1.12,1.5,.72)); d=smin(d,cap(s,(.35,-1.95,-.35),(1.22,-2.3,-.3),.34,.38),.25)
        d=smin(d,cap(s,(1.3,-2.35,-.25),(1.5,-3.5,.25),.38,.32),.12)
        d=smin(d,cap(s,(1.5,-3.5,.25),(.62,-3.72,1.75),.32,.2),.12)
        q=s-A(0,-1.62,-.28); q=np.stack([q[...,0],q[...,1]*.92-q[...,2]*.38,q[...,2]*.92+q[...,1]*.38],-1)
        r=np.sqrt(q[...,0]**2+q[...,2]**2)-.62
        d=smin(d,np.sqrt(r**2+(q[...,1]*.8)**2)-.21,.08)
        d=smax(d,-cap(s,(0,-1.0,-.1),(0,-1.75,-.2),.45),.05)
        return d+fold(p)
    def col(v):
        c=np.tile(A(.72,.20,.13),(len(v),1)); s=sym(v)
        c[(np.abs(s[:,0]-.17)<.025)&(s[:,1]<-1.75)&(s[:,1]>-2.5)&(s[:,2]>0)]=(.85,.8,.7); return c
    save('editor_body',f,(-2.1,-4.4,-1.3),(2.1,-1.0,2.2),.04,col)
    def fh(p):
        s=sym(p); d=ell(s,(.55,-3.72,1.98),(.2,.12,.24))
        for i in range(4): d=smin(d,cap(s,(.42+.09*i,-3.7,2.12),(.36+.085*i,-3.78,2.42-.03*abs(i-1.5)),.052,.042),.03)
        return smin(d,cap(s,(.4,-3.74,1.95),(.24,-3.79,2.18),.055,.045),.04)
    save('editor_hands',fh,(-.95,-4,1.6),(.95,-3.4,2.6),.02,lambda v:np.tile(A(.82,.55,.40),(len(v),1)))
def body_client():
    def f(p):
        s=sym(p)
        d=ell(s,(0,-3.1,-.35),(1.2,1.6,.72)); d=smin(d,cap(s,(.3,-1.75,-.35),(1.35,-2.1,-.35),.3,.36),.2)
        d=smin(d,cap(s,(1.42,-2.15,-.3),(1.62,-3.4,.2),.36,.3),.1)
        d=smin(d,cap(s,(1.62,-3.4,.2),(.5,-3.72,1.5),.3,.2),.1)
        d=smax(d,-cap(s,(0,-1.0,-.1),(0,-1.75,-.2),.47),.03)
        lap=smax(ell(s,(0,-3.1,-.31),(1.2,1.6,.74)),plane(np.abs(s-A(.36,0,0))*A(1,0,0)+A(0,1,0)*0,(1,0,0),.17+0*s[...,0]),.02)
        return smin(d,lap,.02)+fold(p)*.4
    def col(v):
        s=sym(v); c=np.tile(A(.13,.15,.18),(len(v),1)); y,x=s[:,1],s[:,0]
        w=np.clip((y+3.3)*.3,0,.45); sh=(x<w)&(s[:,2]>.0); c[sh]=(.78,.77,.70)
        c[sh&(x<.09)]=(.45,.07,.08); return c
    save('client_body',f,(-2.2,-4.4,-1.3),(2.2,-1.0,2.0),.036,col)
    skin=lambda v:np.tile(A(.80,.62,.52),(len(v),1))
    # fist with one raised finger, wrist at origin, finger up +y, knuckles facing +z
    def fh(p):
        d=ell(p,(0,.32,0),(.25,.27,.14)); d=smin(d,cap(p,(0,-.5,-.02),(0,.1,0),.15,.15),.08)
        d=smin(d,cap(p,(-.17,.5,.02),(-.19,.83,.03),.072,.066),.04); d=smin(d,cap(p,(-.19,.83,.03),(-.17,1.14,.0),.064,.05),.02)
        for i in range(3):
            x=-.02+.125*i; y=.55-.035*i
            d=smin(d,cap(p,(x,y,.03),(x,y-.02,.2),.07),.025); d=smin(d,cap(p,(x,y-.02,.2),(x,y-.24,.19),.066,.06),.02)
        d=smin(d,cap(p,(-.24,.18,.1),(-.05,.3,.29),.075,.065),.03); return smin(d,cap(p,(-.05,.3,.29),(.14,.33,.29),.062,.055),.02)
    save('client_finger',fh,(-.45,-.6,-.35),(.45,1.3,.5),.018,skin)
    save('client_cuff',lambda p:smin(cap(p,(0,-1.9,-.25),(0,-.55,-.03),.34,.24),cap(p,(0,-.52,-.03),(0,-.42,-.02),.185),.01)+fold(p)*.4,(-.6,-2.2,-.8),(.6,0,.5),.028,
         lambda v:np.where((v[:,1]>-.36)[:,None],A(.78,.77,.70),A(.13,.15,.18)))
for m in [(0,0),(0,.35),(0,-.35)]: head('editor',m)
for m in [(0,.15),(.4,.12),(1,.1)]: head('client',m)
hair_editor();hair_client();body_editor();body_client()
