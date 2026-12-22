import sys,os,time; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from kit import *; import random
R=math.radians
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def lerp(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def aim(o,loc,to,focus=None):
    o.location=loc; d=Vector(to)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    o.data.dof.focus_distance=(Vector(focus if focus else to)-Vector(loc)).length
def bg(c,st):
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=st
def text(s,loc,size,m):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.extrude=.003; c.space_character=1.15; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=(R(90),0,0); return o
def studio():
    random.seed(4); bg((.10,.12,.2),.35)
    wood=mat('wood','7a4a30',.45); wall=mat('wall','2f4a44',.85); dark=mat('dark','221f22',.45); cream=mat('cream','e6d6b8',.75); gold=mat('gold','b98a4a',.3,0,.7); red=mat('red','8c3f3a',.85)
    for i in range(20): box((.48,9,.1),(-4.7+i*.5,.2,-.05),mat('w%d'%(i%3),['7a4a30','6c3f28','85543a'][i%3],.4),.01)
    box((3.6,2.6,.03),(-.2,.6,.015),mat('rug','7c3734',.95),.01); box((3.3,2.3,.034),(-.2,.6,.016),mat('g2','a98554',.95),.01); box((3.12,2.12,.038),(-.2,.6,.017),mat('rug','7c3734'),.01)
    # back wall with doorway x .55..2.05
    box((5.05,.2,4.4),(-1.975,3.2,2.2),wall,0); box((3,.2,4.4),(3.55,3.2,2.2),wall,0); box((1.5,.2,1.8),(1.3,3.2,3.5),wall,0)
    for x in(-4.6,4.6): box((.2,9,4.4),(x,0,2.2),wall,0)
    box((10,9,.1),(0,0,4.45),mat('ceil','3a2a22',.9),0)
    for y in(-1,.6,2.2): box((10,.22,.26),(0,y,4.25),wood,.03)
    for i in range(30):
        x=-4.4+i*.3
        if not .4<x<2.2: box((.05,.06,1.2),(x,3.08,.6),wood,.015)
    box((4.95,.1,.1),(-1.98,3.06,1.22),wood,.02); box((2.4,.1,.1),(3.3,3.06,1.22),wood,.02)
    for x in(.5,2.1): box((.13,.3,2.68),(x,3.17,1.34),wood,.02)
    box((1.73,.3,.13),(1.3,3.17,2.68),wood,.02)
    box((1.6,.05,.3),(1.3,3.05,3.0),dark,.03); box((1.1,.05,.18),(1.3,3.02,3.0),mat('rec','a8281c',.5,.9),.03); text('RECORDING',(1.3,2.985,2.965),.135,mat('rt','ffe9d0',.5,1.6))   # red light
    # corridor beyond door
    box((3,.1,4),(1.3,5.2,2),mat('corr','f0d9ae',.9),0); box((3,1.9,.1),(1.3,4.25,-.03),mat('cf','8a6248',.8),0)
    door=empty((2.03,3.12,1.3)); box((1.44,.08,2.56),(-.72,0,0),wood,.02,door); box((.9,.1,.7),(-.72,0,.55),mat('glassd','8fb0c4',.2,.4),.02,door); ball(.055,(-1.32,-.09,-.1),gold,door)
    # shelf of tape boxes
    for z in(1.75,2.35,2.95):
        box((2.5,.32,.06),(-1.6,2.93,z),wood,.01); x=-2.8
        while x<-.45:
            w=random.choice([.08,.1,.13]); h=random.uniform(.33,.46); box((w*.92,.24,h),(x+w/2,2.92,z+.03+h/2),mat(*random.choice([('b1','b5563c'),('b2','d8c29a'),('b3','3f6a66'),('b4','8c3f3a'),('b5','c9964f')]),.8),.008); x+=w
    # tape machine
    box((1.1,.6,1.05),(-2.9,2.5,.52),dark,.05); box((1.1,.14,.95),(-2.9,2.62,1.5),mat('alu','8d8a85',.4,0,.5),.04)
    reels=[]
    for x in(-3.16,-2.64):
        r=empty((x,2.5,1.62)); cyl(.21,.04,(0,0,0),gold,r,(90,0,0),bev=.01); cyl(.07,.06,(0,-.01,0),cream,r,(90,0,0)); reels.append(r)
        for k in range(3): a=k*2.094; cyl(.045,.05,(.135*math.cos(a),-.005,.135*math.sin(a)),dark,r,(90,0,0))
    # guitar on stand by the wall
    g=empty((-.15,2.75,.62)); g.rotation_euler=(R(-10),R(6),0)
    cyl(.29,.12,(0,0,0),mat('gt','c0703a',.25),g,(90,0,0),bev=.03); cyl(.22,.12,(0,0,.36),mat('gt','c0703a'),g,(90,0,0),bev=.03); cyl(.09,.125,(0,0,.14),dark,g,(90,0,0)); box((.08,.05,.8),(0,-.05,.85),wood,.01,g); box((.13,.05,.2),(0,-.05,1.32),dark,.02,g)
    # hanging bulbs
    for x,y,z in((-2.2,1.6,3.3),(-.3,2.2,3.55),(2.9,1.7,3.25)):
        cyl(.012,4.4-z,(x,y,(4.4+z)/2),dark); ball(.085,(x,y,z),mat('bulb','ffd08a',.5,9))
    # desk (y -.95..-.25), writer behind it
    box((2.7,.8,.09),(0,-.62,.86),wood,.025); box((2.6,.06,.8),(0,-.95,.42),mat('wd','5e3522',.5),.01)
    for x in(-1.25,1.25): box((.1,.7,.8),(x,-.62,.42),wood,.02)
    desk=1; book=empty((-.05,-.66,.915)); book.rotation_euler.z=R(4)
    for s in(-1,1):
        box((.3,.4,.03),(s*.155,0,0),mat('pg','f1e6cf',.9),.008,book)
        for k in range(6): box((.2,.008,.004),(s*.155,.13-k*.05,.017),mat('ink2','4a3d38',.9),0,book)
    cyl(.09,.03,(-1.12,-.5,.92),gold); cyl(.018,.5,(-1.12,-.5,1.17),gold); cyl(.2,.24,(-1.12,-.5,1.5),mat('shade','ffc988',.8,3.2),None,r2=.11)
    cyl(.075,.15,(.42,-.78,.98),mat('mug','b5563c',.4),bev=.015); cyl(.06,.01,(.42,-.78,1.053),dark)
    # framed photo: two friends
    f=empty((-.74,-.78,1.15)); f.rotation_euler=(R(-10),0,R(4)); box((.44,.04,.5),(0,0,0),gold,.015,f); box((.37,.045,.43),(0,-.003,0),mat('ph','e9b36c',.9,.25),0,f)
    for x,c,h in((-.08,'f2ead9','2a1712'),(.09,'3f6a66','5a3422')):
        box((.11,.02,.13),(x,-.03,-.12),mat('pt'+c,c,.9),.01,f); box((.13,.02,.11),(x,-.032,.02),mat('ske0a27a','e0a27a'),.015,f); box((.15,.025,.06),(x,-.034,.085),mat('hh'+h,h,.6),.012,f)
        for e in(-.025,.025): box((.012,.01,.02),(x+e,-.045,.025),mat('ink','120c0c'),0,f)
    w=character((0,.25,.1),0,skin='d99a72',top='3f6a66',pants='26232a',hair='5a3422',sit=True,sad=-.004,brow=12,head=(14,0,6),arms=((-62,0,24),(-58,0,-16)))
    box((.7,.6,.46),(0,.33,.23),dark,.04)
    pen=cyl(.014,.26,(.0,-.11,-.6),mat('pen','d8b04a',.3),w['arms'][0],(60,0,0))
    st=character((1.3,3.55,0),0,top='ece4d2',pants='4a4046',sad=.018,head=(4,0,0),brows=False)
    box((.34,.16,.4),(0,-.02,-.82),mat('bag','cfd6d2',.6),.05,st['arms'][1])
    L=dict(key=area((-1.7,-2.6,3.0),(0,.2,1.2),120,1.3,'ffc58a'),lamp=area((-1.0,-.68,1.75),(0,.1,1.3),14,.3,'ffb870'),fill=area((2.8,-2.8,2.4),(0,.3,1.2),40,2.2,'8fb0ff'),back=area((-.6,2.6,3.9),(0,.3,1.4),90,1.2,'ff9f5e'),wallw=area((-2,1.2,4.0),(-2,3,1.8),90,1.5,'ffc07a'),
      corr=area((1.3,4.9,2.6),(1.3,2.5,.4),0,1.1,'ffe3b0'),corr2=area((1.3,3.9,3.6),(1.3,5.2,1.6),0,1.2,'ffe3b0'))
    return dict(w=w,st=st,door=door,reels=reels,L=L,desk=desk)
def blink(c,on):
    for i,e in enumerate(c['eyes']):
        if i%2: e.hide_render=on
        else: e.scale.z=.12 if on else 1.55
def setdoor(S,o):  # 0 shut .. 1 open
    S['door'].rotation_euler.z=R(100*o); S['L']['corr'].data.energy=260*o; S['L']['corr2'].data.energy=150*o
def write_arm(S,t): S['w']['arms'][0].rotation_euler=(R(-62+1.6*math.sin(t*19)),0,R(24+3.5*math.sin(t*7.3)+2*math.sin(t*23)))
def s1(S,t,d):
    S['st']['root'].hide_render=True; setdoor(S,0); write_arm(S,t); h=S['w']['head']; u=ease((t-1.5)/.8)
    h.rotation_euler=(R(14-3*u),0,R(6-36*u)); blink(S['w'],1.25<t<1.42)     # looks up toward the photo
    aim(S['cam'],lerp((-.5,-4.5,1.95),(-.42,-3.7,1.75),t/d),lerp((-.08,.1,1.42),(-.1,0,1.36),t/d),(0,-.1,1.4))
def s2(S,t,d):
    setdoor(S,ease(t/.55)); st=S['st']; u=max(0,min(1,(t-.2)/1.05)); st['root'].location=(1.3,4.35-1.35*u,0)
    a=math.sin(u*math.pi*3)*24*(1 if u<1 else 0)
    for i,l in enumerate(st['legs']): l.rotation_euler.x=R(a*(1-2*i))
    for i,m in enumerate(st['arms']): m.rotation_euler.x=R(-a*.7*(1-2*i))
    st['root'].location.z=.03*abs(math.sin(u*math.pi*3)); blink(st,1.36<t<1.48)
    aim(S['cam'],lerp((1.05,-1.35,1.55),(1.15,-.75,1.5),t/d),lerp((1.3,3,1.62),(1.3,3,1.5),t/d),(1.3,3.2,1.5))
def s3(S,t,d):
    setdoor(S,1); st=S['st']; st['root'].location=(1.3,2.75,0); w=S['w']; write_arm(S,t*(t<.5 or t>1.5))
    u=ease((t-.25)/.5)-ease((t-1.35)/.5); w['head'].rotation_euler=(R(12-9*u),0,R(4+80*u)); blink(w,(.3<t<.42) or (1.5<t<1.64))
    st['head'].rotation_euler=(R(4+12*ease((t-1.5)/.6)),0,R(-4))
    aim(S['cam'],lerp((.85,-3.55,1.7),(.8,-3.2,1.66),t/d),lerp((.52,1.2,1.42),(.53,1.2,1.4),t/d),(0,-.1,1.4) if t<1.45 else (1.3,2.6,1.6))
def exterior():
    random.seed(9); bg((.20,.27,.46),.75); s=bpy.context.scene
    W=mat('hw','e9e2d3',.8); W2=mat('hw2','cfc6b4',.8); road=mat('road','34353c',.9); st_=mat('stripe','e8e4da',.8); lit=mat('lit','ffc06a',.5,3.2); un=mat('unlit','2d3a52',.25); blk=mat('blk','1c1b20',.4); leaf=[mat('lf%d'%i,c,.9) for i,c in enumerate(['9c4a2a','b8662e','7c3a28','6b5a2c'])]
    box((50,64,.1),(0,10,-.1),mat('pave','77706c',.95),0); box((40,4.6,.1),(0,-3,-.04),road,0)
    for i in range(9): box((.62,4.4,.012),(-4.9+i*1.22,-3,.018),st_,.0)
    sky=bpy.data.materials.new('sky'); sky.use_nodes=True; N=sky.node_tree.nodes; K=sky.node_tree.links; N.clear()
    g=N.new('ShaderNodeTexCoord'); se=N.new('ShaderNodeSeparateXYZ'); ra=N.new('ShaderNodeValToRGB'); em=N.new('ShaderNodeEmission'); ou=N.new('ShaderNodeOutputMaterial')
    K.new(g.outputs['Generated'],se.inputs[0]); K.new(se.outputs[2],ra.inputs[0]); K.new(ra.outputs[0],em.inputs[0]); K.new(em.outputs[0],ou.inputs[0]); e=ra.color_ramp.elements
    e[0].position=.13; e[0].color=(.75,.34,.2,1); e[1].position=.47; e[1].color=(.03,.055,.15,1); q=e.new(.236); q.color=(.27,.2,.3,1)
    o=box((60,.1,44),(0,26,18),mat('x','000000'),0); o.data.materials.clear(); o.data.materials.append(sky)
    ball(.75,(-2.9,22,15.2),mat('moon','fff0d0',.9,1.6))
    for i in range(14): box((random.uniform(2,3.4),2,random.uniform(3,6)),(-15+i*2.4,18,2),mat('far','39405c',.9),0)
    box((5.6,2.6,.7),(0,7,5.75),mat('roof','3b3f4c',.7),.25)
    for x in(-2.4,2.4): box((.55,.55,1.0),(x,7,6.2),mat('chim','8a5442',.9),.03)
    box((7,4,4.6),(0,7,2.9),W,.03); box((7.3,4.3,.22),(0,7,5.3),W2,.04); box((7.1,4.1,.5),(0,7,.35),W2,.03); box((7.05,4.05,.1),(0,7,2.98),W2,.02)
    for x in(-2.75,-1.45,0,1.45,2.75):
        for z in((1.75,4.05) if x else (4.05,)):
            box((.8,.12,1.32),(x,4.98,z),W2,.02); box((.62,.12,1.12),(x,4.95,z),lit if (x,z) in((-1.45,1.75),(-2.75,1.75),(1.45,4.05)) else un,0)
            box((.04,.14,1.12),(x,4.93,z),W,0); box((.62,.14,.04),(x,4.93,z),W,0); box((.95,.25,.09),(x,4.93,z-.7),W2,.02)
    box((1.1,.12,1.85),(0,4.96,1.5),mat('dr','d89a50',.5,.55),.02); box((.8,.13,.3),(0,4.95,2.6),lit,0)
    for x in(-.75,.75): cyl(.12,2.2,(x,4.55,1.68),W)
    box((1.95,.85,.18),(0,4.6,2.85),W2,.03)
    for i in range(4): box((1.9-.0*i,.3,.15*(i+1)),(0,3.75+i*.28,.075*(i+1)),W2,.015)
    # forecourt wall + gate posts
    for sx in(-1,1):
        box((4.6,.25,.75),(sx*3.6,.55,.33),W,.03); box((4.7,.33,.1),(sx*3.6,.55,.74),W2,.02); box((.4,.4,1.15),(sx*1.25,.55,.55),W,.04); ball(.17,(sx*1.25,.55,1.26),mat('gl2','ffd9a0',.5,6))
        for k in range(15): box((.03,.03,.5),(sx*(1.6+k*.3),.55,1.02),blk,0)
        # Belisha beacon
        for k in range(7): cyl(.055,.36,(sx*2.15,-.42,.18+k*.36),blk if k%2 else st_)
        ball(.2,(sx*2.15,-.42,2.72),mat('bel','ff7a1a',.4,1.5))
        # trees
        x0=sx*3.75; cyl(.16,3.2,(x0,1.9,1.6),mat('tr','4a3228',.9),r2=.1)
        for k in range(120):
            a=random.uniform(0,6.28); r=random.uniform(.2,1.55); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.14,.3),location=(x0+r*math.cos(a),1.9+r*.8*math.sin(a),3.6+random.uniform(-.8,1.4)*(1.15-r/2.4)),rotation=(a,r,a)); bpy.context.object.data.materials.append(random.choice(leaf))
    for k in range(90): 
        box((.1,.08,.012),(random.uniform(-5,5),random.choice([random.uniform(-.7,3.5),random.uniform(-5,-.8)]),.05),random.choice(leaf),0,None,(0,random.uniform(-15,15),random.uniform(0,360)))
    leaves=[box((.12,.09,.012),(0,0,-5),random.choice(leaf),0) for _ in range(16)]; seeds=[(random.uniform(-3.5,3.5),random.uniform(-3,2.5),random.uniform(0,5),random.uniform(.5,.9),random.uniform(0,6)) for _ in leaves]
    st=character((0,-3.5,0),180,top='ece4d2',pants='4a4046',sad=.018,brows=False); box((.34,.16,.4),(0,-.02,-.82),mat('bag','cfd6d2',.6),.05,st['arms'][1])
    area((0,4.5,2.4),(0,0,0),70,1,'ffb566'); area((-6,-6,8),(0,3,1),420,4,'8aa6ff'); area((6,-4,5),(0,5,2.4),330,2.5,'ffb27a')
    return dict(st=st,leaves=leaves,seeds=seeds)
