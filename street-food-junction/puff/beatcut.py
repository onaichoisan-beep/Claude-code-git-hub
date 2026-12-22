#!/usr/bin/env python3
"""SFJ paneer makhani puff reel - beat cut on Nagada Sang Dhol. Every cut after the hook lands on a beat.
HLG HDR footage is tone-mapped to SDR. Usage: python3 beatcut.py [--nomusic] [--echo]
Needs: ffmpeg, numpy, scipy, opencv-python-headless(<5), librosa (beat grid, cached in beats.json)."""
import json, os, subprocess, sys
import numpy as np, cv2
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "media", "raw2")
SONG = os.path.join(HERE, "..", "media", "music", "nagada_sang_dhol.wav")
OUT = os.path.join(HERE, "..", "media", "renders")
os.makedirs(OUT, exist_ok=True)
NOMUSIC = "--nomusic" in sys.argv
NOECHO = "--echo" not in sys.argv  # voices dry by default (client removed the echo on the dosa reel)
TONEMAP = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=gbrp"
W, H, FPS, SR = 1080, 1920, 30, 48000
ORANGE = (32, 123, 244)  # BGR of #F47B20

# ---------------- beat grid ----------------
BEATS = os.path.join(HERE, "beats.json")
if not os.path.exists(BEATS):
    import librosa
    y, sr = librosa.load(SONG, sr=22050)
    _, b = librosa.beat.beat_track(y=y, sr=sr, units="time", tightness=200)
    json.dump([float(x) for x in b], open(BEATS, "w"))
beats = np.array(json.load(open(BEATS)))
half = beats   # v2: cuts on FULL beats only (half-beat cuts put later shots on the off-beat)
# v2: the song starts ON the dhol entry (29.0 s) so frame 1 already hits hard - no quiet build under the hook
SONG_START = 28.975
HOOK_H = 3                                # beats of the woman's question before the first making shot
k1 = int(np.argmin(abs(half - 32.067)))   # first cut (hook shot -> her) lands on this beat
i0 = k1 + HOOK_H
PRE = half[k1] - SONG_START               # hook shot length (~3.09 s) = VO line + small lead-in
OFFSET = SONG_START
def T(k):                                 # timeline time of beat k (k=0 -> end of hook = first cut)
    return half[i0 - HOOK_H + k] - OFFSET
D = T(HOOK_H)

# ---------------- edit ----------------
# (clip, h, src_in, kind, audio) ; sync shots play 1x, others are speed-fitted to src_out
# kind: person | food | walk | still ; audio: amb | mute | (sync handled by LINES)
SHOTS = [   # lengths in BEATS (~0.766 s); the first shot is cut to the end of the VO line (PRE s)
 ("IMG_1505", 0, (1.60,3.15), "food","mute"),     # HOOK: payoff first - slow-mo push-in on the paneer, VO 'London ma puff to...' + headline
 ("IMG_1482", 3, (4.76,None), "person","mute"),   # '...pan paneer makhani puff khadho che kyare?' + 'Not THIS one' 
 # ---- DROP ----
 ("IMG_1467", 2, (0.20,1.75), "food","amb"),      # filling sizzling (v3: 2 beats, real speed)
 ("IMG_1477", 2, (3.50,5.30), "food","mute"),     # glove places filling (landscape, cropped)
 ("IMG_1479", 1, (0.60,2.10), "food","mute"),     # rows of filled squares
 ("IMG_1480", 1, (0.00,1.50), "food","mute"),     # rows, tracking
 ("IMG_1483", 1, (0.20,1.75), "food","mute"),     # folding - close
 ("IMG_1484", 2, (0.00,0.00), "food","mute"),     # SPEED RAMP: fast fold -> slow-mo press
 ("IMG_1485", 2, (0.50,4.45), "food","mute"),     # finished triangles
 ("IMG_1489", 3, (1.95,None), "person","mute"),   # 'Ek minute, pehla stuffing to joi lyo' + onion in  [whip in]
 ("IMG_1493", 2, (0.00,0.00), "food","amb"),      # SPEED RAMP: capsicum tipped in from the box (after her line)
 ("IMG_1494", 1, (0.20,1.70), "food","amb"),      # paneer + capsicum
 ("IMG_1495", 2, (0.70,2.90), "food","amb"),      # makhani sauce in
 ("IMG_1496", 2, (0.00,0.00), "food","amb"),      # SPEED RAMP: toss
 ("IMG_1497", 1, (0.00,1.03), "food","amb"),      # done, wok on the flame
 ("IMG_1498", 1, (0.00,1.23), "food","amb"),      # garnish
 ("IMG_1502", 8, (2.05,None), "person","mute"),   # host closing line  [whip in]
 ("IMG_1502", 2, (8.18,9.46), "food","mute"),     # ...he loads the puff - v3: ends as he holds it up (client frame), gentle 0.84x
 ("IMG_1503", 1, (0.00,1.05), "food","amb"),      # stuffed puff close - v3: ends before the motion blur
 ("IMG_1504", 1, (1.05,1.55), "food","mute"),     # MATCH CUT: puff in hand -> plate - v3: slow-mo 0.65x, ends before it goes soft
 ("IMG_1507", 2, (0.45,1.78), "food","mute"),     # pull-out reveal (v3: 2 beats, ~0.87x)
 ("IMG_1505", 2, (0.00,1.55), "food","mute"),     # push-in (wide part; the close slow-mo part opens the reel)
 ("IMG_1506", 1, (0.20,1.70), "food","mute"),     # push-in
 ("IMG_1508", 3, (2.15,3.57), "food","mute"),     # pull-out to the full plate - v3: slow-mo 0.62x hero ending
 ("END",      3, (0,0),       "end","mute"),      # SFJ logo end card
]
RAMPS = {   # clip -> (beat inside the shot where the speed changes, source time at that beat, speed before, speed after)
 "IMG_1484": (1, 2.40, 2.2, 0.6),   # 60 fps: fast fold -> slow-mo
 "IMG_1493": (1, 6.00, 2.0, 1.0),   # 30 fps: fast -> real time as the capsicum drops
 "IMG_1496": (1, 1.60, 2.0, 1.0),   # 30 fps: fast -> real time on the toss
}
CROPX = {"IMG_1477": 0.25}          # landscape clip -> 9:16 window (left edge as a fraction of the width)
FRAMING = {}
LINES = [   # (clip, src_in, src_out, anchor clip, speech_on, speech_off, gain_db)
 ("IMG_1478", 0.85, 3.93, "IMG_1505", 1.20, 3.80, 0),   # VO from 1478 laid over the hook shot
 ("IMG_1482", 4.76, 7.20, "IMG_1482", 4.80, 7.10, 0),
 ("IMG_1489", 1.95, 4.35, "IMG_1489", 2.00, 4.20, 0),
 ("IMG_1502", 2.05, 7.75, "IMG_1502", 2.20, 7.60, 2),   # closing line, a touch louder
]
_names = [x[0] for x in SHOTS]
LINES = [(c, a_, b_, _names.index(an), on, off, g) for c, a_, b_, an, on, off, g in LINES]
FACES = {"IMG_1502": [(2,.28,.16),(3,.27,.16),(4,.30,.15),(5,.38,.15),(6,.35,.15),(7,.33,.12),(8.2,.35,.10)]}

