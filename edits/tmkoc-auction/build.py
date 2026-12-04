#!/usr/bin/env python3
"""Build the TMKOC auction Short in the challenge-Shorts reference style.

Usage:  python3 build.py RAW.mp4 OUT.mp4 [--preview]

Stages: plan cuts -> render base segments from the 4K source (with punch-ins)
-> draw the graphics layer frame by frame -> synthesize SFX -> composite + mix.
Character photos: drop assets/chars/<key>.png|jpg (key = jethalal, bagha,
hathi, nattu, abdul) next to this script and re-run; otherwise a designed
name badge is used.
"""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
RAW, OUT = sys.argv[1], sys.argv[2]
PREVIEW = "--preview" in sys.argv
WORK = os.environ.get("WORK", "/tmp/tmkoc_work")
FONTS = os.environ.get("FONTS", os.path.join(HERE, "fonts"))
os.makedirs(WORK, exist_ok=True)
W, H = 1080, 1920
OFPS = 30          # graphics layer fps (video stays 60)
SR = 44100

# --------------------------------------------------------------------------
# 1. EDIT DECISIONS (all times are SOURCE seconds)
# --------------------------------------------------------------------------
START, END = 2.85, 89.55
OUTRO_AT = 85.55      # after "Ok, sold" -> mute + dim (cuts the "...for $4" line), final-teams card
MIN_SIL, KEEP_PRE, KEEP_POST = 0.55, 0.16, 0.14   # silence compression
# protect these ranges from silence cuts (tension beats / reactions)
PROTECT = [(19.3, 25.6), (32.4, 35.0), (43.9, 47.9), (64.5, 67.6), (79.0, 89.6)]
# punch-ins: (src_in, src_out, zoom, centre_x, centre_y) in 1080x1920 frame coords
# punch-ins: (src_in, src_out, zoom, cx, cy, look, caption, sfx)
ZOOMS = [(32.55, 34.9, 1.75, 735, 760, "color", "BAGHA?! \U0001F62D", "bruh"),          # Ayush, hands on head
         (46.35, 47.75, 1.75, 735, 760, "color", "BAGHA GAYA HAATH SE \U0001F62D", "sad_trombone"),
         (58.55, 60.45, 1.7, 790, 740, "color", "KOI BOLI NAHI? \U0001F997", "cricket"),
         (65.95, 67.55, 1.6, 250, 720, "color", "$1 MEIN DR. HATHI?! \U0001F602", "giggle")]

CHARS = {  # key: (display name, badge colours)
    "jethalal": ("JETHALAL", ((255, 176, 32), (214, 92, 0))),
    "bagha":    ("BAGHA", ((90, 200, 255), (20, 90, 200))),
    "hathi":    ("DR. HATHI", ((140, 230, 120), (20, 140, 70))),
    "nattu":    ("NATTU KAKA", ((255, 120, 170), (190, 30, 90))),
    "abdul":    ("ABDUL", ((190, 150, 255), (100, 50, 200))),
}
# face crop boxes (left, top, right, bottom) in each photo's own pixels
FACE_CROP = {"jethalal": (225, 40, 805, 620), "hathi": (85, 30, 615, 560),
             "bagha": (100, 10, 640, 550), "abdul": (110, 50, 680, 620), "nattu": (90, 0, 590, 500)}
# Vishal = LEFT (white shirt), Ayush = RIGHT (blue jersey)
PLAYERS = {"vishal": {"name": "VISHAL", "x": 265, "slots": [110, 265, 420]},
           "ayush": {"name": "AYUSH", "x": 815, "slots": [660, 815, 970]}}
PURSE = 10
# rounds: announce, name reveal, bids, sold time, buyer, price
ROUNDS = [
    dict(n=1, key="jethalal", ann=2.9, reveal=5.85,
         bids=[(10.75, 1), (13.35, 2), (15.25, 3), (17.05, 4), (19.5, 5)], out=21.5,
         sold=23.95, buyer="ayush", price=5),
    dict(n=2, key="bagha", ann=27.05, reveal=30.3,
         bids=[(34.85, 1), (36.42, 2), (38.0, 3), (40.3, 5)], out=None,
         sold=44.1, buyer="vishal", price=5),
    dict(n=3, key="hathi", ann=54.25, reveal=57.95,
         bids=[(62.02, 1)], out=60.48, sold=64.67, buyer="ayush", price=1),
    dict(n=4, key="nattu", ann=70.4, reveal=72.82,
         # checked on camera: Vishal says $2, Ayush shows 3 fingers for $3, Vishal says $4;
         # $5 (user's call) goes on Vishal's next line at 81.65; Ayush waves out at 83.2
         bids=[(75.96, 2, "vishal"), (77.97, 3, "ayush"), (79.13, 4, "vishal"), (81.65, 5, "vishal")], out=83.2,
         sold=84.45, buyer="vishal", price=5),
]
FINAL_AT = OUTRO_AT
# who dropped out each round (the other player made the last bid)
OUT_BY = {1: "vishal", 3: "vishal", 4: "ayush"}
CHEST = {"vishal": (270, 905), "ayush": (790, 955)}   # bid bubble anchor per player

