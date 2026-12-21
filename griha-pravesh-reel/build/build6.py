#!/usr/bin/env python3
"""Griha pravesh reel v6 (91.8 s): beat cut on the main pulse, every footage window
used once (no repeated moments), all 9 clips and all 9 photos used, eased zoom
in/out on every shot, straight (untilted) polaroids.
Usage: python3 build6.py [segment_numbers...] [join] [list] [check]"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
import build3 as b
import build5 as b5

ROOT = os.path.dirname(os.path.abspath(__file__))
BEATS = b5.BEATS
H_ = 'h:IMG_0785.mov'
CROP = dict(z=1.42, cx=.62, cy=.62)   # girl walking: crop away dad filming

# (beats, source, in_point, extra)   extra: dict(z=base zoom, cx, cy)
PLAN = [
    # intro, 4 beats each
    (4, 'IMG_0752.mov', 25.0, dict(z=1.08, cx=.45, cy=.7)),
    (4, 'IMG_0749.mov', 2.6, {}),
    (4, 'IMG_0751.mov', 0.0, dict(cy=.55)),
    (4, 'IMG_0761.mov', 50.0, dict(cy=.55)),
    (4, H_, 0.0, {}),
    (4, 'IMG_0748.mov', 18.3, {}),
    # details + mehndi + prep, 2 beats
    (2, 'IMG_0749.mov', 4.6, {}),
    (2, 'IMG_0750.mov', 0.0, {}),
    (2, 'IMG_0748.mov', 4.3, dict(z=1.3, cx=.78, cy=.42)),
    (2, 'IMG_0761.mov', 57.8, dict(z=1.45, cx=.6, cy=.85)),
    (2, 'IMG_0748.mov', 10.6, {}),
    (2, 'IMG_0748.mov', 15.6, {}),
    (4, 'IMG_0717.mov', 1.15, {}),                       # fist opens 2 beats in
    (2, 'IMG_0748.mov', 0.0, {}),                        # match cut: mom's palm
    (2, 'IMG_0752.mov', 35.0, dict(z=1.08, cx=.45, cy=.7)),
    (2, 'IMG_0751.mov', 3.5, dict(cy=.55)),
    (2, H_, 3.5, {}),
    (2, H_, 12.52, dict(cx=.55)),                        # hands hit the wall 1 beat in
    (4, 'IMG_0760.mov', 15.57, dict(cy=.6)),             # feet on thali 3 beats in
    (1, 'IMG_0760.mov', 19.2, dict(cy=.6)),
    (1, 'IMG_0760.mov', 20.6, dict(cy=.6)),
    (1, 'IMG_0760.mov', 22.0, {}),
    (1, 'IMG_0760.mov', 23.4, {}),
    (6, 'IMG_0760.mov', 25.9, {}),                       # kumbh lands on head 2 beats in (30.56)
    # girl
    (2, 'snap:IMG_0798.jpg', 0, dict(cy=.45)),
    (2, 'IMG_0760.mov', 29.0, {}),
    (2, 'IMG_0760.mov', 32.0, dict(cx=.45, cy=.55)),
    (2, 'IMG_0760.mov', 35.0, dict(cx=.45, cy=.55)),
    (2, 'IMG_0760.mov', 38.5, dict(cx=.45, cy=.55)),
    (2, 'IMG_0760.mov', 136.5, dict(cy=.55)),
    (4, 'IMG_0760.mov', 143.0, dict(cy=.55)),
    (2, 'IMG_0760.mov', 146.0, dict(cy=.55)),
    (2, 'IMG_0760.mov', 169.5, CROP),
    # mom (42.01 match cut)
    (4, 'IMG_0761.mov', 15.5, dict(cy=.45)),
    (2, 'IMG_0761.mov', 19.5, dict(cy=.4)),
    (2, 'IMG_0761.mov', 22.0, dict(cy=.4)),
    (2, 'IMG_0761.mov', 24.5, dict(cy=.4)),
    (2, 'IMG_0761.mov', 27.5, dict(cy=.4)),
    (2, 'IMG_0761.mov', 30.5, dict(cy=.45)),
    (2, 'IMG_0761.mov', 33.5, {}),
    (6, 'IMG_0761.mov', 45.4, dict(cx=.55)),             # kumbh set down 4 beats in
    # details, then a 1-beat burst into 63.90
    (2, 'snap:IMG_0766.heic', 0, dict(cy=.45)),
    (2, 'IMG_0750.mov', 2.2, {}),
    (2, 'snap:IMG_0802.jpg', 0, {}),
    (2, 'IMG_0748.mov', 5.6, {}),
    (2, 'IMG_0749.mov', 6.6, {}),
    (2, 'IMG_0752.mov', 45.0, dict(z=1.08, cx=.45, cy=.7)),
    (2, H_, 6.0, {}),
    (2, 'IMG_0751.mov', 10.0, dict(cy=.55)),
    (2, 'IMG_0748.mov', 12.8, {}),
    (1, 'IMG_0750.mov', 4.4, {}),
    (1, 'IMG_0750.mov', 6.5, {}),
    (1, 'IMG_0749.mov', 8.6, {}),
    (1, 'IMG_0748.mov', 7.6, {}),
    (1, 'IMG_0748.mov', 9.0, {}),
    (1, 'IMG_0752.mov', 55.0, dict(z=1.08, cx=.45, cy=.7)),
    # 63.90 big hit
    (4, H_, 13.6, {}),                                   # couple's hand prints
    (4, 'IMG_0761.mov', 0.0, dict(cy=.45)),              # mom lifts kumbh at the door
    (4, 'IMG_0751.mov', 6.5, dict(cy=.55)),              # overhead smile
    (2, 'IMG_0761.mov', 2.5, dict(cy=.45)),
    (2, 'IMG_0760.mov', 172.0, CROP),
    (4, 'IMG_0761.mov', 42.0, dict(cx=.55)),
    (4, 'IMG_0760.mov', 41.0, dict(cx=.45, cy=.55)),
    # 75.33 big hit
    (2, 'IMG_0761.mov', 48.6, dict(cx=.55)),
    (12, 'polaroids', 0, {}),
    # 81.99 big hit
    (4, 'IMG_0761.mov', 8.5, dict(cy=.45)),
    (4, 'IMG_0760.mov', 174.0, CROP),
    (4, 'IMG_0761.mov', 11.5, dict(cy=.45)),
    (None, 'IMG_0804.jpg', 0, dict(cx=.45, cy=.45)),     # final family shot
]
POLAROIDS = ['IMG_0799.jpg', 'IMG_0811.jpg', 'IMG_0803.jpg', 'IMG_0756.jpg']
ZOOM = {1: 0.05, 2: 0.10, 4: 0.15, 6: 0.18, 12: 0.0, None: 0.12}


def build_s():
    s = [(0.0, 'IMG_0710.heic', 0, 1.00, 1.12, .5, .5)]   # mehndi opener, zoom in
    k = int(np.argmin(np.abs(BEATS - 2.00)))
    for j, (beats, src, inp, ex) in enumerate(PLAN):
        base, amt = ex.get('z', 1.0), ZOOM[beats]
        zin = j % 2 == 0                                   # alternate zoom in / zoom out
        z0, z1 = (base, base + amt) if zin else (base + amt, base)
        s.append((float(BEATS[k]), src, inp, round(z0, 3), round(z1, 3), ex.get('cx', .5), ex.get('cy', .5)))
        if beats:
            k += beats
    return s


def eased_zoompan(z0, z1, cx, cy, n):
    e = f"(1-cos(PI*on/{max(n-1,1)}))/2"                  # ease in-out
    z = f"{z0}+({z1}-{z0})*{e}"
    x = f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))"
    y = f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={b.W}x{b.H}:fps={b.FPS}"


b.zoompan = eased_zoompan
b.S0, b.S1 = 0.0, 91.80
b.DUR = b.S1
b.S = build_s()
b.SEG = os.path.join(ROOT, 'segs6')
b.OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v6.mp4')
b.FLASHES = [(30.56, 0.20), (41.98, 0.22), (63.90, 0.26), (75.33, 0.22)]
b.BURNS = [(0.25, 1.0), (29.61, 0.85), (52.47, 0.85), (87.72, 0.9)]


def render_polaroids(i):
    t0, t1, n = b5.seg_bounds(i)
    W, H = b.W, b.H
    bg = ImageOps.fit(b5.photo('IMG_0804.jpg'), (W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.62)
    bg = Image.blend(bg, Image.new('RGB', (W, H), (90, 45, 20)), 0.18)
    offs = [(-36, -60), (34, -20), (-24, 24), (30, 64)]   # straight cards, slightly staggered
    cards = []
    k = int(np.argmin(np.abs(BEATS - t0)))
    for j, name in enumerate(POLAROIDS):
        pw, ph, side, bottom = 780, 975, 32, 130
        im = ImageOps.fit(b5.photo(name), (pw, ph), centering=(0.5, 0.42))
        card = Image.new('RGBA', (pw + 2 * side, ph + side + bottom), (250, 246, 238, 255))
        card.paste(im, (side, side))
        sh = Image.new('RGBA', card.size, (0, 0, 0, 0))
        sh.putalpha(card.getchannel('A').point(lambda a: int(a * 0.45)))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        appear = b.fr(float(BEATS[k + 3 * j])) - b.fr(t0)
        cards.append((card, sh, W // 2 + offs[j][0], H // 2 + offs[j][1] - 40, appear))
    out = os.path.join(b.SEG, f'{i:02d}.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(b.FPS), '-i', '-', '-vf', f'{b.GRADE},format=yuv420p', '-frames:v', str(n),
                          '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    settled, done = bg.copy(), 0
    for f in range(n):
        while done < len(cards) and f >= cards[done][4] + 7:
            card, sh, cx, cy, _ = cards[done]
            settled.paste(sh, (cx - card.width // 2 + 14, cy - card.height // 2 + 22), sh)
            settled.paste(card, (cx - card.width // 2, cy - card.height // 2), card)
            done += 1
        frame = settled.copy()
        if done < len(cards) and f >= cards[done][4]:
            card, sh, cx, cy, a = cards[done]
            u = (f - a) / 7
            sc = 1.15 - 0.15 * (1 - (1 - u) ** 3)
            cw, ch = int(card.width * sc), int(card.height * sc)
            c2 = card.resize((cw, ch), Image.BICUBIC)
            c2.putalpha(c2.getchannel('A').point(lambda v: int(v * min(1, u * 2.2 + 0.2))))
            frame.paste(c2, (cx - cw // 2, cy - ch // 2 - int(40 * (1 - u))), c2)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    print(f'seg {i:02d} song {t0:6.2f}-{t1:6.2f} polaroids frames={n}', flush=True)


def render(i):
    if b.S[i][1] == 'polaroids':
        render_polaroids(i)
    else:
        b5.render(i)


def check():
    """No footage window used twice; every clip and photo used."""
    used = {}
    for i, (t0, src, inp, *_) in enumerate(b.S):
        t1 = b.S[i + 1][0] if i + 1 < len(b.S) else b.S1
        if src.endswith('.mov'):
            used.setdefault(src.replace('h:', ''), []).append((inp, inp + (t1 - t0), i))
    bad = []
    for src, w in used.items():
        w.sort()
        for (a0, a1, i), (c0, c1, j) in zip(w, w[1:]):
            if c0 < a1 - 0.02:
                bad.append((src, i, j, round(a1 - c0, 2)))
    photos = [x[1].replace('snap:', '') for x in b.S if not x[1].endswith('.mov') and x[1] != 'polaroids'] + POLAROIDS
    print('clips used:', sorted(used), len(used))
    print('photos used:', sorted(photos), len(photos), 'dupes:', len(photos) - len(set(photos)))
    print('overlaps:', bad or 'none')
    return not bad


if __name__ == '__main__':
    if 'list' in sys.argv:
        for j, x in enumerate(b.S):
            print(f'{j:02d} {x[0]:6.2f} {x[1]} {x[2]} z{x[3]}->{x[4]}')
        sys.exit()
    if 'check' in sys.argv:
        sys.exit(0 if check() else 1)
    os.makedirs(b.SEG, exist_ok=True)
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'join' not in sys.argv or only:
        for i in (only or range(len(b.S))):
            render(i)
    if not os.path.exists(os.path.join(b.SEG, 'burns.mp4')):
        b.make_burns()
    if not only or 'join' in sys.argv:
        b.join()