# timeline positions
starts = []; k = 0
for s in SHOTS:
    starts.append(k); k += s[1]
TOTAL_H = k
tl = [(T(a), T(a + s[1])) for a, s in zip(starts, SHOTS)]
tl[0] = (0.0, T(0))
TOTAL = tl[-1][1]
print(f"drop at {D:.3f}s  total {TOTAL:.2f}s  song {OFFSET:.3f}-{OFFSET+TOTAL:.3f}")

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def beats_in(a, b):   # full-beat times (timeline) inside [a,b)
    bt = beats - OFFSET
    return [t for t in bt if a + 0.05 <= t < b - 0.05]

# ---------------- smooth zooms (no punch-ins) + transitions ----------------
def ease_io(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x) if x < 1 else 1.0
def eio(x):     x = min(max(x, 0.0), 1.0); return 0.5 - 0.5 * np.cos(np.pi * x)
def lerp(a, b, x): return a + (b - a) * x

def face_track(clip, src_t):
    pts = np.array(FACES[clip])
    return float(np.interp(src_t, pts[:, 0], pts[:, 1])), float(np.interp(src_t, pts[:, 0], pts[:, 2]))

def ease_cubic(x):
    x = min(max(x, 0.0), 1.0)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

FACE_LEVELS = [1.00, 1.18, 1.05, 1.22, 1.02, 1.16, 1.06, 1.20]
FACE_CENTRE = {"IMG_1482": (0.50, 0.38), "IMG_1489": (0.32, 0.17)}
MOVE = 0.38   # seconds per zoom move: quick enough to feel alive, slow enough to never read as a cut

def face_zoom(idx, tloc, dur):
    """zoom keeps moving in and out on every 2nd beat, each move eased over MOVE s, slow creep in between."""
    t0 = tl[idx][0]
    keys = [b - t0 for b in beats_in(t0 + 0.25, t0 + dur - 0.2)][::2]
    lv = FACE_LEVELS[idx % 2:] + FACE_LEVELS[:idx % 2]
    z = lv[0]; last = 0.0
    for i, k in enumerate(keys):
        if tloc < k: break
        a_, b_ = lv[i % len(lv)], lv[(i + 1) % len(lv)]
        z = a_ + (b_ - a_) * ease_cubic((tloc - k) / MOVE); last = k + MOVE
    return z * (1 + 0.012 * max(0.0, tloc - last))      # gentle creep so it never sits dead still

def zoom_at(idx, tloc, dur, src_t):
    """(zoom, (cx, cy) centre in source fractions, face_mode)."""
    clip = SHOTS[idx][0]
    if clip in FACE_CENTRE:
        return face_zoom(idx, tloc, dur), FACE_CENTRE[clip], True
    if clip == "IMG_1502" and SHOTS[idx][3] == "person":   # host: beat zooms, eased back as he leans in at the end
        z = face_zoom(idx, tloc, dur)
        if src_t > 6.6: z = 1 + (z - 1) * (1 - 0.85 * eio((src_t - 6.6) / 0.6))
        return z, face_track(clip, src_t), True
    if clip in FRAMING:      # static crop that lines up a match cut
        z, x0, y0 = FRAMING[clip]
        return z, (x0 + 0.5 / z, y0 + 0.5 / z), False
    return 1.0, None, False

# ---------------- hook text behind the host ----------------
HOOK_TEXT = [("PANEER MAKHANI", (255, 255, 255), 0.115), ("PUFF", (32, 123, 244), 0.30)]   # (text, BGR, cap height / frame width)
TEXT_TOP = 0.17           # top of the text block as a fraction of frame height
TEXT_IN = 0.05            # seconds into the hook when the text lands
_matte_sess = None; _text_layer = {}
def person_matte(img):
    global _matte_sess
    if _matte_sess is None:
        import onnxruntime as ort
        _matte_sess = ort.InferenceSession(os.path.join(HERE, "..", "media", "models", "modnet.onnx"), providers=["CPUExecutionProvider"])
    hh, ww = img.shape[:2]
    x = cv2.resize(img, (288, 512), interpolation=cv2.INTER_AREA)[:, :, ::-1].astype(np.float32) / 127.5 - 1
    m = _matte_sess.run(None, {"input": x.transpose(2, 0, 1)[None]})[0][0, 0]
    m = cv2.GaussianBlur(cv2.resize(m, (ww, hh), interpolation=cv2.INTER_LINEAR), (0, 0), 2)
    return np.clip(m, 0, 1)[..., None]

