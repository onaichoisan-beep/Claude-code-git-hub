#!/usr/bin/env python3
"""10 s sample (song 23.89-33.90) on the v6 base, cut in the style of the two client-approved
references: steady holds on the beat -> half-beat build -> 16th-note strobe with B&W flicker
and a light-leak stutter -> clean drop on the big hit (kumbh lands as the vocals come in).
Usage: python3 build8.py"""
import os, sys
import numpy as np
sys.argv = sys.argv[:1] + ['A']          # build7 reads its style from argv at import
import build3 as b
import build7 as m

ROOT = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(ROOT, 'segs8')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-sample-10s.mp4')
m.SEG, m.GRADE = SEG, b.GRADE           # v6 look
FPS, W, H = m.FPS, m.W, m.H
BEATS = m.BEATS
K0 = int(np.argmin(np.abs(BEATS - 23.89)))
S0, S1 = float(BEATS[K0]), float(BEATS[K0 + 21])   # 23.89 .. 33.90


def T(i):    # beat i of the sample, fractional beats interpolate
    k = int(np.floor(i)); f = i - k
    return float(BEATS[K0 + k] + f * (BEATS[K0 + k + 1] - BEATS[K0 + k]))


def fr(t):
    return round((t - S0) * FPS)


GIRL_CROP = (1.42, .62, .62)
HOLDS = [  # (beat0, beat1, src, in, z0, z1, cx, cy)
    (0, 4, 'IMG_0760.mov', 10.0, 1.0, 1.12, .5, .55),          # girl arrives at the door
    (4, 8, 'IMG_0760.mov', 15.56, 1.12, 1.0, .5, .6),          # lifted onto the thali, feet land on beat 7
]
HALF = [  # half-beat build, beats 8..11
    ('IMG_0749.mov', 6.0, 1.0, .5, .5), ('IMG_0750.mov', 0.3, 1.0, .5, .5), ('IMG_0751.mov', 3.5, 1.0, .5, .55),
    ('IMG_0748.mov', 10.8, 1.0, .5, .5), ('IMG_0752.mov', 35.0, 1.08, .45, .7), ('IMG_0748.mov', 16.0, 1.0, .5, .5)]
STROBE = [  # 16th-note strobe, beats 11..14 (12 slots), odd slots in B&W
    ('IMG_0761.mov', 18.0, 1.0, .5, .45), ('h:IMG_0785.mov', 13.1, 1.0, .5, .5), ('IMG_0751.mov', 7.5, 1.0, .5, .55),
    ('IMG_0761.mov', 2.0, 1.0, .5, .45), ('IMG_0717.mov', 2.4, 1.0, .5, .5), ('IMG_0748.mov', 0.6, 1.0, .5, .5),
    ('IMG_0760.mov', 140.0, 1.0, .5, .55), ('IMG_0761.mov', 47.5, 1.0, .55, .5), ('IMG_0750.mov', 6.5, 1.0, .5, .5),
    ('IMG_0760.mov', 170.5, 1.42, .62, .62), ('IMG_0752.mov', 50.0, 1.08, .45, .7), ('IMG_0761.mov', 58.0, 1.45, .6, .85)]
DROP = (14, 21, 'IMG_0760.mov', 26.84, 1.28, 1.14, .55, .42)   # kumbh lands on her head at the cut (30.56)
LEAK = [T(13.5), T(13.75)]          # light-leak stutter on the last two strobe slots
FLASHES = [(T(11), .18), (T(14), .28)]
BURNS = [(T(14) - 0.3, .55)]   # straddles the cut, clears before the kumbh settles


def shot(i, t0, t1, src, inp, z0, z1, cx, cy, bw=False, leak=False):
    n = fr(t1) - fr(t0)
    f = m.render_piece(i, 0, src, inp, 1.0, n)
    vf = f"scale={2 * W}:{2 * H},{m.ezoom(z0, z1, cx, cy, n)},{b.GRADE}"
    if bw:
        vf += ",hue=s=0,eq=contrast=1.12"
    if leak:   # blown-out warm frame, like the film-light stutter in the reference
        vf += ",eq=brightness=0.32:contrast=0.8:saturation=1.6,colorbalance=rs=.3:gs=.08:bs=-.25"
    m.ff(['-i', f, '-vf', vf + ',format=yuv420p', '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14',
          '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), os.path.join(SEG, f'{i:02d}.mp4')])
    print(f'seg {i:02d} {t0:6.2f}-{t1:6.2f} {src} {"bw" if bw else ""}{"leak" if leak else ""} frames={n}', flush=True)


def main():
    os.makedirs(SEG, exist_ok=True)
    i = 0
    for b0, b1, src, inp, z0, z1, cx, cy in HOLDS:
        shot(i, T(b0), T(b1), src, inp, z0, z1, cx, cy); i += 1
    for k, (src, inp, z, cx, cy) in enumerate(HALF):
        shot(i, T(8 + k / 2), T(8.5 + k / 2), src, inp, z, z + .06, cx, cy); i += 1
    for k, (src, inp, z, cx, cy) in enumerate(STROBE):
        t0 = T(11 + k / 4)
        shot(i, t0, T(11.25 + k / 4), src, inp, z, z + .03, cx, cy, bw=k % 2 == 1, leak=t0 in LEAK); i += 1
    b0, b1, src, inp, z0, z1, cx, cy = DROP
    shot(i, T(b0), T(b1), src, inp, z0, z1, cx, cy); i += 1
    # join
    b.S0, b.S1, b.SEG, b.BURNS = S0, S1, SEG, BURNS
    if not os.path.exists(os.path.join(SEG, 'burns.mp4')):
        b.make_burns()
    lst = os.path.join(SEG, 'list.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{k:02d}.mp4'\n" for k in range(i))
    DUR = S1 - S0
    fl = '+'.join(f"{a}*gte(t,{t - S0:.3f})*exp(-max(0,t-{t - S0:.3f})/0.06)" for t, a in FLASHES)
    fc = (f"[0:v]setpts=PTS-STARTPTS,format=gbrp[m];[1:v]format=gbrp[bu];[m][bu]blend=all_mode=screen,"
          f"format=yuv420p,eq=brightness='{fl}':eval=frame,fade=t=out:st={DUR - 0.5:.2f}:d=0.5,trim=0:{DUR:.3f}[v];"
          f"[2:a]atrim={S0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.1,afade=t=out:st={DUR - 0.8:.2f}:d=0.8[a]")
    b.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', os.path.join(SEG, 'burns.mp4'),
           '-i', b.SONG, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18',
           '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k',
           '-movflags', '+faststart', OUT])
    print('wrote', OUT)


if __name__ == '__main__':
    main()
