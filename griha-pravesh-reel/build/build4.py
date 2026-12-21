#!/usr/bin/env python3
"""Griha pravesh reel v4: true beat cut. Every cut sits on the song's main pulse
(~126 BPM, 0.476 s); base rhythm = a new shot every 2 beats, bursts every beat,
key actions held 4-6 beats with the action landing on a beat. Reuses the v3 renderer
(look, film burns, flashes). Usage: python3 build4.py [segment_numbers...] [join]"""
import os, sys
import numpy as np
import build3 as b

ROOT = os.path.dirname(os.path.abspath(__file__))
BEATS = np.loadtxt(os.path.join(ROOT, '..', 'beat-markers.csv'), delimiter=',', skiprows=1,
                   usecols=0, dtype=float)
START = 13.42

# (beats, source, in_point, z0, z1, cx, cy) ; in_point = source second at the shot's first frame
V, H_ = 'IMG_07', 'h:IMG_0785.mov'
PLAN = [
    # intro details, 2 beats each
    (2, 'IMG_0749.mov', 3.0, 1.00, 1.04, .5, .5),
    (2, 'IMG_0750.mov', 0.5, 1.00, 1.04, .5, .5),
    (2, 'IMG_0748.mov', 5.0, 1.00, 1.04, .5, .5),
    (2, 'IMG_0761.mov', 58.9, 1.22, 1.26, .5, .75),     # devi + diya
    (2, 'IMG_0748.mov', 11.5, 1.00, 1.04, .5, .5),     # milk
    (2, 'IMG_0748.mov', 16.0, 1.00, 1.04, .5, .5),     # mandir
    # fist opens 2 beats in
    (4, 'IMG_0717.mov', 1.15, 1.00, 1.05, .5, .5),
    (2, 'IMG_0748.mov', 0.0, 1.04, 1.07, .5, .5),      # match cut: mom's palm
    (2, 'IMG_0752.mov', 20.0, 1.08, 1.11, .45, .7),
    (2, 'IMG_0751.mov', 3.0, 1.00, 1.04, .5, .55),
    (2, H_, 2.0, 1.00, 1.03, .5, .5),                  # hands in kanku plates
    (2, H_, 12.52, 1.00, 1.03, .55, .5),               # hands hit wall 1 beat in
    # girl: feet onto thali 3 beats in
    (4, 'IMG_0760.mov', 15.57, 1.00, 1.04, .5, .6),
    # build, every beat
    (1, 'IMG_0760.mov', 19.0, 1.00, 1.02, .5, .6),
    (1, 'IMG_0760.mov', 21.0, 1.00, 1.02, .5, .6),
    (1, 'IMG_0760.mov', 23.0, 1.00, 1.02, .5, .5),
    (1, 'IMG_0760.mov', 24.5, 1.00, 1.02, .5, .5),
    # kumbh lands on her head 2 beats in = 30.56 (singing starts)
    (6, 'IMG_0760.mov', 25.9, 1.00, 1.06, .5, .5),
    (2, 'IMG_0760.mov', 28.0, 1.04, 1.00, .5, .5),
    (2, 'IMG_0760.mov', 33.0, 1.04, 1.00, .45, .55),
    (2, 'IMG_0760.mov', 36.0, 1.00, 1.04, .45, .55),
    (2, 'IMG_0760.mov', 39.0, 1.04, 1.00, .45, .55),
    (4, 'IMG_0760.mov', 143.0, 1.00, 1.04, .5, .55),   # steps in with mom
    (2, 'IMG_0760.mov', 145.5, 1.00, 1.04, .5, .55),
    (4, 'IMG_0760.mov', 169.5, 1.42, 1.48, .63, .62),  # walks in alone
    (2, 'IMG_0760.mov', 173.0, 1.42, 1.48, .6, .62),
    # 41.98 big hit, match cut to mom walking in
    (4, 'IMG_0761.mov', 18.0, 1.00, 1.04, .5, .45),
    (2, 'IMG_0761.mov', 21.0, 1.00, 1.04, .5, .4),
    (2, 'IMG_0761.mov', 23.0, 1.00, 1.04, .5, .4),
    (2, 'IMG_0761.mov', 26.0, 1.00, 1.04, .5, .4),
    (2, 'IMG_0761.mov', 28.5, 1.00, 1.04, .5, .4),
    (2, 'IMG_0761.mov', 33.0, 1.00, 1.04, .5, .5),
    (2, 'IMG_0761.mov', 36.0, 1.00, 1.04, .5, .5),
    # kumbh set down 4 beats in
    (6, 'IMG_0761.mov', 45.4, 1.00, 1.06, .55, .5),
    # details, 2 beats each
    (2, 'IMG_0761.mov', 51.0, 1.04, 1.08, .5, .6),
    (2, 'IMG_0752.mov', 80.0, 1.08, 1.12, .45, .7),
    (2, 'IMG_0749.mov', 8.0, 1.00, 1.04, .5, .5),
    (2, 'IMG_0750.mov', 6.0, 1.00, 1.04, .5, .5),
    (2, 'IMG_0748.mov', 8.5, 1.00, 1.04, .5, .5),
    (2, 'IMG_0748.mov', 14.0, 1.00, 1.04, .5, .5),
    (2, 'IMG_0752.mov', 50.0, 1.08, 1.11, .45, .7),
    (2, 'IMG_0751.mov', 15.0, 1.00, 1.04, .5, .55),
    # burst into the 63.90 hit, every beat
    (1, 'IMG_0761.mov', 52.5, 1.06, 1.08, .5, .6),
    (1, 'IMG_0761.mov', 59.4, 1.04, 1.06, .5, .5),
    (1, 'IMG_0748.mov', 12.5, 1.06, 1.08, .5, .5),
    (1, 'IMG_0748.mov', 17.0, 1.04, 1.06, .5, .5),
    (1, 'IMG_0749.mov', 5.0, 1.04, 1.06, .5, .5),
    (1, 'IMG_0750.mov', 3.0, 1.04, 1.06, .5, .5),
    (1, 'IMG_0751.mov', 18.0, 1.00, 1.02, .5, .55),
    (1, 'IMG_0752.mov', 100.0, 1.08, 1.10, .45, .7),
    # 63.90 big hit
    (4, H_, 13.3, 1.00, 1.04, .5, .5),                 # couple's hand prints
    (4, 'IMG_0761.mov', 27.0, 1.00, 1.04, .5, .4),     # mom smiling
    (4, 'IMG_0751.mov', 7.0, 1.00, 1.04, .5, .55),     # overhead smile
    (2, 'IMG_0761.mov', 48.5, 1.04, 1.08, .55, .5),
    (2, 'IMG_0760.mov', 174.5, 1.42, 1.48, .6, .62),
    (4, 'IMG_0760.mov', 30.0, 1.00, 1.04, .5, .5),
    (4, 'IMG_0761.mov', 1.0, 1.00, 1.04, .5, .45),     # mom lifts kumbh at the door
    # 75.31 big hit: family, to the end
    (None, 'IMG_0804.jpg', 0, 1.00, 1.06, .45, .45),
]


def build_s():
    i0 = int(np.argmin(np.abs(BEATS - START)))
    s, k = [], i0
    for beats, *rest in PLAN:
        s.append((float(BEATS[k]),) + tuple(rest))
        if beats:
            k += beats
    return s


b.S = build_s()
b.S1 = 77.40
b.DUR = b.S1 - b.S0
b.SEG = os.path.join(ROOT, 'segs4')
b.OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v4.mp4')
t = {round(x[0], 2) for x in b.S}
b.FLASHES = [(30.56, 0.20), (41.98, 0.22), (63.90, 0.26), (75.35, 0.26)]
b.BURNS = [(13.55, 1.0), (29.61, 0.85), (52.47, 0.85), (76.70, 1.0)]

if __name__ == '__main__':
    for x in b.S:
        print(f'{x[0]:6.2f} {x[1]} {x[2]}')
    os.makedirs(b.SEG, exist_ok=True)
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'list' in sys.argv:
        sys.exit()
    if 'join' not in sys.argv or only:
        for i in (only or range(len(b.S))):
            b.render(i)
    if not os.path.exists(os.path.join(b.SEG, 'burns.mp4')):
        b.make_burns()
    if not only or 'join' in sys.argv:
        b.join()
