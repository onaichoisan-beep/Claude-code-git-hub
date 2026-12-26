#!/usr/bin/env python3
"""SFJ dhokla/khaman - render the rough cut from roughcut_edl.json (1x speed, in step order).
HLG HDR iPhone footage is tone-mapped to SDR Rec.709. Usage: python3 render_rough.py [--nolabels]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "media", "raw3")
OUT = os.path.join(HERE, "..", "media", "renders"); TMP = os.path.join(OUT, "tmp_dhokla")
os.makedirs(TMP, exist_ok=True)
labels = "--nolabels" not in sys.argv
edl = json.load(open(os.path.join(HERE, "roughcut_edl.json")))["segments"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LOGO = os.path.join(HERE, "..", "media", "brand", "sfj_endcard.png")
TONEMAP = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
def esc(s): return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019").replace(",", "\\,")
parts = []; t = 0.0
for s in edl:
    d = round(s["out"] - s["in"], 3); o = os.path.join(TMP, f"{s['id']}.mp4")
    if "xcrop" in s:   # landscape clip -> 9:16 crop at the given left edge (fraction of width)
        geo = f"scale=-2:1920:flags=lanczos,crop=1080:1920:'(iw)*{s['xcrop']}':0"
    else:
        geo = "scale=1080:1920:flags=lanczos"
    vf = f"{TONEMAP},{geo},fps=30,format=yuv420p" if s["clip"] != "BLACK" else "format=yuv420p"
    if labels:
        txt = esc(f"{s['id']}  {s['part']}  {s['clip']}  {s['in']:.2f}-{s['out']:.2f}s")
        txt2 = esc(s["label"][:60]); txt3 = esc(s["label"][60:120])
        vf += (f",drawbox=y=0:w=iw:h={190 if txt3 else 150}:color=black@0.55:t=fill,"
               f"drawtext=fontfile={FONT}:text='{txt}':x=30:y=28:fontsize=40:fontcolor=yellow,"
               f"drawtext=fontfile={FONT}:text='{txt2}':x=30:y=86:fontsize=30:fontcolor=white")
        if txt3: vf += f",drawtext=fontfile={FONT}:text='{txt3}':x=30:y=130:fontsize=30:fontcolor=white"
    fa = (f"afade=t=in:d=0.02," if s["in"] > 0 else "") + f"afade=t=out:st={d - 0.03:.3f}:d=0.03"
    if s["clip"] == "BLACK":
        src = ["-loop", "1", "-framerate", "30", "-t", str(d), "-i", LOGO] if os.path.exists(LOGO) else \
              ["-f", "lavfi", "-i", f"color=black:s=1080x1920:r=30:d={d}"]
        cmd = ["ffmpeg", "-v", "error", "-y", *src, "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
               "-vf", "scale=1080:1920," + vf, "-map", "0:v", "-map", "1:a", "-t", str(d)]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(s["in"]), "-t", str(d), "-i", os.path.join(RAW, s["clip"] + ".MOV")]
        if s["audio"] == "mute":
            cmd += ["-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo", "-vf", vf, "-map", "0:v", "-map", "1:a"]
        else:
            vol = "1.0" if s["audio"] == "sync" else "0.35"
            cmd += ["-vf", vf, "-af", f"aresample=48000,pan=stereo|c0=c0|c1=c0,volume={vol},{fa}"]
    cmd += ["-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", o]
    subprocess.run(cmd, check=True)
    parts.append(o); print(f"{s['id']} @ {t:6.2f}s  len {d:.2f}  {s['clip']:9s} {s['audio']:4s} {s['label']}"); t += d
name = "SFJ_dhokla_roughcut_v1_labelled.mp4" if labels else "SFJ_dhokla_roughcut_v1_clean.mp4"
final = os.path.join(OUT, name)
inputs = []
for p in parts: inputs += ["-i", p]
n = len(parts)
fc = "".join(f"[{i}:v][{i}:a]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-movflags", "+faststart", final], check=True)
print("TOTAL", round(t, 2), "->", final)
