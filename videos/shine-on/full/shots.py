import bpy
import sys; from sets import *
# --- shot functions: f(S, t, d) ---
def face(c,x=0,y=0,z=0): c['head'].rotation_euler=(R(x),R(y),R(z))
def seated(S):
    hide([S['st']['root']]); hide([S['ss']['root'],S['bag']],False); S['sl'].data.energy=17
def s_door(S,t,d): s2(S,t,d)
def s5(S,t,d):   # tape reels
    for k,n in enumerate(S['vu']): n.rotation_euler.y=R(18*math.sin(t*7+k)+10*math.sin(t*17+k*2)-8)
    aim(S['cam'],lerp((-3.3,.35,1.75),(-3.42,.72,1.62),t/d),lerp((-3.5,2.5,1.52),(-3.5,2.5,1.5),t/d),(-3.5,2.45,1.7))
def s6(S,t,d):   # photo push-in
    u=ease(t/d); write_arm(S,t); aim(S['cam'],lerp((-.66,-2.0,1.4),(-.715,-1.42,1.2),u),lerp((-.7,-.78,1.12),(-.735,-.78,1.15),u),(-.74,-.8,1.15))
def s7(S,t,d):
    play(S,t+1); aim(S['cam'],lerp((.5,-6.4,1.7),(.05,-5.1,1.55),t/d),(-.1,.6,1.45),(-.35,0,1.5))
def s8(S,t,d):   # Syd: warm to cold
    u=ease((t-2.3)/2.2); play(S,t+4,1-u); sy=S['sy']; setmouth(sy,lerp((-.034,),(.006,),u)[0]); q=ease((t-2.5)/1.6)
    if u>0: sy['head'].rotation_euler.x+=R(9*u)
    blink(sy,.9<t<1.03 or 3.3<t<3.55)
    if t>=3.55:
        for e in sy['eyes'][1::2]: e.hide_render=True      # the light goes out
    for l,p in zip(S['L'],(190,130,150)): l.data.energy=p*(1-.93*u)
    S['C'].data.energy=75*u; S['em'].inputs[1].default_value=1-.95*u
    aim(S['cam'],lerp((.25,-2.75,1.85),(.02,-2.05,1.78),t/d),lerp((-.3,0,1.68),(-.34,0,1.72),t/d),(-.35,-.35,1.8))
def s9(S,t,d):   # the car goes past
    S['car'].location.x=-9.5+6.6*t; face(S['sy'],2,0,lerp((-38,),(34,),ease((t-.7)/1.4))[0]); S['sy']['arms'][1].rotation_euler=(0,0,0); w=ease((t-.5)/.4)-ease((t-1.9)/.6); S['sy']['arms'][0].rotation_euler=(0,R(130*w+(10*math.sin(t*12)*w)),0)
    aim(S['cam'],lerp((-.5,-8.3,1.7),(-.2,-7.6,1.65),t/d),(-.1,0,1.75),(-.35,0,1.4))
def s10(S,t,d):  # left behind
    S['car'].location.x=3.6+5.2*t; sy=S['sy']; u=ease((t-1.1)/.9); face(sy,2+12*u,0,46-20*u); setmouth(sy,.004+.018*u); blink(sy,1.35<t<1.5)
    aim(S['cam'],lerp((-1.55,-3.1,1.75),(-1.2,-2.75,1.72),t/d),lerp((.1,.3,1.6),(-.05,.3,1.6),t/d),(-.35,0,1.8))
def s11(S,t,d):  # stranger crosses behind them and sits
    hide([S['fr']['root']],False); st,ss=S['st'],S['ss']; S['sl'].data.energy=17; write_arm(S,t); face(S['w'],13,0,4); face(S['fr'],10,0,-6); S['fr']['arms'][0].rotation_euler.x=R(-56+2*math.sin(t*5))
    sit=t>=2.05; hide([st['root']],sit); hide([ss['root']],not sit); hide([S['bag']],not sit)
    u=min(1,t/1.75); st['root'].location=(1.9-3.4*u,2.0-.03*u,.03*abs(math.sin(t*6.2))); st['root'].rotation_euler.z=R(-84+84*ease((t-1.6)/.4)); a=26*math.sin(t*6.2)*(u<1)
    for i,l in enumerate(st['legs']): l.rotation_euler.x=R(a*(1-2*i))
    st['arms'][0].rotation_euler.x=R(-a*.6); st['arms'][1].rotation_euler.x=R(a*.3)
    v=max(0,t-2.05); ss['root'].location.z=.05+.42*max(0,1-v/.2)-.03*math.exp(-6*max(0,v-.2))*math.sin(max(0,v-.2)*22); face(ss,8,0,0)
    aim(S['cam'],lerp((.1,-4.2,3.3),(.02,-3.8,3.1),t/d),(-.12,.6,1.12),(-.8,1.3,1.4))
