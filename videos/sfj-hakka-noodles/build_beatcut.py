#!/usr/bin/env python3
"""SFJ Hakka Noodles - beat cut (Kala Chashma).

python3 build_beatcut.py            -> renders/beat_cut_v1.mp4 and renders/beat_cut_v1_nomusic.mp4
Needs: media/raw/*.MOV, media/music/kala_chashma.mp4, media/ref2/logo_frame.png,
       media/fonts/Anton-Regular.ttf, rembg (u2net_human_seg), librosa, opencv, scipy.
"""
import subprocess, pathlib, math, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import butter, sosfilt

HERE = pathlib.Path(__file__).parent
M = HERE / "media"
OUT = HERE / "renders"; OUT.mkdir(exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 48000
ORANGE = (0xF4, 0x7B, 0x20)
VERSION = "v6"

GRADE = ("zscale=t=linear:npl=100,format=gbrpf32le,tonemap=hable:desat=0,"
         "zscale=p=bt709:t=bt709:m=bt709:r=tv,format=yuv420p,"
         "eq=contrast=1.07:saturation=1.10:gamma=0.98,"          # v6: toned down (was sat 1.30 + warm highlights
         "colorbalance=rm=0.02:bm=-0.02")                         #     -> yellow cast on foil/noodles)

# ---------------------------------------------------------------- music grid
SONG = M / "music/kala_chashma.mp4"
_B = np.load(M / "music/beats.npy")             # librosa beat times (s), ~107.7 bpm
# Final chorus: build 129-135s, full kick-in at beat 238 (134.93s), full energy to beat 272 (154.2s).
# The montage needs 42 beats, so the chorus is extended by 2 bars: at beat 266 jump back to beat 258
# (both bar lines, chroma/MFCC match 0.995).
# Edited song = original beats [0,266) + [258,272) + [260,end):
#  - 266->258 extends the chorus by 2 bars so the montage gets 42 full-energy beats
#  - 272->260 after the montage keeps the chorus going under tasting + final line (12 beats),
#    so the song's real ending (from beat 272) plays over the logo instead of silence.
SONG_SEGS = [(0, 266), (258, 266), (258, 272), (260, None)]   # v2: chorus +2 bars twice (50-beat montage)
AFTER_MONTAGE_BEATS = 12
_parts, _off = [], 0.0
for k, (a_, b_) in enumerate(SONG_SEGS):
    seg = _B[a_:b_] if b_ is not None else _B[a_:]
    if k: _off = _parts[-1][-1] + (_B[prev_end] - _B[prev_end - 1]) - seg[0]   # continue grid seamlessly
    _parts.append(seg + _off); prev_end = b_
BEATS = np.concatenate(_parts)
DROP_BEAT = 238

# ---------------------------------------------------------------- edit list
# Hook (speech-driven), then montage (beat-driven, starts on the drop), tasting, final line, logo.
HOOK = [  # clip, in, out, kind, zoom-spec
    dict(clip=1042, a=6.40, b=8.60, kind="foley", label="bite",
         zoom=dict(type="punch", c=(0.27, 0.60), steps=[("beat", 1.25)])),
    dict(clip=1042, a=9.95, b=12.15, kind="voice", label="mmm very tasty",
         zoom=dict(type="punch", c=(0.52, 0.47), steps=[("beat", 1.15)])),
    dict(clip=1042, a=12.50, b=16.75, kind="voice", label="first time hakka noodles in london",
         zoom=dict(type="punch", c=(0.51, 0.40), steps=[("beat", 1.08), ("beat+4", 1.15)]),
         text=True),
]
MAX_SPEED = 1.3                 # v2: client found 1.6-1.8x too fast
MONTAGE = [  # clip, in, out(max), beats, impact strength
    (1020, 0.30, 2.10, 3, 0.07),   # oil in
    (1019, 2.00, 4.20, 3, 0.07),   # oil heats
    (1021, 0.20, 2.00, 3, 0.07),   # veg in
    (1022, 4.80, 6.80, 3, 0.07),   # veg toss
    (1026, 0.60, 3.40, 4, 0.12),   # FIRE (bar start)
    (1028, 2.80, 5.60, 4, 0.12),   # sauce + chilli   (v3: smoke shot 1027 removed at client request)
    (1030, 0.60, 2.60, 3, "cook"), # noodles lifted, cook on screen
    (1031, 3.80, 5.80, 3, 0.07),   # noodles drop in
    (1032, 2.00, 3.90, 3, 0.12),   # soy sauce
    (1033, 1.20, 3.45, 4, 0.12),   # spring onion
    (1035, 0.00, 2.00, 3, 0.12),   # toss
    (1036, 0.00, 2.00, 3, 0.12),   # toss close
    (1039, 1.40, 4.40, 4, 0.07),   # into tray
    (1040, 2.30, 3.50, 2, 0.12),   # garnish - v6: only the best moment (onion ring + greens landing)
    (1041, 0.30, 3.20, 5, 0.12),   # final tray (hero glide, takes the spare beat)
]
# v5: camera move inside each montage shot (varied, subtle) and the transition INTO the next shot
MOVES = ["push", "pan_r", "pull", "pan_l", "push", "pull", "cook", "push", "push", "pan_d",
         "pull", "push", "pan_d", "pull", "slow_push"]
# keyed by OUTGOING shot index in `shots` (0-2 hook, 3-17 montage, 18 tasting, 19-21 final line)
CUTS = {0: "zoom", 1: "zoom", 2: "zoom",
        3: "push",            # oil pour -> oil heats: new shot slides in
        4: "ramp", 5: "ramp", # oil heats -> veg in -> veg toss: speed ramps
        6: "whip_up+flash",   # veg toss -> FIRE: whip up with the flame + warm flash
        7: "flash",           # fire -> sauce: fire bloom out
        8: "whip_left",       # sauce -> noodles lifted (cook)
        9: "shake",           # noodles lifted -> noodles land in the wok
        10: "match", 11: "match",   # wok -> wok -> wok: soft match dissolve, wok held in place
        12: "whip_right",     # spring onion -> toss
        13: "ramp",           # toss -> toss close
        14: "spin",           # toss close -> into tray
        15: "ramp", 16: "ramp",     # into tray -> garnish -> hero tray
        17: "match", 18: "match", 19: "match", 20: "match"}   # v6: soft dissolves, no zooms, in the last section
MATCH_IN = {11: (1.30, (0.55, 0.62))}   # 1032 arrives scaled so its wok lines up with 1031, then eases out
TAIL = 10                                  # extra decoded frames per shot (ramps / overlaps)

TASTE = dict(clip=1043, a=1.25, b=3.45, kind="foley", label="tasting bite",
             zoom=dict(type="punch", c=(0.30, 0.66), steps=[("beat", 1.25)]))
# v6: ONE steady framing for the whole final line (no extra punches); the pause cuts are
# hidden with short soft dissolves instead of zooms.
FINAL = [
    dict(clip=1043, a=10.00, b=12.05, kind="final", label="very fresh, very tasty",
         zoom=dict(type="punch", c=(0.50, 0.52), start=1.12, steps=[], drift=0.0)),
    dict(clip=1043, a=12.90, b=14.05, kind="final", label="nice spice level",
         zoom=dict(type="punch", c=(0.50, 0.52), start=1.12, steps=[], drift=0.0)),
    dict(clip=1043, a=15.35, b=16.65, kind="final", label="please come try it",
         zoom=dict(type="punch", c=(0.50, 0.52), start=1.12, steps=[], drift=0.0)),
]
LOGO_DUR = 2.0
VOICE_DB = -15          # v3: voice up 3 dB (was -18)
ECHO_DB = -10           # v3: echo more audible (was -14); still ONE repeat, no feedback, no reverb
PHRASE_GAP = 0.15       # pause that ends a phrase -> its last word gets the echo
MUSIC_DUCK_DB = -26     # music under the man (both appearances)

# hook text: (word, src time in IMG_1042, line, colour)
TEXT_WORDS = [("HAKKA", 13.92, 0, "y"), ("NOODLES", 14.27, 1, "y"),
              ("IN", 14.82, 2, "w"), ("LONDON", 14.98, 2, "w")]
MAP_AT = 15.20                                   # src time: map rises once "London" has landed
TEXT_COMPACT = {0: (0.45, 125), 1: (0.45, 240)}    # dish name shrinks to the top to make room
# final-line stickers: (shot index in FINAL, src time, text, emoji, colour, x, y, rotation)
# v3: normal size, straight, centred above his head inside the Reels safe zone (y 470-700).
STICKERS = [(0, 10.13, "VERY FRESH", "\U0001F33F", (46, 158, 68)),
            (0, 11.19, "VERY TASTY", "\U0001F60B", (244, 123, 32)),
            (1, 13.02, "NICE SPICE", "\U0001F336", (215, 38, 30)),
            (2, 15.60, "COME TRY IT!", "\U0001F449", (244, 123, 32))]
TEXT_LINE_Y = [300, 555, 800]                   # cap-centre per line (px); line 3 tucks behind the head
TEXT_MAX_SIZE, TEXT_MAX_W = 310, 980


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


# ---------------------------------------------------------------- timeline
hook_len = sum(s["b"] - s["a"] for s in HOOK)
T_DROP = round(hook_len * FPS) / FPS
S0 = BEATS[DROP_BEAT] - T_DROP                   # song time at T=0
beatsT = BEATS - S0                              # beat times on output timeline

shots = []
t = 0.0
for s in HOOK:
    shots.append(dict(s, t0=t, t1=t + s["b"] - s["a"], speed=1.0)); t += s["b"] - s["a"]
bi = DROP_BEAT
for clip, a, bmax, nb, imp in MONTAGE:
    t0, t1 = beatsT[bi], beatsT[bi + nb]
    d = t1 - t0
    speed = min(MAX_SPEED, max(1.0, (bmax - a) / d))
    z = (dict(type="punch", c=(0.16, 0.36), steps=[("beat", 1.12)]) if imp == "cook"
         else dict(type="impact", amt=imp))
    shots.append(dict(clip=clip, a=a, b=a + d * speed, t0=t0, t1=t1, speed=speed,
                      kind="sizzle", zoom=z, label=f"cook {clip}", move=MOVES[len(shots) - 3]))
    bi += nb
t = beatsT[bi]
logo_T = beatsT[bi + AFTER_MONTAGE_BEATS]
_used = sum(x["b"] - x["a"] for x in [TASTE] + FINAL[:-1])
FINAL[-1]["b"] = FINAL[-1]["a"] + (logo_T - t - _used)
assert FINAL[-1]["b"] >= 16.50, FINAL[-1]["b"]          # never clip "try it" (word ends 16.45)
for k, s in enumerate([TASTE] + FINAL):
    shots.append(dict(s, t0=t, t1=t + s["b"] - s["a"], speed=1.0, final_idx=k - 1)); t += s["b"] - s["a"]
shots.append(dict(clip="logo", t0=t, t1=t + LOGO_DUR, kind="none", speed=1.0,
                  zoom=dict(type="push"), label="logo"))
TOTAL = t + LOGO_DUR
NF = round(TOTAL * FPS)
for s in shots:
    s["f0"], s["f1"] = round(s["t0"] * FPS), round(s["t1"] * FPS)
print(f"drop at T={T_DROP:.3f}  song offset {S0:.3f}  total {TOTAL:.2f}s")


def next_beat(t, k=0):
    i = int(np.searchsorted(beatsT, t + 0.03))
    return beatsT[i + k]


# ---------------------------------------------------------------- zoom
def ease(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def ease_io(x):
    x = min(1.0, max(0.0, x)); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


PUNCH_DUR = 0.36        # v4: face punches are smooth eases (were 0.12 s snaps that read as hard cuts)
DRIFT = 0.025           # slow continuous push per second after a punch, so shots never sit dead still


def zoom_at(s, tl):
    """scale and centre for local time tl (s)."""
    z = s["zoom"]
    dur = s["t1"] - s["t0"]
    if z["type"] == "impact":           # v5: varied subtle camera moves (push / pull / pans)
        u = ease_io(tl / dur); mv = s.get("move", "push")
        if mv == "push": sc, c = 1.0 + 0.07 * u, (0.5, 0.55)
        elif mv == "slow_push": sc, c = 1.0 + 0.05 * u, (0.5, 0.55)
        elif mv == "pull": sc, c = 1.07 - 0.07 * u, (0.5, 0.55)
        elif mv == "pan_r": sc, c = 1.08, (0.465 + 0.07 * u, 0.55)
        elif mv == "pan_l": sc, c = 1.08, (0.535 - 0.07 * u, 0.55)
        elif mv == "pan_d": sc, c = 1.08, (0.5, 0.465 + 0.07 * u)
        else: sc, c = 1.0 + 0.07 * u, (0.5, 0.55)
        si = shots.index(s)
        if si in MATCH_IN and tl < 0.5:
            ms, mc = MATCH_IN[si]; k = ease_io(tl / 0.5)
            sc = sc * (ms + (1 - ms) * k); c = (mc[0] + (c[0] - mc[0]) * k, mc[1] + (c[1] - mc[1]) * k)
        return sc, c
    if z["type"] == "push":
        return 1 + 0.04 * tl / LOGO_DUR, (0.5, 0.5)
    sc = z.get("start", 1.0)
    for when, target in z["steps"]:
        k = 4 if when == "beat+4" else 0
        tb = next_beat(s["t0"], k) - s["t0"]
        t_start = tb - PUNCH_DUR * 0.45                 # move peaks right on the beat
        if tl >= t_start:
            sc = sc + (target - sc) * ease_io((tl - t_start) / PUNCH_DUR)
    return sc * (1 + z.get("drift", DRIFT) * tl), z["c"]


TR_OUT, TR_IN = 3, 4    # frames of zoom-through on each side of every cut


def zoom_blur(img, scale, blur, centre=(540, 900)):
    """scale about centre with a radial (zoom) blur of strength `blur` (fraction of scale)."""
    cx, cy = centre
    def warp(sc):
        Mx = np.float32([[sc, 0, cx - sc * cx], [0, sc, cy - sc * cy]])
        return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if blur < 0.004:
        return warp(scale)
    n = 6
    acc = np.zeros_like(img, dtype=np.float32)
    for k in range(n):
        acc += warp(scale * (1 + blur * k / (n - 1)))
    return acc / n


def transition(img, i, n, has_prev, has_next):
    """zoom-through across cuts: outgoing pushes forward + blurs, incoming arrives zoomed + settles."""
    k_out = n - 1 - i
    if has_next and k_out < TR_OUT:
        u = (TR_OUT - k_out) / TR_OUT                 # 1/3, 2/3, 1
        return zoom_blur(img, 1 + 0.16 * u ** 2, 0.07 * u)
    if has_prev and i < TR_IN:
        u = 1 - i / TR_IN                              # 1, .75, .5, .25
        return zoom_blur(img, 1 + 0.16 * u ** 2, 0.07 * u)
    return img


def transform(img, scale, c):
    h, w = img.shape[:2]
    cw, ch = w / scale, h / scale
    x0 = min(max(c[0] * w - cw / 2, 0), w - cw)
    y0 = min(max(c[1] * h - ch / 2, 0), h - ch)
    Mx = np.float32([[scale, 0, -x0 * scale], [0, scale, -y0 * scale]])
    return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


# ---------------------------------------------------------------- sources
def decode(s, n):
    if s["clip"] == "logo":
        im = np.array(Image.open(M / "ref2/logo_frame.png").convert("RGB"))
        return [im] * n
    src = M / f"raw/IMG_{s['clip']}.MOV"
    dur = s["b"] - s["a"] + 0.3 + TAIL / FPS * s["speed"]   # v5: extra tail for ramps/overlaps
    vf = f"{GRADE},setpts=(PTS-STARTPTS)/{s['speed']:.4f},fps={FPS},scale={W}:{H},format=rgb24"
    raw = run(["ffmpeg", "-v", "error", "-ss", f"{s['a']}", "-t", f"{dur}", "-i", str(src),
               "-vf", vf, "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    out = [fr[min(i, len(fr) - 1)] for i in range(n)]
    return out


def audio(s, n_samples):
    if s["clip"] == "logo":
        return np.zeros((n_samples, 2), np.float32)
    src = M / f"raw/IMG_{s['clip']}.MOV"
    af = f"atempo={s['speed']:.4f}" if s["speed"] != 1.0 else "anull"
    raw = run(["ffmpeg", "-v", "error", "-ss", f"{s['a']}", "-t", f"{s['b'] - s['a']}", "-i", str(src),
               "-af", af, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    x = np.pad(x, ((0, max(0, n_samples - len(x))), (0, 0)))[:n_samples]
    f = min(int(0.012 * SR), len(x) // 2)
    ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
    x[:f] *= ramp; x[-f:] *= ramp[::-1]
    return x


# ---------------------------------------------------------------- hook text
FONT = str(M / "fonts/Anton-Regular.ttf")


def build_text_layout():
    lines = {}
    for wd, _, ln, _ in TEXT_WORDS:
        lines.setdefault(ln, []).append(wd)
    pos, sprites = {}, {}
    for ln, ws in lines.items():
        size = TEXT_MAX_SIZE
        while ImageFont.truetype(FONT, size).getlength(" ".join(ws)) > TEXT_MAX_W:
            size -= 4
        f = ImageFont.truetype(FONT, size)
        cap = f.getbbox("H")                     # cap top/bottom for vertical centring
        sp = f.getlength(" ")
        x = (W - f.getlength(" ".join(ws))) / 2
        for wd in ws:
            col = [c for w_, _, _, c in TEXT_WORDS if w_ == wd][0]
            pad = 40
            wl = f.getlength(wd)
            im = Image.new("RGBA", (int(wl) + 2 * pad, cap[3] + 2 * pad), (0, 0, 0, 0))
            sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((pad, pad), wd, font=f, fill=(0, 0, 0, 140))
            sh = sh.filter(ImageFilter.GaussianBlur(12))
            im.alpha_composite(sh, (0, 8))
            ImageDraw.Draw(im).text((pad, pad), wd, font=f,
                                    fill=(*(ORANGE if col == "o" else (255, 255, 255)), 255))
            # sprite centre in sprite coords = (pad + wl/2, pad + cap mid)
            sprites[wd] = (im, (pad + wl / 2, pad + (cap[1] + cap[3]) / 2))
            pos[wd] = (x + wl / 2, TEXT_LINE_Y[ln])
            x += wl + sp
    return pos, sprites


def text_layer(tl_src, layout):
    """RGBA layer for source time tl_src in IMG_1042 (words pop in on speech)."""
    pos, sprites = layout
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for wd, ts, ln, col in TEXT_WORDS:
        dt = tl_src - ts
        if dt < 0: continue
        if dt < 0.12: sc = 0.55 + (1.12 - 0.55) * ease(dt / 0.12)
        elif dt < 0.22: sc = 1.12 - 0.12 * ease((dt - 0.12) / 0.10)
        else: sc = 1.0
        al = min(1.0, dt / 0.06)
        im, (ax, ay) = sprites[wd]
        im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
        if al < 1:
            a = np.array(im2); a[..., 3] = (a[..., 3] * al).astype(np.uint8); im2 = Image.fromarray(a)
        cx, cy = pos[wd]
        layer.alpha_composite(im2, (int(cx - ax * sc), int(cy - ay * sc)))
    return np.array(layer)


_session = None


def person_mask(frame):
    global _session
    from rembg import remove, new_session
    if _session is None:
        _session = new_session("u2net_human_seg")
    small = Image.fromarray(frame).resize((540, 960), Image.BILINEAR)
    m = remove(small, session=_session, only_mask=True)
    m = np.array(m.resize((W, H), Image.BILINEAR)).astype(np.float32) / 255.0
    return cv2.GaussianBlur(m, (0, 0), 2.0)


# ---------------------------------------------------------------- render video
def render_video(path):
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                            "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                            str(path)], stdin=subprocess.PIPE)
    import graphics as G
    hook = G.HookText(TEXT_WORDS, TEXT_LINE_Y)
    lmap = G.LondonMap(centre=(540, 610), width=820)
    stick = [(fi, ts, G.Sticker(tx, em, col)) for fi, ts, tx, em, col in STICKERS]
    import transitions as X
    prev_mask = None
    prev_tail = None

    def compose(s, fr, tl):
        nonlocal prev_mask
        sc, c = zoom_at(s, tl)
        img = transform(fr, sc, c).astype(np.float32)
        if s.get("text"):                    # map + words BEHIND the person
            tsrc = s["a"] + tl
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            lmap.layer(tsrc - MAP_AT, lay)
            hook.layer(tsrc, lay, compact_at=MAP_AT, compact=TEXT_COMPACT)
            lay = np.array(lay).astype(np.float32) / 255.0
            m = person_mask(img.astype(np.uint8))
            prev_mask = m if prev_mask is None else 0.6 * m + 0.4 * prev_mask
            a = lay[..., 3:4] * (1 - prev_mask[..., None])
            img = img * (1 - a) + lay[..., :3] * 255.0 * a
        fi = s.get("final_idx", -9)
        if fi >= 0:                           # stickers ON TOP, kept clear of the face
            tsrc = s["a"] + tl
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            G.sticker_stack(lay, [(ts, st) for k, ts, st in stick if k == fi], tsrc)
            lay = np.array(lay).astype(np.float32) / 255.0
            img = img * (1 - lay[..., 3:4]) + lay[..., :3] * 255.0 * lay[..., 3:4]
        return img

    for si, s in enumerate(shots):
        n = s["f1"] - s["f0"]
        frames = decode(s, n + TAIL)
        cut_in = CUTS.get(si - 1, "none") if si > 0 else "none"
        cut_out = CUTS.get(si, "none")
        print(f"  {s['label']:<38} T {s['t0']:6.2f}-{s['t1']:6.2f}  x{s['speed']:.2f}  {n}f  in:{cut_in} out:{cut_out}")
        for i in range(n):
            tl = i / FPS
            fidx = X.ramp_index(i, n, cut_in == "ramp", cut_out == "ramp")
            f0_ = int(fidx); fr_ = fidx - f0_
            fr = frames[min(f0_, len(frames) - 1)]
            if fr_ > 0.05:                    # temporal blend while ramping = natural motion blur
                fr = (fr.astype(np.float32) * (1 - fr_) +
                      frames[min(f0_ + 1, len(frames) - 1)].astype(np.float32) * fr_).astype(np.uint8)
            img = compose(s, fr, tl)
            img = X.in_fx(cut_in, img, i, prev_tail)
            img = X.out_fx(cut_out, img, n - 1 - i)
            if s["clip"] == "logo" and i < 6:              # logo fades up from black as it settles
                img = img * ease(i / 6)
            T = (s["f0"] + i) / FPS
            dtf = T - T_DROP                     # white flash on the drop
            if -2 / FPS <= dtf < 0.25:
                fa = 0.85 if dtf < 0 else 0.95 * (1 - ease(dtf / 0.25))
                img = img * (1 - fa) + 255.0 * fa
            enc.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
        # continuation frames of this shot, for overlap transitions into the next one
        prev_tail = ([compose(s, frames[min(n + k, len(frames) - 1)], (n + k) / FPS) for k in range(6)]
                     if CUTS.get(si) in ("push", "match") else None)
    enc.stdin.close(); enc.wait()


# ---------------------------------------------------------------- audio mix
def db(x): return 10 ** (x / 20)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def speech_rms_db(x):
    e = np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(2400) / 2400, "same"))
    act = e[e > db(-45)]
    return 20 * np.log10(np.mean(act) + 1e-9) if len(act) else -90


def build_audio():
    N = int(round(TOTAL * SR)) + int(0.5 * SR)
    voice = np.zeros((N, 2), np.float32); foley = np.zeros((N, 2), np.float32)
    sizzle = np.zeros((N, 2), np.float32)
    speech_spans = []
    for s in shots:
        i0 = int(round(s["f0"] / FPS * SR)); n = int(round((s["f1"] - s["f0"]) / FPS * SR))
        x = audio(s, n)
        if s["kind"] in ("voice", "final"):
            g = min(30.0, VOICE_DB - speech_rms_db(x)) + (3 if s["kind"] == "final" else 0)
            voice[i0:i0 + n] += x * db(g)
            speech_spans.append((s["t0"], s["t1"], s["kind"]))
        elif s["kind"] == "foley":
            g = min(24.0, -19 - speech_rms_db(x))      # silent clips must not be blown up
            pk = 20 * np.log10(np.abs(x).max() + 1e-9)
            foley[i0:i0 + n] += x * db(min(g, -8 - pk))
        elif s["kind"] == "sizzle":
            sizzle[i0:i0 + n] += x * db(-30 - rms_db(x))
    # Echo "throw": only the LAST word of each phrase is sent to one clean repeat
    # (350 ms, -14 dB, 300-3500 Hz, no feedback). v1 echoed every syllable, which smeared
    # under continuous speech and read as reverb.
    sos = butter(2, [300, 3500], btype="band", fs=SR, output="sos")
    d = int(0.35 * SR)
    send = np.zeros(N, np.float32)
    for t0, t1, _ in speech_spans:
        i0, i1 = int(t0 * SR), int(t1 * SR)
        e = np.sqrt(np.convolve(voice[i0:i1].mean(1) ** 2, np.ones(480) / 480, "same"))
        act = e > db(-40)
        k = 0; L = len(act)
        while k < L:                              # phrase = speech with gaps < 0.22 s
            if not act[k]: k += 1; continue
            j = k
            while j < L and (act[j] or act[j:j + int(PHRASE_GAP * SR)].any()): j += 1
            end = j; last = end
            while last > k and not act[last - 1]: last -= 1
            a0 = max(k, last - int(0.30 * SR))
            win = np.ones(last - a0, np.float32); r_ = min(len(win) // 2, int(0.03 * SR))
            if r_: win[:r_] = np.linspace(0, 1, r_); win[-r_:] = np.linspace(1, 0, r_)
            send[i0 + a0:i0 + last] = win
            k = end
    # gentle gate on the dry voice so the room tail drops away cleanly after each phrase
    env = np.sqrt(np.convolve(voice.mean(1) ** 2, np.ones(480) / 480, "same"))
    gdb = np.clip((20 * np.log10(env + 1e-9) + 44) * 1.5, -15, 0)
    g = db(gdb)
    rel = np.exp(-1 / (0.08 * SR)); gs = np.empty_like(g); acc = 1.0
    for k in range(len(g)):                       # instant attack, 80 ms release
        acc = g[k] if g[k] > acc else rel * acc + (1 - rel) * g[k]; gs[k] = acc
    voice = voice * gs[:, None].astype(np.float32)
    echo = np.zeros_like(voice)
    echo[d:] = sosfilt(sos, (voice * send[:, None])[:-d], axis=0) * db(ECHO_DB)
    voice_fx = voice + echo

    # music section
    raw = run(["ffmpeg", "-v", "error", "-i", str(SONG),
               "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    song = np.frombuffer(raw, np.float32).reshape(-1, 2)
    xf = int(0.015 * SR); r = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    edited = None
    for a_, b_ in SONG_SEGS:
        seg = song[int(round(_B[a_] * SR)) - xf: (int(round(_B[b_] * SR)) if b_ is not None else len(song))]
        if edited is None:
            edited = seg[xf:]
        else:
            edited = np.concatenate([edited[:-xf], edited[-xf:] * (1 - r) + seg[:xf] * r, seg[xf:]])
    i0 = int(round(S0 * SR))
    mus = edited[i0:i0 + N].copy()
    mus = np.pad(mus, ((0, max(0, N - len(mus))), (0, 0)))[:N]
    mus *= db(-12 - rms_db(mus[int(T_DROP * SR):int((T_DROP + 10) * SR)]))

    # music envelope (gain keyframes, linear interpolation)
    hook_speech_start = shots[1]["t0"] + (10.07 - shots[1]["a"])
    hook_speech_end = shots[2]["t0"] + (16.57 - shots[2]["a"])
    fin = [s for s in shots if s["kind"] == "final"]
    final_start = fin[0]["t0"] + (10.13 - fin[0]["a"])
    final_end = fin[-1]["t0"] + (16.45 - fin[-1]["a"])
    DUCK = FDUCK = db(MUSIC_DUCK_DB)
    taste_t0 = [x for x in shots if x["label"] == "tasting bite"][0]["t0"]
    # 1st appearance (hook, T=0): music fades gradually over ~1.2 s as he appears, stays low
    # 2nd appearance (tasting bite): same gradual fade as soon as he's back on screen
    # v4.1: fades run in dB (a linear-gain ramp sounds flat, then plunges at the end = "sudden").
    # Hook: slides down from when he appears until he speaks. Ending: starts when he reappears
    # (tasting bite) and glides down over ~2.3 s until his line.
    keys = [(0, 0.45), (hook_speech_start - 0.1, DUCK), (hook_speech_end + 0.05, DUCK), (T_DROP - 0.02, 1.0),
            (taste_t0, 1.0), (final_start - 0.1, FDUCK),
            (final_end + 0.1, FDUCK), (final_end + 0.5, 0.75), (TOTAL - 1.2, 0.75), (TOTAL, 0.0), (N / SR, 0.0)]
    kt, kg = zip(*keys)
    kdb = [20 * np.log10(max(g_, 1e-3)) for g_ in kg]          # interpolate in dB, floor -60 dB
    env = db(np.interp(np.arange(N) / SR, kt, kdb)).astype(np.float32)[:, None]
    env[np.arange(N) / SR >= TOTAL] = 0
    music = mus * env

    with_music = voice_fx + foley + sizzle + music
    no_music = voice_fx + foley + sizzle * db(8)
    json.dump(dict(keys=keys, speech=speech_spans), open(M / "check/mix_keys.json", "w"), indent=1)
    return with_music[:int(round(TOTAL * SR))], no_music[:int(round(TOTAL * SR))]


def write_wav(x, path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2",
                          "-i", "-", str(path)], stdin=subprocess.PIPE)
    p.stdin.write(x.astype(np.float32).tobytes()); p.stdin.close(); p.wait()


def loudnorm(src, dst):
    r = run(["ffmpeg", "-v", "info", "-i", str(src), "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
             "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,"
          f"alimiter=limit=0.79:level=false:attack=2:release=50")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-ar", str(SR), str(dst)])


if __name__ == "__main__":
    (M / "check").mkdir(exist_ok=True)
    tmp = M / "beat_tmp"; tmp.mkdir(exist_ok=True)
    wm, nm = build_audio()
    write_wav(wm, tmp / "mix_music.wav"); write_wav(nm, tmp / "mix_nomusic.wav")
    loudnorm(tmp / "mix_music.wav", tmp / "mix_music_ln.wav")
    loudnorm(tmp / "mix_nomusic.wav", tmp / "mix_nomusic_ln.wav")
    vid = tmp / "video.mp4"
    render_video(vid)
    for wav, name in [("mix_music_ln.wav", f"beat_cut_{VERSION}.mp4"),
                      ("mix_nomusic_ln.wav", f"beat_cut_{VERSION}_nomusic.mp4")]:
        run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(tmp / wav), "-map", "0:v", "-map", "1:a",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart",
             str(OUT / name)])
        print(OUT / name)
