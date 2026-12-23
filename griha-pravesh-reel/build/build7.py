#!/usr/bin/env python3
"""Griha pravesh reel: two 20 s style samples for the client (song 13.42-33.41 s).
A = traditional with spice: hook flash-forward + rewind, speed ramps snapping on the beat,
    Gujarati text on the hits, warmer/brighter grade, bell + whoosh sound design.
B = trendy: everything in A plus a freeze-frame sticker cutout, faster 1-beat burst,
    split-screen triptych, punch-ins with a little shake, reversed-audio rewind and a riser.
Usage: python3 build7.py A|B [text] [seg N...] [join]"""
import os, sys, subprocess, json, math
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import build3 as b

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW, FPS, W, H, TM = b.RAW, b.FPS, b.W, b.H, b.TM
MEDIA = os.path.join(ROOT, '..', 'media')
BEATS = np.loadtxt(os.path.join(ROOT, '..', 'beat-markers.csv'), delimiter=',', skiprows=1, usecols=0)
K0 = int(np.argmin(np.abs(BEATS - 13.42)))
S0, S1 = float(BEATS[K0]), float(BEATS[K0 + 42])          # 13.42 .. 33.41 (20 s)
GRADE = ("eq=contrast=1.07:brightness=0.025:saturation=1.22:gamma=1.07,"
         "colorbalance=rs=0.04:gs=0.01:bs=-0.05:rm=0.05:gm=0.01:bm=-0.05:rh=0.03:bh=-0.03,"
         "curves=master='0/0 0.25/0.27 0.75/0.80 1/1',vignette=angle=PI/6")


def T(i):            # song time of beat i of the sample
    return float(BEATS[K0 + i])


def fr(t):
    return round((t - S0) * FPS)


def nfr(b0, b1):
    return fr(T(b1)) - fr(T(b0))


# A clip shot: pieces = [(beats, speed)], anchor = (piece_index, source time at that piece's start)
def clip(b0, src, pieces, anchor, z0=1.0, z1=1.12, cx=.5, cy=.5, **kw):
    return dict(kind='clip', b0=b0, src=src, pieces=pieces, anchor=anchor, z0=z0, z1=z1, cx=cx, cy=cy, **kw)


def simple(b0, beats, src, inp, z0, z1, cx=.5, cy=.5):
    return clip(b0, src, [(beats, 1.0)], (0, inp), z0, z1, cx, cy)


STICKER_BOX = (504, 530, 786, 1540)   # girl + kumbh column in the 1080x1920 frame
HOOK_LAND = 26.88   # kumbh settles on her head (IMG_0760)
FEET_LAND = 17.0    # her feet touch the kanku thali (IMG_0760)
WALL_HIT = 13.0     # hands hit the wall (IMG_0785)