def s4(S,t,d):
    st=S['st']; v=1.05; st['root'].location=(0,-4.1+v*t,.03*abs(math.sin(t*5.2))); a=26*math.sin(t*5.2)
    for i,l in enumerate(st['legs']): l.rotation_euler.x=R(a*(1-2*i))
    for i,m in enumerate(st['arms']): m.rotation_euler.x=R(-a*.7*(1-2*i))
    for o,(x,y,z,vv,p) in zip(S['leaves'],S['seeds']):
        zz=(z-vv*t)%5+.05; o.location=(x+.35*math.sin(t*1.7+p)-.25*t,y,zz); o.rotation_euler=(t*2+p,math.sin(t*2.3+p),p+t)
    aim(S['cam'],lerp((.0,-12.2,1.5),(0,-10.6,2.5),ease(t/d)*.5+.5*t/d),lerp((0,3,2.35),(0,3,2.3),t/d),(0,st['root'].location.y,1.2))
SH={1:(studio,s1,2.7083,40,2.2),2:(studio,s2,1.5417,34,2.4),3:(studio,s3,2.1667,38,1.8),4:(exterior,s4,4.2083,38,2.8)}
DUR={int(k):float(v) for k,v in (x.split('=') for x in os.environ.get('DUR','').split(',') if x)}
def run(n,times,out,w,h,sm):
    s=reset(w,h,sm); b,f,d,lens,fs=SH[n]; d=DUR.get(n,d); S=b(); S['cam']=camera((0,-5,1),(0,0,1),lens,fs)
    if n<3 and n!=2: 
        for o in [S['st']['root'],*S['st']['root'].children_recursive]: o.hide_render=True
    for i,t in times(d):
        p=out%i
        if os.path.exists(p): continue
        if n<4:
            for k,r in enumerate(S['reels']): r.rotation_euler.y=t*2.2
        f(S,t,d); s.render.filepath=p; t0=time.time(); bpy.ops.render.render(write_still=True); print('shot',n,'f',i,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    n=int(sys.argv[1]); m=sys.argv[2]
    if m=='still': run(n,lambda d:[(j,d*q) for j,q in enumerate((.12,.72))],D+f'/st{n}_%d.png',540,960,12)
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); fps=24; os.makedirs(D+f'/fr{n}',exist_ok=True)
        run(n,lambda d:[(i,i/fps) for i in range(a,b)],D+f'/fr{n}/%04d.png',720,1280,int(os.environ.get('SM',14)))
