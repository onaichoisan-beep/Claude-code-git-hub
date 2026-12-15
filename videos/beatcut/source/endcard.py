# End card (poster-style CTA) for v8: 4.6 s, 1080x1920 @50fps, staggered build-in.
# usage: python3 -I endcard.py <bg_frame.png> <logo.png> <fonts_dir> <out.mp4>
import sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
BG, LOGO, FD, OUT = sys.argv[1:5]
W, H, FPS, DUR, SS = 1080, 1920, 50, 4.6, 2
GOLD0, GOLD1 = (255, 236, 160), (232, 168, 52)
NAVY = (14, 30, 66)
def F(name, size): return ImageFont.truetype(f"{FD}/Poppins-{name}.ttf", size * SS)
def eo(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def oback(x):
    x = min(max(x, 0), 1); c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------- layers: each is (rgba crop float, x, y, t_in, kind) at 1x ----------
layers = []
def new(): im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def add(im, t_in, kind='rise'):
    im = im.resize((W, H), Image.LANCZOS); a = np.asarray(im, np.float32) / 255
    ys, xs = np.nonzero(a[..., 3] > 0.002); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    layers.append((a[y0:y1, x0:x1].copy(), x0, y0, t_in, kind))
def tw(f, s, tr=0): return sum(f.getlength(c) for c in s) + tr * f.size * (len(s) - 1)
def text(d, cx, y, s, f, fill, tr=0.0):
    x = cx * SS - tw(f, s, tr) / 2
    for c in s: d.text((x, y * SS), c, font=f, fill=fill); x += f.getlength(c) + tr * f.size
def grad_text(cx, y, s, f, c0, c1, tr=0.0, glow=True):
    m = Image.new('L', (W * SS, H * SS), 0); dm = ImageDraw.Draw(m); text(dm, cx, y, s, f, 255, tr)
    A = np.asarray(m, np.float32) / 255; ys = np.nonzero(A.max(1) > 0)[0]; a0, a1 = ys.min(), ys.max()
    k = np.clip((np.arange(H * SS) - a0) / max(1, a1 - a0), 0, 1)[:, None, None]
    col = np.array(c0, np.float32) * (1 - k) + np.array(c1, np.float32) * k
    rgb = np.broadcast_to(col, (H * SS, W * SS, 3)); al = A
    if glow:
        g = cv2.GaussianBlur(A, (0, 0), 26) * 0.55; gc = (np.array(c0) + np.array(c1)) / 2
        out_rgb = gc * g[..., None] * (1 - A[..., None]) + rgb * A[..., None]; al = A + g * (1 - A)
        out_rgb = out_rgb / np.maximum(al[..., None], 1e-4)
    else: out_rgb = rgb
    return Image.fromarray(np.dstack([np.clip(out_rgb, 0, 255), al * 255]).astype(np.uint8), 'RGBA')

# logo (navy M on a light background -> white mark with alpha from darkness)
lg = np.asarray(Image.open(LOGO).convert('L').resize((150 * SS, 150 * SS), Image.LANCZOS), np.float32)
la = np.clip((205 - lg) / 150, 0, 1)
im, d = new()
logo = Image.fromarray(np.dstack([np.full_like(la, 255)] * 3 + [la * 255]).astype(np.uint8), 'RGBA')
im.alpha_composite(logo, ((W // 2 - 75) * SS, 150 * SS))
text(d, 540, 316, 'MITHOON MAHAJAN', F('SemiBold', 30), (255, 255, 255, 235), 0.28)
add(im, 0.10, 'fade')

# headline
im, d = new(); text(d, 540, 410, 'READY TO BUILD', F('ExtraBold', 76), (255, 255, 255, 255), 0.01); add(im, 0.35)
im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
f = F('ExtraBold', 76); sa, sb = 'YOUR OWN ', 'BUSINESS?'; wa, wb = tw(f, sa, .01), tw(f, sb, .01)
d = ImageDraw.Draw(im); x0 = 540 - (wa + wb) / SS / 2
text(d, x0 + wa / SS / 2, 505, sa, f, (255, 255, 255, 255), .01)
im.alpha_composite(grad_text(x0 + wa / SS + wb / SS / 2, 505, sb, f, GOLD0, GOLD1, .01))
add(im, 0.55)

# 90-day panel with gold border
im, d = new(); bx0, by0, bx1, by1 = 150, 660, 930, 930
d.rounded_rectangle((bx0 * SS, by0 * SS, bx1 * SS, by1 * SS), 34 * SS, fill=(10, 20, 44, 170), outline=GOLD1 + (255,), width=4 * SS)
im.alpha_composite(grad_text(540, 662, '90-DAY', F('ExtraBold', 128), GOLD0, GOLD1, -0.01))
text(d, 540, 838, 'PERSONAL MENTORSHIP', F('Bold', 54), (255, 255, 255, 255), 0.04)
add(im, 0.85, 'pop')

# ribbon
im, d = new(); f = F('Bold', 34); s = 'WITH MITHOON MAHAJAN'; w = tw(f, s, .12) / SS
d.rounded_rectangle(((540 - w / 2 - 40) * SS, 962 * SS, (540 + w / 2 + 40) * SS, 1030 * SS), 34 * SS, fill=(36, 86, 196, 255))
text(d, 540, 974, s, f, (255, 255, 255, 255), .12); add(im, 1.15)

# tagline
im, d = new(); f = F('SemiBoldItalic', 44) if False else ImageFont.truetype(f"{FD}/Poppins-BoldItalic.ttf", 44 * SS)
text(d, 540, 1062, 'From Idea to Execution', f, GOLD0 + (255,)); add(im, 1.35)

# icons
def icon(d, i, cx, cy):
    s = SS; c = (255, 255, 255, 255); w = 4 * s
    X = lambda v: (cx + v) * s; Y = lambda v: (cy + v) * s
    if i == 0:   # box
        d.polygon([(X(-26), Y(-12)), (X(0), Y(-26)), (X(26), Y(-12)), (X(0), Y(2))], outline=c, width=w)
        d.line([(X(-26), Y(-12)), (X(-26), Y(16)), (X(0), Y(30)), (X(26), Y(16)), (X(26), Y(-12))], fill=c, width=w, joint='curve')
        d.line([(X(0), Y(2)), (X(0), Y(30))], fill=c, width=w)
    elif i == 1:  # globe
        d.ellipse((X(-28), Y(-28), X(28), Y(28)), outline=c, width=w)
        d.ellipse((X(-12), Y(-28), X(12), Y(28)), outline=c, width=w)
        d.line([(X(-28), Y(0)), (X(28), Y(0))], fill=c, width=w)
    elif i == 2:  # rising chart
        d.line([(X(-28), Y(-28)), (X(-28), Y(28)), (X(30), Y(28))], fill=c, width=w, joint='curve')
        d.line([(X(-20), Y(16)), (X(-4), Y(0)), (X(6), Y(8)), (X(24), Y(-16))], fill=GOLD1 + (255,), width=w, joint='curve')
        d.polygon([(X(28), Y(-22)), (X(14), Y(-20)), (X(26), Y(-8))], fill=GOLD1 + (255,))
    elif i == 3:  # megaphone
        d.polygon([(X(-22), Y(-10)), (X(16), Y(-28)), (X(16), Y(24)), (X(-22), Y(8))], outline=c, width=w)
        d.rectangle((X(-30), Y(-10), X(-22), Y(8)), outline=c, width=w)
        d.line([(X(-16), Y(8)), (X(-10), Y(26))], fill=c, width=w)
        d.arc((X(14), Y(-14), X(34), Y(10)), -60, 60, fill=c, width=w)
    else:        # rocket
        d.polygon([(X(0), Y(-32)), (X(12), Y(-12)), (X(12), Y(16)), (X(-12), Y(16)), (X(-12), Y(-12))], outline=c, width=w)
        d.polygon([(X(-12), Y(4)), (X(-24), Y(20)), (X(-12), Y(16))], fill=c)
        d.polygon([(X(12), Y(4)), (X(24), Y(20)), (X(12), Y(16))], fill=c)
        d.ellipse((X(-5), Y(-10), X(5), Y(0)), outline=c, width=3 * s)
        d.line([(X(0), Y(20)), (X(0), Y(32))], fill=GOLD1 + (255,), width=w)
labs = [['Product', 'Selection'], ['China Sourcing', '& Supplier', 'Connect'], ['Business', 'Strategy &', 'Roadmap'],
        ['Branding &', 'Marketing'], ['Product', 'Launch', 'Guidance']]
fl = F('SemiBold', 23)
for i, lab in enumerate(labs):
    im, d = new(); cx = 108 + i * 216; cy = 1210
    d.ellipse(((cx - 54) * SS, (cy - 54) * SS, (cx + 54) * SS, (cy + 54) * SS), fill=(255, 255, 255, 26), outline=GOLD1 + (255,), width=3 * SS)
    icon(d, i, cx, cy)
    for j, l in enumerate(lab): text(d, cx, 1282 + j * 31, l, fl, (255, 255, 255, 240))
    add(im, 1.55 + 0.12 * i, 'pop')

# button
im, d = new(); bw = 470; by = 1470
d.rounded_rectangle(((540 - bw / 2) * SS, by * SS, (540 + bw / 2) * SS, (by + 104) * SS), 52 * SS, fill=(242, 184, 70, 255))
im.alpha_composite(grad_text(540, by - 6, ' ', F('Bold', 10), GOLD0, GOLD1, glow=False)) if False else None
f = F('ExtraBold', 46); s = 'APPLY NOW'; w = tw(f, s, .05) / SS
text(d, 540 - 26, by + 22, s, f, NAVY + (255,), .05)
ax = 540 - 26 + w / 2 + 22; ay = by + 52
d.line([(ax * SS, ay * SS), ((ax + 34) * SS, ay * SS)], fill=NAVY + (255,), width=6 * SS)
d.line([((ax + 20) * SS, (ay - 14) * SS), ((ax + 35) * SS, ay * SS), ((ax + 20) * SS, (ay + 14) * SS)], fill=NAVY + (255,), width=6 * SS, joint='curve')
add(im, 2.30, 'button')

im, d = new(); text(d, 540, 1606, 'Take the next step with clarity, strategy and confidence.', F('SemiBold', 27), (255, 255, 255, 220))
add(im, 2.50)
im, d = new(); f = F('Bold', 40); s = 'mithoonmahajan.com'; w = tw(f, s) / SS
gx = 540 - w / 2 - 12; gy = 1712
for bb, ww in (((gx - 20, gy - 20, gx + 20, gy + 20), 3), ((gx - 9, gy - 20, gx + 9, gy + 20), 2)):
    d.ellipse(tuple(v * SS for v in bb), outline=GOLD1 + (255,), width=ww * SS)
d.line([((gx - 20) * SS, gy * SS), ((gx + 20) * SS, gy * SS)], fill=GOLD1 + (255,), width=2 * SS)
text(d, 540 + 22, 1686, s, f, (140, 178, 255, 255)); add(im, 2.65)

# ---------- background: last frame -> blurred, navy-tinted ----------
bg0 = cv2.resize(np.asarray(Image.open(BG).convert('RGB'), np.float32), (W, H))
bgb = cv2.GaussianBlur(bg0, (0, 0), 38)
yy = np.linspace(0, 1, H)[:, None, None]
tint = np.array(NAVY, np.float32) * (0.75 + 0.25 * yy)
bgd = bgb * 0.30 + tint * 0.62
rng = np.random.default_rng(3)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', OUT], stdin=subprocess.PIPE)
N = round(DUR * FPS)
for fi in range(N):
    t = fi / FPS
    k = eo(t / 0.35)
    out = bg0 * (1 - k) + bgd * k
    # slow light sweep on the background for life
    sx = (t / DUR) * 1.6 - 0.3
    xs = np.linspace(0, 1, W)[None, :, None]
    out = out + 18 * np.exp(-((xs - sx - yy * 0.3) ** 2) / 0.02)
    for rgba, x0, y0, t_in, kind in layers:
        p = (t - t_in) / 0.45
        if p <= 0: continue
        a = min(1, (t - t_in) / 0.25)
        dy = 0; sc = 1.0
        if kind == 'rise': dy = 34 * (1 - eo(p))
        elif kind == 'pop': sc = 0.86 + 0.14 * oback(p)
        elif kind == 'button':
            sc = 0.8 + 0.2 * oback(p)
            if t > t_in + 0.5: sc *= 1 + 0.035 * math.sin((t - t_in - 0.5) * 2 * math.pi / 0.9) ** 2
        h, w = rgba.shape[:2]
        if sc != 1.0:
            nw, nh = max(1, round(w * sc)), max(1, round(h * sc))
            rgba_ = cv2.resize(rgba, (nw, nh), interpolation=cv2.INTER_LINEAR)
            X0 = round(x0 + (w - nw) / 2); Y0 = round(y0 + (h - nh) / 2 + dy)
        else:
            rgba_ = rgba; X0, Y0 = x0, round(y0 + dy)
        hh, ww = rgba_.shape[:2]
        cx0, cy0 = max(0, X0), max(0, Y0); cx1, cy1 = min(W, X0 + ww), min(H, Y0 + hh)
        src = rgba_[cy0 - Y0:cy1 - Y0, cx0 - X0:cx1 - X0]
        al = src[..., 3:4] * a
        out[cy0:cy1, cx0:cx1] = out[cy0:cy1, cx0:cx1] * (1 - al) + src[..., :3] * 255 * al
    out = out + rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)  # light grain, matches the film look
    enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('done', OUT, N)
