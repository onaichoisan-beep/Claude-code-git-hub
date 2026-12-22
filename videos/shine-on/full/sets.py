from base import *
def guitar(p,c,loc=(0,-.33,1.0)):
    g=empty(loc,p); g.rotation_euler=(0,R(62),0); m=mat('g'+c,c,.25); dk=mat('dark','221f22')
    cr=mat('pick','efe2c6',.5); br=mat('neck','5e3522',.5)
    cyl(.215,.1,(0,0,-.13),m,g,(90,0,0),bev=.014,v=64); cyl(.165,.107,(0,0,.13),m,g,(90,0,0),bev=.014,v=64); box((.25,.094,.2),(0,0,.03),m,.014,g)
    cyl(.075,.004,(0,-.055,.03),cr,g,(90,0,0),v=48); cyl(.06,.008,(0,-.055,.03),dk,g,(90,0,0),v=48); box((.15,.02,.035),(0,-.055,-.17),br,.006,g)
    box((.065,.03,.62),(0,-.058,.42),br,.008,g); box((.11,.03,.15),(0,-.058,.79),dk,.012,g)
    for x in(-.018,0,.018): box((.004,.004,.95),(x,-.077,.3),cr,0,g)
    return g
def stage():
    bg((.10,.06,.08),.3); random.seed(2); dk=mat('dark','221f22',.45); al=mat('chrome','b9b4aa',.25,0,.8)
    for i in range(26): box((.48,9,.1),(-6+i*.5,1,-.05),mat('sf%d'%(i%2),['5a3626','4e2e20'][i%2],.35),.01)
    m=bpy.data.materials.new('oil'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear()
    tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.noise_dimensions='4D'; no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=1.2; no.inputs['Distortion'].default_value=1.6
    ra=N.new('ShaderNodeValToRGB'); em=N.new('ShaderNodeEmission'); ou=N.new('ShaderNodeOutputMaterial'); e=ra.color_ramp.elements
    e[0].position=.3; e[0].color=(.16,.02,.05,1); e[1].position=.72; e[1].color=(1,.62,.2,1)
    for p,c in((.42,(.55,.08,.06,1)),(.5,(.95,.3,.07,1)),(.56,(.06,.22,.24,1)),(.62,(.8,.2,.12,1))): q=e.new(p); q.color=c
    K.new(tc.outputs['Object'],no.inputs['Vector']); K.new(no.outputs[0],ra.inputs[0]); K.new(ra.outputs[0],em.inputs[0]); K.new(em.outputs[0],ou.inputs[0])
    o=box((13,.1,7),(0,4,3),mat('x','000000'),0); o.data.materials.clear(); o.data.materials.append(m)
    for x,z in((-2.6,.5),(-2.6,1.45),(2.5,.5),(2.5,1.45)): box((1.0,.6,.92),(x,2.7,z),dk,.05); cyl(.32,.05,(x,2.38,z),mat('cone','4a4038',.9),None,(90,0,0),bev=.01)
    sy=character((-.35,0,0),0,top='f2ead9',pants='5a3422',hair='2a1712',sad=-.03,brow=4,arms=((-48,0,30),(-58,0,14)))
    ro=character((1.15,.75,0),-8,skin='d99a72',top='3f6a66',hair='5a3422',sad=-.02,brow=6,arms=((-48,0,30),(-58,0,14)))
    ri=character((-1.75,1.25,0),24,skin='d9a07c',top='7d3a44',hair='9a6a3c',sad=-.02,brow=6,arms=((-62,0,6),(-62,0,-6)))
    ni=character((.35,2.35,.3),0,skin='d99a72',top='c9964f',hair='3a2018',sad=-.03,brow=6,arms=((-70,0,10),(-70,0,-10)))
    guitar(sy['root'],'d9b884'); guitar(ro['root'],'a8432f')
    k=empty((-1.55,.72,0)); k.rotation_euler.z=R(24); box((1.15,.36,.16),(0,0,.98),mat('org','7a3b2a',.4),.03,k); box((1.0,.2,.03),(0,-.05,1.07),mat('keys','f1e6cf',.4),.005,k)
    for x in(-.45,.45): box((.06,.3,.9),(x,0,.45),dk,.01,k)
    dr=mat('drum','b5563c',.35); sk=mat('skin2','efe6d2',.6)
    cyl(.42,.42,(.35,1.55,.45),dr,None,(90,0,0),bev=.02); cyl(.38,.43,(.35,1.55,.45),sk,None,(90,0,0))
    for x in(-.12,.82): cyl(.2,.24,(x,1.7,1.02),dr,bev=.015); cyl(.18,.25,(x,1.7,1.02),sk)
    cy=[cyl(.27,.02,(x,1.75,1.5),mat('cym','d9a94f',.25,0,.8),None,(8,0,0)) for x in(-.45,1.15)]
    for x in(-.45,1.15): cyl(.015,1.5,(x,1.75,.75),al)
    cyl(.014,1.42,(-.62,-.72,.71),al); cyl(.16,.03,(-.62,-.72,.02),dk); cyl(.05,.16,(-.6,-.68,1.46),dk,None,(-60,0,0),bev=.015)
    L=[area((-2.2,-3,3.6),(-.3,0,1.3),190,1,'ffbd78'),area((2.4,-2.6,3.4),(.6,.8,1.2),130,1,'ff8f5a'),area((0,3.4,3.4),(-.2,.3,1.5),150,2.5,'ff9a4a')]
    C=area((-1.6,-3.2,2.6),(-.3,0,1.4),0,1.6,'8fb0dd')
    return dict(sy=sy,ro=ro,ri=ri,ni=ni,cy=cy,L=L,C=C,noise=no,em=em)
def play(S,t,k=1):
    S['noise'].inputs['W'].default_value=t*.22
    for n,c in enumerate((S['sy'],S['ro'])):
        g=k if n==0 else 1; c['arms'][0].rotation_euler.x=R(-48+7*math.sin(t*8.4+n)*g); c['root'].rotation_euler.y=R(2.4*math.sin(t*4.2+n)*g); c['root'].location.z=.025*abs(math.sin(t*4.2+n))*g
        c['head'].rotation_euler=(R(4*math.sin(t*4.2+n*2)*g),R(3*math.sin(t*2.1+n)*g),R(5*math.sin(t*1.3+n)*g))
    for i in(0,1):
        S['ri']['arms'][i].rotation_euler.x=R(-62+4*math.sin(t*8.4+i*3)); S['ni']['arms'][i].rotation_euler.x=R(-78+24*max(0,math.sin(t*8.4+i*math.pi))); S['cy'][i].rotation_euler.x=R(8+4*math.sin(t*8.4))
    S['ri']['head'].rotation_euler.x=R(5+5*math.sin(t*4.2)); S['ni']['head'].rotation_euler.x=R(5*math.sin(t*4.2+1))
def street():
    random.seed(5); bg((.10,.15,.30),.55)
    box((60,30,.1),(0,6,-.02),mat('pave2','4c4f5a',.8),0); box((60,6.4,.1),(0,-3.6,-.06),mat('road2','23252d',.35),0); box((60,.22,.12),(0,-.42,.0),mat('kerb','8a8a8c',.8),.02)
    for i in range(12): box((1.1,.12,.01),(-11+i*2.1,-3.6,-.004),mat('stripe','c9c6bc',.8),0)
    un=mat('unlit','1e2a42',.25); lit=mat('lit','ffb45e',.5,1.6)
    for i in range(7):
        x=-10.2+i*3.4; c=['4a3a3c','3d4152','54423c'][i%3]; box((3.36,2,5.6),(x,4.4,2.8),mat('hs'+c,c,.9),.03); box((3.4,2.1,.16),(x,4.4,5.6),mat('hw2','7d7f8a',.8),.02); box((.8,.1,1.75),(x-.95,3.4,.95),mat('dr%d'%(i%3),['5a2d2d','23303c','2f4a3c'][i%3],.4),.02)
        for wx,wz in((.6,1.35),(-.85,3.6),(.75,3.6)): box((.95,.1,1.3),(x+wx,3.41,wz),mat('hw2','7d7f8a'),.02); box((.78,.12,1.13),(x+wx,3.39,wz),lit if (i*7+int(wz*3)+int(wx>0))%9==0 else un,0); box((.05,.14,1.13),(x+wx,3.38,wz),mat('hw2','7d7f8a'),0); box((.78,.14,.05),(x+wx,3.38,wz),mat('hw2','7d7f8a'),0)
        for k in range(8): box((.03,.03,.7),(x-1.5+k*.42,2.3,.38),mat('blk','1c1b20'),0)
    dk=mat('blk','1c1b20',.4); cyl(.05,3.3,(.85,.15,1.65),dk); cyl(.11,.4,(.85,.15,.2),dk); box((.34,.34,.42),(.85,.15,3.45),mat('lampg','ffca80',.5,5),.05); box((.42,.42,.07),(.85,.15,3.7),dk,.02)
    sy=character((-.35,.35,.03),0,top='f2ead9',pants='5a3422',hair='2a1712',sad=.004,brow=10); box((.8,.42,.34),(0,-.0,1.42),mat('scarf','8c3f3a',.95),.12,sy['root'])
    c=empty((.42,.25,.03)); c.rotation_euler=(0,R(4),0); m=mat('case','2e2523',.5); box((.52,.2,.62),(0,0,.33),m,.1,c); box((.4,.2,.42),(0,0,.76),m,.1,c); box((.2,.16,.55),(0,0,1.15),m,.05,c)
    car=empty((-12,-2.2,0)); body=mat('bent','4a5878',.2,0,.2); ch=mat('chrome2','c9c9c4',.2,0,.9)
    box((4.5,1.7,.62),(0,0,.62),body,.18,car); box((2.35,1.5,.72),(-.35,0,1.2),body,.2,car); box((1.2,1.2,.16),(1.4,0,.95),body,.08,car)
    for x in(-.95,.2): box((.95,1.54,.42),(x,0,1.24),mat('carwin','e08a3c',.4,.55),.05,car)
    for x in(-.95,.2):
        sm=mat('sil','3a221a',.9); box((.26,1.57,.27),(x+.05,0,1.265),sm,.05,car); box((.12,1.565,.2),(x+.03,0,1.13),sm,.0,car); box((.44,1.566,.12),(x,0,1.08),sm,.03,car)
    for x in(-1.45,1.4):
        for y in(-.8,.8): cyl(.34,.2,(x,y,.34),dk,car,(90,0,0),bev=.03); cyl(.17,.22,(x,y,.34),ch,car,(90,0,0))
    box((.08,1.5,.12),(2.27,0,.45),ch,.03,car); box((.08,1.5,.12),(-2.27,0,.45),ch,.03,car); box((.08,.5,.42),(2.27,0,.78),ch,.02,car)
    for y in(-.58,.58): ball(.13,(2.24,y,.76),mat('hl','fff0c8',.4,14),car); box((.06,.18,.13),(-2.27,y,.72),mat('tl','ff2a1a',.4,7),.02,car)
    hl=area((0,0,0),(1,0,-.1),160,.5,'ffe6b4'); hl.parent=car; hl.location=(2.4,0,.8)
    tl=area((0,0,0),(-1,0,0),45,.6,'ff4a30'); tl.parent=car; tl.location=(-2.4,0,.8)
    area((.85,-.1,3.1),(-.1,0,0),150,.4,'ffc27a'); area((-5,-7,6),(0,1,1),260,4,'7f9be0'); face=area((-.9,-2.6,2.2),(-.35,.3,1.6),16,.8,'cfd9ff')
    return dict(sy=sy,car=car)
def vinyl():
    bg((.1,.08,.09),.3); box((6,8,.1),(0,0,-.1),mat('wood','7a4a30',.45),0); box((2.7,3.3,.2),(0,-.1,.03),mat('plinth','2f2624',.4),.06)
    d=empty((0,0,.17)); cyl(1.18,.03,(0,0,-.005),mat('plat','8d8a85',.3,0,.7),d,v=96); cyl(1.12,.03,(0,0,.02),mat('vin','17161a',.28),d,v=96)
    for i in range(16):
        bpy.ops.mesh.primitive_torus_add(major_radius=.44+i*.042,minor_radius=.005,location=(0,0,.036),major_segments=96,minor_segments=6); fin(bpy.context.object,mat('grv','2b292f',.22),d)
    cyl(.36,.012,(0,0,.04),mat('lab','c9964f',.7),d,v=64); cyl(.3,.013,(0,0,.041),mat('lab2','3f6a66',.7),d,v=64); box((.3,.03,.004),(0,.17,.05),mat('cream','e6d6b8'),0,d); box((.2,.02,.004),(0,.11,.05),mat('cream','e6d6b8'),0,d); box((.24,.02,.004),(0,-.16,.05),mat('cream','e6d6b8'),0,d); cyl(.02,.12,(0,0,.08),mat('gold','b98a4a',.3,0,.7),d)
    a=empty((1.12,1.15,.32)); cyl(.12,.2,(0,0,-.06),mat('alu','8d8a85',.4,0,.5),a,bev=.02); cyl(.025,1.35,(-.0,-.66,.04),mat('gold','b98a4a'),a,(90,0,0)); box((.13,.22,.07),(0,-1.36,.0),mat('cream','e6d6b8',.75),.02,a)
    L=[area((-2.2,1.8,3.2),(0,0,0),110,1,'ffc58a'),area((2.5,-2,2.5),(0,0,0),45,1.5,'8fb0ff')]
    return dict(d=d,a=a)
