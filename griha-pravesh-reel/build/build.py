#!/usr/bin/env python3
"""Griha pravesh reel: render every segment on the song's beat grid, then join with
beat-centred transitions. Usage: python3 build.py [segment_numbers...]"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, '..', 'media', 'raw')
SONG = os.path.join(ROOT, '..', 'media', 'kumbh-ghadulo-song.mp3')
SEG = os.path.join(ROOT, 'segs')
OUT = os.path.join(ROOT, '..', 'media', 'griha-pravesh-reel.mp4')
FPS = 30
W, H = 1080, 1920
END = 91.80

TM = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,"
      "zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
GRADE = ("eq=contrast=1.05:saturation=1.14:gamma=0.98,"
         "colorbalance=rs=0.03:gs=0.01:bs=-0.04:rm=0.03:gm=0.0:bm=-0.03:rh=0.02:bh=-0.02,"
         "vignette=angle=PI/5")

# (start, kind, source, in_point, zoom_from, zoom_to, cx, cy, transition_in, trans_dur)
# kind: v = vertical video, h = horizontal video (blur fill), p = photo, t = title
# cx, cy = focus point as a fraction of the frame
S = [
    (0.00,  't', None,            0,     1.00, 1.04, .5, .5,  None,       0),
    (2.00,  'v', 'IMG_0717.mov',  0.9,   1.00, 1.08, .5, .5,  'fade',     0.40),
    (4.83,  'p', 'IMG_0710.heic', 0,     1.08, 1.00, .5, .5,  'fade',     0.16),
    (7.71,  'v', 'IMG_0748.mov',  5.2,   1.00, 1.05, .5, .5,  'fade',     0.16),
    (10.61, 'v', 'IMG_0748.mov',  11.0,  1.05, 1.10, .5, .5,  'fade',     0.16),
    (13.42, 'v', 'IMG_0750.mov',  0.0,   1.00, 1.06, .5, .5,  'fade',     0.16),
    (16.32, 'v', 'IMG_0749.mov',  5.0,   1.00, 1.06, .5, .5,  'fade',     0.16),
    (19.16, 'v', 'IMG_0752.mov',  15.0,  1.10, 1.16, .45, .7, 'fade',     0.16),
    (21.99, 'p', 'IMG_0756.jpg',  0,     1.00, 1.08, .5, .5,  'fade',     0.16),
    (24.85, 'h', 'IMG_0785.mov',  2.0,   1.55, 1.65, .5, .5,  'fade',     0.16),
    (27.70, 'h', 'IMG_0785.mov',  12.5,  1.55, 1.65, .5, .5,  'fade',     0.16),
    (30.56, 'v', 'IMG_0760.mov',  24.0,  1.00, 1.08, .5, .5,  'fadewhite', 0.30),
    (36.27, 'v', 'IMG_0760.mov',  33.0,  1.06, 1.12, .45, .55, 'fade',     0.16),
    (42.00, 'v', 'IMG_0760.mov',  142.8, 1.00, 1.06, .5, .55, 'fade',     0.16),
    (47.72, 'v', 'IMG_0760.mov',  169.0, 1.42, 1.50, .63, .62, 'fade',    0.16),
    (53.43, 'v', 'IMG_0761.mov',  2.5,   1.00, 1.06, .5, .5,  'fade',     0.16),
    (59.14, 'v', 'IMG_0761.mov',  17.7,  1.00, 1.05, .5, .5,  'fade',     0.16),
    (62.00, 'v', 'IMG_0761.mov',  25.0,  1.00, 1.05, .5, .4,  'fade',     0.16),
    (64.85, 'v', 'IMG_0761.mov',  36.0,  1.00, 1.05, .5, .5,  'fade',     0.16),
    (67.71, 'v', 'IMG_0761.mov',  46.0,  1.00, 1.05, .5, .5,  'fade',     0.16),
    (70.57, 'v', 'IMG_0761.mov',  50.0,  1.00, 1.08, .5, .5,  'fade',     0.16),
    (76.28, 'p', 'IMG_0766.heic', 0,     1.00, 1.07, .5, .45, 'fade',     0.16),
    (79.13, 'p', 'IMG_0798.jpg',  0,     1.07, 1.00, .5, .45, 'fade',     0.16),
    (81.99, 'p', 'IMG_0802.jpg',  0,     1.00, 1.07, .5, .5,  'fade',     0.16),
    (84.85, 'p', 'IMG_0803.jpg',  0,     1.00, 1.07, .45, .45,'fade',     0.16),
    (87.72, 'p', 'IMG_0804.jpg',  0,     1.00, 1.08, .45, .45,'circleopen', 0.50),
]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-3000:])


def zoompan(z0, z1, cx, cy, n, iw, ih):
    # works on a 2x upscaled frame for smooth sub-pixel motion
    z = f"{z0}+({z1}-{z0})*on/{max(n-1,1)}"
    x = f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))"
    y = f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS}"


def seg_window(i):
    start = S[i][0]
    nxt = S[i + 1][0] if i + 1 < len(S) else END
    d_in = S[i][9]
    d_out = S[i + 1][9] if i + 1 < len(S) else 0
    return start, nxt, d_in, d_out


def render(i):
    start, nxt, d_in, d_out, = seg_window(i)
    _, kind, src, inp, z0, z1, cx, cy, _, _ = S[i]
    length = (nxt - start) + d_in / 2 + d_out / 2
    n = round(length * FPS)
    out = os.path.join(SEG, f'{i:02d}.mp4')
    cover = f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H}"
    zp = zoompan(z0, z1, cx, cy, n, 2 * W, 2 * H)
    enc = ['-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), out]
    if kind == 't':
        fc = (f"[0:v]scale={2*W}:{2*H},{zp},format=yuv420p[bg];"
              f"[1:v]format=rgba,fade=in:st=0.15:d=0.6:alpha=1[tx];"
              f"[bg][tx]overlay=0:0:format=auto,format=yuv420p")
        cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS), '-t', f'{length}', '-i', os.path.join(ROOT, 'title_bg.png'),
               '-loop', '1', '-framerate', str(FPS), '-t', f'{length}', '-i', os.path.join(ROOT, 'title_text.png'),
               '-filter_complex', fc] + enc
    elif kind == 'p':
        src_path = os.path.join(RAW, src)
        if src.endswith('.heic'):
            jpg = os.path.join(SEG, src.replace('.heic', '.jpg'))
            if not os.path.exists(jpg):
                run(['python3', '-I', '-c',
                     "import sys;from pillow_heif import register_heif_opener;from PIL import Image,ImageOps;"
                     "register_heif_opener();ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB').save(sys.argv[2],quality=95)",
                     src_path, jpg])
            src_path = jpg
        vf = f"{cover},{zp},{GRADE},format=yuv420p"
        cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS), '-i', src_path, '-vf', vf] + enc
    else:
        ss = max(0, inp - d_in / 2)
        base = f"fps={FPS},{TM}"
        if kind == 'v':
            fc = f"[0:v]{base},{cover},{zp},{GRADE},format=yuv420p"
        else:  # horizontal: blurred cover behind, full frame centred
            fc = (f"[0:v]{base},split[a][b];"
                  f"[a]scale={W//4}:{H//4}:force_original_aspect_ratio=increase,crop={W//4}:{H//4},boxblur=12:2,"
                  f"scale={2*W}:{2*H},eq=brightness=-0.08[bg];"
                  f"[b]scale={2*W}:-2[fg];[bg][fg]overlay=0:(H-h)/2,{zp},{GRADE},format=yuv420p")
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', f'{ss}', '-i', os.path.join(RAW, src),
               '-filter_complex', fc] + enc
    run(cmd)
    print(f'seg {i:02d} {start:6.2f}-{nxt:6.2f}  {src or "title"}  frames={n}', flush=True)


def join():
    inputs, fc, last = [], [], '[0:v]'
    for i in range(len(S)):
        inputs += ['-i', os.path.join(SEG, f'{i:02d}.mp4')]
    for i in range(1, len(S)):
        t, d = S[i][8], S[i][9]
        off = S[i][0] - d / 2
        lbl = f'[x{i}]'
        fc.append(f"{last}[{i}:v]xfade=transition={t}:duration={d}:offset={off:.4f}{lbl}")
        last = lbl
    fc.append(f"[{len(S)}:a]atrim=0:{END},afade=t=out:st={END-2.3}:d=2.3[a]")
    fc.append(f"{last}trim=0:{END},fade=t=out:st={END-0.6}:d=0.6[v]")
    cmd = ['ffmpeg', '-y', '-v', 'error'] + inputs + ['-i', SONG, '-filter_complex', ';'.join(fc),
           '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '256k',
           '-movflags', '+faststart', OUT]
    run(cmd)
    print('wrote', OUT)


if __name__ == '__main__':
    os.makedirs(SEG, exist_ok=True)
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'join' not in sys.argv:
        for i in (only or range(len(S))):
            render(i)
    if not only or 'join' in sys.argv:
        join()