# --------------------------------------------------------------------------
def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"command failed: {cmd[:6]}")
    return r


def silences():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", RAW, "-vn", "-af",
                        "silencedetect=n=-32dB:d=%s" % MIN_SIL, "-f", "null", "-"],
                       capture_output=True, text=True)
    out, s = [], None
    for ln in r.stderr.splitlines():
        if "silence_start:" in ln:
            s = float(ln.split("silence_start:")[1].split()[0])
        elif "silence_end:" in ln and s is not None:
            out.append((s, float(ln.split("silence_end:")[1].split()[0]))); s = None
    return out


def plan():
    cuts = []
    for s, e in silences():
        a, b = s + KEEP_PRE, e - KEEP_POST
        for ps, pe in PROTECT:            # don't cut inside protected beats
            if a < pe and b > ps:
                if a < ps: b = min(b, ps)
                else: a = max(a, pe)
        if b - a > 0.2 and a > START and b < END:
            cuts.append((a, b))
    keep, t = [], START
    for a, b in sorted(cuts):
        if a > t: keep.append([t, a])
        t = max(t, b)
    keep.append([t, END])
    # split by zoom boundaries
    bounds = sorted({z[0] for z in ZOOMS} | {z[1] for z in ZOOMS} | {OUTRO_AT})
    segs = []
    for a, b in keep:
        pts = [a] + [x for x in bounds if a < x < b] + [b]
        for i in range(len(pts) - 1):
            if pts[i + 1] - pts[i] < 1 / 60: continue
            mid = (pts[i] + pts[i + 1]) / 2
            z = next((zz for zz in ZOOMS if zz[0] <= mid < zz[1]), None)
            segs.append(dict(a=pts[i], b=pts[i + 1], zoom=z, outro=mid >= OUTRO_AT))
    # quantise to frames and assign output times
    t = 0.0
    for s in segs:
        s["a"] = round(s["a"] * 60) / 60; s["b"] = round(s["b"] * 60) / 60
        s["o"] = t; t += s["b"] - s["a"]
    return segs, t


SEGS, DUR = plan()


def o(src):
    """source time -> output time (snaps to next kept time if inside a cut)."""
    for s in SEGS:
        if src < s["a"]: return s["o"]
        if src < s["b"]: return s["o"] + src - s["a"]
    return DUR


def in_zoom(t_out):
    for s in SEGS:
        if s["o"] <= t_out < s["o"] + s["b"] - s["a"]:
            return s["zoom"]
    return None

# --------------------------------------------------------------------------
# 2. BASE VIDEO SEGMENTS
# --------------------------------------------------------------------------
def vf_for(z):
    if not z:
        return f"scale={W}:{H}:flags=lanczos"
    zf, cx, cy, look = z[2:6]
    sw, sh_ = 2160, 3840                       # rotated source size
    cw, ch = sw / zf, sh_ / zf
    x = min(max(cx * 2 - cw / 2, 0), sw - cw); y = min(max(cy * 2 - ch * 0.42, 0), sh_ - ch)
    f = f"crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)},scale={W}:{H}:flags=lanczos"
    if look == "bw":
        f += ",hue=s=0,eq=contrast=1.12:brightness=-0.02"
    return f