def text_layer(ww, hh):
    if (ww, hh) in _text_layer: return _text_layer[(ww, hh)]
    from PIL import Image, ImageDraw, ImageFont
    font_path = os.path.join(HERE, "..", "media", "brand", "Anton-Regular.ttf")
    img = Image.new("RGBA", (ww, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    y = TEXT_TOP * hh
    for txt, bgr, cap in HOOK_TEXT:
        size = int(cap * ww * 1.35); f = ImageFont.truetype(font_path, size)
        while d.textlength(txt, font=f) > 0.74 * ww: size -= 4; f = ImageFont.truetype(font_path, size)
        x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f)
        x = (ww - (x1 - x0)) / 2 - x0
        d.text((x + ww * 0.006, y - y0 + ww * 0.008), txt, font=f, fill=(0, 0, 0, 140))       # soft drop shadow
        d.text((x, y - y0), txt, font=f, fill=(bgr[2], bgr[1], bgr[0], 255))
        y += (y1 - y0) + 0.012 * hh
    arr = np.array(img).astype(np.float32) / 255.0
    lay = (arr[..., [2, 1, 0]], arr[..., 3:4])
    _text_layer[(ww, hh)] = lay
    return lay

def text_behind(img, tloc):
    """text sits on the background, the host is composited back on top of it."""
    p = eio((tloc - TEXT_IN) / 0.35)
    if p <= 0: return img
    hh, ww = img.shape[:2]
    rgb, al = text_layer(ww, hh)
    s_ = 0.88 + 0.12 * p                                          # settles into place as it fades up
    if s_ < 0.999:
        M = cv2.getRotationMatrix2D((ww / 2, TEXT_TOP * hh + 0.15 * hh), 0, s_)
        rgb = cv2.warpAffine(rgb, M, (ww, hh)); al = cv2.warpAffine(al, M, (ww, hh))[..., None]
    al = al * p
    f = img.astype(np.float32) / 255.0
    m = person_matte(img)
    bg = f * (1 - al) + rgb * al
    return (np.clip(bg * (1 - m) + f * m, 0, 1) * 255).astype(np.uint8)

# ---------------- v2 hook headline: words pop in on the half-beats (screen space, upper safe area) ----------------
HEADLINES = {0: [("HAD", 0), ("EVERY", 1), ("PUFF", 0), ("IN", 0), ("LONDON?", 0)],
             1: [("NOT", 0), ("THIS", 1), ("ONE", 0), ("\U0001F440", 2)]}
HL_TOP = 0.125; HL_LINE = [[0, 1], [2, 3, 4]], [[0, 1, 2, 3]]
_hl = {}
def _word_img(txt, style):
    from PIL import Image, ImageDraw, ImageFont
    if style == 2:     # colour emoji (Noto renders only at 109 px)
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        im = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((8, 8), txt, font=f, embedded_color=True)
        im = im.crop(im.getbbox()); h = int(0.085 * H); return np.array(im.resize((int(im.width * h / im.height), h), Image.LANCZOS))
    f = ImageFont.truetype(os.path.join(HERE, "..", "media", "brand", "Anton-Regular.ttf"), int(0.105 * H if style else 0.075 * H))
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    x0, y0, x1, y1 = d0.textbbox((0, 0), txt, font=f, stroke_width=10)
    im = Image.new("RGBA", (x1 - x0 + 20, y1 - y0 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill = (244, 123, 32, 255) if style else (255, 255, 255, 255)
    d.text((10 - x0 + 6, 10 - y0 + 8), txt, font=f, fill=(0, 0, 0, 120), stroke_width=10, stroke_fill=(0, 0, 0, 120))   # soft shadow
    d.text((10 - x0, 10 - y0), txt, font=f, fill=fill, stroke_width=7, stroke_fill=(0, 0, 0, 255))
    return np.array(im)
def _layout(idx):
    if idx in _hl: return _hl[idx]
    words = HEADLINES[idx]; imgs = [_word_img(w, st) for w, st in words]
    lines = HL_LINE[idx]; pos = [None] * len(words); y = HL_TOP * H
    for ln in lines:
        hh_ = max(imgs[i].shape[0] for i in ln); gap = 0.012 * W
        tw = sum(imgs[i].shape[1] for i in ln) + gap * (len(ln) - 1); x = (W - tw) / 2
        for i in ln:
            pos[i] = (x + imgs[i].shape[1] / 2, y + hh_ - imgs[i].shape[0] / 2 - (0.01 * H if words[i][1] == 2 else 0)); x += imgs[i].shape[1] + gap
        y += hh_ - 0.012 * H
    xs = [p[0] - im.shape[1] / 2 for p, im in zip(pos, imgs)] + [p[0] + im.shape[1] / 2 for p, im in zip(pos, imgs)]
    span = max(xs) - min(xs)
    if span > 0.84 * W:        # keep every line inside the safe width
        k = 0.84 * W / span; ty = HL_TOP * H
        imgs = [cv2.resize(im, (int(im.shape[1] * k), int(im.shape[0] * k)), interpolation=cv2.INTER_AREA) for im in imgs]
        pos = [(W / 2 + (x - W / 2) * k, ty + (y_ - ty) * k) for x, y_ in pos]
    _hl[idx] = (imgs, pos); return _hl[idx]
def headline(fr, idx, tloc):
    imgs, pos = _layout(idx)
    out = fr.astype(np.float32)
    for i, (im, (cx, cy)) in enumerate(zip(imgs, pos)):
        t_in = 0.04 + i * HALFBEAT * (0.5 if idx == 0 else 0.75)    # hook words land every quarter-beat-ish, next line every 3/8 beat
        p = (tloc - t_in) / 0.16
        if p <= 0: continue
        sc = 1.0 + 0.35 * np.exp(-6 * p) * np.cos(7 * p) if p < 1.5 else 1.0          # pop: overshoot then settle
        sc = max(sc * min(1, 0.55 + p), 0.3)
        hh_, ww_ = im.shape[:2]; nh, nw = max(2, int(hh_ * sc)), max(2, int(ww_ * sc))
        w_ = cv2.resize(im, (nw, nh), interpolation=cv2.INTER_LINEAR).astype(np.float32)
        x0, y0 = int(cx - nw / 2), int(cy - nh / 2)
        xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + nw, W), min(y0 + nh, H)
        if xb <= xa or yb <= ya: continue
        sub = w_[ya - y0:yb - y0, xa - x0:xb - x0]; al = sub[..., 3:4] / 255 * min(1, p * 2)
        out[ya:yb, xa:xb] = out[ya:yb, xa:xb] * (1 - al) + sub[..., [2, 1, 0]] * al
    return out.astype(np.uint8)
HALFBEAT = float(np.median(np.diff(beats))) / 2

# ---------------- v4 captions, styled like the reference reel ----------------
# selective 1-3 word pop-ups (not full subtitles): white Montserrat Black with soft shadow, key words as tilted
# coloured "stickers" with a thick white outline. Each pops in with a bounce, holds ~1-1.5 s, pops out.
CAPS_ON = "--nocaps" not in sys.argv
MONT = os.path.join(HERE, "..", "media", "brand", "Montserrat-Black.ttf")
STK = {"red": (229, 57, 53), "yel": (255, 196, 0), "cyan": (0, 213, 224), "org": (244, 123, 32)}   # RGB
def at(clip, src, nth=0):
    """timeline time of source time `src` inside the nth shot using `clip`."""
    ids = [i for i, x in enumerate(SHOTS) if x[0] == clip]; i = ids[nth]
    a_, b_, dur_ = src_range(i)
    return tl[i][0] + (src - a_) * dur_ / (b_ - a_) if b_ > a_ else tl[i][0]
def CAP_LIST():
    return [  # (start, end, y as fraction of H, [[(word, style), ...] per line])
     (0.05, at("IMG_1482", 4.76), 0.20, [[("Had", "w"), ("EVERY", "red")], [("puff in London?", "w")]]),
     (at("IMG_1482", 4.79), tl[1][1] - 0.05, 0.64, [[("Not", "w"), ("THIS", "yel"), ("one", "w"), ("\U0001F440", "emo")]]),
     (tl[2][0] + 0.15, tl[2][1] - 0.05, 0.42, [[("Masala", "yel")], [("filling", "w")]]),
     (tl[7][0] + 0.10, tl[8][0] - 0.05, 0.40, [[("Hand", "w")], [("folded", "org")]]),
     (at("IMG_1489", 2.00), at("IMG_1489", 2.68), 0.62, [[("Ek minute!", "w")]]),
     (at("IMG_1489", 2.70), tl[9][1] - 0.05, 0.62, [[("Pehla", "w"), ("stuffing", "yel")]]),
     (tl[11][0] + 0.05, tl[11][1] - 0.05, 0.40, [[("Paneer", "yel")]]),
     (tl[12][0] + 0.10, tl[12][1] - 0.05, 0.40, [[("Makhani", "red")], [("tadka", "w")]]),
     (at("IMG_1502", 4.56), at("IMG_1502", 5.32), 0.56, [[("Bolo kai?", "w")]]),
     (at("IMG_1502", 5.36), tl[16][1] - 0.05, 0.56, [[("Street Food", "w")], [("Junction!", "org")]]),
     (tl[19][0] + 0.05, tl[19][1] + 0.35, 0.36, [[("Ahhh", "cyan")]]),
     (tl[23][0] + 0.15, tl[23][1] - 0.05, 0.36, [[("Paneer Makhani", "w")], [("Puff", "org")]]),
    ]
_cap_img = {}
def _cap_word(txt, st):
    key = (txt, st)
    if key in _cap_img: return _cap_img[key]
    from PIL import Image, ImageDraw, ImageFont
    if st == "emo":
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        im = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((8, 8), txt, font=f, embedded_color=True)
        im = im.crop(im.getbbox()); h = int(0.062 * H)
        arr = np.array(im.resize((int(im.width * h / im.height), h), Image.LANCZOS)); _cap_img[key] = arr; return arr
    big = st != "w"
    f = ImageFont.truetype(MONT, int((0.085 if big else 0.066) * H))
    sw = 14 if big else 0
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    x0, y0, x1, y1 = d0.textbbox((0, 0), txt, font=f, stroke_width=sw + 4)
    pad = 30; im = Image.new("RGBA", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox, oy = pad - x0, pad - y0
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.text((ox + 5, oy + 9), txt, font=f, fill=(0, 0, 0, 170), stroke_width=sw + 3, stroke_fill=(0, 0, 0, 170))
    from PIL import ImageFilter
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    if big:
        d.text((ox, oy), txt, font=f, fill=STK[st] + (255,), stroke_width=sw, stroke_fill=(255, 255, 255, 255))
        im = im.rotate(-5 if hash(txt) % 2 else 5, resample=Image.BICUBIC, expand=True)
    else:
        d.text((ox, oy), txt, font=f, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(30, 30, 30, 255))
    arr = np.array(im); _cap_img[key] = arr; return arr
_caps = None
def captions(fr, tt):
    global _caps
    if _caps is None: _caps = CAP_LIST()
    out = None
    for c0, c1, yf, lines in _caps:
        if not (c0 <= tt <= c1 + 0.12): continue
        if out is None: out = fr.astype(np.float32)
        k = 0; y = yf * H; rows = []
        for ln in lines:
            ims = [_cap_word(w, st) for w, st in ln]
            rows.append((ims, ln)); 
        heights = [max(i.shape[0] for i in ims) * 0.80 for ims, _ in rows]
        y = yf * H - sum(heights) / 2
        for (ims, ln), hh_ in zip(rows, heights):
            gap = -0.01 * W
            tw = sum(i.shape[1] for i in ims) + gap * (len(ims) - 1)
            sc_fit = min(1.0, 0.9 * W / tw); x = W / 2 - tw * sc_fit / 2
            for im, (w, st) in zip(ims, ln):
                t_in = c0 + k * 0.12; k += 1
                p = (tt - t_in) / 0.18
                if p <= 0: x += (im.shape[1] + gap) * sc_fit; continue
                bounce = 1.0 + 0.30 * np.exp(-5 * p) * np.cos(8 * p) if p < 2 else 1.0
                sc = sc_fit * bounce * min(1.0, 0.4 + 0.6 * p)
                q = (tt - c1) / 0.12                       # pop out: quick shrink + fade
                alpha = min(1.0, p * 2)
                if q > 0: sc *= 1 - 0.4 * min(q, 1); alpha *= max(0.0, 1 - q)
                cx, cy = x + im.shape[1] * sc_fit / 2, y + hh_ / 2
                hh2, ww2 = max(2, int(im.shape[0] * sc)), max(2, int(im.shape[1] * sc))
                w_ = cv2.resize(im, (ww2, hh2), interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_LINEAR).astype(np.float32)
                x0, y0 = int(cx - ww2 / 2), int(cy - hh2 / 2)
                xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + ww2, W), min(y0 + hh2, H)
                if xb > xa and yb > ya:
                    sub = w_[ya - y0:yb - y0, xa - x0:xb - x0]; al = sub[..., 3:4] / 255 * alpha
                    out[ya:yb, xa:xb] = out[ya:yb, xa:xb] * (1 - al) + sub[..., [2, 1, 0]] * al
                x += (im.shape[1] + gap) * sc_fit
            y += hh_
    return fr if out is None else out.astype(np.uint8)

def transform(img, z, c, face):
    hh, ww = img.shape[:2]
    if c is None: c = (0.5, 0.5)
    cw, ch = 1 / z, 1 / z
    x0 = c[0] - cw / 2
    y0 = c[1] - (0.38 if face else 0.5) * ch          # faces sit at ~38 % height
    x0 = min(max(x0, 0), 1 - cw); y0 = min(max(y0, 0), 1 - ch)
    sx, sy = z * W / ww, z * H / hh
    M = np.float32([[sx, 0, -x0 * ww * sx], [0, sy, -y0 * hh * sy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)

# transitions, keyed by the index of the INCOMING shot. Cut point stays exactly on the beat.
TRANS = {}
def set_trans():
    names = [s[0] for s in SHOTS]
    TRANS[names.index("IMG_1502")] = "whip"     # stuffing done -> the host
set_trans()
K = 4   # frames each side of a whip / zoom-through

def whip(fr, p, direction):
    """p 0..1 strength; direction -1 = moving left (outgoing), +1 = arriving from right (incoming)."""
    shift = direction * (p ** 2) * 0.55 * W
    M = np.float32([[1, 0, shift], [0, 1, 0]])
    out = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT_101)
    k = int(6 + 150 * p)
    return cv2.blur(out, (k, 1))

def zoomblur(fr, p, sign):
    """sign +1 = outgoing (zooming into it), -1 = incoming (settling from zoomed)."""
    z0 = 1 + 0.7 * p
    acc = np.zeros(fr.shape, np.float32)
    zs = [z0 * (1 + 0.05 * i * p) for i in range(5)]
    for z in zs: acc += transform(fr, z, None, False).astype(np.float32)
    return (acc / len(zs)).astype(np.uint8)

def whip_pair(outs, ins):
    """real whip pan: outgoing slides out left while incoming slides in from the right, motion-blurred by speed."""
    n = len(outs) + len(ins); res = []
    for i in range(n):
        P = (i + 0.5) / n
        off = int(round(W * eio(P)))
        o = outs[min(i, len(outs) - 1)]; c = ins[max(i - len(outs), 0)]
        fr = np.empty_like(o)
        fr[:, :W - off] = o[:, off:]; fr[:, W - off:] = c[:, :off]
        k = 1 + int(160 * np.sin(np.pi * P))
        res.append(cv2.blur(fr, (k, 1)))
    return res

def apply_out(frames, kind):
    n = len(frames)
    for j in range(n):
        p = (j + 1) / (n + 1)
        frames[j] = whip(frames[j], p, -1) if kind == "whip" else zoomblur(frames[j], p, 1)
    return frames
def apply_in(fr, j, kind):
    p = 1 - (j + 1) / (K + 1)
    return whip(fr, p, 1) if kind == "whip" else zoomblur(fr, p, -1)

def src_range(idx):
    clip, h, (a, b), kind, _ = SHOTS[idx]
    dur = tl[idx][1] - tl[idx][0]
    if b is None: b = a + dur
    return a, b, dur

def ramp_times(idx):
    """source time for every output frame of a speed-ramped shot (smooth 0.2 s speed change on the beat)."""
    clip = SHOTS[idx][0]; k, hero, v0, v1 = RAMPS[clip]
    t0, t1 = tl[idx]; tr = T(starts[idx] + k) - t0
    n = round(t1 * FPS) - round(t0 * FPS)
    tt = np.arange(n) / FPS
    fine = np.linspace(0, n / FPS, 4000)
    v = v1 + (v0 - v1) * (1 - np.array([ease_io((x - (tr - 0.1)) / 0.2) for x in fine]))
    src = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(fine))])
    src += hero - np.interp(tr, fine, src)
    return np.interp(tt, fine, src)

