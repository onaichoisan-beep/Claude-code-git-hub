#!/usr/bin/env python3
"""Meta Glasses POV edit in the Crickso reference style.

Layout: 3:4 glasses footage at 1080x1440 centred on black (bars 240px top/bottom), a one-line
lowercase title with an emoji in the top bar, simple white lowercase captions near the bottom of
the picture, punch-in zooms + emoji stickers + SFX for meme beats, original BGM ducked under voice.

Usage: meta_edit.py spec.json out.mp4 workdir
Spec (times in each clip's own seconds):
{
  "clips": {"a": "/path/a.mp4"},
  "segments": [["a", in, out, zoom], ...],          # zoom 1.0 = none; joined with straight cuts
  "title": ["2 rupaye bhi reject kar diye", "skull"],
  "captions": [["a", start, end, "text"], ...],
  "stickers": [["a", start, end, "skull"], ...],     # emoji_<name>.png rendered here
  "sfx": [["a", t, "boom|pop|whoosh|ding"], ...],
  "bgm_seed": 1
}
"""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SPEC, OUT, WD = sys.argv[1:4]
spec = json.load(open(SPEC))
os.makedirs(WD, exist_ok=True)
FPS, W, H, VW, VH, TOP = 30, 1080, 1920, 1080, 1440, 240
SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
EMOJI = {"skull": "\U0001F480", "sob": "\U0001F62D", "laugh": "\U0001F602", "smirk": "\U0001F60F",
         "eyes": "\U0001F440", "fire": "\U0001F525", "clown": "\U0001F921", "moai": "\U0001F5FF",
         "sweat": "\U0001F605", "facepalm": "\U0001F926"}
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def run(cmd): subprocess.run(cmd, check=True)
def probe(f, entries):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           f"stream={entries}", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()

# ---------- timeline: source time -> output time ----------
segs = []; t = 0.0
for clip, a, b, z in spec["segments"]:
    n = round((b - a) * FPS); segs.append(dict(clip=clip, a=a, b=a + n / FPS, z=z, n=n, o=t)); t += n / FPS
DUR = t
def out_t(clip, s, end=False):
    for g in segs:
        if g["clip"] == clip and g["a"] - 1e-6 <= s <= g["b"] + 1e-6 and not (end and s <= g["a"] + 1e-6 and g is not segs[0]):
            return round((g["o"] + s - g["a"]) * FPS) / FPS
    # not inside a kept segment: snap to the nearest kept edge of that clip
    best = min((g for g in segs if g["clip"] == clip), key=lambda g: min(abs(s - g["a"]), abs(s - g["b"])))
    return best["o"] if abs(s - best["a"]) < abs(s - best["b"]) else best["o"] + best["n"] / FPS

# ---------- emoji + title PNGs ----------
def emoji_png(name, size):
    p = f"{WD}/emoji_{name}_{size}.png"
    if not os.path.exists(p):
        f = ImageFont.truetype(EMOJI_FONT, 109)
        im = Image.new("RGBA", (140, 130), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), EMOJI[name], font=f, embedded_color=True)
        im = im.crop(im.getbbox()); im.resize((size, round(size * im.height / im.width)), Image.LANCZOS).save(p)
    return p
