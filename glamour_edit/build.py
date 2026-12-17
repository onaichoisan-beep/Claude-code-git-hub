import subprocess, glob, os
S = "/tmp/claude-0/s/610581879760/scratchpad"
U = "/root/.claude/uploads/ecb5bc0d-66ac-5683-a0d0-17781e281d86"
REEL = glob.glob(S + "/dl/folder/*/Video by*.mp4")[0]
PNG = glob.glob(S + "/dl/folder/*/file_*.png")[0]
VO = glob.glob(U + "/8e422df7-*.mp3")[0]
LOGO = S + "/logo.png"            # used if present
OUT = "/home/user/Claude-code-git-hub/glamour_edit"
os.makedirs(OUT, exist_ok=True); os.makedirs(S + "/seg", exist_ok=True)
def src(k): return glob.glob(f"{U}/{k}-*.mp4")[0]
FPS = 30
def f(t): return round(t * FPS) / FPS

# (timeline start, end, source, in, out, crop-watermark?)
CUTS = [0.0, 3.4, 6.767, 8.433, 11.867, 13.4, 15.7, 18.333, 20.333, 21.467, 22.467, 24.0,
        27.6, 29.5, 31.367, 32.967, 34.667, 36.467, 38.0, 40.6]
SEG = [
    (src("050d116c"), 0.0, 3.4, False),     # stain on fabric (AI)            "jiddi daag"
    (src("ce9fe9d0"), 4.15, 7.5, False),    # costly embroidered outfits      "mehenge kapde"
    (src("2f7fbd86"), 1.8, 3.47, False),    # silk flowing (AI)               "ab chinta chhodiye"
    (REEL, 0.0, 2.85, True),                # real shopfront                  "aa gaya hai"
    (REEL, 4.38, 5.30, True),               # GLAMOUR DRY CLEANERS board      brand name
    (REEL, 31.05, 32.6, True),              # steam boiler / press table      "safai aur dekhbhal"
    (src("14bfd9cd"), 0.0, 2.2, False),     # packed folded clothes shelves   "khaas dhyan"
    (src("1e617982"), 2.5, 4.5, False),     # sarees rack                     "saree"
    (src("eb0ee5a1"), 1.85, 2.98, False),   # gown (AI)                       "party wear dress"
    (src("9eb16416"), 2.4, 3.4, False),     # suits                           "suit"
    (src("bbd45e02"), 0.0, 0.95, False),    # trousers/jeans                  "rozana pehenne wale"
    (src("8c98ea9c"), 1.2, 4.8, False),     # crisp white shirt reveal (AI)   "professional cleaning"
    (src("1e617982"), 0.0, 1.9, False),     # sarees                          "pareshan hone ki..."
    (src("9eb16416"), 3.45, 5.2, False),    # blazers                         "...zarurat nahi"
    (REEL, 2.95, 4.1, True),                # gold G wall logo                "Glamour Dry Cleaners"
    (src("eb0ee5a1"), 0.0, 1.7, False),     # golden saree (AI)               "chamak"
    (src("ce9fe9d0"), 2.0, 2.95, False),     # embroidered lehenga packs       "hamari zimmedari"
    (REEL, 28.1, 29.6, True),               # shop from the street            "aaj hi laaiye"
    (PNG, 0, 0, False),                     # shopfront hold, push-in         "Glamour Dry Cleaners par"
]
assert len(SEG) == len(CUTS) - 1
POPS = [0.25, 3.55, 13.6, 18.4, 20.4, 21.5, 22.5, 27.7, 33.05, 36.6]   # keyword pop-ins not on a burn
BURNS = [6.767, 11.867, 24.0, 31.367]   # film burn + flash + whoosh on these cuts

