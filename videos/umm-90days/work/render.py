"""Frame renderer for the UMM 90 Days reel. Usage:
  python3 render.py full            -> renders/video_silent.mp4
  python3 render.py stills t1 t2 .. -> stills/still_<t>.png (+ stills/boxes.json with graphic boxes)"""
import sys, json, math, subprocess, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

P = json.load(open("plan.json"))
FPS, DUR = P["fps"], P["duration"]
W, H = 1080, 1920
SRC = "../media/aroll_dl/A roll/roughcut.mp4"
SW, SH = 1440, 2560                      # decode size for the 4K A-roll (enough for a 130% crop)
CARD = (42, 303, 996, 1314); CARD_R = 34
YEL, TEAL, WHITE = (255, 211, 107), (46, 230, 197), (255, 255, 255)
FONT = "fonts/Poppins-ExtraBold.ttf"; FONT_SB = "fonts/Poppins-SemiBold.ttf"

def font(sz, f=FONT): return ImageFont.truetype(f, sz, layout_engine=ImageFont.Layout.RAQM)
def ease_out(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def ease_io(x): x = min(max(x, 0), 1); return 3 * x * x - 2 * x * x * x

# ---------------- sprite helpers ----------------
def text_sprite(txt, sz, color, glow=None, f=FONT, pad=40, shadow=True):
    fn = font(sz, f); l, t, r, b = fn.getbbox(txt)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    base = Image.new("RGBA", (w, h)); ImageDraw.Draw(base).text((pad - l, pad - t), txt, font=fn, fill=color + (255,))
    out = Image.new("RGBA", (w, h))
    if shadow:
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sh.putalpha(base.getchannel("A").point(lambda v: v * 0.55))
        out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(6)))
    if glow:
        for rad, k in ((16, 0.55), (5, 0.45)):
            gl = Image.new("RGBA", (w, h), glow + (0,)); gl.putalpha(base.getchannel("A").filter(ImageFilter.GaussianBlur(rad)).point(lambda v: min(255, v * k)))
            out = Image.alpha_composite(out, gl)
    return Image.alpha_composite(out, base)

def panel(w, h, r=24, fill=(12, 12, 14, 170), border=None, bw=3, glow=None):
    pad = 30; im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad))
    if glow:
        g = Image.new("RGBA", im.size); ImageDraw.Draw(g).rounded_rectangle((pad, pad, pad + w, pad + h), r, outline=glow + (200,), width=8)
        im = Image.alpha_composite(im, g.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((pad, pad, pad + w, pad + h), r, fill=fill)
    if border: d.rounded_rectangle((pad, pad, pad + w, pad + h), r, outline=border + (255,), width=bw)
    return im, pad

def paste(dst, spr, x, y):           # PIL paste with alpha
    dst.alpha_composite(spr, (int(x), int(y)))

def to_np(im): return np.array(im, dtype=np.uint8)

def blend(frame, spr, x, y, alpha=1.0, scale=1.0):
    """alpha-composite RGBA numpy sprite whose top-left is (x,y) at scale 1; scale about its centre."""
    if alpha <= 0.003: return None
    h, w = spr.shape[:2]
    if abs(scale - 1) > 1e-3:
        nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
        spr2 = cv2.resize(spr, (nw, nh), interpolation=cv2.INTER_LINEAR)
        x, y = x + (w - nw) / 2, y + (h - nh) / 2; spr, w, h = spr2, nw, nh
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return None
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = s[..., 3:4] / 255.0 * alpha
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (roi * (1 - a) + s[..., :3] * a).astype(np.uint8)
    ys, xs = np.nonzero(s[..., 3] * alpha > 25)
    return None if len(xs) == 0 else [x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()), y0 + int(ys.max())]

def rounded_mask(w, h, r):
    m = np.zeros((h, w), np.uint8); r = int(max(0, r))
    if r == 0: m[:] = 255; return m
    cv2.rectangle(m, (r, 0), (w - r - 1, h - 1), 255, -1); cv2.rectangle(m, (0, r), (w - 1, h - r - 1), 255, -1)
    for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m

