"""Playvanta cricket coaching ad - overlay compositor.
Reads base.mp4 (cut timeline), adds logo, text, film burns + flashes, end card, and mixes audio.
Usage: python3 compose.py [out.mp4] [--preview t1,t2,...]
"""
import sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ---------------------------------------------------------------- config
PHONE = "+91 XXXXX XXXXX"          # <-- client number goes here
W, H, FPS, DUR = 1080, 1920, 30, 43.0
N = int(DUR * FPS)
NAVY = (11, 31, 92); NAVY2 = (6, 18, 60); ORANGE = (255, 106, 19); WHITE = (255, 255, 255)
WA_GREEN = (37, 211, 102)
FONT = "fonts/Baloo800.ttf"
LOGO = "/root/.claude/uploads/c571cd2b-052a-5728-b838-0c8d511cd486/a511dbb3-image.jpg"
CUTS = [14.56, 19.62, 29.32, 37.30]   # film burn + flash + whoosh transitions
SEGS = json.load(open("segs.json"))

def F(sz): return ImageFont.truetype(FONT, sz, layout_engine=ImageFont.Layout.RAQM)

# ---------------------------------------------------------------- drawing helpers
def text_img(txt, sz, fill=WHITE, stroke=0, stroke_fill=NAVY2, shadow=True):
    f = F(sz)
    l, t, r, b = f.getbbox(txt, stroke_width=stroke)
    pad = 24
    w, h = r - l + pad * 2, b - t + pad * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((pad - l + 3, pad - t + 6), txt, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return im

def pin_icon(sz, col=ORANGE):
    s = 4; im = Image.new("RGBA", (sz * s, int(sz * 1.3) * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = sz * s // 2
    d.ellipse((0, 0, 2 * R, 2 * R), fill=col)
    d.polygon([(R * 0.25, R * 1.45), (R * 1.75, R * 1.45), (R, int(sz * 1.3) * s)], fill=col)
    d.ellipse((R * 0.55, R * 0.55, R * 1.45, R * 1.45), fill=WHITE)
    return im.resize((sz, int(sz * 1.3)), Image.LANCZOS)

def handset(sz, col=WHITE):
    """simple phone handset glyph"""
    s = 4; S = sz * s; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lw = int(S * 0.2)
    d.arc((S * 0.08, S * 0.08, S * 1.55, S * 1.55), 180, 270, fill=col, width=lw)
    for (cx, cy, a) in [(S * 0.24, S * 0.78, 0), (S * 0.78, S * 0.24, 0)]:
        d.rounded_rectangle((cx - S * 0.17, cy - S * 0.17, cx + S * 0.17, cy + S * 0.17), radius=S * 0.08, fill=col)
    im = im.rotate(0)
    return im.resize((sz, sz), Image.LANCZOS)

def circle_icon(sz, bg, whatsapp=False):
    s = 4; S = sz * s; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, S - 1, S - 1), fill=bg)
    if whatsapp:
        # white speech-bubble ring with tail + handset inside
        m = S * 0.17; lw = int(S * 0.065)
        d.ellipse((m, m, S - m, S - m), outline=WHITE, width=lw)
        d.polygon([(S * 0.22, S * 0.66), (S * 0.15, S * 0.86), (S * 0.38, S * 0.79)], fill=WHITE)
        d.ellipse((m + lw, m + lw, S - m - lw, S - m - lw), fill=bg)
        hs = handset(int(sz * 0.38)); hs = hs.resize((int(S * 0.38), int(S * 0.38)))
        im.alpha_composite(hs, (int(S * 0.31), int(S * 0.31)))
    else:
        hs = handset(int(sz * 0.5)).resize((int(S * 0.5), int(S * 0.5)))
        im.alpha_composite(hs, (int(S * 0.25), int(S * 0.25)))
    return im.resize((sz, sz), Image.LANCZOS)

def pill(txt, sz, bg=NAVY, fg=WHITE, padx=34, pady=14, icon=None, border=None, radius=None):
    f = F(sz); l, t, r, b = f.getbbox(txt)
    tw, th = r - l, b - t
    iw = (icon.width + 16) if icon else 0
    w, h = tw + padx * 2 + iw, th + pady * 2
    rad = radius if radius is not None else h // 2
    m = 14
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((m, m + 6, m + w, m + h + 6), rad, fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((m, m, m + w, m + h), rad, fill=bg + (240,), outline=border, width=5 if border else 0)
    x = m + padx
    if icon:
        im.alpha_composite(icon, (x, m + (h - icon.height) // 2)); x += iw
    d.text((x - l, m + pady - t), txt, font=f, fill=fg)
    return im

def stack(imgs, gap=0):
    w = max(i.width for i in imgs); h = sum(i.height for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); y = 0
    for i in imgs:
        out.alpha_composite(i, ((w - i.width) // 2, y)); y += i.height + gap
    return out

def hstack(imgs, gap=0):
    h = max(i.height for i in imgs); w = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); x = 0
    for i in imgs:
        out.alpha_composite(i, (x, (h - i.height) // 2)); x += i.width + gap
    return out

# ---------------------------------------------------------------- logo
lg = Image.open(LOGO).convert("RGBA")
mask = Image.new("L", (lg.width * 2, lg.height * 2), 0)
ImageDraw.Draw(mask).ellipse((lg.width * 0.02, lg.height * 0.02, lg.width * 1.98, lg.height * 1.98), fill=255)
lg.putalpha(mask.resize(lg.size, Image.LANCZOS))
def logo_badge(sz):
    m = 18; im = Image.new("RGBA", (sz + 2 * m, sz + 2 * m), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((m, m + 5, m + sz, m + sz + 5), fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    im.alpha_composite(lg.resize((sz, sz), Image.LANCZOS), (m, m))
    return im
CORNER = logo_badge(178)
CORNER_POS = (W - CORNER.width - 22, 40)

# ---------------------------------------------------------------- timeline of overlay items
items = []   # dict(img, t0, t1, cx, cy, anim)
def add(img, t0, t1, cx, cy, anim="pop"):
    items.append(dict(img=img, t0=t0, t1=t1, cx=cx, cy=cy, anim=anim))

# 1) Localities (client note #1): names appear on screen as they are spoken
add(hstack([pin_icon(62), text_img("गया जी के इन इलाकों से हैं?", 66, stroke=0)], 10), 0.25, 11.30, W // 2, 330, "slide")
names = [("घुटिया", 1.32), ("कठोतिया", 1.94), ("सिगड़िया मोड़", 2.70), ("मगध कॉलोनी", 3.64), ("मेडिकल", 4.60),
         ("कटारी हिल", 5.24), ("चंदौती", 6.12), ("एपी कॉलोनी", 6.94), ("मुस्तफाबाद", 7.88), ("आशा सिंह मोड़", 8.74),
         ("हनुमान नगर", 9.96)]
chips = [(pill(n, 50, bg=NAVY, icon=pin_icon(30), padx=26, pady=10, border=ORANGE), t) for n, t in names]
# flow layout, centred rows
rows, row, rw, maxw, gap = [], [], 0, 1010, 4
for c, t in chips:
    if row and rw + c.width > maxw:
        rows.append(row); row, rw = [], 0
    row.append((c, t)); rw += c.width + gap
rows.append(row)
y = 420
for row in rows:
    tot = sum(c.width for c, _ in row) + gap * (len(row) - 1); x = (W - tot) // 2
    for c, t in row:
        add(c, t - 0.05, 11.30, x + c.width // 2, y + c.height // 2, "pop"); x += c.width + gap
    y += row[0][0].height - 4

# 2) dream
add(stack([text_img("क्या आपका सपना है", 64), text_img("बेहतरीन क्रिकेटर बनने का?", 84, fill=ORANGE, stroke=4, stroke_fill=NAVY2)], -14), 11.50, 14.45, W // 2, 1360)
# 3) brand reveal
brand = stack([text_img("PLAYVANTA", 150, stroke=6, stroke_fill=NAVY2),
               pill("SPORTS VENTURES PRIVATE LIMITED", 40, bg=ORANGE, fg=WHITE, padx=30, pady=8),
               text_img("लेकर आया है", 60)], -6)
add(brand, 14.70, 17.62, W // 2, 1250)
add(pill("आपके लिए शानदार अवसर!", 70, bg=ORANGE, padx=40, pady=16), 17.80, 19.50, W // 2, 1390)
# 4) Deep Field coaching
add(pill("DEEP FIELD", 76, bg=NAVY, icon=pin_icon(52), border=ORANGE, padx=40), 19.70, 22.95, W // 2, 1250)
add(stack([text_img("में शुरू हो चुकी है", 56), text_img("प्रोफेशनल क्रिकेट कोचिंग", 80, fill=ORANGE, stroke=4)], -16), 20.55, 22.95, W // 2, 1420)
add(stack([text_img("अनुभवी कोचेज के", 60), text_img("मार्गदर्शन में", 84, fill=ORANGE, stroke=4)], -16), 23.10, 25.15, W // 2, 1380)
for word, t0, t1 in [("बैटिंग", 25.25, 26.02), ("बॉलिंग", 26.08, 26.60), ("फील्डिंग", 26.64, 27.36), ("फिटनेस", 27.42, 29.25)]:
    add(pill(word, 104, bg=ORANGE, padx=50, pady=6, radius=26), t0, t1, W // 2, 1400, "punch")
add(text_img("की बेहतर ट्रेनिंग", 62), 28.10, 29.25, W // 2, 1530)
# 5) direction + flight
add(stack([text_img("अपने क्रिकेट टैलेंट को", 62), text_img("सही दिशा दें", 96, fill=ORANGE, stroke=4)], -16), 29.42, 31.58, W // 2, 1380)
add(stack([text_img("अपने सपने को", 62), text_img("नई उड़ान दें!", 110, fill=ORANGE, stroke=5)], -18), 31.75, 34.70, W // 2, 1360)
# 6) call to action (number shows when VO says "screen par diye number")
add(text_img("आज ही कॉल या WhatsApp करें", 64, stroke=3, stroke_fill=NAVY2), 34.85, 37.22, W // 2, 1250)
cta_num = pill(PHONE, 74, bg=NAVY, border=ORANGE, padx=30, pady=12,
               icon=hstack([circle_icon(78, ORANGE), circle_icon(78, WA_GREEN, True)], 10))
add(cta_num, 35.30, 37.22, W // 2, 1390)

# 7) End card (last ~5.7 s, client note #3)
add(logo_badge(470), 37.42, 99, W // 2, 610, "pop")
add(text_img("सपने आपके,", 78), 38.20, 99, W // 2, 975)
add(text_img("सही मार्गदर्शन हमारा!", 86, fill=ORANGE, stroke=4), 39.15, 99, W // 2, 1075)
add(text_img("कॉल / WhatsApp करें", 56), 37.80, 99, W // 2, 1250)
add(pill(PHONE, 84, bg=NAVY, border=ORANGE, padx=34, pady=14,
         icon=hstack([circle_icon(88, ORANGE), circle_icon(88, WA_GREEN, True)], 12)), 37.90, 99, W // 2, 1375)
add(hstack([pin_icon(40), text_img("Deep Field, गया जी", 54)], 8), 38.40, 99, W // 2, 1520, "slide")

# ---------------------------------------------------------------- animation
def ease_back(p):
    c1, c3 = 1.70158 * 1.2, 1.70158 * 1.2 + 1
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2

def draw_items(fr, t):
    for it in items:
        t0, t1 = it["t0"], it["t1"]
        if t < t0 or t > t1 + 0.18: continue
        p = min(1, (t - t0) / 0.30)
        a = min(1, p * 2.5); sc = 1.0; dy = 0
        if it["anim"] == "pop":   sc = 0.4 + 0.6 * ease_back(p)
        elif it["anim"] == "punch": sc = 1.35 - 0.35 * (1 - (1 - min(1, (t - t0) / 0.18)) ** 3); a = min(1, (t - t0) / 0.08)
        elif it["anim"] == "slide": dy = int(40 * (1 - ease_back(p)))
        if t > t1:
            q = (t - t1) / 0.18; a *= 1 - q; sc *= 1 + 0.08 * q
        img = it["img"]
        if abs(sc - 1) > 0.01:
            img = img.resize((max(1, int(img.width * sc)), max(1, int(img.height * sc))), Image.BILINEAR)
        if a < 0.999:
            al = img.getchannel("A").point(lambda v: int(v * a)); img = img.copy(); img.putalpha(al)
        fr.alpha_composite(img, (int(it["cx"] - img.width / 2), int(it["cy"] - img.height / 2 + dy)))

# ---------------------------------------------------------------- film burn
rng = np.random.default_rng(7)
BURNS = []
for k, T in enumerate(CUTS):
    blobs = []
    for j in range(6):
        side = rng.integers(4)
        x0, y0 = [(rng.uniform(-.1, .2), rng.uniform(0, 1)), (rng.uniform(.8, 1.1), rng.uniform(0, 1)),
                  (rng.uniform(0, 1), rng.uniform(-.1, .15)), (rng.uniform(0, 1), rng.uniform(.85, 1.1))][side]
        blobs.append((x0, y0, rng.uniform(-1.2, 1.2), rng.uniform(-1.5, 1.5), rng.uniform(.25, .55), rng.uniform(.6, 1.2)))
    noise = [rng.random((24, 14)) for _ in range(4)]
    BURNS.append((T, blobs, noise))
gy, gx = np.mgrid[0:240, 0:135]; gx = gx / 135.0; gy = gy / 240.0 * (16 / 9)

def burn_layer(t):
    out = None
    for T, blobs, noise in BURNS:
        dt = t - T
        if dt < -0.40 or dt > 0.50: continue
        env = math.exp(-(dt / 0.20) ** 2) if dt < 0 else math.exp(-(dt / 0.26) ** 2)
        f = np.zeros_like(gx)
        for x0, y0, vx, vy, r, w in blobs:
            cx, cy = x0 + vx * (dt + .4) * .5, (y0 + vy * (dt + .4) * .3) * (16 / 9)
            f += w * np.exp(-((gx - cx) ** 2 + (gy - cy) ** 2) / (r * r))
        ph = (dt + .4) / .9 * 3; i0 = int(ph) % 3; fr = ph - int(ph)
        nz = noise[i0] * (1 - fr) + noise[i0 + 1] * fr
        nz = np.array(Image.fromarray((nz * 255).astype(np.uint8)).resize((135, 240), Image.BICUBIC)) / 255.0
        f = f * (0.65 + 0.7 * nz) * env * 1.5
        out = f if out is None else out + f
    if out is None: return None
    i = np.clip(out, 0, 2)
    rgb = np.stack([np.clip(i * 1.35, 0, 1), np.clip(i ** 1.4 * 0.85, 0, 1), np.clip(i ** 2.6 * 0.55, 0, 1)], -1)
    return np.array(Image.fromarray((rgb * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255.0

def flash_alpha(t):
    a = 0
    for T in CUTS:
        dt = t - T
        if -0.07 <= dt <= 0: a = max(a, 0.9 * (1 + dt / 0.07))
        elif 0 < dt <= 0.22: a = max(a, 0.9 * (1 - dt / 0.22) ** 1.6)
    return a

# ---------------------------------------------------------------- per-segment slow zoom
seg_frames = []; acc = 0
for s in SEGS:
    n = round(s["d"] * 30); seg_frames.append((acc, acc + n, s["kind"])); acc += n
def zoom_for(fi):
    for k, (a, b, kind) in enumerate(seg_frames):
        if a <= fi < b:
            if kind == "endbg": return 1.0 + 0.04 * (fi - a) / (b - a)
            if kind.startswith("tri"): return 1.0
            p = (fi - a) / max(1, b - a)
            return 1.0 + 0.05 * p if k % 2 == 0 else 1.05 - 0.05 * p
    return 1.0

def zoom(img, z):
    if z <= 1.001: return img
    cw, ch = W / z, H / z
    return img.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))

# end-card navy gradient
grad = np.zeros((H, W, 4), np.uint8); grad[..., :3] = NAVY2
grad[..., 3] = (np.linspace(150, 215, H)[:, None]).astype(np.uint8)
GRAD = Image.fromarray(grad, "RGBA")

def render(fi, base_rgb):
    t = fi / FPS
    fr = zoom(Image.fromarray(base_rgb), zoom_for(fi)).convert("RGBA")
    if t >= CUTS[-1]:
        g = GRAD.copy(); g.putalpha(g.getchannel("A").point(lambda v: int(v * min(1, (t - CUTS[-1]) / 0.3)))); fr.alpha_composite(g)
    draw_items(fr, t)
    fr.alpha_composite(CORNER, CORNER_POS)          # logo: top-right, whole video
    arr = np.asarray(fr.convert("RGB")).astype(np.float32) / 255.0
    bl = burn_layer(t)
    if bl is not None: arr = 1 - (1 - arr) * (1 - bl)
    fa = flash_alpha(t)
    if fa > 0: arr = arr * (1 - fa) + fa
    return (np.clip(arr, 0, 1) * 255).astype(np.uint8)

def read_frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "base.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    sz = W * H * 3
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

if __name__ == "__main__":
    if "--preview" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
        want = {round(t * FPS): t for t in ts}; got = {}
        for fi, fr in enumerate(read_frames()):
            if fi in want: got[fi] = Image.fromarray(render(fi, fr)).resize((360, 640))
            if fi > max(want): break
        sheet = Image.new("RGB", (360 * min(6, len(got)), 640 * math.ceil(len(got) / 6)))
        for k, fi in enumerate(sorted(got)): sheet.paste(got[fi], ((k % 6) * 360, (k // 6) * 640))
        sheet.save("preview.jpg", quality=85); print("preview.jpg"); sys.exit()

    out = sys.argv[1] if len(sys.argv) > 1 else "playvanta_final.mp4"
    # ---- audio mix: VO + ducked BGM + whooshes on each burn
    wh = []; flt = []; inputs = ["-i", "vo.mp3", "-i", "bgm.mp3"]
    for k, T in enumerate(CUTS):
        f, pk, vol = ("sfx/whoosh1.mp3", 0.93, 0.30) if k % 2 == 0 else ("sfx/whoosh2.mp3", 0.95, 1.1)
        inputs += ["-i", f]; d = int((T - pk) * 1000)
        flt.append(f"[{k+3}:a]volume={vol},adelay={d}|{d}[w{k}]"); wh.append(f"[w{k}]")
    fc = (f"[1:a]aresample=48000,loudnorm=I=-16:TP=-2,asplit=2[vo][sc];"
          f"[2:a]aresample=48000,volume=0.30,afade=t=out:st={DUR-1.6}:d=1.6[bg0];"
          f"[bg0][sc]sidechaincompress=threshold=0.04:ratio=4:attack=20:release=350[bg];"
          + ";".join(flt) + ";"
          f"[vo][bg]{''.join(wh)}amix=inputs={2+len(wh)}:normalize=0,atrim=0:{DUR},"
          f"loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + \
          inputs + ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi, fr in enumerate(read_frames()):
        if fi >= N: break
        p.stdin.write(render(fi, fr).tobytes())
        if fi % 150 == 0: print("frame", fi, flush=True)
    p.stdin.close(); p.wait(); print("done", out)