def run(a): subprocess.run(a, check=True)
parts = []
for i, (path, a, b, wm) in enumerate(SEG):
    dur = f(CUTS[i+1]) - f(CUTS[i]); o = f"{S}/seg/{i:02d}.mp4"; parts.append(o)
    if path == PNG:
        n = round(dur * FPS)
        vf = (f"scale=1440:-2,zoompan=z='1+0.08*on/{n}':x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom/2)':"
              f"d={n}:s=720x1280:fps={FPS},setsar=1")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", path, "-vf", vf, "-frames:v", str(n),
             "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", o]); continue
    speed = (b - a) / dur                       # <1 means slow-mo
    crop = "crop=574:1020:73:0," if wm else ""  # crops out reel's handle tag and address bar
    vf = (f"{crop}scale=720:1280:flags=lanczos,setsar=1,setpts=(PTS-STARTPTS)/{speed},"
          f"fps={FPS},trim=duration={dur},setpts=PTS-STARTPTS,"
          f"scale=w='trunc(720*(1+0.08*exp(-t/0.16)+0.04*t/{dur:.3f})/2)*2':"
          f"h='trunc(1280*(1+0.08*exp(-t/0.16)+0.04*t/{dur:.3f})/2)*2':eval=frame,crop=720:1280")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a + 0.3), "-i", path, "-an",
         "-vf", vf, "-frames:v", str(round(dur * FPS)), "-c:v", "libx264", "-crf", "16",
         "-pix_fmt", "yuv420p", o])
with open(S + "/seg/list.txt", "w") as fh:
    fh.writelines(f"file '{p}'\n" for p in parts)
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", S + "/seg/list.txt",
     "-c", "copy", S + "/seg/base.mp4"])

# film burns: screen-blend overlay, each burn's cut frame (0.433 s in) on the cut
TOTAL = f(CUTS[-1])
inputs = ["-i", S + "/seg/base.mp4"]
fc = "[0:v]format=gbrp[v0];"
cur = "v0"
for k, t in enumerate(BURNS):
    inputs += ["-itsoffset", f"{t - 0.433:.3f}", "-i", f"{S}/fx/burn{k+1}_b.mp4"]
    fc += (f"[{k+1}:v]format=gbrp,tpad=start_duration={t-0.433:.3f}:color=black,"
           f"tpad=stop_duration=45:color=black,trim=duration={TOTAL},setpts=PTS-STARTPTS[b{k}];"
           f"[{cur}][b{k}]blend=all_mode=screen[v{k+1}];")
    cur = f"v{k+1}"
inputs = ["-i", S + "/seg/base.mp4"] + sum((["-i", f"{S}/fx/burn{k+1}_b.mp4"] for k in range(4)), [])
GFX = S + "/gfx/gfx.mov"
inputs += ["-i", GFX]
fc += f"[{cur}]format=yuv420p[vpre];[vpre][{len(BURNS)+1}:v]overlay=0:0:format=auto[vg];"
cur = "vg"
nxt = len(BURNS) + 2
if os.path.exists(LOGO):
    inputs += ["-i", LOGO]
    fc += (f"[{nxt}:v]scale=160:-1[lg];[{cur}]format=yuv420p[vb];"
           f"[vb][lg]overlay=W-w-24:24[vout];")
else:
    fc += f"[{cur}]format=yuv420p[vout];"
# audio: VO + BGM (ducked low) + soft whooshes peaking on each burn cut
ai = len(inputs) // 2
inputs += ["-i", VO, "-i", S + "/audio/bgm.wav"] + sum((["-i", S + "/audio/whoosh.wav"] for _ in BURNS), []) + sum((["-i", S + "/audio/pop.wav"] for _ in POPS), [])
fc += f"[{ai}:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.0[vo];"
fc += (f"[{ai+1}:a]atrim=0:{TOTAL},volume=0.20,afade=t=in:d=0.4,"
       f"afade=t=out:st={TOTAL-1.6}:d=1.6[bgm];")
ws = []
for k, t in enumerate(BURNS):
    d = int((t - 0.35) * 1000)
    fc += f"[{ai+2+k}:a]volume=0.22,adelay={d}|{d}[w{k}];"; ws.append(f"[w{k}]")
for k, t in enumerate(POPS):
    d = int(t * 1000)
    fc += f"[{ai+2+len(BURNS)+k}:a]volume=0.18,adelay={d}|{d}[p{k}];"; ws.append(f"[p{k}]")
fc += (f"[vo][bgm]{''.join(ws)}amix=inputs={2+len(ws)}:normalize=0:duration=longest,"
       f"atrim=0:{TOTAL},alimiter=limit=0.95[aout]")
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
     "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(TOTAL),
     OUT + "/glamour_dry_cleaners_edit.mp4"])
print("done", TOTAL)