def geo(clip, ww, hh):
    if clip in CROPX: return f"scale=-2:{hh}:flags=lanczos,crop={ww}:{hh}:'iw*{CROPX[clip]}':0"
    return f"scale={ww}:{hh}:flags=lanczos"

def read_remap(clip, times, big):
    """generator: one frame per requested source time, from the native 60 fps source (real slow-mo)."""
    ww, hh = (1350, 2400) if big else (W, H)
    rate = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0",
                           os.path.join(RAW, clip + ".MOV")], capture_output=True, text=True).stdout.strip().split("\n")[0].strip(",")
    num, den = rate.split("/"); fps = float(num) / float(den)
    a = max(0.0, float(times[0]) - 0.02)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{times[-1] - a + 0.1:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
                          "-vf", f"setpts=PTS-STARTPTS,{TONEMAP},{geo(clip, ww, hh)}", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    sz = ww * hh * 3; cur = None; ci = -1
    for t in times:
        want = int(round((t - a) * fps))
        while ci < want:
            buf = p.stdout.read(sz)
            if len(buf) < sz: break
            cur = np.frombuffer(buf, np.uint8).reshape(hh, ww, 3); ci += 1
        yield cur, 0
    p.stdout.close(); p.wait()

def read_frames(clip, a, b, n, big):
    """generator: n frames, speed-fitted, at 1350x2400 (headroom for zooms) or 1080x1920."""
    sp = (b - a) / (n / FPS)
    ww, hh = (1350, 2400) if big else (W, H)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a + 0.3:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
           "-vf", f"setpts=(PTS-STARTPTS)/{sp:.5f},fps={FPS},{TONEMAP},{geo(clip, ww, hh)}", "-frames:v", str(n),
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    last = None; got = 0; sz = ww * hh * 3
    while got < n:
        buf = p.stdout.read(sz)
        if len(buf) < sz: break
        last = np.frombuffer(buf, np.uint8).reshape(hh, ww, 3); got += 1
        yield last, sp
    while got < n: got += 1; yield last, sp
    p.wait()

def end_card(n):
    logo = os.path.join(HERE, "..", "media", "brand", "sfj_endcard.png")
    if os.path.exists(logo): return [cv2.resize(cv2.imread(logo), (W, H))] * n
    img = np.zeros((H, W, 3), np.uint8)
    f = cv2.FONT_HERSHEY_DUPLEX
    for txt, y, col in [("STREET FOOD", 900, (255, 255, 255)), ("JUNCTION", 1040, ORANGE)]:
        (tw, th), _ = cv2.getTextSize(txt, f, 3.2, 9)
        cv2.putText(img, txt, ((W - tw) // 2, y), f, 3.2, col, 9, cv2.LINE_AA)
    cv2.putText(img, "[placeholder - swap for SFJ logo]", (250, 1200), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (90, 90, 90), 2, cv2.LINE_AA)
    return [img] * n

# ---------------- v2 film burns (organic warm light leak that peaks on the cut and hides it) ----------------
_names2 = [x[0] for x in SHOTS]
BURNS = [tl[1][1], tl[_names2.index("IMG_1489")][0], tl[_names2.index("END")][0]]   # hook->making (old drop), into the stuffing, into the logo
BURN_PRE, BURN_POST = 0.30, 0.45
_burn_cache = {}
def _burn_field(k, t):
    """low-res animated burn intensity 0..1 for burn k at time t (s) relative to its cut."""
    rng = np.random.default_rng(11 + 7 * k)
    if k not in _burn_cache:
        _burn_cache[k] = [cv2.GaussianBlur(rng.random((96, 54)).astype(np.float32), (0, 0), s) for s in (9, 5, 3)]
    f0, f1, f2 = _burn_cache[k]
    dirx = (1, -1, 1)[k % 3]
    sh = lambda a, dx, dy: np.roll(np.roll(a, int(dy), 0), int(dx), 1)
    n = 0.55 * sh(f0, dirx * 60 * t, 25 * t) + 0.3 * sh(f1, -dirx * 90 * t, 40 * t) + 0.15 * sh(f2, dirx * 140 * t, -30 * t)
    n = (n - n.min()) / (np.ptp(n) + 1e-6)
    yy, xx = np.mgrid[0:96, 0:54] / np.array([96, 54])[:, None, None]
    side = xx if dirx > 0 else 1 - xx                         # the burn sweeps in from one edge
    env = np.exp(-((t) / (0.17 if t < 0 else 0.26)) ** 2)    # rises into the cut, decays after
    front = np.clip((side - 1 + 1.9 * (t + BURN_PRE) / (BURN_PRE + BURN_POST)) * 2.2, 0, 1)
    return np.clip(((n * 2.4 - 0.85) * (0.3 + 0.7 * front) + 0.08) * env, 0, 1)
_LUT = np.array([[0, 0, 0], [10, 10, 120], [10, 40, 210], [20, 100, 255], [60, 170, 255], [140, 215, 255]], np.float32)   # BGR: deep red -> orange -> amber, never pure white
def film_burn(fr, tt):
    for k, c in enumerate(BURNS):
        dt = tt - c
        if -BURN_PRE <= dt <= BURN_POST:
            v = cv2.resize(cv2.GaussianBlur(_burn_field(k, dt), (0, 0), 2.5), (W, H), interpolation=cv2.INTER_CUBIC)
            v = cv2.GaussianBlur(v, (0, 0), 12)                    # soft organic edges, no blocks
            idx = np.clip(v * (len(_LUT) - 1), 0, len(_LUT) - 1.001); i0_ = idx.astype(int); w_ = (idx - i0_)[..., None]
            col = (_LUT[i0_] * (1 - w_) + _LUT[i0_ + 1] * w_) / 255
            f = fr.astype(np.float32) / 255
            f = 1 - (1 - f) * (1 - col * 0.95)                 # screen blend
            f = f * (1 + 0.10 * v[..., None])                  # slight exposure lift where it burns
            g = np.random.default_rng(int(tt * 1000)).normal(0, 0.025 * float(v.mean() * 3 + 0.2), (H // 2, W // 2)).astype(np.float32)
            f += cv2.resize(g, (W, H))[..., None]              # film grain while burning
            return (np.clip(f, 0, 1) * 255).astype(np.uint8)
    return fr

# ---------------- video ----------------
name = "SFJ_puff_beatcut_v4" + ("" if NOECHO else "_echo") + ("_nomusic" if NOMUSIC else "")
vtmp = os.path.join(OUT, "tmp_" + name + "_video.mp4")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", vtmp], stdin=subprocess.PIPE)
FRAME = [0]
def put(fr):
    fr = film_burn(fr, FRAME[0] / FPS)
    if CAPS_ON: fr = captions(fr, FRAME[0] / FPS)
    FRAME[0] += 1
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
held = []          # last K frames of the previous shot, held back in case the next cut has a transition
report = []
for idx, s_ in enumerate(SHOTS):
    clip, h, _, kind, _ = s_
    t0, t1 = tl[idx]
    f0, f1 = round(t0 * FPS), round(t1 * FPS); n = f1 - f0
    tr = TRANS.get(idx)
    if tr == "zoomthru": held = apply_out(held, tr)
    whip_outs = held if tr == "whip" else None
    if tr != "whip":
        for fr in held: put(fr)
    held = []; whip_ins = []
    if clip == "END":
        logo = end_card(1)[0]; a = b = sp = 0
        gen = ((logo, 0) for _ in range(n))
    else:
        big = True
        if clip in RAMPS:
            rt = ramp_times(idx); a, b = float(rt[0]), float(rt[-1]); dur = t1 - t0
            gen = read_remap(clip, rt, big)
        else:
            a, b, dur = src_range(idx)
            gen = read_frames(clip, a, b, n, big)
    out = []
    for j, (fr, sp) in enumerate(gen):
        tloc = j / FPS
        if clip == "END":                                 # soft logo reveal: fade up from black + gentle settle
            q = eio(tloc / 0.45)
            fr = transform(fr, lerp(1.10, 1.0, eio(tloc / 0.8)), None, False)
            fr = (fr.astype(np.float32) * q).astype(np.uint8)
        else:
            z, c, face = zoom_at(idx, tloc, t1 - t0, (rt[j] if clip in RAMPS else a + tloc * sp))
            fr = transform(fr, z, c, face)
            if tr == "zoomthru" and j < K: fr = apply_in(fr, j, tr)
            if tr == "whip" and j < K:
                whip_ins.append(fr)
                if j == K - 1:
                    for g in whip_pair(whip_outs, whip_ins): put(g)
                continue
        if j >= n - K and idx + 1 < len(SHOTS): held.append(fr)
        else: put(fr)
    report.append(f"{idx:02d} {t0:6.2f}-{t1:6.2f} ({h}b) {clip} src {a:.2f}-{b:.2f} speed {sp:.2f}x {kind} {tr or ''}")
for fr in held: put(fr)
enc.stdin.close(); enc.wait()
print("\n".join(report))

# ---------------- audio ----------------
N = int(round(TOTAL * SR)) + SR
def load(clip, a, b, speed=1.0):
    af = f"atempo={speed:.5f}," if abs(speed - 1) > 1e-3 else ""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
                          "-af", af + "aresample=48000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def fade(x, ms=12):
    k = min(len(x) // 2, int(SR * ms / 1000)); r = np.linspace(0, 1, k)
    x[:k] *= r; x[-k:] *= r[::-1]; return x
def rms_db(x):
    env = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, "same")) + 1e-9
    db = 20 * np.log10(env); thr = np.percentile(db, 95) - 15
    return 20 * np.log10(np.sqrt(np.mean(x[db > thr] ** 2)) + 1e-9)

voice = np.zeros(N, np.float32); amb = np.zeros(N, np.float32)
hp = butter(2, 90, "highpass", fs=SR, output="sos")
bp = butter(2, [300, 3000], "bandpass", fs=SR, output="sos")
speech = []
for clip, a, b, si, on, off, gdb in LINES:
    x = sosfilt(hp, load(clip, a, b)).astype(np.float32)
    x *= 10 ** ((-14 - rms_db(x) + gdb) / 20)                       # level-match every line, final +3 dB
    x = fade(x, 8 if a > 0 else 2)
    st = int(round(tl[si][0] * SR))
    voice[st:st + len(x)] += x
    e = sosfilt(bp, x).astype(np.float32) * 10 ** (-14 / 20)         # ONE clean repeat, 350 ms, -14 dB, lows/highs cut
    d = st + int(0.35 * SR)
    if not NOECHO: voice[d:d + len(e)] += e[:max(0, N - d)]
    speech.append((tl[si][0] + on - a, tl[si][0] + off - a))
for idx, s in enumerate(SHOTS):
    if s[4] != "amb": continue
    if s[0] in RAMPS:   # sizzle under a speed ramp: take the same source span at its average speed
        rt = ramp_times(idx); a, b = float(rt[0]), float(rt[-1]) + 1 / FPS; dur = tl[idx][1] - tl[idx][0]
    else:
        a, b, dur = src_range(idx)
    x = sosfilt(hp, load(s[0], a, b, (b - a) / dur)).astype(np.float32)
    x *= min(10 ** ((-31 - rms_db(x)) / 20), 4.0)                    # faint natural sizzle
    x = fade(x, 15); st = int(round(tl[idx][0] * SR)); amb[st:st + len(x)] += x

# music gain envelope: duck under every line, fast back up, gradual 1 s fade before the final line
t = np.arange(N) / SR
duck, base = 10 ** (-17 / 20), 1.0      # v2: music louder overall, ducks a bit deeper so lines stay clear
pts = [(0, duck * 0.0), (0.35, duck)]   # start under the hook line, fade-in
env_t, env_v = [], []
g = np.full(N, base, np.float32)
def ramp(x): x = np.clip(x, 0, 1); return 0.5 - 0.5 * np.cos(np.pi * x)   # smooth S-curve
for i, (s0, s1) in enumerate(speech):
    att = 1.0 if i == len(speech) - 1 else 0.6                        # music fades down over 0.6 s before each line
    if i == 0: att = 0.3                                              # hook: the dhol hits full on frame 1, then glides under the VO
    duck = 10 ** ((-12 if i == 0 else -19) / 20)
    rel = 0.6                                                         # and fades back up over 0.6 s after it
    s1e = s1                                                          # music starts rising the moment the line ends
    m = np.ones(N, np.float32)
    r1 = (t >= s0 - att) & (t < s0); m[r1] = 1 - (1 - duck) * ramp((t[r1] - (s0 - att)) / att)
    m[(t >= s0) & (t < s1e)] = duck
    r2 = (t >= s1e) & (t < s1e + rel); m[r2] = duck + (1 - duck) * ramp((t[r2] - s1e) / rel)
    g = np.minimum(g, m)
g[t < 0.02] *= t[t < 0.02] / 0.02                                   # no fade-in: hit on frame 1
FO = TOTAL - tl[-1][0]                                               # fade-out across the whole logo card
fo = (t > TOTAL - FO); g[fo] *= ramp((TOTAL - t[fo]) / FO)
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{OFFSET:.4f}", "-t", f"{TOTAL + 1:.3f}", "-i", SONG, "-ac", "2", "-ar", str(SR),
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
mus = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N].copy()
mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus *= (10 ** (3 / 20)) * g[:, None]
# film-burn SFX: whoosh swelling into the cut + soft low thump + film crackle tail; a lighter whoosh on the whip
def sfx_burn(seed, dur_pre=0.45, dur_post=0.7, gain=1.0):
    r = np.random.default_rng(seed); n1, n2 = int(dur_pre * SR), int(dur_post * SR)
    tt = np.arange(n1 + n2) / SR - dur_pre
    noise = r.normal(0, 1, n1 + n2).astype(np.float32)
    out = np.zeros(n1 + n2, np.float32)
    for k, (lo, hi) in enumerate([(300, 900), (900, 2200), (2200, 5000)]):   # rising sweep = 3 bands faded in sequence
        band = sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), noise).astype(np.float32)
        out += band * np.exp(-((tt + 0.18 - 0.09 * k) / 0.16) ** 2)
    out *= np.where(tt < 0, 1.0, np.exp(-tt / 0.18))
    thump = np.sin(2 * np.pi * (55 + 40 * np.exp(-np.maximum(tt, 0) * 25)) * np.maximum(tt, 0)) * np.exp(-np.maximum(tt, 0) / 0.18) * (tt >= 0)
    out = out / (np.abs(out).max() + 1e-9) * 0.5 + 0.55 * thump
    crk = np.zeros_like(out); idx = r.integers(n1, n1 + n2, 70); crk[idx] = r.uniform(-1, 1, 70)
    crk = sosfilt(butter(2, 1500, "highpass", fs=SR, output="sos"), crk).astype(np.float32) * np.exp(-np.maximum(tt, 0) / 0.35) * 2.5
    out = (out + crk) * gain
    return out.astype(np.float32), n1
sfx = np.zeros(N, np.float32)
def place(x, n1, at, db):
    st = int(round(at * SR)) - n1
    a = max(0, -st); e = min(len(x), N - st)
    if e > a: sfx[st + a:st + e] += x[a:e] * 10 ** (db / 20)
for k, c in enumerate(BURNS): x, n1 = sfx_burn(5 + k); place(x, n1, c, -15)
for idx, kind in TRANS.items():
    if kind == "whip": x, n1 = sfx_burn(40 + idx, 0.3, 0.25); place(x, n1, tl[idx][0], -21)
mix = np.stack([voice + amb + sfx] * 2, 1)
if not NOMUSIC: mix = mix + mus
mix = mix[:int(TOTAL * SR)]
atmp = os.path.join(OUT, "tmp_" + name + ".wav")
import wave
pk = np.abs(mix).max()
if pk > 0.98: mix *= 0.98 / pk                                      # headroom before loudnorm, never clip
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
with wave.open(atmp, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
# two-pass loudnorm to -14 LUFS
st = subprocess.run(["ffmpeg", "-hide_banner", "-i", atmp, "-af", "loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
js = json.loads(st[st.rfind("{"):st.rfind("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
      f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
final = os.path.join(OUT, name + ".mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vtmp, "-i", atmp, "-af", ln + ",aresample=48000", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", final], check=True)
os.remove(vtmp); os.remove(atmp)
json.dump({"drop": D, "total": TOTAL, "song_offset": OFFSET, "shots": report, "speech": speech},
          open(os.path.join(OUT, name + "_timeline.json"), "w"), indent=1)
print("DONE", final)
