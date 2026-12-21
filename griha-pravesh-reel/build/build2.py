#!/usr/bin/env python3
"""Griha pravesh reel v2: cuts on the song's real hits (not a grid), key actions
landed on accents, variable pacing, punch-ins on the big hits, title over the decor
opening, photo burst on the drum run, 2x2 collage finale.
Usage: python3 build2.py [segment_numbers...] [join]"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, '..', 'media', 'raw')
SONG = os.path.join(ROOT, '..', 'media', 'kumbh-ghadulo-song.mp3')
SEG = os.path.join(ROOT, 'segs2')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel-v2.mp4')
FPS, W, H, END = 30, 1080, 1920, 91.80

TM = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,"
      "zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
GRADE = ("eq=contrast=1.07:saturation=1.18:gamma=0.97,"
         "colorbalance=rs=0.04:gs=0.01:bs=-0.05:rm=0.03:bm=-0.03:rh=0.02:bh=-0.03,"
         "vignette=angle=PI/4.5")

# start, src, in (source second at shot start), z0, z1, cx, cy, extras
# extras: punch=<sec into shot> (zoom kick that settles), flash=<sec into shot>
P = dict
S = [
    # -- intro: decor on the intro hits, title over it --
    (0.00,  'IMG_0749.mov', 4.0,  1.00, 1.06, .5, .5, P()),
    (1.03,  'IMG_0750.mov', 0.0,  1.06, 1.00, .5, .5, P()),
    (2.00,  'IMG_0748.mov', 7.0,  1.00, 1.06, .5, .5, P()),
    (3.44,  'IMG_0748.mov', 16.5, 1.06, 1.00, .5, .5, P()),
    (4.90,  'IMG_0761.mov', 52.0, 1.00, 1.06, .5, .5, P()),
    (6.27,  'IMG_0748.mov', 11.5, 1.06, 1.00, .5, .5, P()),
    (7.69,  'IMG_0752.mov', 85.0, 1.10, 1.16, .45, .7, P()),
    # -- mehndi: palm opens on the 11.04 hit --
    (9.60,  'IMG_0717.mov', 0.66, 1.00, 1.08, .5, .5, P()),
    (13.41, 'IMG_0710.heic', 0,   1.10, 1.00, .5, .5, P(punch=0)),
    # -- doorstep prep --
    (15.33, 'IMG_0752.mov', 20.0, 1.10, 1.16, .45, .7, P()),
    (17.71, 'IMG_0751.mov', 5.0,  1.00, 1.06, .5, .6, P()),
    (19.47, 'IMG_0756.jpg', 0,    1.00, 1.08, .5, .5, P()),
    (21.04, 'h:IMG_0785.mov', 1.0, 1.55, 1.62, .5, .5, P()),
    # hands hit the wall on the 23.19 big hit
    (22.43, 'h:IMG_0785.mov', 12.24, 1.55, 1.65, .5, .5, P(punch=0.76)),
    # -- the girl: feet on thali at 26.75, kumbh on head at 30.56 (singing starts) --
    (25.31, 'IMG_0760.mov', 15.56, 1.00, 1.06, .5, .6, P()),
    (27.24, 'IMG_0760.mov', 23.53, 1.00, 1.10, .5, .5, P(punch=3.32, flash=3.32)),
    (31.75, 'IMG_0760.mov', 33.0, 1.10, 1.04, .45, .55, P()),
    (35.75, 'IMG_0760.mov', 142.8, 1.00, 1.06, .5, .55, P()),
    (39.20, 'IMG_0811.jpg', 0,    1.00, 1.08, .5, .45, P()),
    # -- mom with the kumbh, from the 41.98 big hit --
    (41.98, 'IMG_0761.mov', 1.0,  1.12, 1.18, .5, .45, P(punch=0)),
    (46.02, 'IMG_0761.mov', 19.0, 1.00, 1.06, .5, .5, P()),
    (48.15, 'IMG_0760.mov', 169.5, 1.42, 1.50, .63, .62, P()),
    (50.62, 'IMG_0761.mov', 25.0, 1.00, 1.06, .5, .4, P()),
    # kumbh set down on the 57.43 accent
    (53.42, 'IMG_0761.mov', 43.29, 1.00, 1.10, .55, .5, P()),
    # -- detail burst building into the 63.90 big hit --
    (58.19, 'IMG_0749.mov', 6.0,  1.00, 1.05, .5, .5, P()),
    (59.50, 'IMG_0750.mov', 5.0,  1.00, 1.05, .5, .5, P()),
    (61.03, 'IMG_0761.mov', 57.6, 1.00, 1.06, .5, .5, P()),
    (61.49, 'IMG_0761.mov', 52.0, 1.10, 1.14, .5, .6, P()),
    (61.99, 'IMG_0748.mov', 12.0, 1.10, 1.16, .5, .5, P()),
    (63.18, 'IMG_0748.mov', 17.5, 1.10, 1.16, .5, .5, P()),
    (63.90, 'h:IMG_0785.mov', 13.3, 1.55, 1.62, .5, .5, P(punch=0)),
    (66.75, 'IMG_0766.heic', 0,   1.00, 1.08, .5, .45, P()),
    (69.61, 'IMG_0761.mov', 33.0, 1.00, 1.06, .5, .5, P()),
    (72.46, 'IMG_0761.mov', 29.0, 1.06, 1.00, .5, .4, P()),
    # -- photo burst on the drum run --
    (75.31, 'IMG_0803.jpg', 0,    1.12, 1.04, .45, .45, P(punch=0)),
    (76.28, 'IMG_0799.jpg', 0,    1.00, 1.06, .5, .45, P()),
    (78.18, 'IMG_0802.jpg', 0,    1.06, 1.00, .5, .5, P()),
    (79.12, 'IMG_0756.jpg', 0,    1.12, 1.04, .5, .5, P(punch=0)),
    (80.29, 'IMG_0710.heic', 0,   1.00, 1.06, .5, .5, P()),
    (81.03, 'IMG_0766.heic', 0,   1.06, 1.00, .5, .45, P()),
    # -- collage: a photo drops in on each hit, then the final family shot --
    (81.99, 'grid', 0,            1.00, 1.04, .5, .5, P(punch=0)),
    (86.32, 'IMG_0804.jpg', 0,    1.00, 1.10, .45, .45, P()),
]
GRID = [('IMG_0803.jpg', 0.0), ('IMG_0799.jpg', 0.74), ('IMG_0766.heic', 1.51), ('IMG_0802.jpg', 2.38)]
TITLE_END = 9.60


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(' '.join(cmd)[:400] + '\n' + r.stderr[-3000:])


def frames(t):
    return round(t * FPS)


def photo_path(name):
    p = os.path.join(RAW, name)
    if name.endswith('.heic'):
        jpg = os.path.join(SEG, name.replace('.heic', '.jpg'))
        if not os.path.exists(jpg):
            run(['python3', '-I', '-c',
                 "import sys;from pillow_heif import register_heif_opener;from PIL import Image,ImageOps;"
                 "register_heif_opener();ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB').save(sys.argv[2],quality=95)",
                 p, jpg])
        return jpg
    return p


def zoompan(z0, z1, cx, cy, n, ex):
    z = f"({z0}+({z1}-{z0})*on/{max(n-1,1)})"
    if 'punch' in ex:
        k = round(ex['punch'] * FPS)
        # kick 9% in, settle back over ~10 frames
        z += f"+0.09*gte(on,{k})*pow(max(0,1-(on-{k})/10),2)"
    x = f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))"
    y = f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS}"


def flash(ex):
    if 'flash' not in ex:
        return ''
    t = ex['flash']
    return f",eq=brightness='0.35*gte(t,{t})*max(0,1-(t-{t})/0.18)':eval=frame"


def render(i):
    start, src, inp, z0, z1, cx, cy, ex = S[i]
    nxt = S[i + 1][0] if i + 1 < len(S) else END
    n = frames(nxt) - frames(start)
    out = os.path.join(SEG, f'{i:02d}.mp4')
    cover = f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H}"
    zp = zoompan(z0, z1, cx, cy, n, ex)
    tail = f"{zp},{GRADE}{flash(ex)},format=yuv420p"
    enc = ['-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), out]
    if src == 'grid':
        inputs, fc = [], [f"color=c=0xF3E7CF:s={2*W}x{2*H}:r={FPS}:d={n/FPS+1}[b0]"]
        cw, ch, g = W - 24, H - 24, 16
        pos = [(g, g), (W + 8, g), (g, H + 8), (W + 8, H + 8)]
        for k, (ph, t) in enumerate(GRID):
            inputs += ['-loop', '1', '-framerate', str(FPS), '-i', photo_path(ph)]
            fc.append(f"[{k}:v]scale={cw}:{ch}:force_original_aspect_ratio=increase,crop={cw}:{ch},"
                      f"format=yuva420p,fade=in:st={t}:d=0.12:alpha=1[c{k}]")
            fc.append(f"[b{k}][c{k}]overlay={pos[k][0]}:{pos[k][1]}:enable='gte(t,{t})'[b{k+1}]")
        fc.append(f"[b4]{tail}")
        cmd = ['ffmpeg', '-y', '-v', 'error'] + inputs + ['-filter_complex', ';'.join(fc)] + enc
    elif src.endswith(('.jpg', '.heic', '.png')):
        vf = f"{cover},{tail}"
        cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS), '-i', photo_path(src),
               '-vf', vf] + enc
    else:
        horiz = src.startswith('h:')
        path = os.path.join(RAW, src[2:] if horiz else src)
        base = f"fps={FPS},{TM}"
        if horiz:
            fc = (f"[0:v]{base},split[a][b];"
                  f"[a]scale={W//4}:{H//4}:force_original_aspect_ratio=increase,crop={W//4}:{H//4},boxblur=12:2,"
                  f"scale={2*W}:{2*H},eq=brightness=-0.08[bg];"
                  f"[b]scale={2*W}:-2[fg];[bg][fg]overlay=0:(H-h)/2,{tail}")
        else:
            fc = f"[0:v]{base},{cover},{tail}"
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', f'{inp}', '-i', path, '-filter_complex', fc] + enc
    run(cmd)
    print(f'seg {i:02d} {start:6.2f}-{nxt:6.2f} {src} frames={n}', flush=True)


def join():
    lst = os.path.join(SEG, 'list.txt')
    with open(lst, 'w') as f:
        for i in range(len(S)):
            f.write(f"file '{i:02d}.mp4'\n")
    title = os.path.join(ROOT, 'title_overlay.png')
    fc = (f"[0:v]noise=alls=5:allf=t+u[v0];"
          f"[1:v]format=rgba,fade=in:st=0.1:d=0.5:alpha=1,fade=out:st={TITLE_END-0.7}:d=0.6:alpha=1[tt];"
          f"[v0][tt]overlay=0:0:enable='lt(t,{TITLE_END})',"
          f"trim=0:{END},fade=t=out:st={END-0.7}:d=0.7,format=yuv420p[v];"
          f"[2:a]atrim=0:{END},afade=t=out:st={END-2.3}:d=2.3[a]")
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
           '-loop', '1', '-framerate', str(FPS), '-t', f'{TITLE_END}', '-i', title, '-i', SONG,
           '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17',
           '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k',
           '-movflags', '+faststart', OUT]
    run(cmd)
    print('wrote', OUT)


if __name__ == '__main__':
    os.makedirs(SEG, exist_ok=True)
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'join' not in sys.argv or only:
        for i in (only or range(len(S))):
            render(i)
    if not only or 'join' in sys.argv:
        join()
