#!/usr/bin/env python3
"""10 s sample v2 (song 23.89-33.90): calm cuts on the dhol "dhum".
The low dhol hits come in pairs every 6 beats (23.89/24.38, 26.77/27.24, 29.63/30.09, 32.48/32.95):
each shot starts on the first dhum and its action lands on the second.
No strobe, B&W flicker or light leaks. v6 look. Opens on the girl entering the house.
Usage: python3 build9.py"""
import os
import build8 as s8
import build3 as b

ROOT = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(ROOT, 'segs9')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-sample-10s-v2.mp4')
s8.m.SEG = s8.SEG = SEG
S0, S1, FPS = s8.S0, s8.S1, s8.FPS

SHOTS = [  # (song start, src, in, z0, z1, cx, cy)
    (23.89, 'IMG_0760.mov', 143.0, 1.15, 1.27, .45, .5),    # girl with the kumbh steps in through the door with mom
    (26.77, 'IMG_0760.mov', 16.53, 1.10, 1.0, .5, .6),     # feet land on the kanku thali on the second dhum (27.24)
    (29.63, 'IMG_0760.mov', 26.40, 1.28, 1.14, .55, .42),  # kumbh settles on her head on the second dhum (30.09)
    (32.48, 'IMG_0761.mov', 15.5, 1.0, 1.06, .5, .45),     # mom walks in with the kumbh
]
FLASHES = [(30.09, .14)]


def main():
    os.makedirs(SEG, exist_ok=True)
    for i, (t0, src, inp, z0, z1, cx, cy) in enumerate(SHOTS):
        t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else S1
        s8.shot(i, t0, t1, src, inp, z0, z1, cx, cy)
    lst = os.path.join(SEG, 'list.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{k:02d}.mp4'\n" for k in range(len(SHOTS)))
    DUR = S1 - S0
    fl = '+'.join(f"{a}*gte(t,{t - S0:.3f})*exp(-max(0,t-{t - S0:.3f})/0.08)" for t, a in FLASHES)
    fc = (f"[0:v]setpts=PTS-STARTPTS,eq=brightness='{fl}':eval=frame,fade=t=in:st=0:d=0.2,"
          f"fade=t=out:st={DUR - 0.5:.2f}:d=0.5,trim=0:{DUR:.3f}[v];"
          f"[1:a]atrim={S0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.1,afade=t=out:st={DUR - 0.8:.2f}:d=0.8[a]")
    b.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', b.SONG,
           '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT])
    small = OUT.replace('.mp4', '-small.mp4')
    b.run(['ffmpeg', '-y', '-v', 'error', '-i', OUT, '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', '24',
           '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', small])
    print('wrote', OUT, small)


if __name__ == '__main__':
    main()