def render_base():
    lst = os.path.join(WORK, "segs.txt")
    with open(lst, "w") as L:
        for i, s in enumerate(SEGS):
            zk = s["zoom"][5] + str(s["zoom"][2]) if s["zoom"] else ("outro" if s["outro"] else "w")
            p = os.path.join(WORK, f"seg_{s['a']:.4f}_{s['b']:.4f}_{zk}.mkv")
            L.write(f"file '{p}'\n")
            if os.path.exists(p) and not os.environ.get("FORCE"): continue
            d = s["b"] - s["a"]
            fade = min(0.012, d / 4)
            sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['a']:.4f}", "-i", RAW, "-t", f"{d:.4f}",
                "-vf", vf_for(s["zoom"]) + (",eq=brightness=-0.10:saturation=0.35,gblur=sigma=14" if s["outro"] else "") + ",fps=60,format=yuv420p",
                "-af", f"aresample={SR},afade=t=in:d={fade},afade=t=out:st={d - fade:.4f}:d={fade}" + (",volume=0" if s["outro"] else ""),
                "-c:v", "libx264", "-preset", "veryfast" if PREVIEW else "fast", "-crf", "15",
                "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2", p])
    base = os.path.join(WORK, "base.mkv")
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])
    return base

# --------------------------------------------------------------------------
# 3. GRAPHICS
# --------------------------------------------------------------------------
def font(sz, w=900):
    return ImageFont.truetype(os.path.join(FONTS, f"M{w}.woff"), sz)

WHITE, YEL, GRN, RED = (255, 255, 255), (255, 226, 0), (57, 255, 58), (235, 28, 28)
GOLD, NAVY = (247, 186, 24), (22, 30, 74)


