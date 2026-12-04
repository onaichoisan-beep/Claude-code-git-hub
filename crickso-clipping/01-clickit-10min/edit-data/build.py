#!/usr/bin/env python3
"""Crickso clip 01 (source: Influencer/1021 (1)(1) (2).mp4) -> 19.5s Reel.
Usage: python3 build.py <source.mp4> <out.mp4> <workdir>"""
import sys, subprocess, math, wave, struct, random, os
SRC, OUT, WD = sys.argv[1:4]
T0, T1 = 10.10, 29.60          # trim: start on the hook, drop the slow setup + meme insert
FPS = 30
# dead air removed (growth guide: "remove unnecessary pauses")
CUTS = [(17.88,18.2467),(23.48,24.1467)]
KEEP = []; _a = T0
for c0,c1 in CUTS: KEEP.append((_a,c0)); _a = c1
KEEP.append((_a,T1))
def tp(s):  # source time -> output time, frame snapped
    for c0,c1 in CUTS:
        if c0 < s < c1: s = c1
    return round((s - T0 - sum(c1-c0 for c0,c1 in CUTS if c1 <= s + 1e-6)) * FPS) / FPS

# ---- shots (source times) and punch-ins: (start, end, zoom, y_bias)
segs = [(10.10,13.56,1.0,0),(13.56,14.7667,1.18,-120),(14.7667,18.96,1.0,0),
        (18.96,19.7667,1.15,-60),(19.7667,26.36,1.0,0),(26.36,28.2667,1.12,-80),(28.2667,29.60,1.0,0)]
# close-up shots -> captions go low so they don't sit on a mouth
CLOSEUPS = [(14.7667,17.9333,1430),(17.9333,19.7667,1650),(23.7333,26.2333,1660)]  # (start,end,caption y)
Y = "#FFD400"
caps = [  # (src start, src end, text) ; *word* = yellow highlight
 (10.26,11.02,"Bhai hasi-mazaak"),(11.02,11.86,"chhod yaar"),(11.86,12.84,"Ek toh Clickit wale ne"),
 (12.84,13.56,"10 minute bolke"),(13.56,14.7667,"*20 minute* mein aaye"),
 (14.94,15.86,"Arre bhai tu"),(15.86,16.78,"har jagah 10 minute"),(16.78,17.93,"pe bharosa kyun karta hai?"),
 (18.2467,18.96,"Toh phir kis pe"),(18.96,19.7667,"karun? *Tere pe?*"),
 (19.98,20.54,"Arre bhai"),(20.54,21.42,"*Crickso* pe kar na"),(21.46,22.08,"*Crickso* pe sirf"),
 (22.08,22.62,"10 minute mein"),(22.62,23.7333,"*withdrawal* mil jaata hai"),
 (24.1467,24.74,"Matlab rider"),(24.74,25.42,"late ho sakta hai"),(25.42,26.2333,"par *withdrawal nahi*"),
 (26.36,27.00,"Bhai bas"),(27.00,28.2667,"*Crickso* Google kar le"),(28.30,29.55,"Ruk, abhi karta hoon"),
]
HOOK = (0.0, 2.75, ["10 minute ka vaada,", "20 minute mein delivery"])

def ts(t):
    t=max(t,0); cs=round(t*100); return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"
def asscol(h): return "&H00%s%s%s&" % (h[5:7],h[3:5],h[1:3])
def fmt(txt):
    out=[];on=False
    for i,p in enumerate(txt.split("*")):
        if i: out.append("{\\c%s}"%(asscol(Y) if (on:=not on) else asscol("#FFFFFF")))
        out.append(p)
    return "".join(out)
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,6,3,5,80,80,0,1
Style: Hook,Inter Black,70,&H00000000,&H00000000,&H0000D4FF,&H00000000,0,0,0,0,100,100,0,0,3,14,0,8,80,80,300,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for a,b,txt in caps:
    y = next((cy for s,e,cy in CLOSEUPS if s<=a<e), 1190)
    # quick pop-in: 100%->108%->100% over the first 120ms
    pop = "{\\fscx92\\fscy92\\t(0,90,\\fscx106\\fscy106)\\t(90,150,\\fscx100\\fscy100)}"
    ass += f"Dialogue: 1,{ts(tp(a))},{ts(tp(b))},Cap,,0,0,0,,{{\\pos(540,{y})}}{pop}{fmt(txt)}\n"
