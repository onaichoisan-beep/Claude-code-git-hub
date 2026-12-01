#!/usr/bin/env python3
"""Rough cut for SFJ Hakka Noodles reel: cleaned, graded, labelled, no music.
Usage: python3 build_rough.py  (reads media/raw, writes renders/rough_cut_v1.mp4)
"""
import subprocess, pathlib

HERE = pathlib.Path(__file__).parent
RAW = HERE / "media/raw"
TMP = HERE / "media/segs"
OUT = HERE / "renders"
TMP.mkdir(parents=True, exist_ok=True)
OUT.mkdir(exist_ok=True)
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

GRADE = ("zscale=t=linear:npl=100,format=gbrpf32le,tonemap=hable:desat=0,"
         "zscale=p=bt709:t=bt709:m=bt709:r=tv,format=yuv420p,"
         "eq=contrast=1.10:saturation=1.30:gamma=0.97,"
         "colorbalance=rs=0.03:bs=-0.04:rm=0.05:gm=0.01:bm=-0.06:rh=0.03:bh=-0.04")

# (label, clip, in, out, zoom)  zoom>1 = punch-in hiding a jump cut inside one shot
EDL = [
    ("01 HOOK - bite",                 1042,  6.40,  8.60, 1.00),
    ("02 HOOK - 'Mmm, it's very tasty'", 1042,  9.95, 12.15, 1.00),
    ("03 HOOK - 'first time... London'", 1042, 12.50, 16.75, 1.10),
    ("04 OIL in wok",                  1020,  0.30,  2.10, 1.00),
    ("05 VEG in",                      1021,  0.20,  2.00, 1.00),
    ("06 VEG toss",                    1022,  5.00,  6.80, 1.00),
    ("07 FIRE (music drop here)",      1026,  0.60,  3.40, 1.00),
    ("08 FIRE / smoke",                1027,  2.20,  4.20, 1.00),
    ("09 SAUCE + chilli in",           1028,  2.80,  5.20, 1.00),
    ("10 NOODLES lifted (cook)",       1030,  0.80,  2.80, 1.00),
    ("11 NOODLES drop in",             1031,  4.00,  5.80, 1.00),
    ("12 SOY SAUCE",                   1032,  2.00,  3.80, 1.00),
    ("13 SPRING ONION toss",           1033,  1.40,  3.20, 1.00),
    ("14 TOSS",                        1035,  0.20,  1.80, 1.00),
    ("15 TOSS close",                  1036,  0.20,  1.80, 1.00),
    ("16 TOSS",                        1037,  4.40,  6.00, 1.00),
    ("17 TOSS wide",                   1038,  2.60,  4.40, 1.00),
    ("18 INTO TRAY",                   1039,  1.40,  4.20, 1.00),
    ("19 GARNISH",                     1040,  1.80,  3.40, 1.00),
    ("20 FINAL TRAY",                  1041,  0.40,  3.00, 1.00),
    ("21 END - 'very fresh, very tasty'", 1043, 10.00, 12.05, 1.00),
    ("22 END - 'nice spice level'",    1043, 12.90, 14.05, 1.10),
    ("23 END - 'please come try it'",  1043, 15.35, 16.65, 1.00),
]


def run(cmd):
    subprocess.run(cmd, check=True)


def esc(t):
    return t.replace("\\", "\\\\").replace("'", "’").replace(":", "\\:")


segs = []
for i, (label, clip, a, b, z) in enumerate(EDL):
    d = b - a
    src = RAW / f"IMG_{clip}.MOV"
    tag = f"{label}  |  IMG_{clip}  {a:.2f}-{b:.2f}"
    zoom = f",scale=iw*{z}:ih*{z},crop=1080:1920" if z != 1 else ""
    vf = (f"{GRADE}{zoom},scale=1080:1920,fps=30,setsar=1,"
          f"drawtext=fontfile={FONT}:text='{esc(tag)}':fontsize=34:fontcolor=white:"
          f"box=1:boxcolor=black@0.6:boxborderw=12:x=(w-tw)/2:y=90")
    af = (f"aresample=48000,aformat=channel_layouts=stereo,"
          f"afade=t=in:d=0.015,afade=t=out:st={d-0.015:.3f}:d=0.015")
    seg = TMP / f"seg{i:02d}.mp4"
    segs.append(seg)
    if seg.exists():
        continue
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{d}", "-i", str(src),
         "-vf", vf, "-af", af, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", str(seg)])

# End card: SFJ logo on black, taken from the client's own reel end card
LOGO = HERE / "media/ref2/logo_frame.png"
card = TMP / "seg99.mp4"
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "2", "-i", str(LOGO),
     "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "2",
     "-vf", "scale=1080*(1+0.04*t/2):-2:eval=frame,crop=1080:1920,setsar=1,"
            f"drawtext=fontfile={FONT}:text='24 END CARD':fontsize=34:fontcolor=white:"
            f"box=1:boxcolor=black@0.6:boxborderw=12:x=(w-tw)/2:y=90",
     "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
     str(card)])
segs.append(card)

lst = TMP / "list.txt"
lst.write_text("".join(f"file '{s.resolve()}'\n" for s in segs))
out = OUT / "rough_cut_v1.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
     "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", str(out)])
print(out)
