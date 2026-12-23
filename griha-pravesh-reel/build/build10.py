#!/usr/bin/env python3
"""Griha pravesh reel v7 (song 1.04-91.80, 90.8 s), v6 look.
One shot per dhol "dhum": the low dhol hits come in pairs every 6 beats; every cut sits on the
first dhum of a pair, with a short transition centred on it, and the key action in each shot
lands on the second dhum. Story in real order: prep -> girl's entry -> mom's entry -> rituals -> family.
All 9 clips and all 9 photos, no footage reused.
Usage: python3 build10.py [list | N... | join]"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
sys.argv, _args = sys.argv[:1] + ['A'], sys.argv[1:]     # build7 reads its style from argv at import
import build3 as b
import build5 as b5
import build7 as m

ROOT = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(ROOT, 'segs10')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v7.mp4')
m.SEG = SEG
FPS, W, H, RAW = b.FPS, b.W, b.H, b.RAW
# first dhum of each pair (from the low-band onset map of the song)
DHUM = [1.04, 3.90, 6.76, 9.61, 12.49, 15.32, 18.20, 21.06, 23.89, 26.77, 29.63, 32.48, 35.32, 38.20,
        41.05, 43.91, 46.74, 49.62, 52.48, 55.33, 58.19, 61.05, 63.90, 66.76, 69.61, 72.47, 75.33, 78.18,
        81.04, 83.89, 86.77]
S0, S1 = DHUM[0], 91.80
HALF = 5                     # transition = 2*HALF frames, centred on the dhum
SECOND = 0.48                # second dhum comes one beat after the first

CROP = dict(z=1.42, cx=.62, cy=.62)
# (src, in_point, extra). For video, in_point is the source time at the cut (first dhum).
# 'land': source time of an action that must land on the second dhum (overrides in_point).
PLAN = [
    # -- preparation --
    ('IMG_0710.heic', 0, dict(t='fadewhite')),                               # mehndi hands
    ('IMG_0752.mov', 25.0, dict(z=1.08, cx=.45, cy=.7)),                     # mom draws shubh-labh at the door
    ('IMG_0751.mov', 0.3, dict(cy=.55)),                                     # overhead: drawing the swastik
    ('IMG_0748.mov', 5.0, {}),                                               # counter glide: rangoli
    ('IMG_0749.mov', 4.0, {}),                                               # kalash pull-back
    ('IMG_0750.mov', 0.3, {}),                                               # paan with laddoos
    ('IMG_0748.mov', 10.3, {}),                                              # milk on the stove
    ('IMG_0748.mov', 15.4, {}),                                              # mandir
    ('IMG_0761.mov', 57.3, dict(z=1.45, cx=.6, cy=.85)),                     # devi photo + diya
    ('IMG_0717.mov', 0, dict(land=2.1)),                                     # little fist opens
    ('IMG_0748.mov', 0.2, {}),                                               # match cut: गृह प्रवेश palm
    ('IMG_0756.jpg', 0, dict(t='fadewhite', cx=.5, cy=.45)),                 # mom at the doorstep
    # -- the girl's entry --
    ('IMG_0760.mov', 10.0, dict(t='burn', cy=.55)),                          # girl arrives at the door
    ('IMG_0760.mov', 0, dict(land=17.0, cy=.6)),                             # feet land on the kanku thali
    ('IMG_0760.mov', 0, dict(land=26.86, z=1.24, cx=.55, cy=.42)),           # kumbh settles on her head
    ('IMG_0760.mov', 33.0, dict(cx=.45, cy=.55)),                            # standing with mom and dad
    ('IMG_0798.jpg', 0, dict(t='fadewhite', cy=.45)),                        # photo: girl with the kumbh
    ('IMG_0760.mov', 143.0, dict(z=1.15, cx=.45, cy=.5)),                    # steps in with mom
    ('IMG_0760.mov', 169.5, CROP),                                           # walks in on her own
    ('IMG_0811.jpg', 0, dict(t='fadewhite', cy=.45)),                        # photo: girl inside
    # -- mom's entry --
    ('IMG_0761.mov', 0, dict(t='burn', land=1.75, cy=.45)),                  # mom lifts the kumbh at the door
    ('IMG_0761.mov', 15.5, dict(cy=.45)),                                    # walks in
    ('IMG_0761.mov', 22.0, dict(cy=.4)),
    ('IMG_0761.mov', 33.5, {}),                                              # into the kitchen
    ('IMG_0761.mov', 0, dict(land=47.3, cx=.55)),                            # kumbh set down on the counter
    # -- rituals and family --
    ('h:IMG_0785.mov', 3.0, dict(t='burn')),                                 # kumkum plates
    ('h:IMG_0785.mov', 0, dict(land=13.0)),                                  # hand prints on the wall
    ('IMG_0766.heic', 0, dict(t='fadewhite', cy=.45)),                       # pranam
    ('IMG_0802.jpg', 0, dict(t='fadewhite')),                                # the counter, all set
    ('polaroids', 0, dict(t='fadewhite')),                                   # 0799 + 0803, straight cards
    ('IMG_0804.jpg', 0, dict(t='burn', cx=.45, cy=.45)),                     # family (to the end)
]
POLA = ['IMG_0799.jpg', 'IMG_0803.jpg']
assert len(PLAN) == len(DHUM)
MOVES = ['zoomin', 'smoothleft', 'zoomin', 'smoothright']      # default transitions, rotating


def fr(t):
    return round((t - S0) * FPS)


def bounds(i):
    """Frame range of segment i in output time, including the transition overlap."""
    a = fr(DHUM[i]) - (HALF if i else 0)
    e = fr(DHUM[i + 1]) + HALF if i + 1 < len(DHUM) else fr(S1)
    return a, e


def trans(i):    # transition INTO segment i
    t = PLAN[i][2].get('t')
    if t == 'burn':
        return 'fade'
    return t or MOVES[i % len(MOVES)]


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
    second = fr(DHUM[i] + SECOND) - a
    cards = []
    for j, name in enumerate(POLA):
        pw, ph, side, bottom = 660, 820, 28, 110
        im = ImageOps.fit(Image.open(photo_file(name)).convert('RGB'), (pw, ph), centering=(.5, .42))
        card = Image.new('RGBA', (pw + 2 * side, ph + side + bottom), (250, 246, 238, 255))
        card.paste(im, (side, side))
        sh = Image.new('RGBA', card.size, (0, 0, 0, 0))
        sh.putalpha(card.getchannel('A').point(lambda v: int(v * .45)))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        cards.append((card, sh, W // 2 + (-70 if j == 0 else 70), [560, 1370][j], [HALF, second][j]))
    out = os.path.join(SEG, f'{i:02d}_p.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '12',
                          '-preset', 'fast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(n):
        fr_ = bg.copy().convert('RGBA')
        for card, sh, cx, cy, ap in cards:
            if f < ap:
                continue
            u = min(1, (f - ap) / 7); e = 1 - (1 - u) ** 3
            sc = 1.12 - .12 * e
            c2 = card.resize((int(card.width * sc), int(card.height * sc)), Image.BICUBIC)
            s2 = sh.resize(c2.size, Image.BICUBIC)
            al = c2.getchannel('A').point(lambda v: int(v * min(1, u * 2.2 + .2)))
            c2.putalpha(al)
            fr_.alpha_composite(s2, (cx - c2.width // 2 + 14, cy - c2.height // 2 + 22 - int(40 * (1 - e))))
            fr_.alpha_composite(c2, (cx - c2.width // 2, cy - c2.height // 2 - int(40 * (1 - e))))
        p.stdin.write(fr_.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    grade_zoom(out, n, 1.0, 1.03, .5, .5, os.path.join(SEG, f'{i:02d}.mp4'))


def render(i):
    src, inp, ex = PLAN[i]
    a, e = bounds(i)
    n = e - a
    head = (fr(DHUM[i]) - a) / FPS          # seconds of overlap before the dhum
    zb = ex.get('z', 1.0)
    amt = .18 if i == len(PLAN) - 1 else .12
    z0, z1 = (zb, zb + amt) if i % 2 == 0 else (zb + amt, zb)
    cx, cy = ex.get('cx', .5), ex.get('cy', .5)
    out = os.path.join(SEG, f'{i:02d}.mp4')
    if src == 'polaroids':
        render_polaroids(i, n, a)
    elif src.endswith(('.jpg', '.heic')):
        grade_zoom(photo_file(src), n, z0, z1, cx, cy, out, loop=True)
    else:
        t = ex['land'] - SECOND if 'land' in ex else inp
        f = m.render_piece(i, 0, src, t - head, 1.0, n)
        grade_zoom(f, n, z0, z1, cx, cy, out)
    print(f'seg {i:02d} {DHUM[i]:6.2f} {src} frames={n} into={trans(i) if i else "-"}', flush=True)


def join():
    burns = [(DHUM[i], .8) for i in range(len(PLAN)) if PLAN[i][2].get('t') == 'burn']
    b.S0, b.S1, b.SEG, b.BURNS = S0, S1, SEG, burns
    if not os.path.exists(os.path.join(SEG, 'burns.mp4')):
        b.make_burns()
    ins, fc, last = [], [], '0:v'
    for i in range(len(PLAN)):
        ins += ['-i', os.path.join(SEG, f'{i:02d}.mp4')]
    for i in range(1, len(PLAN)):
        off = (fr(DHUM[i]) - HALF) / FPS
        fc.append(f"[{last}][{i}:v]xfade=transition={trans(i)}:duration={2 * HALF / FPS:.4f}:offset={off:.4f}[x{i}]")
        last = f'x{i}'
    k = len(PLAN)
    DUR = S1 - S0
    ins += ['-i', os.path.join(SEG, 'burns.mp4'), '-i', b.SONG]
    fc.append(f"[{last}]format=gbrp[mv];[{k}:v]format=gbrp[bu];[mv][bu]blend=all_mode=screen,format=yuv420p,"
              f"fade=t=in:st=0:d=0.3,fade=t=out:st={DUR - 1.2:.2f}:d=1.2,trim=0:{DUR:.3f}[v]")
    fc.append(f"[{k + 1}:a]atrim={S0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.2,"
              f"afade=t=out:st={DUR - 1.8:.2f}:d=1.8[a]")
    b.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
          '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
          '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT])
    small = OUT.replace('.mp4', '-small.mp4')
    b.run(['ffmpeg', '-y', '-v', 'error', '-i', OUT, '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', '24',
           '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', small])
    print('wrote', OUT, small, flush=True)


def check():
    """Footage windows must not overlap (no repeated moments)."""
    used = {}
    for i, (src, inp, ex) in enumerate(PLAN):
        if not src.endswith('.mov'):
            continue
        a, e = bounds(i)
        head = (fr(DHUM[i]) - a) / FPS
        t = (ex['land'] - SECOND if 'land' in ex else inp) - head
        used.setdefault(src.replace('h:', ''), []).append((round(t, 2), round(t + (e - a) / FPS, 2), i))
    bad = []
    for src, w in used.items():
        w.sort()
        bad += [(src, x[2], y[2]) for x, y in zip(w, w[1:]) if y[0] < x[1] - 0.02]
        print(src, w)
    print('overlaps:', bad or 'none')


if __name__ == '__main__':
    os.makedirs(SEG, exist_ok=True)
    if 'list' in _args:
        check(); sys.exit()
    only = [int(x) for x in _args if x.isdigit()]
    if 'join' not in _args or only:
        for i in (only or range(len(PLAN))):
            render(i)
    if not only or 'join' in _args:
        join()