def shadowed(layer, blur=7, off=(0, 5), alpha=190):
    a = layer.split()[3]
    sh_ = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh_.putalpha(a.point(lambda v: v * alpha // 255).filter(ImageFilter.GaussianBlur(blur)))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.paste(sh_, off, sh_)
    return Image.alpha_composite(out, layer)


def text_img(parts, size, stroke=0, stroke_fill=(0, 0, 0), pad=24, w=900):
    """parts: [(text, colour), ...] on one line, with a soft drop shadow."""
    f = font(size, w)
    widths = [f.getlength(t) for t, _ in parts]
    tw = int(sum(widths)); asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + pad * 2 + stroke * 2, asc + desc + pad * 2 + stroke * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); x = pad + stroke
    for (t, c), wd in zip(parts, widths):
        d.text((x, pad + stroke), t, font=f, fill=c, stroke_width=stroke, stroke_fill=stroke_fill)
        x += wd
    return shadowed(im)


def pill(parts, size, bg, pad=(30, 14), radius=None, border=None):
    f = font(size)
    widths = [f.getlength(t) for t, _ in parts]
    asc, desc = f.getmetrics()
    bw, bh = int(sum(widths)) + pad[0] * 2, asc + desc + pad[1] * 2 - 6
    im = Image.new("RGBA", (bw + 30, bh + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((15, 15, 15 + bw, 15 + bh), radius=radius or bh // 2, fill=bg,
                        outline=border, width=4 if border else 0)
    x = 15 + pad[0]
    for (t, c), wd in zip(parts, widths):
        d.text((x, 15 + pad[1] - 4), t, font=f, fill=c); x += wd
    return shadowed(im, blur=6, off=(0, 4), alpha=150)


def char_badge(key, d=400):
    name, (c1, c2) = CHARS[key]
    S = d * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    photo = None
    for ext in ("png", "jpg", "jpeg", "webp"):
        p = os.path.join(HERE, "assets", "chars", f"{key}.{ext}")
        if os.path.exists(p): photo = Image.open(p).convert("RGBA"); break
    ring = int(S * 0.045)
    mask = Image.new("L", (S, S), 0); ImageDraw.Draw(mask).ellipse((ring, ring, S - ring, S - ring), fill=255)
    if photo:
        pw, ph = photo.size; s = min(pw, ph)
        box = FACE_CROP.get(key) or ((pw - s) // 2, max(0, (ph - s) // 4), (pw - s) // 2 + s, max(0, (ph - s) // 4) + s)
        photo = photo.crop(box)
        fill = photo.resize((S, S), Image.LANCZOS)
    else:
        g = np.linspace(0, 1, S)[:, None]
        arr = np.zeros((S, S, 4), np.uint8)
        for i in range(3): arr[..., i] = (c1[i] * (1 - g) + c2[i] * g).astype(np.uint8)
        arr[..., 3] = 255
        fill = Image.fromarray(arr, "RGBA")
        dd = ImageDraw.Draw(fill)
        words = name.split(" ")
        fs = int(S * (0.2 if max(len(w) for w in words) <= 6 else 0.15))
        f = font(fs)
        lines = words if len(words) > 1 else [name]
        lh = f.getmetrics()[0] + f.getmetrics()[1]
        y0 = S / 2 - lh * len(lines) / 2
        for i, ln in enumerate(lines):
            dd.text((S / 2, y0 + i * lh), ln, font=f, fill=WHITE, anchor="mt",
                    stroke_width=int(S * 0.012), stroke_fill=(0, 0, 0, 120))
    im.paste(fill, (0, 0), mask)
    ImageDraw.Draw(im).ellipse((ring // 2, ring // 2, S - ring // 2, S - ring // 2), outline=WHITE, width=ring)
    im = im.resize((d, d), Image.LANCZOS)
    pad = 30; out = Image.new("RGBA", (d + pad * 2, d + pad * 2), (0, 0, 0, 0)); out.paste(im, (pad, pad), im)
    return shadowed(out, blur=10, off=(0, 8), alpha=170)


EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"


def caption_img(text, size=72):
    """TikTok-style caption: white heavy caps, black stroke, colour emoji at the end."""
    words, emo = [], ""
    for ch in text:
        if ord(ch) > 0x2FFF: emo += ch
        else: words.append(ch)
    txt = "".join(words).rstrip()
    f = font(size); st = 7
    tw = int(f.getlength(txt)); asc, desc = f.getmetrics()
    eimg = None
    if emo and os.path.exists(EMOJI_FONT):
        ef = ImageFont.truetype(EMOJI_FONT, 109)
        e = Image.new("RGBA", (140 * len(emo), 140), (0, 0, 0, 0))
        ImageDraw.Draw(e).text((0, 0), emo, font=ef, embedded_color=True)
        e = e.crop(e.getbbox()); k = (asc + desc) * 0.95 / e.height
        eimg = e.resize((int(e.width * k), int(e.height * k)), Image.LANCZOS)
    ew = eimg.width + 16 if eimg else 0
    im = Image.new("RGBA", (tw + ew + 2 * st + 40, asc + desc + 2 * st + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20 + st, 20 + st), txt, font=f, fill=WHITE, stroke_width=st, stroke_fill=(0, 0, 0))
    if eimg: im.paste(eimg, (20 + st + tw + 16, 20 + st + (asc + desc - eimg.height) // 2), eimg)
    out = shadowed(im, blur=6, off=(0, 5), alpha=160)
    if out.width > 1010:
        out = out.resize((1010, int(out.height * 1010 / out.width)), Image.LANCZOS)
    return out


def speed_lines(t, t0, dur=0.45, seed=0):
    """anime speed lines from the frame edges toward a centre (reveal hype)."""
    u = (t - t0) / dur
    if not 0 <= u < 1: return None
    rng = np.random.default_rng(seed)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = W / 2, 1180; a = int(200 * (1 - u))
    for _ in range(70):
        ang = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(520, 700) - 120 * u; r1 = 1500
        w = rng.uniform(3, 10)
        p0 = (cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)); p1 = (cx + r1 * math.cos(ang), cy + r1 * math.sin(ang))
        d.line([p0, p1], fill=(255, 255, 255, a), width=int(w))
    return im


def scale_img(im, s):
    if s <= 0.01: return None
    if abs(s - 1) < 1e-3: return im
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)


def pop(t, t0, dur=0.22):
    """0 -> 1.12 -> 1 overshoot pop; returns scale."""
    if t < t0: return 0.0
    u = (t - t0) / dur
    if u >= 1: return 1.0
    return math.sin(u * math.pi * 0.5) * 1.12 if u < 0.7 else 1.12 - 0.12 * (u - 0.7) / 0.3


def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3


class Canvas:
    def __init__(self): self.im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def put(self, img, cx, cy, s=1.0):
        img = scale_img(img, s)
        if img is None: return
        self.im.paste(img, (int(cx - img.width / 2), int(cy - img.height / 2)), img)


# timeline in OUTPUT seconds
def bidders(r):
    other = {"ayush": "vishal", "vishal": "ayush"}
    if all(len(b) == 3 for b in r["bids"]):
        return [b[2] for b in r["bids"]]
    who, out = r["buyer"], []
    for _ in r["bids"]:
        out.append(who); who = other[who]
    return out[::-1]
R = []
for r in ROUNDS:
    R.append(dict(r, ann=o(r["ann"]), reveal=o(r["reveal"]), sold=o(r["sold"]),
                  bids=[(o(x[0]), x[1], b) for x, b in zip(r["bids"], bidders(r))], out=o(r["out"]) if r["out"] else None))
FINAL = o(FINAL_AT)
FLY_DELAY, FLY_DUR = 1.0, 0.4

# assets
A = {}
A["title"] = text_img([("TMKOC ", WHITE), ("AUCTION", YEL)], 84)
A["sub"] = text_img([(f"${PURSE} PURSE EACH", GRN)], 46)
A["hook"] = caption_img("WHO BUILDS THE BETTER TEAM? \U0001F914", 70)
A["cta"] = caption_img("WHO HAS THE BETTER TEAM? \U0001F447", 64)
for r in ROUNDS:
    A[f"round{r['n']}"] = text_img([(f"CHARACTER {r['n']} OF {len(ROUNDS)}", GRN)], 50)
    A[f"mid_{r['key']}"] = char_badge(r["key"], 230)
    A[f"big_{r['key']}"] = char_badge(r["key"], 370)
    A[f"small_{r['key']}"] = char_badge(r["key"], 150)
    A[f"name_{r['key']}"] = pill([(CHARS[r["key"]][0], NAVY)], 44, GOLD, border=WHITE)
    A[f"sold_{r['n']}"] = pill([("SOLD TO ", NAVY), (PLAYERS[r["buyer"]]["name"], (170, 0, 0)),
                                (f"  ${r['price']}", NAVY)], 58, GOLD, pad=(40, 22), radius=24, border=WHITE)
A["final"] = text_img([("FINAL TEAMS", GRN)], 50)
A["finalbig"] = text_img([("FINAL ", WHITE), ("TEAMS", YEL)], 104, stroke=6)
for _k, _p in PLAYERS.items():
    _left = PURSE - sum(r["price"] for r in ROUNDS if r["buyer"] == _k)
    A[f"fname_{_k}"] = pill([(_p["name"], NAVY)], 56, GOLD, border=WHITE)
    A[f"fleft_{_k}"] = text_img([("LEFT: ", WHITE), (f"${_left}", RED if _left == 0 else GRN)], 54, stroke=4)
    A[f"fdead_{_k}"] = caption_img("BUDGET ZERO \U0001F480" if _left == 0 else "STILL RICH \U0001F60E", 50)
A["out"] = text_img([("I'M OUT", RED)], 64, stroke=5, stroke_fill=WHITE)
A["lead"] = {}
A["trail"] = {}
for _r in ROUNDS:
    for _v in [x[1] for x in _r["bids"]]:
        A["lead"][_v] = pill([(f"${_v}", NAVY)], 96, (57, 255, 58), pad=(34, 10), border=WHITE)
        A["trail"][_v] = pill([(f"${_v}", (220, 220, 220))], 64, (20, 20, 30, 190), pad=(26, 8))
_rng = np.random.default_rng(7)
CONF = [dict(x=_rng.uniform(0, W), vy=_rng.uniform(380, 700), vx=_rng.uniform(-60, 60), d=_rng.uniform(0, 0.5),
             sz=_rng.uniform(10, 20), c=tuple(int(v) for v in _rng.choice(
                 [(255, 226, 0), (57, 255, 58), (235, 28, 28), (90, 200, 255), (255, 255, 255), (255, 120, 170)])),
             spin=_rng.uniform(4, 9)) for _ in range(160)]
_cache = {}
def cached(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]


def purse_at(p, t):
    left = PURSE
    for r in R:
        if r["buyer"] == p and t >= r["sold"] + FLY_DELAY + FLY_DUR: left -= r["price"]
    return left


def draw(t):
    c = Canvas()
    z = in_zoom(t)
    c.put(A["title"], W / 2, 108)
    if z:   # punch-ins stay clean: title + context caption only
        if len(z) > 6 and z[6]:
            cap = cached(("cap", z[6]), lambda: caption_img(z[6]))
            c.put(cap, W / 2, 1450, pop(t, o(z[0]) + 0.08, 0.18))
        return c
    # round line
    cur = None
    for r in R:
        if t >= r["ann"]: cur = r
    if t >= FINAL: c.put(A["final"], W / 2, 192, pop(t, FINAL))
    elif cur: c.put(A[f"round{cur['n']}"], W / 2, 192, pop(t, cur["ann"]))
    else: c.put(A["sub"], W / 2, 192)
    # name tags with live purse
    for k, p in PLAYERS.items():
        left = purse_at(k, t)
        col = RED if left == 0 else GRN
        won = False
        tag = cached(("tag", k, left, col, won), lambda: pill([(p["name"] + "  ", NAVY if won else WHITE),
                     (f"${left}", NAVY if won else col)], 36, GOLD if won else (12, 16, 40, 205),
                     border=WHITE if won else None))
        changed = [r["sold"] + FLY_DELAY + FLY_DUR for r in R if r["buyer"] == k]
        tp = max([x for x in changed if x <= t] or [-9])
        c.put(tag, p["x"], 272, 1.0 if t - tp > 0.25 else max(1.0, pop(t, tp)))
    for r in R:   # hype layers
        sl = speed_lines(t, r["reveal"] - 0.05, seed=r["n"])
        if sl: c.im.alpha_composite(sl)
        if r["sold"] <= t < r["sold"] + 0.12:
            c.im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - (t - r["sold"]) / 0.12)))))
    if t < 2.4:
        c.put(A["hook"], W / 2, 1600, pop(t, 0.1, 0.2))
    if FINAL <= t < FINAL + 0.12:
        c.im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - (t - FINAL) / 0.12)))))
    # team grids
    for r in R:
        land = r["sold"] + FLY_DELAY
        if t < land or t >= FINAL: continue
        p = PLAYERS[r["buyer"]]
        slot = [x["n"] for x in R if x["buyer"] == r["buyer"]].index(r["n"])
        sx, sy = p["slots"][slot], 395
        if t < land + FLY_DUR:   # fly from centre to slot
            u = ease((t - land) / FLY_DUR)
            x = W / 2 + (sx - W / 2) * u; y = 1255 + (sy - 1255) * u
            c.put(A[f"big_{r['key']}"], x, y, 1 - (1 - 150 / 370) * u)
        else:
            c.put(A[f"small_{r['key']}"], sx, sy)
            price = cached(("price", r["price"]), lambda: text_img([(f"${r['price']}", GRN)], 40))
            c.put(price, sx, sy + 92, pop(t, land + FLY_DUR))
    # active round centre stage
    if cur and t < FINAL:
        r = cur
        land = r["sold"] + FLY_DELAY
        if r["reveal"] <= t < land:
            c.put(A[f"big_{r['key']}"], W / 2, 1255, pop(t, r["reveal"], 0.26))
            c.put(A[f"name_{r['key']}"], W / 2, 1478, pop(t, r["reveal"] + 0.12))
        if t >= r["sold"] and t < land + 0.6:
            c.put(A[f"sold_{r['n']}"], W / 2, 1615, pop(t, r["sold"], 0.2))
        elif r["reveal"] <= t < r["sold"]:
            made = [(bt, v, who) for bt, v, who in r["bids"] if bt <= t]
            last = {}
            for bt, v, who in made: last[who] = (bt, v)
            top = made[-1][2] if made else None
            for who, (bt, v) in last.items():
                x, y = CHEST[who]
                if who == top: c.put(A["lead"][v], x, y, pop(t, bt, 0.18))
                else: c.put(A["trail"][v], x, y + 10)
            if r["out"] and r["out"] <= t < r["sold"] and r["n"] in OUT_BY:
                x, y = CHEST[OUT_BY[r["n"]]]
                c.put(A["out"], x, y + 105, pop(t, r["out"]))
    if t >= FINAL:   # final-teams card over the dimmed, blurred, muted tail
        c.put(A["finalbig"], W / 2, 560, pop(t, FINAL, 0.25))
        for k, p in PLAYERS.items():
            x = 285 if p["x"] < W / 2 else 795
            d0 = FINAL + (0.25 if x < W / 2 else 0.55)
            c.put(A[f"fname_{k}"], x, 730, pop(t, d0))
            for i_, r in enumerate([r for r in ROUNDS if r["buyer"] == k]):
                c.put(A[f"mid_{r['key']}"], x, 930 + i_ * 250, pop(t, d0 + 0.15 + i_ * 0.15))
                pr = cached(("fprice", r["price"]), lambda: text_img([(f"${r['price']}", GRN)], 44, stroke=3))
                c.put(pr, x + 125, 1010 + i_ * 250, pop(t, d0 + 0.25 + i_ * 0.15))
            c.put(A[f"fleft_{k}"], x, 1440, pop(t, d0 + 0.55))
            c.put(A[f"fdead_{k}"], x, 1530, pop(t, d0 + 0.9))
        c.put(A["cta"], W / 2, 1700, pop(t, FINAL + 2.0, 0.25))
    return c