def s12(S,t,d):  # no hair, no eyebrows
    for o in bpy.data.objects:  # camera starts inside the desk lamp: keep its light, hide it from view
        if o.type=='MESH' and abs(o.matrix_world.translation.x+1.12)<.02 and abs(o.matrix_world.translation.y+.5)<.02: o.visible_camera=False
    seated(S); ss=S['ss']; face(ss,7-5*ease((t-.7)/1.2),0,-4); blink(ss,1.05<t<1.2)
    aim(S['cam'],lerp((-1.2,-.5,1.55),(-1.34,-.1,1.5),t/d),(-1.5,2.2,1.32),(-1.5,1.9,1.45))
def s13(S,t,d):  # who is he?
    seated(S); hide([S['fr']['root']],False); w,f=S['w'],S['fr']; u=ease(t/.4); v=ease((t-.75)/.3)-ease((t-1.45)/.35)
    face(w,4,5*v,8+48*u); face(f,4,-5*v,-6-50*u); blink(f,.62<t<.74)
    for c in(w,f):
        for i in(0,1): s=1 if i else -1; c['arms'][i].rotation_euler=(R(-58-22*v),0,R(-18*s))
        c['root'].location.z=.1+.035*v
    aim(S['cam'],lerp((.68,-3.6,3.0),(.68,-3.35,2.9),t/d),(.68,.1,1.16),(.68,-.1,1.5))
def s14(S,t,d):  # photo lowers, stranger behind it
    seated(S); hide(S['desk']); hide([S['w']['root']]); h=S.get('held')
    if not h:
        h=S['held']=empty((0,0,0)); q=photo(h,1.2); sk=mat('skd99a72','d99a72'); tp=mat('t3f6a66','3f6a66')
        for x in(-.35,.35): box((.13,.13,.15),(x,.02,-.12),sk,.035,h,(0,-10*(x>0)+10*(x<0),0)); box((.17,.36,.17),(x*1.12,-.14,-.27),tp,.04,h,(28,0,0))
        S['w']['root'].location.x=9
    hide([h],False); u=ease((t-1.05)/1.1); h.location=lerp((-1.3,1.28,1.47),(-1.02,1.18,.93),u); h.rotation_euler=(R(-4-26*u),0,R(-3))
    ss=S['ss']; face(ss,9-7*ease((t-1.9)/.9),0,14); blink(ss,2.55<t<2.7); f=lerp((-1.3,1.26,1.47),(-1.5,1.92,1.45),ease((t-1.2)/.7))
    aim(S['cam'],lerp((-.86,-.12,1.62),(-.93,.12,1.58),t/d),lerp((-1.34,1.4,1.43),(-1.32,1.9,1.38),ease(t/d)),f)
def s15(S,t,d):  # it was Syd
    seated(S); ss=S['ss']; face(ss,3,0,0); setmouth(ss,.018-.024*ease((t-.5)/1)); blink(ss,.95<t<1.1)
    aim(S['cam'],lerp((-1.3,-.1,1.5),(-1.37,.2,1.48),t/d),(-1.5,2.2,1.43),(-1.5,1.9,1.45))
def s16(S,t,d):  # the tear
    seated(S); hide([S['photo']]); w=S['w']; face(w,4+7*ease((t-.7)/1),0,-26); setmouth(w,.008+.016*ease(t/.7)); blink(w,.55<t<.72)
    for i,m in enumerate(w['arms']): m.rotation_euler.x=R(-48)
    k=S.get('tear')
    if not k: k=S['tear']=[ball(.026,(x,-.383,.27),mat('tear','bfe0ff',.05,.5),w['head'],(1,.6,1.35)) for x in(-.19,.19)]
    for i,o in enumerate(k): v=max(0,t-.72-.22*i); o.location.z=.29-.21*min(1,v/.85)**1.5; o.hide_render=v<=0
    aim(S['cam'],lerp((-.32,-2.35,1.95),(-.25,-2.05,1.86),t/d),(-.0,.2,1.36),(0,-.1,1.4))
def s17(S,t,d):  # record
    S['d'].rotation_euler.z=-t*2.1; S['a'].rotation_euler.z=R(-24-1.2*t/d); aim(S['cam'],lerp((.0,-1.25,5.4),(.0,-.7,4.6),t/d),lerp((0,.1,0),(0,.1,0),t/d),(0,0,.2))