ass += f"Dialogue: 2,{ts(HOOK[0])},{ts(HOOK[1])},Hook,,0,0,0,,{{\\pos(540,300)}}" + "\\N".join(HOOK[2]) + "\n"
open(f"{WD}/caps.ass","w").write(ass)

# ---- SFX (synthesised, no licensing): boom on "20 minute", pop on "tere pe?", ding on "Crickso"
SR=48000; dur=tp(T1); N=int(dur*SR); buf=[0.0]*N
random.seed(3)
def add(t, gen, n):
    s=int(t*SR)
    for i in range(n):
        if s+i<N: buf[s+i]+=gen(i/SR)
def boom(t):
    f=110*math.exp(-t*6)+42; return 0.9*math.sin(2*math.pi*f*t*1.0)*math.exp(-t*4.5)+0.25*random.uniform(-1,1)*math.exp(-t*40)
def pop(t):
    return 0.6*math.sin(2*math.pi*(900-3000*t)*t)*math.exp(-t*45)
def ding(t):
    return 0.18*(math.sin(2*math.pi*1568*t)+0.6*math.sin(2*math.pi*2093*t)+0.3*math.sin(2*math.pi*3136*t))*math.exp(-t*5)
add(tp(13.56), boom, int(0.9*SR)); add(tp(18.96), pop, int(0.15*SR)); add(tp(20.54), ding, int(0.9*SR))
add(tp(27.00), pop, int(0.15*SR))
with wave.open(f"{WD}/sfx.wav","w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1,min(1,x))*32767)) for x in buf))

# ---- video: per-segment punch-ins, concat, captions
fc=[]; labels=[]
cut_segs=[]
for a,b,z,yb in segs:
    for k0,k1 in KEEP:
        lo,hi=max(a,k0),min(b,k1)
        if hi-lo>1e-6: cut_segs.append((lo,hi,z,yb))
segs=cut_segs
for i,(a,b,z,yb) in enumerate(segs):
    n=round((tp(b)-tp(a))*FPS) if i<len(segs)-1 else round((dur-tp(a))*FPS)
    v=f"[0:v]trim=start={a}:end={a+n/FPS+0.2},setpts=PTS-STARTPTS,setsar=1"
    if z>1:
        cw=int(1080/z)//2*2; ch=int(1920/z)//2*2
        cy=min(max(0,(1920-ch)//2+yb),1920-ch)
        v+=f",scale=1080:1920,crop={cw}:{ch}:{(1080-cw)//2}:{cy},scale=1080:1920:flags=lanczos"
    v+=f",setsar=1,fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS[v{i}]"
    fc.append(v); labels.append(f"[v{i}]")
fc.append("".join(labels)+f"concat=n={len(segs)}:v=1:a=0,setsar=1,eq=saturation=1.12:contrast=1.04,ass={WD}/caps.ass[vout]")
# the creator's mic drops ~11-13 dB on two two-shots (measured per shot); lift them to match the rest
QUIET = [(19.7667,23.7333,11.5),(28.2667,T1,12.5)]   # (src start, src end, dB)
gain="+".join(f"between(t,{tp(a):.4f},{tp(b):.4f})*{10**(db/20)-1:.3f}" for a,b,db in QUIET)
acat=""
for j,(k0,k1) in enumerate(KEEP):
    fc.append(f"[0:a]atrim={k0}:{k1},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.01,afade=t=out:st={k1-k0-0.015:.4f}:d=0.015[k{j}]"); acat+=f"[k{j}]"
fc.append(f"{acat}concat=n={len(KEEP)}:v=0:a=1[araw]")
fc.append(f"[araw]volume='1+{gain}':eval=frame,"
          "acompressor=threshold=-18dB:ratio=3:attack=5:release=120:makeup=2,"
          "afade=t=in:d=0.03,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[voice]")
fc.append("[1:a]volume=0.55,aresample=48000[sfx]")
fc.append(f"[voice][sfx]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89,afade=t=out:st={dur-0.25}:d=0.25[aout]")
cmd=["ffmpeg","-v","error","-y","-i",SRC,"-i",f"{WD}/sfx.wav","-filter_complex",";".join(fc),
     "-map","[vout]","-map","[aout]","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p",
     "-r","30","-c:a","aac","-ar","48000","-b:a","192k","-movflags","+faststart",OUT]
subprocess.run(cmd,check=True); print("wrote",OUT)