def plan(style):
    s = []
    if style == 'A':
        s.append(clip(0, 'IMG_0760.mov', [(2, 0.4), (2, 1.0)], (1, HOOK_LAND), 1.32, 1.2, .45, .42))
    else:
        s.append(clip(0, 'IMG_0760.mov', [(2, 0.4), (2, 'sticker')], (1, HOOK_LAND), 1.32, 1.24, .45, .42))
    s.append(dict(kind='rewind', b0=4, src='IMG_0760.mov', a=14.0, b=HOOK_LAND - 0.1, z0=1.2, z1=1.05,
                  cx=.45, cy=.45, rgb=style == 'B'))
    if style == 'A':
        s += [simple(6, 2, 'IMG_0749.mov', 2.6, 1.0, 1.12),
              simple(8, 2, 'IMG_0750.mov', 0.0, 1.12, 1.0),
              simple(10, 2, 'IMG_0751.mov', 0.0, 1.0, 1.12, cy=.55)]
    else:   # 1-beat burst
        s += [simple(6, 1, 'IMG_0749.mov', 2.6, 1.0, 1.06),
              simple(7, 1, 'IMG_0750.mov', 0.0, 1.06, 1.0),
              simple(8, 1, 'IMG_0751.mov', 0.0, 1.0, 1.06, cy=.55),
              simple(9, 1, 'IMG_0748.mov', 10.6, 1.06, 1.0),
              simple(10, 1, 'IMG_0752.mov', 35.0, 1.08, 1.14, .45, .7),
              simple(11, 1, 'IMG_0749.mov', 4.6, 1.06, 1.0)]
    s += [simple(12, 2, 'IMG_0717.mov', 1.62, 1.0, 1.1),                       # fist opens on beat 13
          simple(14, 3, 'IMG_0748.mov', 0.0, 1.1, 1.0),                        # match cut: गृह प्रवेश palm
          clip(17, 'h:IMG_0785.mov', [(1, 0.4), (2, 1.0)], (1, WALL_HIT), 1.0, 1.1, .55)]
    if style == 'A':
        s += [simple(20, 2, 'IMG_0752.mov', 25.0, 1.18, 1.08, .45, .7),
              simple(22, 2, 'IMG_0748.mov', 5.6, 1.0, 1.1)]
    else:
        s.append(dict(kind='triptych', b0=20, b1=24, z0=1.0, z1=1.0, cx=.5, cy=.5,
                      clips=[('IMG_0752.mov', 25.0, .45), ('IMG_0748.mov', 5.6, .5), ('IMG_0749.mov', 6.6, .5)]))
    s += [simple(24, 6, 'IMG_0760.mov', 10.0, 1.0, 1.15, .5, .55),            # girl arrives at the door
          clip(30, 'IMG_0760.mov', [(4, 1.0), (2, 0.45), (2, 1.0)], (2, FEET_LAND), 1.15, 1.0, .5, .6),
          simple(38, 4, 'IMG_0760.mov', 29.0, 1.0, 1.12, .45, .45)]
    for i, x in enumerate(s):
        x['b1'] = s[i + 1]['b0'] if i + 1 < len(s) else 42
    return s


STYLE = 'B' if 'B' in sys.argv[1:2] else 'A'
SEG = os.path.join(ROOT, f'segs7{STYLE.lower()}')
OUT = os.path.join(MEDIA, f'griha-pravesh-sample-{STYLE}.mp4')
TEXTS = [  # (name, beat in, beat out, y centre)
    ('t1', 2, 4, 330), ('t2', 14, 17, 1500), ('t3', 36, 42, 1460)]
FLASHES = [(T(2), .26), (T(18), .26), (T(36), .22)]
BURNS = [(T(6) - 0.05, .85), (T(24), .7)]
PUNCH = [(T(2), .07), (T(6), .04), (T(12), .04), (T(18), .08), (T(24), .04), (T(30), .04), (T(36), .07)]
BELLS = [T(2), T(18), T(36)]


def ff(args):
    b.run(['ffmpeg', '-y', '-v', 'error'] + args)


def cover(w=W, h=H):
    return f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"


def base_chain(src):
    if src.startswith('h:'):
        return (f"fps={FPS},{TM},split[a][b];[a]scale={W//4}:{H//4}:force_original_aspect_ratio=increase,"
                f"crop={W//4}:{H//4},boxblur=10:2,scale={W}:{H},eq=brightness=-0.05:saturation=1.1[bg];"
                f"[b]crop=864:1080:(iw-864)*0.55:0,scale={W}:{int(W*1.25)}[fg];[bg][fg]overlay=0:(H-h)/2")
    return f"fps={FPS},{TM},{cover()}"


def src_path(src):
    return os.path.join(RAW, src.replace('h:', ''))


def piece_file(i, j):
    return os.path.join(SEG, f'{i:02d}_{j}.mp4')


def render_piece(i, j, src, inp, speed, n):
    out = piece_file(i, j)
    sp = f",setpts=(PTS-STARTPTS)/{speed},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" \
        if speed < 1 else ''
    fc = f"[0:v]{base_chain(src)}{sp}"
    ff(['-ss', f'{inp:.3f}', '-t', f'{n / FPS * speed + 0.6:.3f}', '-i', src_path(src), '-filter_complex', fc,
        '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', out])
    return out


