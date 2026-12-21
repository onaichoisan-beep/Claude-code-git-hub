#!/usr/bin/env python3
"""Griha pravesh reel v3 (~64 s): v1 look, moving shots only, hard cuts on the song's
real hits, 4 film burns, soft flashes on the big hits, match cuts.
Song window 13.42-77.40 s. Shot times below are SONG times.
Usage: python3 build3.py [segment_numbers...] [join]"""
import os, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, '..', 'media', 'raw')
SONG = os.path.join(ROOT, '..', 'media', 'kumbh-ghadulo-song.mp3')
SEG = os.path.join(ROOT, 'segs3')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v3.mp4')
FPS, W, H = 30, 1080, 1920
S0, S1 = 13.42, 77.40           # song window
DUR = S1 - S0

TM = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,"
      "zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
GRADE = ("eq=contrast=1.05:saturation=1.14:gamma=0.98,"
         "colorbalance=rs=0.03:gs=0.01:bs=-0.04:rm=0.03:gm=0.0:bm=-0.03:rh=0.02:bh=-0.02,"
         "vignette=angle=PI/5")

# song_start, source, in_point, z0, z1, cx, cy
# source prefix 'h:' = horizontal clip shown as a 4:5 crop with soft blur fill
S = [
    # -- details, camera moving --
    (13.42, 'IMG_0749.mov', 3.0,   1.00, 1.05, .5, .5),   # kalash reveal (burn in)
    (15.33, 'IMG_0750.mov', 0.3,   1.00, 1.05, .5, .5),   # paan + laddoo, pans to kalash
    (17.71, 'IMG_0748.mov', 5.4,   1.00, 1.05, .5, .5),   # counter glide
    (19.16, 'IMG_0717.mov', 0.22,  1.00, 1.06, .5, .5),   # kid's fist opens on the 21.04 hit
    (22.43, 'IMG_0748.mov', 0.0,   1.04, 1.08, .5, .5),   # MATCH CUT: kid palm -> mom's गृह प्रवेश palm
    (23.19, 'h:IMG_0785.mov', 12.97, 1.00, 1.04, .55, .5),  # hands hit the wall (flash)
    (25.31, 'IMG_0752.mov', 20.0,  1.08, 1.12, .45, .7),  # swastik being drawn
    # -- the girl --
    (26.75, 'IMG_0760.mov', 16.5,  1.00, 1.05, .5, .6),   # feet onto the kanku thali on 27.24
    (29.62, 'IMG_0760.mov', 25.91, 1.00, 1.06, .5, .5),   # kumbh lands on her head at 30.56 (burn in, flash)
    (31.75, 'IMG_0760.mov', 33.0,  1.06, 1.02, .45, .55), # standing with kumbh, parents beside
    (35.29, 'IMG_0760.mov', 143.0, 1.00, 1.05, .5, .55),  # steps in with mom
    (39.20, 'IMG_0760.mov', 169.5, 1.42, 1.50, .63, .62), # walks in alone
    # -- mom (MATCH CUT: girl walking in -> mom walking in) --
    (41.98, 'IMG_0761.mov', 18.0,  1.00, 1.05, .5, .45),
    (46.02, 'IMG_0761.mov', 22.5,  1.00, 1.05, .5, .4),
    (48.15, 'IMG_0761.mov', 26.0,  1.00, 1.04, .5, .4),   # lowers kumbh into her hands, smiling
    (50.62, 'IMG_0761.mov', 33.0,  1.00, 1.05, .5, .5),   # into the kitchen
    (53.42, 'IMG_0761.mov', 43.29, 1.00, 1.08, .55, .5),  # kumbh set down on 57.43
    # -- detail burst into the 63.90 hit --
    (58.19, 'IMG_0761.mov', 52.0,  1.06, 1.10, .5, .6),   # rangoli (burn in)
    (59.11, 'IMG_0761.mov', 57.0,  1.00, 1.05, .5, .5),   # devi photo + diya
    (61.03, 'IMG_0750.mov', 4.5,   1.04, 1.08, .5, .5),
    (61.49, 'IMG_0748.mov', 12.0,  1.06, 1.10, .5, .5),   # milk
    (61.99, 'IMG_0748.mov', 17.0,  1.04, 1.08, .5, .5),   # mandir
    (63.18, 'IMG_0749.mov', 7.0,   1.04, 1.08, .5, .5),   # kalash
    (63.90, 'h:IMG_0785.mov', 13.3, 1.00, 1.04, .5, .5),  # couple's hand prints (flash)
    # -- ending --
    (66.75, 'IMG_0761.mov', 27.0,  1.00, 1.05, .5, .4),   # mom close, smiling
    (69.61, 'IMG_0751.mov', 7.0,   1.00, 1.05, .5, .55),  # overhead, she looks up and smiles
    (72.46, 'IMG_0760.mov', 172.5, 1.42, 1.50, .6, .62),  # girl walking in
    (75.31, 'IMG_0804.jpg', 0,     1.00, 1.07, .45, .45), # family (flash, burn out)
]
FLASHES = [(23.19, 0.30), (30.56, 0.22), (63.90, 0.30), (75.31, 0.28)]   # song time, strength
BURNS = [(13.55, 1.0), (29.62, 0.9), (58.19, 0.9), (76.70, 1.0)]         # song time, strength


def run(cmd, inp=None):
    r = subprocess.run(cmd, capture_output=True, input=inp)
    if r.returncode:
        sys.exit(' '.join(map(str, cmd))[:300] + '\n' + r.stderr.decode()[-3000:])