def title_png(text, emoji):
    font = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "Inter:style=Bold"], capture_output=True, text=True).stdout, 56)
    em = Image.open(emoji_png(emoji, 62)) if emoji else None
    tw = font.getbbox(text)[2]; total = tw + (16 + em.width if em else 0)
    im = Image.new("RGBA", (W, TOP), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = (W - total) // 2; y = 140
    d.text((x, y), text, font=font, fill="white", anchor="lm")
    if em: im.alpha_composite(em, (x + tw + 16, y - em.height // 2))
    p = f"{WD}/title.png"; im.save(p); return p

# ---------- captions (ASS) ----------
def ts(x):
    cs = round(max(x, 0) * 100); return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter SemiBold,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,1,4,2,5,70,70,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
CAP_Y = TOP + VH - 210
for clip, a, b, text in spec["captions"]:
    s, e = out_t(clip, a), out_t(clip, b, end=True)
    if e - s < 0.2: e = s + 0.3
    ass += f"Dialogue: 1,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\pos({W//2},{CAP_Y})}}{text}\n"
open(f"{WD}/caps.ass", "w").write(ass)

# ---------- SFX + BGM ----------
rng = np.random.default_rng(7)
def env(k, a, d): x = np.arange(k) / SR; return np.minimum(x / a, 1) * np.exp(-x / d)
def sfx_sig(kind):
    if kind == "boom":
        k = int(1.0 * SR); x = np.arange(k) / SR
        return 0.95 * np.sin(2 * np.pi * (45 * x + 70 / 7 * (1 - np.exp(-7 * x)))) * np.exp(-x * 3.5) + 0.2 * rng.uniform(-1, 1, k) * np.exp(-x * 60)
    if kind == "pop":
        k = int(0.12 * SR); x = np.arange(k) / SR; return 0.6 * np.sin(2 * np.pi * (950 - 3200 * x) * x) * np.exp(-x * 45)
    if kind == "ding":
        k = int(0.9 * SR); x = np.arange(k) / SR
        return 0.25 * (np.sin(2*np.pi*1568*x) + 0.6*np.sin(2*np.pi*2093*x) + 0.3*np.sin(2*np.pi*3136*x)) * np.exp(-x * 5)
    if kind == "whoosh":
        k = int(0.45 * SR); n = rng.uniform(-1, 1, k); y = np.zeros(k); c = 0.0
        for i in range(k):   # sweeping one-pole low-pass
            a = 0.02 + 0.5 * math.sin(math.pi * i / k) ** 2; c += a * (n[i] - c); y[i] = c
        return 0.9 * y * np.sin(np.pi * np.arange(k) / k)
    raise ValueError(kind)
buf = np.zeros(int(DUR * SR) + SR)
for clip, at, kind in spec.get("sfx", []):
    sig = sfx_sig(kind); s = int(out_t(clip, at) * SR); e = min(len(buf), s + len(sig)); buf[s:e] += sig[:e - s]
def wav(p, x):
    with wave.open(p, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
wav(f"{WD}/sfx.wav", buf[:int(DUR * SR)])
run([sys.executable, "-I", f"{HERE}/bgm.py", f"{WD}/bgm.wav", f"{DUR:.3f}", str(spec.get("bgm_seed", 1))])

# ---------- filter graph ----------
inputs, idx = [], {}
for k, f in spec["clips"].items(): idx[k] = len(inputs) // 2; inputs += ["-i", f]
# low-res sources (WhatsApp copies, ~480x640 @ <1 Mbps) get no big punch-ins, a light
# denoise before the upscale (hides block artefacts) and a light sharpen after it
lowres = {k: min(int(x) for x in probe(f, "width,height").split(",")[:2]) < 1000 for k, f in spec["clips"].items()}
ZMAX_LOW = 1.06
hdr = {k: probe(f, "color_transfer").startswith(("arib-std-b67", "smpte2084")) for k, f in spec["clips"].items()}
TONEMAP = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
fc, cat = [], ""
for i, g in enumerate(segs):
    k = idx[g["clip"]]
    v = f"[{k}:v]trim=start={g['a']:.4f}:end={g['b'] + 0.1:.4f},setpts=PTS-STARTPTS"
    if hdr[g["clip"]]: v += "," + TONEMAP
    lo = lowres[g["clip"]]
    z = min(g["z"], ZMAX_LOW) if lo else g["z"]
    if lo: v += ",hqdn3d=1.5:1.5:3:3"
    v += f",scale={VW}:{VH}:force_original_aspect_ratio=increase:flags=lanczos,crop={VW}:{VH}"
    if z > 1:
        cw, ch = int(VW / z) // 2 * 2, int(VH / z) // 2 * 2
        v += f",crop={cw}:{ch}:{(VW - cw) // 2}:{(VH - ch) // 2},scale={VW}:{VH}:flags=lanczos"
    if lo: v += ",unsharp=5:5:0.7:5:5:0.0"
    v += f",setsar=1,fps={FPS},trim=end_frame={g['n']},setpts=PTS-STARTPTS,format=yuv420p[v{i}]"
    a = (f"[{k}:a]atrim=start={g['a']:.4f}:end={g['b']:.4f},asetpts=PTS-STARTPTS,aresample={SR},"
         f"aformat=channel_layouts=stereo,afade=t=in:d=0.01,afade=t=out:st={max(g['n']/FPS - 0.015, 0):.4f}:d=0.015[a{i}]")
    fc += [v, a]; cat += f"[v{i}][a{i}]"
fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[cv][ca]")
n_in = len(inputs) // 2
inputs += ["-loop", "1", "-i", title_png(*spec["title"])]; t_in = n_in; n_in += 1
fc.append(f"[cv]eq=contrast=1.03:saturation=1.08,pad={W}:{H}:0:{TOP}:black[p0]")
fc.append(f"[p0][{t_in}:v]overlay=0:0:shortest=1[p1]")
last = "p1"
for j, (clip, a, b, name) in enumerate(spec.get("stickers", [])):
    inputs += ["-loop", "1", "-i", emoji_png(name, 230)]
    s, e = out_t(clip, a), out_t(clip, b, end=True)
    fc.append(f"[{last}][{n_in}:v]overlay=x=W-300:y={TOP + 90}:enable='between(t,{s:.3f},{e:.3f})':shortest=1[s{j}]")
    last = f"s{j}"; n_in += 1
fc.append(f"[{last}]ass={WD}/caps.ass,format=yuv420p[vout]")
inputs += ["-i", f"{WD}/bgm.wav", "-i", f"{WD}/sfx.wav"]; b_in, x_in = n_in, n_in + 1
fc.append(f"[ca]highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=150:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,aresample={SR},asplit=2[voice][key]")
fc.append(f"[{b_in}:a]aresample={SR},aformat=channel_layouts=stereo,volume=-15dB[bgm0]")
fc.append("[bgm0][key]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[bgm]")
fc.append(f"[{x_in}:a]aresample={SR},aformat=channel_layouts=stereo,volume=-4dB[sfx]")
fc.append(f"[voice][bgm][sfx]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.9,afade=t=out:st={DUR - 0.3:.3f}:d=0.3,aresample={SR}[aout]")
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
     "-t", f"{DUR:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS),
     "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
     "-c:a", "aac", "-ar", str(SR), "-b:a", "192k", "-movflags", "+faststart", OUT])
print(f"wrote {OUT} ({DUR:.2f}s)")