def s18(S,t,d):  # as they were
    play(S,t+9); a=R(-24+44*ease(t/d*.8+.1)); aim(S['cam'],(-.1+4.6*math.sin(a),.4-4.6*math.cos(a),1.75),(-.1,.5,1.45),(-.35,0,1.6))
    face(S['sy'],0,0,20*math.sin(t*1.2)); S['L'][2].data.energy=150
def room(S): hide(S['desk']); hide([S['st']['root']])
def s19(S,t,d):  # face to face
    room(S); seated(S); w=S['w']; ss=S['ss']; w['root'].location=(.12,1.25,.05); w['root'].rotation_euler.z=R(-62); S['chair'].location=(.12,1.25,.2); S['chair'].rotation_euler.z=R(-62)
    for i in(0,1): w['arms'][i].rotation_euler=(R(-38),0,0)
    face(w,5+4*ease((t-2.2)/.8),0,0); setmouth(w,.012); ss['root'].rotation_euler.z=R(16); face(ss,4,0,18-14*ease((t-1.3)/1)); blink(w,1.0<t<1.15); blink(ss,2.6<t<2.75)
    aim(S['cam'],lerp((-.55,-2.35,1.5),(-.62,-2.0,1.45),t/d),(-.72,2,1.28),(-.9,1.7,1.4))
def s20(S,t,d):  # empty sofa
    room(S); hide([S['w']['root'],S['chair']]); S['sl'].data.energy=24*(1-.35*t/d); f=S['photo']; hide([f],False); f.location=(-1.5,2.34,.62); f.rotation_euler=(R(-16),0,R(3))
    for k in('key','lamp','fill','back'): S['L'][k].data.energy=S['L0'][k]*(1-.6*ease(t/3))
    aim(S['cam'],lerp((-1.0,-1.35,1.35),(-1.0,-2.0,1.45),t/d),(-1.45,2.4,1.12),(-1.5,2.3,.7))
# number: set, function, frames, lens, f-stop
SH={1:(studio,s1,65,42,2.2),2:(studio,s2,37,34,2.4),3:(studio,s3,52,38,1.8),4:(exterior,s4,92,38,2.8),5:(studio,s5,33,42,1.6),6:(studio,s6,33,40,1.6),7:(stage,s7,75,36,2.4),8:(stage,s8,132,42,1.6),
 9:(street,s9,67,34,2.8),10:(street,s10,62,40,1.8),11:(studio,s11,87,31,2.4),12:(studio,s12,60,42,1.7),13:(studio,s13,46,33,2.2),14:(studio,s14,82,36,1.7),15:(studio,s15,45,44,1.7),16:(studio,s16,43,42,1.7),17:(vinyl,s17,144,50,3.5),18:(stage,s18,96,36,2.4),19:(studio,s19,110,27,2.2),20:(studio,s20,106,30,2.2)}
def run(n,frames,out,w,h,sm):
    s=reset(w,h,sm); b,f,N,lens,fs=SH[n]; d=N/24; S=b(); S['cam']=camera((0,-5,1),(0,0,1),lens,fs)
    if b is studio:
        setdoor(S,0); S['L0']={k:v.data.energy for k,v in S['L'].items()}; S['chair']=next(o for o in bpy.data.objects if o.type=='MESH' and (o.location-Vector((0,.33,.23))).length<.01)
        if n not in(2,3,11): hide([S['st']['root']])
    for i in frames:
        p=out%i
        if os.path.exists(p): continue
        t=i/24
        if b is studio:
            for r in S['reels']: r.rotation_euler.y=t*2.2
        f(S,t,d); s.render.filepath=p+'.tmp.png'; t0=time.time(); bpy.ops.render.render(write_still=True); os.rename(p+'.tmp.png',p); print('shot',n,'f',i,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        for a in sys.argv[2:]:
            n,q=a.split(':'); n=int(n); N=SH[n][2]; run(n,[int(float(x)*N) for x in q.split(',')],D+f'/{os.environ.get("SD","still")}/{n:02d}_%03d.png',432,768,8)
    elif m=='photo':   # picture for the frame: the two friends, warm
        s=reset(420,520,48); S=stage(); hide([S['ri']['root'],S['ni']['root']]); play(S,1.2); face(S['sy'],0,0,10); face(S['ro'],0,0,-6); S['ro']['root'].location=(.98,.1,0); S['cam']=camera((.32,-4.3,1.7),(.32,0,1.35),44,4); s.render.filepath=D+'/photo.png'; bpy.ops.render.render(write_still=True)
    else:
        for n in map(int,sys.argv[2:]):
            os.makedirs(D+f'/fr{n}',exist_ok=True); run(n,range(SH[n][2]),D+f'/fr{n}/%04d.png',720,1280,8)