def cover(img, w, h, focus=(0.5, 0.5), zoom=1.0):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih) * zoom
    cw, ch = w / s, h / s
    x0 = min(max(focus[0] * iw - cw / 2, 0), iw - cw); y0 = min(max(focus[1] * ih - ch / 2, 0), ih - ch)
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)

# ---------------- build sprites ----------------
def product_tile(path, focus, z):
    im = to_np(Image.open(path).convert("RGB")); tw, th = 184, 226
    t = cover(im, tw, th, focus, z); m = rounded_mask(tw, th, 18)
    pad = 24; out = Image.new("RGBA", (tw + 2 * pad, th + 2 * pad))
    g = Image.new("RGBA", out.size); ImageDraw.Draw(g).rounded_rectangle((pad - 2, pad - 2, pad + tw + 1, pad + th + 1), 20, outline=YEL + (230,), width=7)
    out = Image.alpha_composite(out, g.filter(ImageFilter.GaussianBlur(9)))
    tile = Image.fromarray(np.dstack([t, m])); out.alpha_composite(tile, (pad, pad))
    ImageDraw.Draw(out).rounded_rectangle((pad - 2, pad - 2, pad + tw + 1, pad + th + 1), 20, outline=YEL + (255,), width=3)
    return to_np(out)

def label_pill(txt):
    tx = text_sprite(txt, 24, WHITE, shadow=False, pad=0); w = tx.width + 56; h = 42
    im, pad = panel(w, h, 21, fill=(12, 12, 14, 200))
    d = ImageDraw.Draw(im); d.ellipse((pad + 16, pad + 15, pad + 28, pad + 27), fill=YEL + (255,))
    im.alpha_composite(tx, (pad + 38, pad + (h - tx.height) // 2 - 2)); return to_np(im)

def path_sprite(n_on):
    im = Image.new("RGBA", (W, 303)); d = ImageDraw.Draw(im)
    xs = [150, 410, 670, 930]; cy = 118; names = ["China", "Supplier", "Factory", "Amazon"]
    glow = Image.new("RGBA", im.size); gd = ImageDraw.Draw(glow)
    for i in range(3):
        on = i + 1 < n_on
        col = YEL + (255,) if on else (255, 255, 255, 80)
        d.line((xs[i] + 36, cy, xs[i + 1] - 36, cy), fill=col, width=5)
        if on: gd.line((xs[i] + 36, cy, xs[i + 1] - 36, cy), fill=YEL + (220,), width=12)
    for i, x in enumerate(xs):
        on = i < n_on
        if on: gd.ellipse((x - 36, cy - 36, x + 36, cy + 36), fill=YEL + (230,))
    im = Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(12)), im); d = ImageDraw.Draw(im)
    for i, x in enumerate(xs):
        on = i < n_on
        if on: d.ellipse((x - 30, cy - 30, x + 30, cy + 30), fill=YEL + (255,))
        else: d.ellipse((x - 30, cy - 30, x + 30, cy + 30), fill=(12, 12, 14, 200), outline=(255, 255, 255, 110), width=4)
        n = font(30).getbbox(str(i + 1)); d.text((x - (n[2] + n[0]) / 2, cy - (n[3] + n[1]) / 2), str(i + 1), font=font(30), fill=(17, 17, 17, 255) if on else (255, 255, 255, 140))
        lb = font(30).getbbox(names[i]); d.text((x - (lb[2] + lb[0]) / 2, cy + 46), names[i], font=font(30), fill=(255, 255, 255, 255 if on else 115))
    return to_np(im)

def stack_v(parts, gap=0, align="left"):
    w = max(p.width for p in parts); h = sum(p.height for p in parts) + gap * (len(parts) - 1)
    im = Image.new("RGBA", (w, h)); y = 0
    for p in parts:
        x = 0 if align == "left" else (w - p.width) // 2
        im.alpha_composite(p, (x, y)); y += p.height + gap
    return im

