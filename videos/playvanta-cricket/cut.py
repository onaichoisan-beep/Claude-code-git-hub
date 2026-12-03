import subprocess, json
R="real/VID-20261110-WA00%s.mp4"
U="/root/.claude/uploads/c571cd2b-052a-5728-b838-0c8d511cd486/"
import glob
def ai(k): return glob.glob(U+k+"-*.mp4")[0]
END=43.0
# (out_start, src, src_in, kind)  kind: ai | real | realL (landscape)
S=[
 (0.00, ai("fa5ff410"), 0.2, "ai"),     # aerial Gaya city
 (2.70, ai("eb21d70b"), 1.2, "ai"),     # local street
 (4.50, ai("514a89a1"), 0.0, "ai"),     # gully cricket
 (6.90, R%"24", 5.0, "real"),           # kid practising stance
 (9.20, R%"21", 7.5, "realL:0.55"),          # kids watching nets
 (11.44, ai("514a89a1"), 3.3, "ai"),    # dreaming face
 (13.20, ai("e794b1c3"), 0.6, "ai"),    # stadium walkout
 (14.56, ai("b2f2db21"), 1.5, "ai"),    # stadium reveal - brand
 (17.72, ai("fcebc338"), 0.4, "ai"),    # high five coach
 (19.62, R%"38", 13.0, "realL:0.62"),   # Deep Field: coach with group
 (21.44, R%"25", 3.5, "real"),          # pro nets batting
 (23.02, R%"43", 12.6, "real"),         # coach correcting
 (25.20, R%"36", 0.25, "real"),         # batting
 (26.06, R%"29", 6.15, "real"),         # bowling
 (26.62, R%"17", 0.0, "real"),          # fielding drill
 (27.40, R%"33", 0.0, "real"),          # fitness band drill
 (28.40, R%"28", 20.9, "real"),         # stretching
 (29.32, R%"43", 30.3, "real"),         # bowling arm guidance
 (31.64, ai("a6c411bf"), 1.6, "ai"),    # shot -> ball to sky
 (34.78, R%"19", 10.3, "realL:0.5"),        # group with coach
 (37.30, R%"38", 40.0, "endbg"),        # end card bg
]
segs=[]
for i,(t,src,sin,kind) in enumerate(S):
    d=(S[i+1][0] if i+1<len(S) else END)-t
    segs.append(dict(i=i,t=t,d=round(d,3),src=src,sin=sin,kind=kind))
    o=f"seg/{i:02d}.mp4"
    grade="eq=contrast=1.08:saturation=1.22:brightness=0.01,unsharp=5:5:0.6" if kind!="ai" else "eq=saturation=1.05"
    if kind in("ai","real"):
        vf=f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{grade}"
        fc=f"[0:v]fps=30,{vf},setsar=1[v]"
    elif kind.startswith("realL"):
        px=float(kind.split(":")[1])
        fc=(f"[0:v]fps=30,{grade},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:2,eq=brightness=-0.12[bg];"
            f"[b]scale=-2:1180:flags=lanczos,crop=1080:ih:(iw-1080)*{px}:0[fg];[bg][fg]overlay=0:(H-h)/2-30,setsar=1[v]")
    else:
        fc=(f"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:2,eq=brightness=-0.25:saturation=0.8,setsar=1[v]")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(sin),"-t",str(d+0.2),"-i",src,"-filter_complex",fc,"-map","[v]",
                    "-frames:v",str(round(d*30)) ,"-c:v","libx264","-crf","14","-preset","fast","-pix_fmt","yuv420p",o],check=True)
    n=subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",o],capture_output=True,text=True).stdout.strip()
    print(i,kind,d,round(d*30),n)
json.dump(segs,open("segs.json","w"),indent=1)
open("seg/list.txt","w").write("".join(f"file '{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","seg/list.txt","-c","copy","base.mp4"],check=True)
print(subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries","stream=nb_read_frames","-of","csv=p=0","base.mp4"],capture_output=True,text=True).stdout)