def render_overlay_to(proc):
    n = int(DUR * OFPS) + 1
    for i in range(n):
        proc.stdin.write(draw(i / OFPS).im.tobytes())
    proc.stdin.close()

# --------------------------------------------------------------------------
# 4. SFX
# --------------------------------------------------------------------------
def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-t / d)


def sfx_pop():
    n = int(SR * 0.12); t = np.arange(n) / SR
    f = 1100 * np.exp(-t * 18) + 260
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.04) * 0.7


def sfx_ding():
    n = int(SR * 1.2); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(988, 1), (1976, .45), (2964, .2), (1318, .35)])
    return s * env(n, 0.002, 0.35) * 0.32


def sfx_tick():
    n = int(SR * 0.25); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 1568 * t) * env(n, 0.001, 0.06) + np.sin(2 * np.pi * 2093 * t) * env(n, 0.001, 0.09) * (t > 0.07)
    return s * 0.38


def sfx_gavel():
    out = np.zeros(int(SR * 0.7))
    for st in (0.0, 0.2):
        n = int(SR * 0.3); t = np.arange(n) / SR
        h = np.sin(2 * np.pi * 95 * t) * env(n, 0.001, 0.08) + np.random.default_rng(1).normal(0, 1, n) * env(n, 0.0005, 0.012) * 0.6
        i = int(st * SR); out[i:i + n] += h * (1 if st == 0 else 0.8)
    return out * 0.9


