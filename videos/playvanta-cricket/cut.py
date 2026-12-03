"""Cut timeline v2: aesthetic real footage, vertical only; landscape clips -> 3 stacked panels."""
import subprocess, json, glob
R = "real/VID-20261110-WA00%s.mp4"
U = "/root/.claude/uploads/c571cd2b-052a-5728-b838-0c8d511cd486/"
def ai(k): return glob.glob(U + k + "-*.mp4")[0]
END = 43.0
# (out_start, src, src_in(s), kind)  kind: ai | real | tri (landscape -> 3 panels, src_in = 3 start times) | endbg
S = [
 (0.00, ai("fa5ff410"), 0.2, "ai"),                  # aerial Gaya city
 (2.70, ai("eb21d70b"), 1.2, "ai"),                  # local street
 (4.50, ai("514a89a1"), 0.0, "ai"),                  # gully cricket
 (6.90, R % "24", 5.0, "real"),                      # kid AMAN practising
 (9.20, R % "21", (24.0, 40.0, 50.5), "tri"),        # nets – kids training
 (11.44, ai("514a89a1"), 3.3, "ai"),                 # dreaming face
 (13.20, ai("e794b1c3"), 0.6, "ai"),                 # stadium walkout
 (14.56, ai("b2f2db21"), 1.5, "ai"),                 # stadium reveal - brand
 (17.72, R % "19", (28.0, 31.5, 61.0), "tri"),       # trophy + clapping kids = shaandaar avsar
 (19.62, R % "38", (20.5, 30.0, 44.5), "tri"),       # Deep Field: coach briefing group
 (21.44, R % "25", 3.5, "real"),                     # pro net cage batting
 (23.02, R % "43", 12.6, "real"),                    # coach correcting action
 (25.20, R % "36", 26.35, "real"),                   # batting swing
 (26.06, R % "29", 15.25, "real"),                   # bowling delivery
 (26.62, R % "27", (21.0, 74.5, 139.5), "tri:1.35:0.35:0.7"),      # fielding / catching drill
 (27.40, R % "33", 0.0, "real"),                     # fitness: resistance-band drill
 (28.40, R % "28", 20.9, "real"),                    # stretching
 (29.32, R % "43", 30.3, "real"),                    # coach guiding bowling arm
 (31.64, ai("a6c411bf"), 1.6, "ai"),                 # shot -> ball to sky (udaan)
 (34.78, R % "45", 7.9, "real"),                     # batting drive in nets
 (37.30, R % "38", 40.0, "endbg"),                   # end card bg
]
GR = ("hqdn3d=2:2:4:4,eq=contrast=1.12:saturation=1.3:gamma=0.94,"
      "colorbalance=rs=0.03:bs=-0.04:rh=0.03:bh=-0.05,unsharp=5:5:0.8:5:5:0")
PH, GAP = 636, 6   # 3*636 + 2*6 = 1920
segs = []
for i, (t, src, sin, kind) in enumerate(S):
    d = (S[i + 1][0] if i + 1 < len(S) else END) - t
    n = round(d * 30)
    segs.append(dict(i=i, t=t, d=round(d, 3), src=src, sin=sin, kind=kind))
    o = f"seg/{i:02d}.mp4"
    if kind.startswith("tri"):
        z, cx, cy = (list(map(float, kind.split(":")[1:])) + [1, .5, .5])[:3] if ":" in kind else (1, .5, .5)
        zc = f"crop=iw/{z}:ih/{z}:(iw-iw/{z})*{cx}:(ih-ih/{z})*{cy}," if z > 1 else ""
        ins = []
        for s0 in sin: ins += ["-ss", str(s0), "-t", str(d + 0.3), "-i", src]
        fc = "".join(f"[{k}:v]fps=30,{zc}{GR},scale=1080:{PH}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:{PH},setsar=1[p{k}];" for k in range(3))
        fc += (f"color=c=white:s=1080x1920:r=30[cv];[cv][p0]overlay=0:0:shortest=1[c1];[c1][p1]overlay=0:{PH+GAP}[c2];"
               f"[c2][p2]overlay=0:{2*(PH+GAP)},vignette=angle=PI/7[v]")
    else:
        ins = ["-ss", str(sin), "-t", str(d + 0.3), "-i", src]
        if kind == "ai":
            fc = "[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=saturation=1.05,setsar=1[v]"
        elif kind == "real":
            fc = f"[0:v]fps=30,{GR},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,vignette=angle=PI/6,setsar=1[v]"
        else:
            fc = "[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:2,eq=brightness=-0.25:saturation=0.8,setsar=1[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[v]", "-frames:v", str(n),
                    "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", o], check=True)
    print(i, kind, round(d, 2), n)
json.dump(segs, open("segs.json", "w"), indent=1)
open("seg/list.txt", "w").write("".join(f"file '{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "seg/list.txt", "-c", "copy", "base.mp4"], check=True)
print(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", "base.mp4"], capture_output=True, text=True).stdout)
