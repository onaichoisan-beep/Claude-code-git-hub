"""Long-form 16:9 (1920x1080) narrated video from vertical clips.

python longform.py <spec.py> <assets dir ("money spent")> <fonts dir> <narration.wav> <music.wav> <timeline.json> <work dir> <out.mp4>

spec.py defines:
  END      total length (s)
  XD       crossfade length (s)
  SHOTS    list of (clip_name, t0, t1, opts): clip_name is a descriptive name (clip_names.csv) or original stem;
           opts: in (source start), by (0 top..1 bottom: which band of a vertical clip to keep), smooth, speed
  WATERMARK text for the top-left corner, or None
Subtitles come from timeline.json ([{t0, t1, text}]) and are split into readable chunks.
"""
import os, sys, json, csv, glob, runpy, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SPEC, A, FD, NARR, MUSIC, TL, WD, OUT = sys.argv[1:9]
sp = runpy.run_path(SPEC); os.makedirs(WD, exist_ok=True)
W, H, FPS = 1920, 1080, 30
END, XD = sp["END"], sp.get("XD", 0.6)
HERE = os.path.dirname(os.path.abspath(__file__))
ALIAS = {r["new_name"]: r["original"] for r in csv.DictReader(open(os.path.join(HERE, "..", "clip_names.csv")))}

def find(name):
    stem = ALIAS.get(name, name)
    for pat in (name, stem):
        hits = sorted(glob.glob(os.path.join(A, "**", pat + ".*"), recursive=True) + glob.glob(os.path.join(A, "**", pat + "-*"), recursive=True))
        if hits: return hits[0]
    raise FileNotFoundError(name)
def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation:format=duration",
                        "-of", "json", p], capture_output=True, text=True)
    j = json.loads(r.stdout); s = j["streams"][0]; w, h = s["width"], s["height"]
    rot = abs(int(float(next((d.get("rotation", 0) for d in s.get("side_data_list", [])), 0))))
    if rot in (90, 270): w, h = h, w
    return w, h, float(j["format"]["duration"])
def run(c): subprocess.run(c, check=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]