def still(src, t):
    """One tone-mapped 1080x1920 frame as a PIL image."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', src_path(src), '-vf', base_chain(src),
                          '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombytes('RGB', (W, H), raw)


def render_sticker(i, j, src, t, n):
    """Freeze frame: girl + kumbh cut out with a white sticker outline, popping off a dimmed background."""
    from rembg import remove
    base = still(src, t)
    cut = remove(base)                                   # RGBA
    a = cut.getchannel('A').point(lambda v: 255 if v > 110 else 0)
    from PIL import ImageDraw
    keep = Image.new('L', (W, H), 0)
    ImageDraw.Draw(keep).rounded_rectangle(STICKER_BOX, radius=60, fill=255)   # girl + kumbh only
    a = Image.composite(a, keep, keep)
    big = a.filter(ImageFilter.MaxFilter(23)).filter(ImageFilter.GaussianBlur(1.5))
    st = Image.new('RGBA', (W, H), (255, 252, 246, 0)); st.putalpha(big)
    body = base.convert('RGBA'); body.putalpha(a.filter(ImageFilter.GaussianBlur(0.8)))
    st.alpha_composite(body)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(big.point(lambda v: int(v * .5)).filter(ImageFilter.GaussianBlur(20)))
    bx = big.getbbox(); ccx, ccy = (bx[0] + bx[2]) // 2, (bx[1] + bx[3]) // 2
    dim = ImageEnhance.Color(ImageEnhance.Brightness(base.filter(ImageFilter.GaussianBlur(6))).enhance(.5)).enhance(.6)
    out = piece_file(i, j)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '12',
                          '-preset', 'fast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(n):
        u = min(1, f / 4)
        bg = Image.blend(base, dim, u).convert('RGBA')
        k = min(1, f / 5); sc = 1 + 0.09 * (1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2) * (f > 0)  # ease-out-back
        sw, shh = int(W * sc), int(H * sc)
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        layer.alpha_composite(sh, (16, 26))
        layer.alpha_composite(st)
        layer = layer.resize((sw, shh), Image.BICUBIC)
        bg.alpha_composite(layer, (int(ccx - ccx * sc), int(ccy - ccy * sc)))
        p.stdin.write(bg.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    return out


def render_rewind(i, x, n):
    """Fast reverse scrub back through the entry, with motion blur."""
    step = max(1, round((x['b'] - x['a']) * FPS / (n + 2)))
    a = x['b'] - (n + 2) * step / FPS
    rgb = ",rgbashift=rh=-10:bh=10" if x.get('rgb') else ''
    fc = (f"[0:v]fps={FPS},select='not(mod(n\\,{step}))',{TM},{cover()},setpts=N/{FPS}/TB,reverse,"
          f"tmix=frames=3{rgb}")
    out = piece_file(i, 0)
    ff(['-ss', f'{a:.3f}', '-t', f'{x["b"] - a + 0.1:.3f}', '-i', src_path(x['src']), '-filter_complex', fc,
        '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', out])
    return [out]


def render_triptych(i, x):
    """Split screen building up on the beats: 1 panel -> 2 -> 3."""
    n = nfr(x['b0'], x['b1'])
    t1, t2 = (fr(T(x['b0'] + 1)) - fr(T(x['b0']))) / FPS, (fr(T(x['b0'] + 2)) - fr(T(x['b0']))) / FPS
    ins, fc = [], []
    for k, (src, inp, cxk) in enumerate(x['clips']):
        ins += ['-ss', f'{inp}', '-t', f'{n / FPS + .5:.2f}', '-i', src_path(src)]
        fc.append(f"[{k}:v]{base_chain(src)},setpts=PTS-STARTPTS,split=3[f{k}][h{k}][t{k}]")
        fc.append(f"[h{k}]crop=540:{H}:(iw-540)*{cxk}:0[hh{k}]")
        fc.append(f"[t{k}]crop=360:{H}:(iw-360)*{cxk}:0[tt{k}]")
    fc.append("[f1]nullsink;[f2]nullsink;[hh2]nullsink")
    fc.append("[hh0][hh1]hstack=2,drawbox=x=537:y=0:w=6:h=ih:color=0xFFF6E6:t=fill[two]")
    fc.append("[tt0][tt1][tt2]hstack=3,drawbox=x=357:y=0:w=6:h=ih:color=0xFFF6E6:t=fill,"
              "drawbox=x=717:y=0:w=6:h=ih:color=0xFFF6E6:t=fill[three]")
    fc.append(f"[f0][two]overlay=enable='gte(t,{t1:.4f})'[s1];[s1][three]overlay=enable='gte(t,{t2:.4f})'")
    out = piece_file(i, 0)
    ff(ins + ['-filter_complex', ';'.join(fc), '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '12',
              '-preset', 'fast', '-pix_fmt', 'yuv420p', out])
    return [out]


def ezoom(z0, z1, cx, cy, n):
    e = f"(1-cos(PI*on/{max(n - 1, 1)}))/2"
    z = f"{z0}+({z1}-{z0})*{e}"
    return (f"zoompan=z='{z}':x='max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2))':"
            f"y='max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2))':d=1:s={W}x{H}:fps={FPS}")


def render(i, x):
    n = nfr(x['b0'], x['b1'])
    if x['kind'] == 'rewind':
        files = render_rewind(i, x, n)
    elif x['kind'] == 'triptych':
        files = render_triptych(i, x)
    else:
        # source in-points for each piece from the anchor
        durs = [(nfr(x['b0'] + sum(p[0] for p in x['pieces'][:j]),
                     x['b0'] + sum(p[0] for p in x['pieces'][:j + 1]))) for j in range(len(x['pieces']))]
        spd = [p[1] if p[1] != 'sticker' else 0 for p in x['pieces']]
        ai, at = x['anchor']
        ins = [0.0] * len(durs)
        ins[ai] = at
        for j in range(ai - 1, -1, -1):
            ins[j] = ins[j + 1] - durs[j] / FPS * spd[j]
        for j in range(ai + 1, len(durs)):
            ins[j] = ins[j - 1] + durs[j - 1] / FPS * spd[j - 1]
        files = []
        for j, (nn, sp, t) in enumerate(zip(durs, [p[1] for p in x['pieces']], ins)):
            if sp == 'sticker':
                files.append(render_sticker(i, j, x['src'], t, nn))
            else:
                files.append(render_piece(i, j, x['src'], t, sp, nn))
    ins = sum([['-i', f] for f in files], [])
    cat = ''.join(f'[{k}:v]' for k in range(len(files))) + f'concat=n={len(files)}:v=1:a=0,'
    fc = f"{cat}scale={2 * W}:{2 * H},{ezoom(x['z0'], x['z1'], x['cx'], x['cy'], n)},{GRADE},format=yuv420p"
    ff(ins + ['-filter_complex', fc, '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '14',
              '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), os.path.join(SEG, f'{i:02d}.mp4')])
    print(f"seg {i:02d} {T(x['b0']):6.2f}-{T(x['b1']):6.2f} {x['kind']} {x.get('src', '')} frames={n}", flush=True)


# ---------- text ----------
TEXT_HTML = {
    't1': ("<div class='g' style='font-size:156px;font-weight:700;color:#FFE7B0'>ગૃહ પ્રવેશ</div>"
           "<div class='l' style='font-size:34px;letter-spacing:.55em;margin-top:6px'>GRIHA PRAVESH</div>"),
    't2': ("<div class='g' style='font-size:74px;font-weight:600'>નવું ઘર, નવી શરૂઆત</div>"
           "<div class='l' style='font-size:32px;letter-spacing:.3em;margin-top:10px'>NEW HOME · NEW BEGINNINGS</div>"),
    't3': ("<div class='l' style='font-size:104px;letter-spacing:.02em'>Welcome home</div>"
           "<div class='g' style='font-size:46px;font-weight:600;color:#FFE7B0;margin-top:4px'>✦ શુભ ગૃહ પ્રવેશ ✦</div>"),
}


def render_texts():
    fonts = os.path.abspath(os.path.join(MEDIA, 'fonts'))
    for name, body in TEXT_HTML.items():
        html = os.path.join(SEG, f'{name}.html')
        with open(html, 'w') as f:
            f.write(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url('file://{fonts}/NotoSerifGujarati.ttf');}}
@font-face{{font-family:L;src:url('file://{fonts}/Rasa.ttf');}}
html,body{{margin:0;width:{W}px;height:420px;background:transparent}}
.w{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
color:#FFF6E6;text-align:center;text-shadow:0 2px 6px rgba(0,0,0,.55),0 6px 28px rgba(0,0,0,.45)}}
.g{{font-family:G;line-height:1.15}} .l{{font-family:L;line-height:1.1}}
</style></head><body><div class="w">{body}</div></body></html>""")
    js = os.path.join(SEG, 'shot.js')
    with open(js, 'w') as f:
        f.write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:%d,height:420}});