def sfx_whoosh():
    n = int(SR * 0.45); rng = np.random.default_rng(2)
    x = rng.normal(0, 1, n); y = np.zeros(n); a = 0.0
    k = np.linspace(0.02, 0.35, n)
    for i in range(n): a += k[i] * (x[i] - a); y[i] = a
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.9


def sfx_buzz():
    n = int(SR * 0.45); t = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * 140 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 147 * t)) * 0.5
    return s * np.minimum(t / 0.01, 1) * np.clip((0.45 - t) / 0.05, 0, 1) * 0.16


def sfx_tada():
    n = int(SR * 1.4); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) for f in (523, 659, 784, 1046)) / 4
    return s * env(n, 0.01, 0.6) * 0.5


# sample SFX: name -> (file in assets/sfx, start, duration, peak level)
SAMPLES = {"boom": ("boom.mp3", 0.0, 2.2, 0.75), "scratch": ("scratch.mp3", 0, 0.4, 0.6),
           "laugh": ("laugh.mp3", 0.35, 2.3, 0.45), "drumroll": ("drumroll.mp3", 0, 1.0, 0.45),
           "boing": ("boing.mp3", 0, 0.8, 0.6), "airhorn": ("airhorn.mp3", 0.4, 1.3, 0.5),
           "airhorn_short": ("airhorn.mp3", 0.4, 0.55, 0.45), "sad_trombone": ("sad_trombone.mp3", 0.15, 2.0, 0.6),
           "whoosh": ("whoosh.mp3", 0, 0.6, 0.55), "ding": ("ding.mp3", 0, 0.3, 0.55),
           "buzzer": ("buzzer.mp3", 0, 0.7, 0.4), "pop": ("pop.mp3", 0, 0.2, 0.55),
           "kaching": ("kaching.mp3", 0.0, 1.3, 0.6), "coins": ("coins.mp3", 0.3, 0.5, 0.35),
           "applause": ("applause.mp3", 0.0, 4.5, 0.4), "crowd_wow": ("crowd_wow.mp3", 0.1, 1.7, 0.5),
           "gavel": ("gavel.mp3", 0.15, 0.45, 0.8),
           # meme sounds
           "bruh": ("bruh.mp3", 0.1, 0.65, 0.7), "dramatic": ("dramatic.mp3", 0.0, 1.9, 0.5),
           "cricket": ("cricket.mp3", 0.25, 0.75, 0.45), "slide_whistle": ("slide_whistle.mp3", 0.08, 1.0, 0.5),
           "bonk": ("bonk.mp3", 0.0, 0.6, 0.6), "impact": ("impact.mp3", 0.0, 2.0, 0.7),
           "sad_violin": ("sad_violin.mp3", 0.0, 4.0, 0.42), "giggle": ("giggle.mp3", 0.15, 1.7, 0.5),
           "wow": ("wow.mp3", 0.0, 1.4, 0.5), "win": ("win.mp3", 0.0, 2.3, 0.4),
           "brass_sting": ("brass_sting.mp3", 0.0, 0.6, 0.5)}