# ------------------------------------------------------------ segments
segs = []
for i, (name, t0, t1, o) in enumerate(sp["SHOTS"]):
    src = find(name); w, h, dur = probe(src)
    d = round(t1 - t0 + (XD if i + 1 < len(sp["SHOTS"]) else 0), 3)
    speed = o.get("speed", 1.0); sin = o.get("in", 0.0)
    if dur - 0.05 < d * speed:                      # clip too short: slow it smoothly instead of freezing
        speed = max(0.55, (dur - 0.1) / d); sin = 0.0
    elif sin + d * speed > dur - 0.05: sin = max(0.0, dur - 0.05 - d * speed)
    if w / h < W / H:   # vertical (or square): keep a 16:9 band
        geo = [f"scale={W}:-2", f"crop={W}:{H}:0:(ih-{H})*{o.get('by', 0.5)}"]
    else:
        geo = [f"scale={W}:{H}:force_original_aspect_ratio=increase", f"crop={W}:{H}"]
    tempo = [f"setpts=PTS/{speed}"] + ([f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1"] if speed < 0.97 else [f"fps={FPS}"])
    grade = ["eq=saturation=1.05:contrast=1.03", "vignette=PI/5", "setsar=1"]
    import hashlib
    key = hashlib.md5(json.dumps([name, round(t1 - t0, 3), d, o, sin, speed], sort_keys=True).encode()).hexdigest()[:10]
    out = os.path.join(WD, f"seg{i:02d}_{key}.mp4"); segs.append(out)
    if os.path.exists(out):   # unchanged shot: reuse
        print(f"{t0:6.2f}-{t1:6.2f} {name:38.38} (reused)"); continue
    span = ["-ss", f"{sin:.3f}", "-t", f"{d * speed + 0.3:.3f}", "-i", src]
    if o.get("smooth"):
        trf = out + ".trf"
        run(["ffmpeg", "-loglevel", "error", "-y"] + span + ["-vf", ",".join(geo) + f",vidstabdetect=shakiness=6:accuracy=15:result={trf}", "-f", "null", "-"])
        geo = geo + [f"vidstabtransform=input={trf}:smoothing={o.get('smoothing', 25)}:optzoom=2:zoomspeed=0.1:interpol=bicubic"]
    run(["ffmpeg", "-loglevel", "error", "-y"] + span + ["-vf", ",".join(geo + tempo + grade)] + ENC + ["-t", f"{d:.3f}", out])
    print(f"{t0:6.2f}-{t1:6.2f} {name:38.38} in {sin:5.2f} speed {speed:.2f} {'V' if w/h < 1 else 'L'}")

pic = os.path.join(WD, "picture.mp4"); ins, fc, cur = [], [], "0:v"
for x in segs: ins += ["-i", x]
for i in range(1, len(segs)):
    off = sp["SHOTS"][i][1]
    fc.append(f"[{cur}][{i}:v]xfade=transition=fade:duration={XD}:offset={off}[v{i}]"); cur = f"v{i}"
fc.append(f"[{cur}]fade=t=in:st=0:d=1.2,fade=t=out:st={END - 2.0}:d=2.0[vo]")
run(["ffmpeg", "-loglevel", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[vo]"] + ENC + ["-t", str(END), pic])

# ------------------------------------------------------------ subtitles (serif, lower third) + watermark
SUB = ImageFont.truetype(os.path.join(FD, "InstrumentSerif.ttf"), 66)
WMF = ImageFont.truetype(os.path.join(FD, "Inter-Medium.ttf"), 30)
def chunks(text, t0, t1, maxc=46):
    words, out, cur = text.split(), [], ""
    for wd in words:
        if cur and len(cur) + 1 + len(wd) > maxc and cur[-1] in ",.?!" or (cur and len(cur) + 1 + len(wd) > maxc + 10):
            out.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    if cur: out.append(cur)
    tot = sum(len(c) for c in out); res, t = [], t0
    for c in out:
        dd = (t1 - t0) * len(c) / tot; res.append((t - 0.05, t + dd + (0.35 if c is out[-1] else 0.0), c)); t += dd
    return res
def img(text):
    l, t, r, b = SUB.getbbox(text); pad = 40
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((pad - l + 2, pad - t + 3), text, font=SUB, fill=(0, 0, 0, 200)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    ImageDraw.Draw(im).text((pad - l, pad - t), text, font=SUB, fill=(255, 255, 255, 255)); return im
SUBS = [(a, b, img(c)) for x in json.load(open(TL)) for (a, b, c) in chunks(x["text"], x["t0"], x["t1"])]
wm = None
if sp.get("WATERMARK"):
    l, t, r, b = WMF.getbbox(sp["WATERMARK"]); wm = Image.new("RGBA", (r - l + 20, b - t + 20), (0, 0, 0, 0))
    ImageDraw.Draw(wm).text((10 - l, 10 - t), sp["WATERMARK"], font=WMF, fill=(255, 255, 255, 190))

# ------------------------------------------------------------ audio: narration over music, music ducks under the voice
mix = os.path.join(WD, "mix.wav")
run(["ffmpeg", "-loglevel", "error", "-y", "-i", NARR, "-i", MUSIC, "-filter_complex",
     "[0:a]aresample=44100,loudnorm=I=-16:TP=-1.5,asplit=2[v][sc];[1:a]aresample=44100,volume=0.9[m];"
     "[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=600:makeup=1[md];"
     f"[v][md]amix=inputs=2:normalize=0:duration=longest,atrim=0:{END},afade=t=out:st={END - 2.5}:d=2.5,alimiter=limit=0.9[a]",
     "-map", "[a]", "-ar", "44100", "-ac", "2", mix])

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", pic, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "19",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
fsz = W * H * 3; n = 0
while True:
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz: break
    t = n / FPS; cur = [s for s in SUBS if s[0] <= t < s[1]]
    if cur or wm is not None:
        fr = Image.frombuffer("RGB", (W, H), buf).convert("RGBA")
        if wm is not None: fr.alpha_composite(wm, (36, 30))
        if cur:
            im = cur[-1][2]; a = min(1.0, (t - cur[-1][0]) / 0.2, (cur[-1][1] - t) / 0.2)
            if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0, a))))
            fr.alpha_composite(im, ((W - im.width) // 2, int(H * 0.86) - im.height // 2))
        buf = fr.convert("RGB").tobytes()
    enc.stdin.write(buf); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("done", OUT, n, "frames")