for(const n of process.argv.slice(2)){await p.goto('file://'+n+'.html');await p.waitForTimeout(300);
await p.screenshot({path:n+'.png',omitBackground:true});}await b.close();})();""" % W)
    b.run(['node', js] + [os.path.join(SEG, n) for n in TEXT_HTML])
    print('texts rendered', flush=True)


def text_clip(name, n):
    """Pop-in / hold / fade-out animation of one text PNG, as a ProRes 4444 clip with alpha."""
    img = Image.open(os.path.join(SEG, f'{name}.png')).convert('RGBA')
    out = os.path.join(SEG, f'{name}.mov')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x420',
                          '-r', str(FPS), '-i', '-', '-c:v', 'prores_ks', '-profile:v', '4444',
                          '-pix_fmt', 'yuva444p10le', out], stdin=subprocess.PIPE)
    for f in range(n):
        u = min(1, f / 6); e = 1 - (1 - u) ** 3
        fade = min(1, (n - 1 - f) / 6)
        sc = 1.12 - 0.12 * e
        im = img.resize((int(W * sc), int(420 * sc)), Image.BICUBIC)
        fr_ = Image.new('RGBA', (W, 420))
        fr_.alpha_composite(im, ((W - im.width) // 2, (420 - im.height) // 2 + int(18 * (1 - e))))
        alpha = fr_.getchannel('A').point(lambda v: int(v * e * fade))
        fr_.putalpha(alpha)
        p.stdin.write(fr_.tobytes())
    p.stdin.close(); p.wait()
    return out


# ---------- sound design ----------
SR = 48000


def sfx_track():
    from scipy.signal import butter, sosfilt
    N = int((S1 - S0) * SR) + SR
    out = np.zeros(N)
    rng = np.random.default_rng(3)

    def at(t):
        return int((t - S0) * SR)

    def bell(t0, gain):
        L = int(2.6 * SR); tt = np.arange(L) / SR
        y = sum(a * np.exp(-tt / d) * np.sin(2 * np.pi * 1180 * r * tt + ph)
                for r, a, d, ph in [(1, 1, 1.6, 0), (2.32, .55, .9, 1), (4.25, .3, .45, 2), (6.63, .18, .25, 3), (.5, .35, 2.2, 0)])
        y += np.exp(-tt / .004) * rng.normal(0, .6, L)        # strike
        s = at(t0); out[s:s + L] += gain * y[:N - s]

    def whoosh(t0, dur, gain, up=True):
        L = int(dur * SR); x = rng.normal(0, 1, L); y = np.zeros(L); blk = 1024
        for k in range(0, L, blk):
            u = k / L; f = 300 + 3200 * (u if up else 1 - u)
            sos = butter(2, [f * .6, min(f * 1.6, 20000)], 'bandpass', fs=SR, output='sos')
            y[k:k + blk] = sosfilt(sos, x[k:k + blk])
        env = np.sin(np.pi * np.linspace(0, 1, L)) ** 1.5
        s = at(t0); out[s:s + L] += gain * y * env / (np.abs(y).max() + 1e-9)

    for t in BELLS:
        bell(t, .16)
    whoosh(T(4) - .05, T(6) - T(4) + .1, .30, up=False)       # rewind
    whoosh(T(2) - .45, .5, .16)                                # into hook landing
    whoosh(T(17) - .2, .45, .14)                               # into wall slam
    if STYLE == 'B':
        whoosh(T(30), T(36) - T(30), .18)                      # riser into vocals
        whoosh(T(20) - .1, .3, .12); whoosh(T(21) - .1, .3, .12); whoosh(T(22) - .1, .3, .12)  # panels
    path = os.path.join(SEG, 'sfx.wav')
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    import wave
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return path


def join(sh):
    b.S0, b.S1, b.SEG, b.BURNS = S0, S1, SEG, BURNS
    if not os.path.exists(os.path.join(SEG, 'burns.mp4')):
        b.make_burns()
    lst = os.path.join(SEG, 'list.txt')
    with open(lst, 'w') as f:
        for i in range(len(sh)):
            f.write(f"file '{i:02d}.mp4'\n")
    DUR = S1 - S0
    ins = ['-f', 'concat', '-safe', '0', '-i', lst, '-i', os.path.join(SEG, 'burns.mp4'),
           '-i', b.SONG, '-i', sfx_track()]
    fl = '+'.join(f"{a}*gte(t,{t - S0:.3f})*exp(-max(0,t-{t - S0:.3f})/0.06)" for t, a in FLASHES)
    v = (f"[0:v]setpts=PTS-STARTPTS,format=gbrp[m];[1:v]format=gbrp[bu];[m][bu]blend=all_mode=screen,"
         f"format=yuv420p,eq=brightness='{fl}':eval=frame")
    if STYLE == 'B':   # punch-ins + short shake on the hits
        zz = '+'.join(f"{a}*gte(in,{fr(t)})*exp(-(in-{fr(t)})/4)" for t, a in PUNCH)
        sk = '+'.join(f"gte(in,{fr(t)})*exp(-(in-{fr(t)})/5)" for t, a in PUNCH if a >= .07)
        v += (f",scale={W * 2}:{H * 2},zoompan=z='1.02+{zz}':"
              f"x='iw/2-iw/zoom/2+18*({sk})*sin(in*2.1)':y='ih/2-ih/zoom/2+14*({sk})*cos(in*2.7)':"
              f"d=1:s={W}x{H}:fps={FPS}")
    v += "[v0]"
    fc = [v]
    last = 'v0'
    for k, (name, bi, bo, yc) in enumerate(TEXTS):
        n = nfr(bi, bo)
        ins += ['-i', text_clip(name, n)]
        idx = 4 + k
        fc.append(f"[{idx}:v]setpts=PTS-STARTPTS+{(fr(T(bi))) / FPS:.4f}/TB[tx{k}]")
        fc.append(f"[{last}][tx{k}]overlay=0:{yc - 210}:eof_action=pass[v{k + 1}]")
        last = f'v{k + 1}'
    fc.append(f"[{last}]fade=t=in:st=0:d=0.12,fade=t=out:st={DUR - 0.7:.2f}:d=0.7,trim=0:{DUR:.3f}[v]")
    song = f"[2:a]atrim={S0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.12,afade=t=out:st={DUR - 1.2:.2f}:d=1.2"
    if STYLE == 'B':   # rewind: duck the song and play the hook's audio backwards
        r0, r1 = T(4) - S0, T(6) - S0
        song += f",volume='if(between(t,{r0:.3f},{r1:.3f}),0.3,1)':eval=frame[sg];"
        song += (f"[2:a]atrim={S0}:{T(4)},asetpts=PTS-STARTPTS,areverse,atempo=2.0,"
                 f"atrim=0:{r1 - r0:.3f},afade=t=out:st={r1 - r0 - .15:.3f}:d=0.15,volume=0.7,"
                 f"adelay={int(r0 * 1000)}|{int(r0 * 1000)}[rv];[sg][rv]amix=2:normalize=0:duration=first[sg2]")
        song_lbl = 'sg2'
    else:
        song += '[sg2]'; song_lbl = 'sg2'
    fc.append(song)
    fc.append(f"[3:a]aformat=channel_layouts=stereo,atrim=0:{DUR:.3f}[fx];[{song_lbl}][fx]amix=2:normalize=0:duration=first,"
              f"alimiter=limit=0.95[a]")
    b.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
          '-c:v', 'libx264', '-crf', '19', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
          '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT])
    print('wrote', OUT, flush=True)


if __name__ == '__main__':
    os.makedirs(SEG, exist_ok=True)
    sh = plan(STYLE)
    args = sys.argv[2:]
    if 'list' in args:
        for i, x in enumerate(sh):
            print(i, f"{T(x['b0']):.2f}-{T(x['b1']):.2f}", x['kind'], x.get('src', ''), x.get('pieces', ''))
        sys.exit()
    only = [int(a) for a in args if a.isdigit()]
    if not args or 'text' in args:
        render_texts()
    if not args or only:
        for i in (only or range(len(sh))):
            render(i, sh[i])
    if not args or 'join' in args:
        join(sh)
