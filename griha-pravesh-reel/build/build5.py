#!/usr/bin/env python3
"""Griha pravesh reel v5 (~91.8 s, full song): v4 beat cut in the middle, a calm
4-beat intro, photos used creatively:
  - mehndi photo opener through a film burn
  - 'snap:' photos: shutter flash + zoom settle, as if the picture was just taken
  - polaroid stack finale: one polaroid drops per 2 beats onto a blurred background
Usage: python3 build5.py [segment_numbers...] [join] [list]"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
import build3 as b
import build4 as b4

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, '..', 'media', 'raw')
BEATS = b4.BEATS
H_ = 'h:IMG_0785.mov'

INTRO = [  # from the 2.00 beat to 13.42: calm 4-beat shots
    (4, 'IMG_0752.mov', 25.0, 1.08, 1.12, .45, .7),
    (4, 'IMG_0749.mov', 2.6, 1.00, 1.05, .5, .5),
    (4, 'IMG_0751.mov', 0.0, 1.00, 1.05, .5, .55),
    (4, 'IMG_0761.mov', 50.0, 1.00, 1.05, .5, .55),
    (4, H_, 7.0, 1.00, 1.03, .5, .5),
    (4, 'IMG_0748.mov', 18.5, 1.00, 1.05, .5, .5),
]
SWAP = {  # v4 shots replaced by photo snaps (matched by source + in-point)
    ('IMG_0760.mov', 36.0): 'snap:IMG_0798.jpg',
    ('IMG_0752.mov', 80.0): 'snap:IMG_0766.heic',
    ('IMG_0748.mov', 8.5): 'snap:IMG_0802.jpg',
    ('IMG_0751.mov', 15.0): 'snap:IMG_0756.jpg',
}
POLAROIDS = ['IMG_0799.jpg', 'IMG_0756.jpg', 'IMG_0766.heic', 'IMG_0802.jpg', 'IMG_0811.jpg', 'IMG_0710.heic']
OUTRO = [
    (2, 'snap:IMG_0803.jpg', 0, 1.00, 1.04, .45, .45),   # 75.33 big hit
    (12, 'polaroids', 0, 1, 1, .5, .5),
    (4, 'IMG_0761.mov', 14.5, 1.00, 1.05, .5, .45),       # 81.99 big hit: mom sets off with the kumbh
    (8, 'IMG_0760.mov', 40.0, 1.00, 1.05, .45, .55),      # girl standing with her kumbh
    (None, 'IMG_0804.jpg', 0, 1.00, 1.10, .45, .45),      # final family shot
]


def build_s():
    s = [(0.0, 'IMG_0710.heic', 0, 1.00, 1.06, .5, .5)]   # mehndi opener
    k = int(np.argmin(np.abs(BEATS - 2.00)))
    plan = list(INTRO)
    for beats, src, inp, *rest in b4.PLAN[:-1]:           # v4 middle, minus its last shot
        plan.append((beats, SWAP.get((src, inp), src), inp, *rest))
    plan += OUTRO
    for beats, *rest in plan:
        s.append((float(BEATS[k]),) + tuple(rest))
        if beats:
            k += beats
    return s


b.S0, b.S1 = 0.0, 91.80
b.DUR = b.S1
b.S = build_s()
b.SEG = os.path.join(ROOT, 'segs5')
b.OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v5.mp4')
b.FLASHES = [(30.56, 0.20), (41.98, 0.22), (63.90, 0.26), (81.99, 0.22)]
b.BURNS = [(0.25, 1.0), (29.61, 0.85), (52.47, 0.85), (87.72, 0.9)]


def photo(name):
    p = os.path.join(RAW, name)
    if name.endswith('.heic'):
        from pillow_heif import register_heif_opener
        register_heif_opener()
    return ImageOps.exif_transpose(Image.open(p)).convert('RGB')


def seg_bounds(i):
    t0 = b.S[i][0]
    t1 = b.S[i + 1][0] if i + 1 < len(b.S) else b.S1
    return t0, t1, b.fr(t1) - b.fr(t0)


def render_snap(i):
    t0, t1, n = seg_bounds(i)
    _, src, _, z0, z1, cx, cy = b.S[i]
    name = src[5:]
    os.makedirs(b.SEG, exist_ok=True)
    jpg = os.path.join(b.SEG, 'snap_' + name.rsplit('.', 1)[0] + '.jpg')
    if not os.path.exists(jpg):
        photo(name).save(jpg, quality=95)
    # zoom settles from +10% over 7 frames; shutter flash on frames 0-3
    z = f"({z0}+({z1}-{z0})*on/{max(n-1,1)})+0.10*pow(max(0,1-on/7),2)"
    x = f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))"
    y = f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))"
    W, H = b.W, b.H
    vf = (f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H},"
          f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={b.FPS},{b.GRADE},"
          f"eq=brightness='0.55*exp(-t/0.05)':eval=frame,format=yuv420p")
    b.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(b.FPS), '-i', jpg, '-vf', vf,
           '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
           '-pix_fmt', 'yuv420p', '-r', str(b.FPS), os.path.join(b.SEG, f'{i:02d}.mp4')])
    print(f'seg {i:02d} song {t0:6.2f}-{t1:6.2f} {src} frames={n}', flush=True)


def render_polaroids(i):
    t0, t1, n = seg_bounds(i)
    W, H = b.W, b.H
    # background: final family photo, heavily blurred, warm and dimmed
    bg = ImageOps.fit(photo('IMG_0804.jpg'), (W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.62)
    bg = Image.blend(bg, Image.new('RGB', (W, H), (90, 45, 20)), 0.18)
    rng = np.random.default_rng(3)
    cards = []
    k = int(np.argmin(np.abs(BEATS - t0)))
    for j, name in enumerate(POLAROIDS):
        pw, ph, side, bottom = 760, 950, 32, 130
        im = ImageOps.fit(photo(name), (pw, ph), centering=(0.5, 0.42))
        card = Image.new('RGBA', (pw + 2 * side, ph + side + bottom), (250, 246, 238, 255))
        card.paste(im, (side, side))
        rot = [-6, 5, -3, 7, -5, 3][j]
        card = card.rotate(rot, expand=True, resample=Image.BICUBIC)
        sh = Image.new('RGBA', card.size, (0, 0, 0, 0))
        sh.putalpha(card.getchannel('A').point(lambda a: int(a * 0.45)))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        cx = W // 2 + int(rng.uniform(-70, 70))
        cy = H // 2 + int(rng.uniform(-150, 130))
        appear = b.fr(float(BEATS[k + 2 * j])) - b.fr(t0)
        cards.append((card, sh, cx, cy, appear))
    out = os.path.join(b.SEG, f'{i:02d}.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(b.FPS), '-i', '-', '-vf', f'{b.GRADE},format=yuv420p', '-frames:v', str(n),
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    settled = bg.copy()
    done = 0
    for f in range(n):
        while done < len(cards) and f >= cards[done][4] + 7:      # bake finished drops
            card, sh, cx, cy, _ = cards[done]
            settled.paste(sh, (cx - card.width // 2 + 14, cy - card.height // 2 + 22), sh)
            settled.paste(card, (cx - card.width // 2, cy - card.height // 2), card)
            done += 1
        frame = settled.copy()
        if done < len(cards) and f >= cards[done][4]:
            card, sh, cx, cy, a = cards[done]
            u = (f - a) / 7                                       # 0..1 drop
            sc = 1.18 - 0.18 * (1 - (1 - u) ** 3)
            cw, ch = int(card.width * sc), int(card.height * sc)
            c2 = card.resize((cw, ch), Image.BICUBIC)
            alpha = c2.getchannel('A').point(lambda v: int(v * min(1, u * 2.2 + 0.2)))
            c2.putalpha(alpha)
            frame.paste(c2, (cx - cw // 2, cy - ch // 2 - int(40 * (1 - u))), c2)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    print(f'seg {i:02d} song {t0:6.2f}-{t1:6.2f} polaroids frames={n}', flush=True)


def render(i):
    src = b.S[i][1]
    if src.endswith('.heic') and not src.startswith('snap:'):  # plain photo shot from a HEIC: convert, then normal render
        jpg = os.path.join(b.SEG, src.rsplit('.', 1)[0] + '.jpg')
        if not os.path.exists(jpg):
            photo(src).save(jpg, quality=95)
        b.S[i] = (b.S[i][0], os.path.relpath(jpg, RAW)) + tuple(b.S[i][2:])
        try:
            b.render(i)
        finally:
            b.S[i] = (b.S[i][0], src) + tuple(b.S[i][2:])
        return
    if src.startswith('snap:'):
        render_snap(i)
    elif src == 'polaroids':
        render_polaroids(i)
    else:
        b.render(i)


if __name__ == '__main__':
    if 'list' in sys.argv:
        for j, x in enumerate(b.S):
            print(f'{j:02d} {x[0]:6.2f} {x[1]} {x[2]}')
        sys.exit()
    os.makedirs(b.SEG, exist_ok=True)
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'join' not in sys.argv or only:
        for i in (only or range(len(b.S))):
            render(i)
    if not os.path.exists(os.path.join(b.SEG, 'burns.mp4')):
        b.make_burns()
    if not only or 'join' in sys.argv:
        b.join()
