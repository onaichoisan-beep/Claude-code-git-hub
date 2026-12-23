#!/usr/bin/env python3
"""Griha pravesh reel v9 (song 18.20-90.20, 72 s), v6 look, all 31 shots of v7.
Every dhol "dhum" gets a cut with a transition centred on it; six detail slots hold two 1.4 s shots
(the second cut lands on the beat halfway through the slot). Transitions inspired by the reference
reel: whip blur, door-shape reveal, golden light flash, panel slide-in, dark pass, frame pop, crash zoom,
white silhouette, plus the v7 zoom/push and film burns. A frame compositor in numpy builds them.
Usage: python3 build12.py [list | segs N... | comp]"""
import os, sys, subprocess, math
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance, ImageDraw
sys.argv, _args = sys.argv[:1] + ['A'], sys.argv[1:]     # build7 reads its style from argv at import
import build3 as b
import build5 as b5
import build7 as m

ROOT = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(ROOT, 'segs12')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v9.mp4')
m.SEG = SEG
FPS, W, H = b.FPS, b.W, b.H
S0, S1 = 18.20, 90.20
HMAX = 8                     # frames of overlap rendered on each side of every cut
SECOND = 0.48                # second dhum, one beat after the first
CROP = dict(z=1.42, cx=.62, cy=.62)

# (song time of the cut, transition into this shot, src, in_point, extra)
# 'land' = source time of an action that lands on the second dhum
SHOTS = [
    # -- preparation --
    (18.20, None,        'IMG_0710.heic', 0, {}),                                   # mehndi hands
    (21.06, 'whip',      'IMG_0752.mov', 25.0, dict(z=1.08, cx=.45, cy=.7)),        # shubh-labh at the door
    (23.89, 'zoom',      'IMG_0751.mov', 0.6, dict(cy=.55)),                        # overhead: the swastik
    (26.77, 'panel',     'IMG_0748.mov', 7.4, {}),                                  # counter rangoli
    (28.19, 'push',      'IMG_0749.mov', 4.6, {}),                                  # kalash
    (29.63, 'panel',     'IMG_0750.mov', 0.6, {}),                                  # paan with laddoos
    (31.05, 'push_r',    'IMG_0748.mov', 10.6, {}),                                 # milk on the stove
    (32.48, 'flash',     'IMG_0748.mov', 15.6, {}),                                 # mandir
    (33.90, 'push',      'IMG_0761.mov', 57.6, dict(z=1.45, cx=.6, cy=.85)),        # devi photo + diya
    (35.32, 'whip',      'IMG_0717.mov', 0, dict(land=2.1)),                        # little fist opens
    (36.73, 'crash',     'IMG_0748.mov', 0.4, {}),                                  # match cut: गृह प्रवेश palm
    (38.20, 'framepop',  'IMG_0756.jpg', 0, dict(cy=.45)),                          # mom at the doorstep
    # -- the girl's entry --
    (41.05, 'door',      'IMG_0760.mov', 10.0, dict(cy=.55)),                       # girl arrives at the door
    (43.91, 'darkpass',  'IMG_0760.mov', 0, dict(land=17.0, cy=.6)),                # feet land on the thali
    (46.74, 'crash',     'IMG_0760.mov', 0, dict(land=26.86, z=1.24, cx=.55, cy=.42)),  # kumbh on her head
    (49.62, 'burn',      'IMG_0760.mov', 33.0, dict(cx=.45, cy=.55)),               # with mom and dad
    (52.48, 'framepop',  'IMG_0798.jpg', 0, dict(cy=.45)),                          # photo: girl with the kumbh
    (55.33, 'whip_r',    'IMG_0760.mov', 143.0, dict(z=1.15, cx=.45, cy=.5)),       # steps in with mom
    (58.19, 'push',      'IMG_0760.mov', 169.5, CROP),                              # walks in on her own
    (61.05, 'flash',     'IMG_0811.jpg', 0, dict(cy=.45)),                          # photo: girl inside
    # -- mom's entry --
    (63.90, 'door',      'IMG_0761.mov', 0, dict(land=1.75, cy=.45)),               # mom lifts the kumbh at the door
    (66.76, 'whip',      'IMG_0761.mov', 15.5, dict(cy=.45)),                       # walks in
    (68.20, 'push_r',    'IMG_0761.mov', 21.0, dict(cy=.4)),
    (69.61, 'darkpass',  'IMG_0761.mov', 33.5, {}),                                 # into the kitchen
    (72.47, 'zoom',      'IMG_0761.mov', 0, dict(land=47.3, cx=.55)),               # kumbh set down
    # -- rituals and family --
    (75.33, 'burn',      'h:IMG_0785.mov', 3.0, {}),                                # kumkum plates
    (78.18, 'crash',     'h:IMG_0785.mov', 0, dict(land=13.0)),                     # hand prints on the wall
    (81.04, 'flash',     'IMG_0802.jpg', 0, {}),                                    # the counter, all set
    (82.48, 'push',      'IMG_0766.heic', 0, dict(cy=.45)),                         # pranam
    (83.89, 'silhouette', 'polaroids', 0, {}),                                      # 0799 + 0803, straight cards
    (86.77, 'burn',      'IMG_0804.jpg', 0, dict(cx=.45, cy=.45)),                  # family, to the end
]
POLA = ['IMG_0799.jpg', 'IMG_0803.jpg']
LEN = dict(whip=8, whip_r=8, zoom=10, push=10, push_r=10, panel=14, flash=8, crash=8, framepop=14,
           door=14, darkpass=10, burn=16, silhouette=14)


