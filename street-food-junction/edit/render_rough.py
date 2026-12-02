#!/usr/bin/env python3
"""Render the labelled rough cut from roughcut_edl.json.
Usage: python3 render_rough.py [--nolabels]"""
import json, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__))
RAW=os.path.join(HERE,"..","media","raw")
OUT=os.path.join(HERE,"..","media","renders"); TMP=os.path.join(OUT,"tmp")
os.makedirs(TMP,exist_ok=True)
labels="--nolabels" not in sys.argv
edl=json.load(open(os.path.join(HERE,"roughcut_edl.json")))["segments"]
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def esc(s): return s.replace("\\","\\\\").replace(":","\\:").replace("'","\u2019").replace(",","\\,")
parts=[]; t=0.0
for s in edl:
    d=round(s["out"]-s["in"],3); o=os.path.join(TMP,f"{s['id']}.mp4")
    p=s["punch"]
    vf=(f"scale={int(1080*p)}:{int(1920*p)}:flags=lanczos,crop=1080:1920,fps=30,format=yuv420p" )
    if labels:
        txt=esc(f"{s['id']}  {s['part']}  {s['clip']}  {s['in']:.2f}-{s['out']:.2f}s")
        txt2=esc(s["label"])
        vf+=(f",drawbox=y=0:w=iw:h=150:color=black@0.55:t=fill,"
             f"drawtext=fontfile={FONT}:text='{txt}':x=30:y=28:fontsize=40:fontcolor=yellow,"
             f"drawtext=fontfile={FONT}:text='{txt2}':x=30:y=86:fontsize=32:fontcolor=white")
    fa=(f"afade=t=in:d=0.02," if s["in"]>0 else "")+f"afade=t=out:st={d-0.03:.3f}:d=0.03"
    if s["clip"]=="BLACK":
        cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i",f"color=black:s=1080x1920:r=30:d={d}",
             "-f","lavfi","-i",f"anullsrc=r=48000:cl=stereo","-t",str(d),"-vf",vf.split(",",3)[-1] if labels else "format=yuv420p"]
    else:
        src=os.path.join(RAW,s["clip"]+".MOV")
        cmd=["ffmpeg","-v","error","-y","-ss",str(s["in"]),"-t",str(d),"-i",src,"-vf",vf]
        if s["audio"]=="mute":
            cmd[cmd.index("-i")+2:cmd.index("-i")+2]=["-f","lavfi","-t",str(d),"-i","anullsrc=r=48000:cl=stereo"]
            cmd+=["-map","0:v","-map","1:a"]
        else:
            vol="1.0" if s["audio"]=="sync" else "0.35"
            cmd+=["-af",f"aresample=48000,pan=stereo|c0=c0|c1=c0,volume={vol},{fa}"]
    cmd+=["-c:v","libx264","-preset","veryfast","-crf","18","-c:a","aac","-b:a","192k","-ar","48000","-ac","2",o]
    subprocess.run(cmd,check=True)
    parts.append(o); print(f"{s['id']} @ {t:6.2f}s  len {d:.2f}  {s['clip']} {s['label']}"); t+=d
lst=os.path.join(TMP,"list.txt"); open(lst,"w").write("".join(f"file '{p}'\n" for p in parts))
name="SFJ_dosa_roughcut_v3_labelled.mp4" if labels else "SFJ_dosa_roughcut_v3_clean.mp4"
final=os.path.join(OUT,name)
inputs=[]; 
for p in parts: inputs+=["-i",p]
n=len(parts)
fc="".join(f"[{i}:v][{i}:a]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",fc,"-map","[v]","-map","[a]",
  "-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",final],check=True)
print("TOTAL",round(t,2),"->",final)