def fr(song_t):
    return round((song_t - S0) * FPS)


def zoompan(z0, z1, cx, cy, n):
    z = f"{z0}+({z1}-{z0})*on/{max(n-1,1)}"
    x = f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))"
    y = f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS}"


def render(i):
    t0, src, inp, z0, z1, cx, cy = S[i]
    t1 = S[i + 1][0] if i + 1 < len(S) else S1
    n = fr(t1) - fr(t0)
    out = os.path.join(SEG, f'{i:02d}.mp4')
    cover = f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H}"
    tail = f"{zoompan(z0, z1, cx, cy, n)},{GRADE},format=yuv420p"
    enc = ['-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), out]
    if src.endswith('.jpg'):  # photo
        cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS),
               '-i', os.path.join(RAW, src), '-vf', f"{cover},{tail}"] + enc
    elif src.startswith('h:'):
        # 4:5 crop of the landscape clip, full width, soft blurred fill above/below
        fc = (f"[0:v]fps={FPS},{TM},split[a][b];"
              f"[a]scale={W//4}:{H//4}:force_original_aspect_ratio=increase,crop={W//4}:{H//4},"
              f"boxblur=10:2,scale={2*W}:{2*H},eq=brightness=-0.05:saturation=1.1[bg];"
              f"[b]crop=864:1080:(iw-864)*{cx}:0,scale={2*W}:{int(2*W*1.25)}[fg];"
              f"[bg][fg]overlay=0:(H-h)/2,{tail}")
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', f'{inp}', '-i', os.path.join(RAW, src[2:]),
               '-filter_complex', fc] + enc
    else:
        fc = f"[0:v]fps={FPS},{TM},{cover},{tail}"
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', f'{inp}', '-i', os.path.join(RAW, src),
               '-filter_complex', fc] + enc
    run(cmd)
    print(f'seg {i:02d} song {t0:6.2f}-{t1:6.2f} {src} frames={n}', flush=True)


def make_burns():
    """Procedural film burn track: warm light leaks sweeping across the frame,
    black everywhere else (screen-blended on top later)."""
    w, h = 270, 480
    N = fr(S1)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    rng = np.random.default_rng(7)
    out = os.path.join(SEG, 'burns.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-vf', f'scale={W}:{H}:flags=bicubic',
                          '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    blobs = {}
    for k, (t, _) in enumerate(BURNS):
        blobs[k] = [(rng.uniform(-0.3, 0.3), rng.uniform(0.1, 0.9), rng.uniform(0.16, 0.30),
                     rng.choice([0, 1, 2]), rng.uniform(0.8, 1.4)) for _ in range(4)]
    cols = np.array([[255, 110, 25], [255, 190, 70], [220, 45, 20]], np.float32) / 255
    half = 0.55
    for f in range(N):
        t = S0 + f / FPS
        img = np.zeros((h, w, 3), np.float32)
        for k, (tb, strength) in enumerate(BURNS):
            u = (t - tb) / half            # -1..1 across the burn
            if abs(u) >= 1:
                continue
            env = strength * (np.cos(u * np.pi / 2) ** 2)
            side = 1 if k % 2 == 0 else -1
            for (dx, cy, r, ci, sp) in blobs[k]:
                cx = (0.15 if side > 0 else 0.85) + side * (u * sp * 0.6) + dx * 0.5
                d2 = ((xx / w - cx) ** 2) / (r ** 2) + ((yy / h - cy) ** 2) / ((r * 1.8) ** 2)
                img += 0.85 * env * np.exp(-d2)[..., None] * cols[ci] * (0.85 + 0.15 * np.sin(f * 1.7 + ci))
            # edge glow from one side, like light hitting film
            edge = np.clip(1 - (xx / w if side > 0 else 1 - xx / w) * 2.2, 0, 1) ** 2
            img += 0.95 * env * edge[..., None] * cols[0]
        p.stdin.write((np.clip(img, 0, 1) * 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    print('burns done', flush=True)


def join():
    lst = os.path.join(SEG, 'list.txt')
    with open(lst, 'w') as f:
        for i in range(len(S)):
            f.write(f"file '{i:02d}.mp4'\n")
    # soft flashes: short warm-white lift, 2-3 frames, decaying
    fl = '+'.join(f"{a}*gte(t,{t-S0:.3f})*exp(-max(0,t-{t-S0:.3f})/0.06)" for t, a in FLASHES)
    fc = (f"[0:v]setpts=PTS-STARTPTS,format=gbrp[m];[1:v]format=gbrp[b];"
          f"[m][b]blend=all_mode=screen,format=yuv420p,"
          f"eq=brightness='{fl}':eval=frame,"
          f"fade=t=in:st=0:d=0.25,fade=t=out:st={DUR-0.9:.2f}:d=0.9,trim=0:{DUR:.3f}[v];"
          f"[2:a]atrim={S0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.35,"
          f"afade=t=out:st={DUR-1.8:.2f}:d=1.8[a]")
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
           '-i', os.path.join(SEG, 'burns.mp4'), '-i', SONG, '-filter_complex', fc,
           '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k',
           '-movflags', '+faststart', OUT]
    run(cmd)
    print('wrote', OUT)


if __name__ == '__main__':
    os.makedirs(SEG, exist_ok=True)
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'join' not in sys.argv or only:
        for i in (only or range(len(S))):
            render(i)
    if 'burns' in sys.argv or not os.path.exists(os.path.join(SEG, 'burns.mp4')):
        make_burns()
    if not only or 'join' in sys.argv:
        join()