def load_sample(name):
    f, st, du, lvl = SAMPLES[name]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(st), "-t", str(du), "-i",
                          os.path.join(HERE, "assets", "sfx", f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    n = min(len(a), int(0.02 * SR)); a[-n:] *= np.linspace(1, 0, n)
    return a / (np.abs(a).max() + 1e-9) * lvl


def build_sfx(path):
    track = np.zeros(int((DUR + 3) * SR))
    S = {k: load_sample(k) for k in SAMPLES}
    def add(name, at, g=1.0):
        snd = S[name] if isinstance(name, str) else name
        i = max(0, int(at * SR)); track[i:i + len(snd)] += snd[:len(track) - i] * g
    for r in R:
        add("ding", r["ann"]); add("whoosh", r["ann"] + 0.05, 0.7)
        if r["reveal"] - r["ann"] > 1.3: add("drumroll", r["reveal"] - 1.0)
        add("impact", r["reveal"], 0.8); add("dramatic", r["reveal"] + 0.05, 0.75)   # dun dun dun
        for bt, v, _ in r["bids"]:
            add("pop", bt); add("coins", bt + 0.03)
            if v == 5: add("wow", bt + 0.12, 0.8)                 # top bid
            if v == 1: add("slide_whistle", bt + 0.05, 0.8)       # $1 lowball
        if r["out"] and r["out"] < r["sold"]: add("bonk", r["out"]); add("bruh", r["out"] + 0.3, 0.9)
        add("gavel", r["sold"]); add("gavel", r["sold"] + 0.2, 0.8); add("kaching", r["sold"] + 0.25, 0.8)
        add("win", r["sold"] + 0.45, 0.8)
        add("whoosh", r["sold"] + FLY_DELAY - 0.05, 0.8); add("pop", r["sold"] + FLY_DELAY + FLY_DUR, 0.8)
    for z in ZOOMS:
        add("whoosh", o(z[0]) - 0.08, 0.6)
        if len(z) > 7 and z[7]:
            add(z[7], o(z[0]) + 0.05)
            if z[7] == "cricket": add("cricket", o(z[0]) + 0.8); add("cricket", o(z[0]) + 1.4, 0.8)
    v0 = R[-1]["sold"] + FLY_DELAY + FLY_DUR                    # Vishal's purse hits $0
    add("brass_sting", v0 + 0.1, 0.8)
    add("impact", FINAL, 0.9); add("ding", FINAL + 0.05)
    add("sad_violin", FINAL + 1.1, 0.9); add("pop", FINAL + 2.0); add("applause", FINAL + 2.1, 0.5)
    st = np.clip(np.stack([track, track], 1), -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())

# --------------------------------------------------------------------------
def main():
    json.dump(SEGS, open(os.path.join(WORK, "segments.json"), "w"), indent=1)
    print(f"{len(SEGS)} segments, output {DUR:.2f}s", flush=True)
    if "--plan" in sys.argv:
        for r in R:
            print(r["n"], r["key"], "ann %.2f reveal %.2f sold %.2f" % (r["ann"], r["reveal"], r["sold"]),
                  [(round(b, 2), v, w) for b, v, w in r["bids"]])
        print("final %.2f" % FINAL, "zooms", [round(o(z[0]), 2) for z in ZOOMS])
        return
    if "--still" in sys.argv:       # graphics check: render overlay stills at given times
        for ts in sys.argv[sys.argv.index("--still") + 1].split(","):
            draw(float(ts)).im.save(os.path.join(WORK, f"ov_{ts}.png"))
        return
    base = render_base(); print("base done", flush=True)
    sfx = os.path.join(WORK, "sfx.wav"); build_sfx(sfx)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", base,
           "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(OFPS), "-i", "-",
           "-i", sfx, "-filter_complex",
           "[0:v][1:v]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v];"
           "[0:a][2:a]amix=inputs=2:normalize=0:duration=first,"
           "loudnorm=I=-10:TP=-1.0:LRA=9,volume=0.5dB,aresample=176400,"
           "alimiter=limit=0.6:attack=0.5:release=40:level=false,volume=1.5dB,aresample=44100[a]",
           "-map", "[v]", "-map", "[a]", "-r", "60",
           "-c:v", "libx264", "-preset", "veryfast" if PREVIEW else "medium", "-crf", "18",
           "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    render_overlay_to(p); p.wait()
    if p.returncode: raise SystemExit("final encode failed")
    # AAC overshoots the limiter; a second oversampled limiter pass keeps true peak under -1 dBTP
    tmp = OUT + ".tmp.mp4"
    sh(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-c:v", "copy", "-af",
        "volume=-2.5dB,aresample=176400,alimiter=limit=0.6:attack=0.5:release=40:level=false,volume=1.5dB,aresample=44100",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp])
    os.replace(tmp, OUT)
    print("wrote", OUT, flush=True)


if __name__ == "__main__":
    main()