def boxed(inner, pw=None, ph=None, ipad=(30, 22), **kw):
    w = pw or inner.width + 2 * ipad[0]; h = ph or inner.height + 2 * ipad[1]
    im, pad = panel(w, h, **kw); im.alpha_composite(inner, (pad + (w - inner.width) // 2, pad + (h - inner.height) // 2)); return im

def build():
    S = {}
    S["soap"] = product_tile("../media/aroll_dl/Brolls/IMG-20261213-WA0014.jpg", (0.36, 0.72), 1.9)
    S["tooth"] = product_tile("../media/aroll_dl/Brolls/IMG-20261213-WA0013.jpg", (0.37, 0.72), 1.7)
    S["label"] = label_pill("UMM Lifestyle")
    S["how"] = to_np(text_sprite("HOW?", 150, YEL, glow=YEL))
    S["path"] = [path_sprite(k) for k in range(5)]
    ex = stack_v([text_sprite("Not just ideas.", 46, WHITE, pad=6), text_sprite("Execution.", 70, YEL, glow=YEL, pad=6)], gap=-4)
    S["execution"] = to_np(boxed(ex, ipad=(28, 18)))
    S["problems"] = []
    for txt in ["No access", "No ideas", "Don't know where to start"]:
        t = text_sprite(txt, 36 if len(txt) < 14 else 31, WHITE, pad=4)
        im, pad = panel(470, 92, 20)
        d = ImageDraw.Draw(im); d.rounded_rectangle((pad + 18, pad + 22, pad + 26, pad + 70), 4, fill=TEAL + (255,))
        im.alpha_composite(t, (pad + 46, pad + (92 - t.height) // 2)); S["problems"].append(to_np(im))
    S["title90"] = to_np(stack_v([text_sprite("90 DAYS", 128, YEL, glow=YEL, pad=8), text_sprite("M E N T O R S H I P", 44, WHITE, pad=8)], gap=-2, align="center"))
    c1 = stack_v([text_sprite("One-off", 46, WHITE, pad=4), text_sprite("Consultation", 36, (220, 220, 220), f=FONT_SB, pad=4)], gap=0)
    c2 = stack_v([text_sprite("90-Day Guided", 46, YEL, glow=YEL, pad=4), text_sprite("Mentorship", 36, WHITE, f=FONT_SB, pad=4)], gap=0)
    S["cmp1"] = to_np(boxed(c1, pw=484, ph=170, border=(255, 255, 255), bw=2))
    S["cmp2"] = to_np(boxed(c2, pw=484, ph=170, border=YEL, bw=3, glow=YEL))
    items = ["Weekly calls", "Roadmap", "Supplier connect", "Marketing", "Budgeting", "Pricing", "Doorstep delivery", "Brand launch"]
    S["ck_items"] = items
    ckw, rowh, top = 460, 54, 78; ckh = top + rowh * len(items) + 14
    base, pad = panel(ckw, ckh, 24); d = ImageDraw.Draw(base)
    ttl = text_sprite("90-DAY PLAN", 34, YEL, glow=YEL, pad=6); base.alpha_composite(ttl, (pad + 24, pad + 14))
    for i, it in enumerate(items):
        y = pad + top + i * rowh; d.rounded_rectangle((pad + 26, y + 10, pad + 58, y + 42), 8, outline=(255, 255, 255, 120), width=3)
        d.text((pad + 76, y + 6), it, font=font(31), fill=(255, 255, 255, 105))
    S["ck_base"], S["ck_pad"], S["ck_geom"] = to_np(base), pad, (top, rowh)
    rows = []
    for it in items:
        r = Image.new("RGBA", (ckw, rowh)); dr = ImageDraw.Draw(r)
        dr.rounded_rectangle((26, 10, 58, 42), 8, fill=TEAL + (255,)); dr.line((33, 26, 40, 34, 52, 17), fill=(10, 30, 26, 255), width=5, joint="curve")
        dr.text((76, 6), it, font=font(31), fill=WHITE + (255,)); rows.append(to_np(r))
    S["ck_rows"] = rows
    S["ck_check"] = None
    pw_, ph_ = 900, 150; pb, ppad = panel(pw_, ph_, 26); d = ImageDraw.Draw(pb)
    d.text((ppad + 34, ppad + 18), "Day 0", font=font(34), fill=WHITE + (255,))
    t90 = font(34).getbbox("Day 90"); d.text((ppad + pw_ - 34 - t90[2], ppad + 18), "Day 90", font=font(34), fill=YEL + (255,))
    d.rounded_rectangle((ppad + 34, ppad + 88, ppad + pw_ - 34, ppad + 116), 14, fill=(255, 255, 255, 50))
    S["prog_base"], S["prog_geom"] = to_np(pb), (ppad + 34, ppad + 88, pw_ - 68, 28, ppad)
    bt = text_sprite("APPLY NOW", 58, (17, 17, 17), shadow=False, pad=0)
    bw_, bh_ = bt.width + 110, 124; bimg, bpad = panel(bw_, bh_, 62, fill=YEL + (255,), glow=YEL)
    bimg.alpha_composite(bt, (bpad + (bw_ - bt.width) // 2, bpad + (bh_ - bt.height) // 2 - 4)); S["apply"] = to_np(bimg)
    ar = Image.new("RGBA", (120, 90)); da = ImageDraw.Draw(ar); da.line((20, 20, 60, 62, 100, 20), fill=YEL + (255,), width=14, joint="curve")
    gl = ar.filter(ImageFilter.GaussianBlur(8)); S["arrow"] = to_np(Image.alpha_composite(gl, ar))
    S["ideas"] = to_np(boxed(stack_v([text_sprite("Ideas", 124, YEL, glow=YEL, pad=6), text_sprite("दिमाग में नहीं रखना", 72, WHITE, pad=6)], gap=-10, align="center"), ipad=(34, 14), r=30, fill=(10, 10, 12, 190)))
    return S

def gap_slate(w, h, label, dur):
    im = Image.new("RGB", (w, h), (22, 22, 26)); d = ImageDraw.Draw(im)
    for k in range(-h, w, 46): d.line((k, 0, k + h, h), fill=(30, 30, 36), width=14)
    dash = 28
    for x in range(30, w - 30, dash * 2): d.line((x, 30, min(x + dash, w - 30), 30), fill=YEL, width=5); d.line((x, h - 30, min(x + dash, w - 30), h - 30), fill=YEL, width=5)
    for y in range(30, h - 30, dash * 2): d.line((30, y, 30, min(y + dash, h - 30)), fill=YEL, width=5); d.line((w - 30, y, w - 30, min(y + dash, h - 30)), fill=YEL, width=5)
    im = im.convert("RGBA")
    blk = stack_v([text_sprite("GAP", 120, YEL, glow=YEL, pad=8), text_sprite("B-ROLL MISSING", 40, WHITE, pad=8),
                   text_sprite(label, 36 if len(label) < 22 else 30, (210, 210, 210), f=FONT_SB, pad=8), text_sprite(f"{dur:.1f}s", 34, TEAL, pad=8)], gap=4, align="center")
    im.alpha_composite(blk, ((w - blk.width) // 2, (h - blk.height) // 2)); return np.array(im.convert("RGB"))

# ---------------- A-roll reader ----------------
class Reader:
    def __init__(self): self.p = None; self.idx = -1; self.frame = None
    def start(self, t0):
        if self.p: self.p.kill()
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", SRC, "-vf", f"fps={FPS},scale={SW}:{SH}:flags=lanczos",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=SW * SH * 3 * 2)
        self.idx = int(round(t0 * FPS)) - 1; self.frame = None
    def get(self, i):
        if self.p is None or i < self.idx or i > self.idx + 90: self.start(max(0, i / FPS))
        while self.idx < i:
            b = self.p.stdout.read(SW * SH * 3)
            if len(b) < SW * SH * 3: break
            self.frame = np.frombuffer(b, np.uint8).reshape(SH, SW, 3); self.idx += 1
        return self.frame

def src_index(t):
    for c, p in zip(P["src_cuts"], P["pic_cuts"]):
        if p > c and c <= t < p: return int(round(c * FPS)) - 1        # hold outgoing frame
        if p < c and p <= t < c: return int(round(c * FPS))            # show incoming frame early
    return int(round(t * FPS))

def face_at(t):
    for a, b, fx, fy, fh in P["face_seg"]:
        if a <= t < b: return fx, fy, fh
    return P["face_seg"][-1][2:5]

def zoom_at(t):
    for a, b, z0, z1, kind in P["zoom"]:
        if a <= t < b:
            x = (t - a) / max(b - a, 1e-6)
            return z0 + (z1 - z0) * (x if kind == "linear" else ease_io(x) if kind == "ease" else 0)
    return 1.0

def rect_at(t):
    """output rect (x,y,w,h,r) of the A-roll layer and a 0..1 'cardness'."""
    fr = P["framing"]; sw = fr["switch"]; n = fr["switch_frames"] / FPS
    ri, ro = fr["card_return"]; m = fr["card_return_frames"] / FPS
    if t < sw: k = 1.0
    elif t < sw + n: k = 1 - ease_io((t - sw) / n)
    elif ri <= t < ri + m: k = ease_io((t - ri) / m)
    elif ri + m <= t < ro: k = 1.0
    elif ro <= t < ro + m: k = 1 - ease_io((t - ro) / m)
    else: k = 0.0
    x, y, w, h = [a * k + b * (1 - k) for a, b in zip(CARD, (0, 0, W, H))]
    return int(round(x)), int(round(y)), int(round(w)), int(round(h)), CARD_R * k, k

def aroll_layer(frame, w, h, z, face):
    fx, fy, _ = face; s0 = max(w / SW, h / SH); s = s0 * z
    cw, ch = w / s, h / s
    x0 = min(max(fx * SW - cw / 2, 0), SW - cw)
    y0 = min(max(fy * SH - 0.36 * ch, 0), SH - ch)
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    return cv2.warpAffine(frame, M, (w, h), flags=cv2.INTER_AREA)

# ---------------- B-roll cache ----------------
_cache = {}
def broll_frame(b, t, w, h):
    key = id(b)
    if b["kind"] == "gap":
        k = (key, w, h)
        if k not in _cache: _cache[k] = gap_slate(w, h, b["label"], b["t1"] - b["t0"])
        return _cache[k]
    if b["kind"] == "image":
        if key not in _cache:
            from PIL import Image as I
            _cache[key] = np.array(I.open(b["src"]).convert("RGB"))
        x = (t - b["t0"]) / max(b["t1"] - b["t0"], 1e-6)
        return cover(_cache[key], w, h, tuple(b["focus"]), 1.0 + 0.08 * x if b.get("kb") else 1.0)
    if key not in _cache:
        dur = b["t1"] - b["t0"] + 0.2
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{b['ss']}", "-i", b["src"], "-t", f"{dur:.3f}", "-vf", f"fps={FPS},scale=720:-2",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
        pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation", "-of", "json", b["src"]], capture_output=True, text=True)
        st = json.loads(pr.stdout)["streams"][0]; sw_, sh_ = st["width"], st["height"]
        rot = abs(int((st.get("side_data_list") or [{}])[0].get("rotation", 0) or 0))
        if rot in (90, 270): sw_, sh_ = sh_, sw_
        fh = int(round(720 * sh_ / sw_ / 2) * 2); n = len(r.stdout) // (720 * fh * 3)
        _cache[key] = np.frombuffer(r.stdout[:n * 720 * fh * 3], np.uint8).reshape(n, fh, 720, 3)
    fr = _cache[key]; i = min(int((t - b["t0"]) * FPS), len(fr) - 1)
    return cover(fr[i], w, h, tuple(b["focus"]))

def active_broll(t, place):
    for b in P["broll"]:
        if b["place"] == place and b["t0"] <= t < b["t1"]: return b
    return None

# ---------------- graphics ----------------
def anim(t, t0, t1, fin=7, fout=5):
    if t < t0 or t >= t1: return 0.0, 0.86
    a = ease_out((t - t0) * FPS / fin); sc = 0.86 + 0.14 * a
    if t > t1 - fout / FPS: a *= max(0.0, (t1 - t) * FPS / fout)
    return a, sc

def G(name):
    for g in P["graphics"]:
        if g["name"] == name: return g

def draw_graphics(f, t, S, cardk):
    boxes = []
    def B(r, name):
        if r: boxes.append([name] + r)
    top_ok = cardk > 0.98                      # TOP area only exists in card layout
    # products + label (TOP)
    for b in P["broll"]:
        if b["place"] == "TOP" and b["t0"] <= t < b["t1"] and top_ok:
            a, sc = anim(t, b["t0"], b["t1"]); spr = S[b["label"]]
            B(blend(f, spr, (W - spr.shape[1]) / 2, -6, a, sc), "product")
    g = G("label_umm"); a, sc = anim(t, g["t0"] + 4 / FPS, g["t1"])
    if a and top_ok: B(blend(f, S["label"], (W - S["label"].shape[1]) / 2, 232, a, sc), "label")
    g = G("how"); a, sc = anim(t, g["t0"], g["t1"])
    if a and top_ok: B(blend(f, S["how"], (W - S["how"].shape[1]) / 2, 152 - S["how"].shape[0] / 2, a, sc), "how")
    g = G("path"); a, _ = anim(t, g["t0"], g["t1"])
    if a and cardk > 0.5:
        n = sum(1 for s in g["steps"] if t >= s); blend(f, S["path"][n], 0, 0, a * (cardk - 0.5) * 2)
        if n and n <= 4:                       # pulse ring on the newest node
            k = (t - g["steps"][n - 1]) * FPS
            if k < 10: cx = [150, 410, 670, 930][n - 1]; rr = int(30 + k * 3); cv2.circle(f, (cx, 118), rr, YEL, 3, cv2.LINE_AA)
        boxes.append(["path", 100, 70, 980, 220])
    g = G("execution"); a, sc = anim(t, g["t0"], g["t1"])
    if a: B(blend(f, S["execution"], 6, 210, a, sc), "execution")
    g = G("problems")
    for i, st in enumerate(g["steps"]):
        a, _ = anim(t, st, g["t1"])
        if a: B(blend(f, S["problems"][i], 6 - 40 * (1 - ease_out((t - st) * FPS / 7)), 210 + i * 112, a), "problem")
    g = G("title90"); a, sc = anim(t, g["t0"], g["t1"] + 2 / FPS)
    if a and cardk > 0.3:
        spr = S["title90"]; B(blend(f, spr, (W - spr.shape[1]) / 2, 150 - spr.shape[0] / 2, a * min(1, cardk * 1.4), sc), "title90")
    g = G("compare")
    for i, st in enumerate(g["steps"]):
        a, sc = anim(t, st, g["t1"]); spr = S["cmp1" if i == 0 else "cmp2"]
        if a: B(blend(f, spr, 6 + i * 510, 120, a, sc), "compare")
    g = G("checklist"); a, sc = anim(t, g["t0"], g["t1"])
    if a:
        x0, y0 = 6, 150; B(blend(f, S["ck_base"], x0, y0, a, sc), "checklist")
        top, rowh = S["ck_geom"]; pad = S["ck_pad"]
        for i, st in enumerate(g["steps"]):
            if t >= st:
                k = ease_out((t - st) * FPS / 6); blend(f, S["ck_rows"][i], x0 + pad, y0 + pad + top + i * rowh, a * k, 1.0)
    g = G("progress"); a, sc = anim(t, g["t0"], g["t1"])
    if a:
        x0, y0 = (W - S["prog_base"].shape[1]) / 2, 1480; B(blend(f, S["prog_base"], x0, y0, a, sc), "progress")
        bx, by, bw, bh, _ = S["prog_geom"]; k = ease_io((t - g["fill"][0]) / (g["fill"][1] - g["fill"][0]))
        fw = int(bw * k * min(1, a * 1.5))
        if fw > 2 and a > 0.5:
            ov = f.copy(); cv2.rectangle(ov, (int(x0 + bx), int(y0 + by)), (int(x0 + bx + fw), int(y0 + by + bh)), YEL, -1)
            f[:] = cv2.addWeighted(ov, a, f, 1 - a, 0)
    g = G("apply"); a, sc = anim(t, g["t0"], g["t1"])
    if a:
        beat = 60 / 89.1; pulse = 1 + 0.035 * (0.5 + 0.5 * math.cos(2 * math.pi * (t - g["t0"]) / beat))
        spr = S["apply"]; B(blend(f, spr, (W - spr.shape[1]) / 2, 1300, a, sc * pulse), "apply")
        bob = 8 * math.sin(2 * math.pi * (t - g["t0"]) / beat)
        B(blend(f, S["arrow"], (W - 120) / 2, 1300 + spr.shape[0] - 18 + bob, a), "arrow")
    g = G("ideas"); a, sc = anim(t, g["t0"], g["t1"])
    if a: spr = S["ideas"]; B(blend(f, spr, (W - spr.shape[1]) / 2, 120, a, sc), "ideas")
    return boxes

# ---------------- frame ----------------
def render_frame(n, R, S):
    t = n / FPS
    x, y, w, h, r, k = rect_at(t)
    f = np.zeros((H, W, 3), np.uint8)
    place = "CARD" if k > 0.5 else "FULL"
    b = active_broll(t, "CARD") if t < P["framing"]["switch"] else active_broll(t, "FULL")
    if b is not None and b["place"] == "CARD":
        layer = broll_frame(b, t, w, h)
    elif b is not None:
        layer = broll_frame(b, t, W, H); x, y, w, h, r = 0, 0, W, H, 0
    else:
        layer = aroll_layer(R.get(src_index(t)), w, h, zoom_at(t), face_at(t))
    if r > 0.5:
        m = rounded_mask(w, h, r)[..., None] / 255.0
        f[y:y + h, x:x + w] = (layer * m).astype(np.uint8)
    else:
        f[y:y + h, x:x + w] = layer
    boxes = draw_graphics(f, t, S, k)
    return f, boxes, (b["kind"] + ":" + (b["label"] or os.path.basename(b["src"] or ""))) if b else "aroll"

if __name__ == "__main__":
    S = build(); R = Reader()
    if sys.argv[1] == "stills":
        os.makedirs("stills", exist_ok=True); meta = {}
        for ts in sys.argv[2:]:
            n = int(round(float(ts) * FPS)); f, boxes, what = render_frame(n, R, S)
            cv2.imwrite(f"stills/still_{float(ts):07.2f}.png", f[..., ::-1]); meta[ts] = dict(boxes=boxes, layer=what, zoom=zoom_at(n / FPS), rect=rect_at(n / FPS))
        json.dump(meta, open("stills/boxes.json", "w"), ensure_ascii=False, indent=1)
    else:
        os.makedirs("../renders", exist_ok=True)
        N = int(round(DUR * FPS))
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS), "../renders/video_silent.mp4"], stdin=subprocess.PIPE)
        log = []
        for n in range(N):
            f, boxes, what = render_frame(n, R, S); enc.stdin.write(f.tobytes())
            if n % 5 == 0: log.append([n, what, boxes])
            if n % 300 == 0: print("frame", n, "/", N, flush=True)
        enc.stdin.close(); enc.wait(); json.dump(log, open("render_log.json", "w"), ensure_ascii=False)
        print("done")
