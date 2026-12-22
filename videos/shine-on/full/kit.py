import bpy, math
from mathutils import Vector
def reset(w=720,h=1280,samples=32):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples; s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_threshold=.05; s.cycles.use_denoising=True; s.cycles.max_bounces=3
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'; s.view_settings.exposure=.12
    s.cycles.denoising_prefilter='FAST'; s.cycles.denoising_quality='FAST'; s.cycles.use_light_tree=False; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; return s
def mat(name,hexc,rough=.5,emit=0,metal=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    c=[((int(hexc[i:i+2],16)/255)**2.2) for i in(0,2,4)]+[1]
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    return m
def fin(o,m,parent=None,bev=0,rot=(0,0,0)):
    o.data.materials.append(m); o.rotation_euler=[math.radians(a) for a in rot]
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4
    for p in o.data.polygons: p.use_smooth=bool(bev) or len(o.data.polygons)>12
    if bev: o.modifiers.new('wn','WEIGHTED_NORMAL')
    if parent: o.parent=parent
    return o
def box(size,loc,m,bev=.03,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object
    o.data.transform(__import__('mathutils').Matrix.Diagonal((*size,1))); return fin(o,m,parent,bev,rot)
def cyl(r,d,loc,m,parent=None,rot=(0,0,0),r2=None,bev=0,v=40):
    bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r if r2 is None else r2,depth=d,location=loc,vertices=v); return fin(bpy.context.object,m,parent,bev,rot)
def ball(r,loc,m,parent=None,scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=24,ring_count=12); o=fin(bpy.context.object,m,parent); o.scale=scale; return o
def empty(loc,parent=None):
    o=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(o); o.location=loc; o.parent=parent; return o
def area(loc,to,power,size,hexc):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=[(int(hexc[i:i+2],16)/255)**2.2 for i in(0,2,4)]
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc,to,lens=40,f=2.0):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; c.lens=lens
    d=Vector(to)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    c.dof.use_dof=True; c.dof.focus_distance=d.length; c.dof.aperture_fstop=f; bpy.context.scene.camera=o; return o
def smile(parent,loc,w,sad,m):
    cu=bpy.data.curves.new('mouth','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.013; cu.use_fill_caps=True
    s=cu.splines.new('BEZIER'); s.bezier_points.add(2)
    for p,(x,z) in zip(s.bezier_points,[(-w,-sad),(0,sad),(w,-sad)]): p.co=(x,0,z); p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('mouth',cu); bpy.context.collection.objects.link(o); cu.materials.append(m); o.location=loc; o.parent=parent; return o
def character(loc,yaw=0,skin='e0a27a',top='f2ead9',pants='26232a',hair=None,sit=False,sad=.02,brow=12,head=(0,0,0),arms=((0,0,0),(0,0,0)),shoes='3a1d16',brows=True,scale=1):
    """faces -Y at yaw 0; returns dict of rig parts"""
    root=empty(loc); root.scale=(scale,)*3; root.rotation_euler.z=math.radians(yaw)
    S=mat('sk'+skin,skin,.42); T=mat('t'+top,top,.75); P=mat('p'+pants,pants,.8); K=mat('ink','120c0c',.35); SH=mat('sh'+shoes,shoes,.4)
    base=.42 if sit else .72; legs=[]; eyes=[]
    for x in(-.17,.17):
        if sit:
            box((.31,.72,.3),(x,-.28,base),P,.05,root); box((.3,.3,.42),(x,-.56,base-.27),P,.05,root); box((.31,.42,.15),(x,-.62,.075-.03),SH,.05,root)
        else:
            l=empty((x,0,.74),root); legs.append(l)
            box((.31,.32,.62),(0,0,-.32),P,.05,l); box((.32,.42,.16),(0,-.05,-.66),SH,.05,l)
    box((.72,.38,.74),(0,0,base+.42),T,.07,root)
    A=[]
    for i,x in enumerate((-.5,.5)):
        a=empty((x,0,base+.72),root); a.rotation_euler=[math.radians(r) for r in arms[i]]
        box((.27,.32,.5),(0,0,-.2),T,.06,a); box((.24,.28,.24),(0,0,-.53),S,.06,a); A.append(a)
    h=empty((0,0,base+.8),root); h.rotation_euler=[math.radians(r) for r in head]
    box((.88,.74,.72),(0,0,.37),S,.13,h)
    for x in(-.19,.19):
        eyes.append(ball(.052,(x,-.37,.36),K,h,(1,.25,1.55))); eyes.append(ball(.013,(x+.015,-.386,.4),mat('gl','ffffff',.2,1),h))
        if brows: box((.15,.03,.032),(x,-.375,.53),K,.012,h,(0,brow if x>0 else -brow,0))
    mo=smile(h,(0,-.375,.17),.09,sad,K)
    if hair:
        H=mat('h'+hair,hair,.35)
        box((.96,.62,.26),(0,.09,.74),H,.1,h); box((.96,.3,.6),(0,.3,.5),H,.1,h)
        for x,r in((-.33,14),(-.1,-10),(.13,12),(.34,-12)): box((.27,.2,.3),(x,-.33,.72),H,.07,h,(0,r,0))
        for x in(-.45,.45): box((.1,.36,.42),(x,.1,.5),H,.04,h)
    return dict(root=root,head=h,arms=A,legs=legs,eyes=eyes,mouth=mo)

def setmouth(c,s,w=.09):
    p=c['mouth'].data.splines[0].bezier_points
    for q,(x,z) in zip(p,[(-w,-s),(0,s),(w,-s)]): q.co=(x,0,z)
def hide(objs,on=True):
    for o in objs:
        for q in [o,*o.children_recursive]: q.hide_render=on