def fr(t):
    return round((t - S0) * FPS)


def cut(i):
    return fr(SHOTS[i][0])


def bounds(i):
    a = cut(i) - (HMAX if i else 0)
    e = cut(i + 1) + HMAX if i + 1 < len(SHOTS) else fr(S1)
    return a, e


# ---------------- segment rendering ----------------
def photo_file(name):
    out = os.path.join(SEG, name.rsplit('.', 1)[0] + '.png')
    if not os.path.exists(out):
        b5.photo(name).save(out)
    return out


def grade_zoom(src_file, n, z0, z1, cx, cy, out, loop=False):
    pre = ['-loop', '1', '-framerate', str(FPS)] if loop else []
    vf = (f"{m.cover(2 * W, 2 * H) if loop else f'scale={2 * W}:{2 * H}'},"
          f"{m.ezoom(z0, z1, cx, cy, n)},{b.GRADE},format=yuv420p")
    m.ff(pre + ['-i', src_file, '-vf', vf, '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14',
                '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), out])


def render_polaroids(i, n, a):
    bg = ImageOps.fit(Image.open(photo_file('IMG_0802.jpg')).convert('RGB'), (W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(ImageEnhance.Brightness(bg).enhance(.6), Image.new('RGB', (W, H), (90, 45, 20)), .18)
    second = fr(SHOTS[i][0] + SECOND) - a
    cards = []
    for j, name in enumerate(POLA):
        pw, ph, side, bottom = 660, 820, 28, 110
        im = ImageOps.fit(Image.open(photo_file(name)).convert('RGB'), (pw, ph), centering=(.5, .42))
        card = Image.new('RGBA', (pw + 2 * side, ph + side + bottom), (250, 246, 238, 255))
        card.paste(im, (side, side))
        sh = Image.new('RGBA', card.size, (0, 0, 0, 0))
        sh.putalpha(card.getchannel('A').point(lambda v: int(v * .45)))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        cards.append((card, sh, W // 2 + (-70 if j == 0 else 70), [560, 1370][j], [HMAX, second][j]))
    tmp = os.path.join(SEG, f'{i:02d}_p.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '12',
                          '-preset', 'fast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(n):
        im = bg.copy().convert('RGBA')
        for card, sh, cx, cy, ap in cards:
            if f < ap:
                continue
            u = min(1, (f - ap) / 7); e = 1 - (1 - u) ** 3
            sc = 1.12 - .12 * e
            c2 = card.resize((int(card.width * sc), int(card.height * sc)), Image.BICUBIC)
            s2 = sh.resize(c2.size, Image.BICUBIC)
            c2.putalpha(c2.getchannel('A').point(lambda v: int(v * min(1, u * 2.2 + .2))))
            im.alpha_composite(s2, (cx - c2.width // 2 + 14, cy - c2.height // 2 + 22 - int(40 * (1 - e))))
            im.alpha_composite(c2, (cx - c2.width // 2, cy - c2.height // 2 - int(40 * (1 - e))))
        p.stdin.write(im.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    grade_zoom(tmp, n, 1.0, 1.03, .5, .5, os.path.join(SEG, f'{i:02d}.mp4'))


def src_in(i):
    t0, _, src, inp, ex = SHOTS[i]
    a, _ = bounds(i)
    head = (cut(i) - a) / FPS
    return (ex['land'] - SECOND if 'land' in ex else inp) - head


def render(i):
    t0, tr, src, inp, ex = SHOTS[i]
    a, e = bounds(i)
    n = e - a
    zb = ex.get('z', 1.0)
    amt = .18 if i == len(SHOTS) - 1 else .12
    z0, z1 = (zb, zb + amt) if i % 2 == 0 else (zb + amt, zb)
    cx, cy = ex.get('cx', .5), ex.get('cy', .5)
    out = os.path.join(SEG, f'{i:02d}.mp4')
    if src == 'polaroids':
        render_polaroids(i, n, a)
    elif src.endswith(('.jpg', '.heic')):
        grade_zoom(photo_file(src), n, z0, z1, cx, cy, out, loop=True)
    else:
        f = m.render_piece(i, 0, src, src_in(i), 1.0, n)
        grade_zoom(f, n, z0, z1, cx, cy, out)
    print(f'seg {i:02d} {t0:6.2f} {src} frames={n} into={tr}', flush=True)


# ---------------- transitions (numpy, float32 0..255) ----------------
def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = min(max(x, 0.0), 1.0)
    return x ** 3


def hblur(img, r):
    r = int(r)
    if r < 2:
        return img
    c = np.cumsum(np.pad(img, ((0, 0), (r + 1, r), (0, 0)), mode='edge'), axis=1, dtype=np.float32)
    return (c[:, 2 * r + 1:] - c[:, :-2 * r - 1]) / (2 * r + 1)


def shift_x(img, dx):
    dx = int(round(dx))
    out = np.zeros_like(img)
    if dx >= 0:
        out[:, dx:] = img[:, :W - dx] if dx < W else 0
    else:
        out[:, :W + dx] = img[:, -dx:]
    return out


def scale(img, s, cx=.5, cy=.5):
    """Scale about a point, keep frame size (s>1 zooms in)."""
    if abs(s - 1) < 1e-3:
        return img
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    if s > 1:
        w, h = W / s, H / s
        x0, y0 = cx * W - w * cx, cy * H - h * cy
        return np.asarray(im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h)), np.float32)
    small = im.resize((max(1, int(W * s)), max(1, int(H * s))), Image.BILINEAR)
    out = Image.new('RGB', (W, H))
    out.paste(small, (int(cx * W - small.width * cx), int(cy * H - small.height * cy)))
    return np.asarray(out, np.float32)


def zoomblur(img, s0, s1, k=3):
    return sum(scale(img, s0 + (s1 - s0) * j / (k - 1)) for j in range(k)) / k


WARM = np.array([255, 236, 200], np.float32)


def tr_push(A, B, p, d=1):
    e = ease(p)
    bl = 70 * math.sin(math.pi * p)
    a, bb = hblur(A, bl), hblur(B, bl)
    return shift_x(a, -d * e * W) + shift_x(bb, d * (1 - e) * W)


def tr_whip(A, B, p, d=1):
    if p < .5:
        e = ease_in(p / .5)
        return hblur(shift_x(A, -d * e * W * .35), 10 + 150 * e)
    e = ease_out((p - .5) / .5)
    return hblur(shift_x(B, d * (1 - e) * W * .35), 10 + 150 * (1 - e))


def tr_zoom(A, B, p):
    if p < .5:
        e = ease_in(p / .5); s = 1 + .5 * e
        x = zoomblur(A, s, s + .12 * e)
    else:
        e = ease_out((p - .5) / .5); s = 1.5 - .5 * e
        x = zoomblur(B, s, s + .12 * (1 - e))
    k = 1 - abs(2 * p - 1)
    return x + (WARM - x) * .25 * k ** 2


def tr_crash(A, B, p):
    if p < .5:
        e = ease_in(p / .5)
        x = zoomblur(A, 1 + .35 * e, 1 + .5 * e)
    else:
        e = ease_out((p - .5) / .5)
        x = zoomblur(B, 1.3 - .3 * e, 1.3 - .3 * e + .15 * (1 - e))
    k = max(0, 1 - abs(2 * p - 1) * 3)
    return x + (WARM - x) * .45 * k


def tr_flash(A, B, p):
    x = A if p < .5 else B
    k = (1 - abs(2 * p - 1)) ** 1.4
    x = np.minimum(255, x * (1 + 1.2 * k))
    return x + (WARM - x) * .85 * k


def tr_panel(A, B, p):
    # B rises as a lower panel, holds at half, then grows to full frame
    if p < .45:
        top = H - ease_out(p / .45) * H * .5
    elif p < .55:
        top = H * .5
    else:
        top = H * .5 * (1 - ease((p - .55) / .45))
    top = int(top)
    out = A.copy()
    off = int((top - (H * .5 if p < .55 else 0)) * .25)
    src = np.roll(B, off, axis=0)
    out[top:] = src[top:]
    if 0 < top < H:
        out[max(0, top - 4):top + 4] = np.array([255, 246, 230], np.float32)
    return out


def tr_darkpass(A, B, p):
    xs = np.arange(W, dtype=np.float32)[None, :, None]
    soft = 220.0
    if p < .5:
        edge = W + soft - ease_in(p / .5) * (W + 2 * soft)     # dark sweeps in from the right
        mk = np.clip((xs - edge) / soft + .5, 0, 1)
        x = hblur(A, 60 * p)
    else:
        edge = W + soft - ease_out((p - .5) / .5) * (W + 2 * soft)  # and clears to the left
        mk = np.clip((edge - xs) / soft + .5, 0, 1)
        x = hblur(B, 60 * (1 - p))
    return x * (1 - .93 * mk) + np.array([18, 10, 6], np.float32) * mk


def arch_mask(sc, cy=.52):
    """Door/arch shape (rounded top), sc = width as a fraction of the frame width."""
    w = sc * W * .62; h = w * 1.55
    im = Image.new('L', (W // 2, H // 2), 0)
    d = ImageDraw.Draw(im)
    x0, x1 = (W / 2 - w / 2) / 2, (W / 2 + w / 2) / 2
    yb = (H * cy + h / 2) / 2; yt = (H * cy - h / 2) / 2
    d.rectangle((x0, yt + w / 4, x1, yb), fill=255)
    d.ellipse((x0, yt, x1, yt + w / 2), fill=255)
    return np.asarray(im.resize((W, H), Image.BILINEAR), np.float32)[..., None] / 255


def tr_door(A, B, p):
    SAFF = np.array([232, 134, 42], np.float32)
    if p < .22:   # saffron door shape pops in
        u = p / .22; s = .45 * (1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2)
        mk = arch_mask(max(s, .01))
        return A * (1 - mk) + SAFF * mk
    if p < .32:   # fills with warm light
        mk = arch_mask(.45)
        return A * (1 - mk) + WARM * mk
    s = .45 + ease_in((p - .32) / .68) * 3.6
    mk = arch_mask(s)
    edge = np.clip(arch_mask(s * 1.03) - mk, 0, 1)
    out = A * .8 * (1 - mk) + B * mk
    return out * (1 - edge) + np.array([240, 196, 110], np.float32) * edge


def tr_framepop(A, B, p, shadow_cache={}):
    dim = A * .65
    if p < .35:
        u = p / .35; s = .42 * (1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2)
    else:
        s = .42 + ease((p - .35) / .65) * .68
    s = max(s, .02)
    bw = int(26 * s / .42)
    im = Image.fromarray(np.clip(B, 0, 255).astype(np.uint8))
    cw, ch = int(W * s), int(H * s)
    card = Image.new('RGB', (cw + 2 * bw, ch + 2 * bw), (250, 246, 238))
    card.paste(im.resize((cw, ch), Image.BILINEAR), (bw, bw))
    out = Image.fromarray(np.clip(dim, 0, 255).astype(np.uint8))
    out.paste(card, (W // 2 - card.width // 2, H // 2 - card.height // 2))
    return np.asarray(out, np.float32)


def tr_burn(A, B, p, side=[0]):
    x = A * (1 - ease((p - .3) / .4)) + B * ease((p - .3) / .4)
    w, h = 270, 480
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    env = math.cos((p * 2 - 1) * math.pi / 2) ** 2
    rng = np.random.default_rng(int(side[0]))
    sd = 1 if side[0] % 2 == 0 else -1
    img = np.zeros((h, w, 3), np.float32)
    cols = np.array([[255, 110, 25], [255, 190, 70], [220, 45, 20]], np.float32) / 255
    u = p * 2 - 1
    for _ in range(4):
        dx, cy, r, ci, sp = rng.uniform(-.3, .3), rng.uniform(.1, .9), rng.uniform(.16, .3), rng.integers(3), rng.uniform(.8, 1.4)
        cx = (.15 if sd > 0 else .85) + sd * u * sp * .6 + dx * .5
        d2 = ((xx / w - cx) ** 2) / r ** 2 + ((yy / h - cy) ** 2) / (r * 1.8) ** 2
        img += .85 * env * np.exp(-d2)[..., None] * cols[ci]
    edge = np.clip(1 - (xx / w if sd > 0 else 1 - xx / w) * 2.2, 0, 1) ** 2
    img += .95 * env * edge[..., None] * cols[0]
    lay = np.asarray(Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)
    return 255 - (255 - x) * (255 - lay) / 255


SIL = {}


def tr_silhouette(A, B, p, key=None):
    if key not in SIL:     # subject mask from the first frame of the transition
        from rembg import remove
        a = remove(Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))).getchannel('A')
        a = a.point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))
        bb = a.getbbox() or (W // 3, H // 3, 2 * W // 3, 2 * H // 3)
        SIL[key] = (a, ((bb[0] + bb[2]) / 2 / W, (bb[1] + bb[3]) / 2 / H))
    a, (cx, cy) = SIL[key]
    if p < .45:   # the subject turns white
        k = ease(p / .45)
        mk = np.asarray(a, np.float32)[..., None] / 255 * k
        glow = np.asarray(a.filter(ImageFilter.GaussianBlur(25)), np.float32)[..., None] / 255 * k * .5
        x = A * (1 - mk) + 255 * mk
        return x + (WARM - x) * glow
    # the next shot fills the silhouette as it grows past the frame
    s = 1 + ease_in((p - .45) / .55) * 7
    big = a.resize((int(W * s), int(H * s)), Image.BILINEAR)
    canvas = Image.new('L', (W, H), 0)
    canvas.paste(big, (int(cx * W - cx * W * s), int(cy * H - cy * H * s)))
    mk = np.asarray(canvas, np.float32)[..., None] / 255
    ring = np.clip(np.asarray(canvas.filter(ImageFilter.MaxFilter(9)), np.float32)[..., None] / 255 - mk, 0, 1)
    out = A * .75 * (1 - mk) + B * mk
    return out * (1 - ring) + 255 * ring


def apply(name, A, B, p, i):
    if name in ('push', 'push_r'):
        return tr_push(A, B, p, 1 if name == 'push' else -1)
    if name in ('whip', 'whip_r'):
        return tr_whip(A, B, p, 1 if name == 'whip' else -1)
    if name == 'burn':
        return tr_burn(A, B, p, side=[i])
    if name == 'silhouette':
        return tr_silhouette(A, B, p, key=i)
    return globals()['tr_' + name](A, B, p)


# ---------------- compositor ----------------
class Reader:
    def __init__(self, i):
        self.i, self.a = i, bounds(i)[0]
        self.pos = 0
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(SEG, f'{i:02d}.mp4'),
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.last = None

    def get(self, f):
        k = f - self.a
        while self.pos <= k:
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                break
            self.last = buf; self.pos += 1
        return self.last

    def close(self):
        self.p.stdout.close(); self.p.wait()


def comp():
    N = fr(S1)
    DUR = S1 - S0
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-i', b.SONG, '-filter_complex',
                            f"[0:v]fade=t=in:st=0:d=0.3,fade=t=out:st={DUR - 1.2:.2f}:d=1.2[v];"
                            f"[1:a]atrim={S0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.2,"
                            f"afade=t=out:st={DUR - 2.0:.2f}:d=2.0[a]",
                            '-map', '[v]', '-map', '[a]', '-frames:v', str(N), '-c:v', 'libx264', '-crf', '18',
                            '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
                            '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    readers = {}

    def rd(i):
        if i not in readers:
            readers[i] = Reader(i)
            for j in [j for j in readers if j < i - 1]:
                readers.pop(j).close()
        return readers[i]

    cur = 0
    for f in range(N):
        while cur + 1 < len(SHOTS) and f >= cut(cur + 1) + LEN[SHOTS[cur + 1][1]] // 2:
            cur += 1
        nxt = cur + 1
        if nxt < len(SHOTS):
            c, L = cut(nxt), LEN[SHOTS[nxt][1]]
            if c - L // 2 <= f < c + L // 2:
                A = np.frombuffer(rd(cur).get(f), np.uint8).reshape(H, W, 3).astype(np.float32)
                B = np.frombuffer(rd(nxt).get(f), np.uint8).reshape(H, W, 3).astype(np.float32)
                p = (f - (c - L // 2) + .5) / L
                out = apply(SHOTS[nxt][1], A, B, p, nxt)
                enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
                continue
        owner = cur if (nxt >= len(SHOTS) or f < cut(nxt)) else nxt
        enc.stdin.write(rd(owner).get(f))
        if f % 300 == 0:
            print('frame', f, '/', N, flush=True)
    enc.stdin.close(); enc.wait()
    for r in readers.values():
        r.close()
    tiny = OUT.replace('.mp4', '-tiny.mp4')
    b.run(['ffmpeg', '-y', '-v', 'error', '-i', OUT, '-vf', 'scale=480:854', '-c:v', 'libx264', '-crf', '30',
           '-preset', 'slow', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', tiny])
    print('wrote', OUT, tiny, flush=True)


def check():
    used = {}
    for i, (t0, tr, src, inp, ex) in enumerate(SHOTS):
        if not src.endswith('.mov'):
            continue
        a, e = bounds(i)
        s = src_in(i)
        used.setdefault(src.replace('h:', ''), []).append((round(s, 2), round(s + (e - a) / FPS, 2), i))
    bad = []
    for src, w in sorted(used.items()):
        w.sort()
        bad += [(src, x[2], y[2]) for x, y in zip(w, w[1:]) if y[0] < x[1] - 0.02]
        bad += [(src, x[2], 'negative in') for x in w if x[0] < 0]
        print(src, w)
    photos = [s[2] for s in SHOTS if s[2].endswith(('.jpg', '.heic'))] + POLA
    print(len(SHOTS), 'shots;', len(used), 'clips;', len(set(photos)), 'photos', sorted(photos))
    print('problems:', bad or 'none')


if __name__ == '__main__':
    os.makedirs(SEG, exist_ok=True)
    if 'list' in _args:
        check(); sys.exit()
    only = [int(x) for x in _args if x.isdigit()]
    if 'comp' not in _args or only:
        for i in (only or range(len(SHOTS))):
            render(i)
    if not only or 'comp' in _args:
        comp()
