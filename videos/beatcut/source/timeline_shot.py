# Editor-style timeline of the real v9 edit, drawn from the project data.
# usage: python3 -I timeline_shot.py <work dir> <out.png>
import sys, json, re, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
S, OUT = sys.argv[1], sys.argv[2]
E = f'{S}/edit'; FD = f'{S}/fonts'
W, H = 2560, 1440
BG, PANEL, GRID, TXT, DIM = (24, 26, 31), (32, 35, 42), (48, 52, 62), (226, 230, 238), (140, 146, 160)
def F(n, s): return ImageFont.truetype(f'{FD}/Poppins-{n}.ttf', s)
f_t, f_h, f_l, f_s, f_xs = F('Bold', 30), F('SemiBold', 20), F('SemiBold', 16), F('SemiBold', 13), F('SemiBold', 11)
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)

# ---------------- data ----------------
plan = sorted(json.load(open(f'{E}/plan_v9.json')), key=lambda x: x['start'])
src = open(f'{E}/composite9.py').read()
heroes = []
for m in re.finditer(r"\((\d+\.\d+),\[\[(.*?)\]\]\),", src[src.index('HEROES=['):src.index('HSPANS')]):
    ws = [(a or b, t, st) for a, b, t, st in re.findall(r"\((?:'([^']+)'|\"([^\"]+)\"),(\d+\.\d+),'(\w+)'\)", m.group(2))]
    big = [w for w, t, st in ws if st != 's']
    heroes.append((min(float(t) for _, t, _ in ws), float(m.group(1)), ' '.join(big) or ws[0][0], [w for w in ws if w[2] != 's']))
HS = [(a - 0.02, b) for a, b, _, _ in heroes]
caps = []
for line in open(f'{E}/captions.txt'):
    for g in line.split('|'):
        ws = [tok.lstrip('^*').rsplit('@', 1) for tok in g.split()]
        if ws: caps.append((float(ws[0][1]), ' '.join(w for w, _ in ws)))
caps = [(t, (caps[i + 1][0] if i + 1 < len(caps) else 131.4), s) for i, (t, s) in enumerate(caps)]
caps = [c for c in caps if not any(a <= c[0] < b for a, b in HS)]
MG = [(0.4, 13.3, 'Brand tag'), (22.45, 30.85, 'Journey tracker'), (51.45, 61.0, 'THE PROBLEM'), (64.45, 66.45, '90 counter'),
      (67.55, 75.4, '2 ways'), (79.3, 99.0, 'WHAT YOU GET checklist'), (103.4, 106.9, '3-month bar'), (119.3, 121.15, 'CTA btn'),
      (124.3, 129.5, 'Website CTA'), (129.6, 131.45, 'Sign-off')]
sfx = [(float(a), b) for a, b in (l.split() for l in open(f'{E}/sfx9_cues.txt'))]
BURNS = [61.143, 82.286, 121.143]; DISS = [127.06, 128.08, 129.08]
END = 138.14
def wave(path, gain=1.0):
    a, sr = sf.read(path); a = a if a.ndim == 1 else a.mean(1); return a * gain, sr
voice, vsr = wave(f'{S}/voice.wav'); music, msr = wave(f'{S}/bgm9.wav', 0.5); fxw, fsr = wave(f'{S}/sfxmix/sfx9.wav')

def thumb(t, h):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', f'{E}/final_v9.mp4', '-frames:v', '1', '-vf', f'scale=-2:{h}',
                        '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    import io; return Image.open(io.BytesIO(r)).convert('RGB')

def is_real(it):
    s = it['src']; return not ('stock/' in s)

# ---------------- generic track renderer ----------------
LBL = 230
def section(x0, y0, x1, t0, t1, tracks, title, ruler_step, playhead=None, keys=None):
    X = lambda t: x0 + LBL + (t - t0) / (t1 - t0) * (x1 - x0 - LBL)
    d.rounded_rectangle((x0, y0, x1, y0 + 36), 6, fill=PANEL); d.text((x0 + 14, y0 + 6), title, font=f_h, fill=TXT)
    y = y0 + 44
    d.rectangle((x0, y, x1, y + 28), fill=PANEL)
    t = np.ceil(t0 / ruler_step) * ruler_step
    while t <= t1 + 1e-6:
        xx = X(t); d.line((xx, y + 16, xx, y + 28), fill=DIM, width=1)
        m, s = divmod(t, 60); lab = f'{int(m)}:{s:04.1f}' if ruler_step < 1 else f'{int(m)}:{int(s):02d}'
        d.text((xx + 3, y + 2), lab, font=f_xs, fill=DIM); t += ruler_step
    y += 32
    for name, h, fn in tracks:
        d.rectangle((x0, y, x0 + LBL - 6, y + h), fill=PANEL); d.text((x0 + 12, y + h / 2 - 10), name, font=f_l, fill=TXT)
        d.rectangle((x0 + LBL, y, x1, y + h), fill=(29, 31, 37))
        d.line((x0 + LBL, y + h, x1, y + h), fill=GRID)
        fn(X, y, h, t0, t1)
        y += h + 4
    if playhead is not None:
        xx = X(playhead); d.line((xx, y0 + 44, xx, y), fill=(255, 70, 70), width=2)
        d.polygon([(xx - 8, y0 + 44), (xx + 8, y0 + 44), (xx, y0 + 56)], fill=(255, 70, 70))
    return y

def clip(X, y, h, a, b, t0, t1, col, label='', font=f_s, tcol=(255, 255, 255), outline=None):
    a, b = max(a, t0), min(b, t1)
    if b <= a: return None
    xa, xb = X(a), X(b)
    d.rounded_rectangle((xa + 1, y + 3, max(xa + 3, xb - 1), y + h - 3), 5, fill=col, outline=outline)
    if label and xb - xa > 30:
        txt = label
        while font.getlength(txt) > xb - xa - 12 and len(txt) > 2: txt = txt[:-2] + '…' if not txt.endswith('…') else txt[:-2] + '…'
        d.text((xa + 7, y + h / 2 - font.size * 0.62), txt, font=font, fill=tcol)
    return xa, xb

def diamond(x, y, c=(255, 214, 110), r=6):
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=c, outline=(30, 30, 30))

def waveform(X, y, h, t0, t1, a, sr, col):
    xa, xb = int(X(t0)), int(X(t1)); n = xb - xa
    for i in range(n):
        ta, tb = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n
        seg = a[int(ta * sr):max(int(ta * sr) + 1, int(tb * sr))]
        v = min(1, np.abs(seg).max() * 1.6) if len(seg) else 0
        d.line((xa + i, y + h / 2 - v * h * 0.42, xa + i, y + h / 2 + v * h * 0.42), fill=col)

HERO_COL = {'orange': (255, 150, 60), 'lime': (170, 235, 60), 'blue': (70, 140, 255), 'red': (235, 70, 80), 'gold': (240, 190, 70), 'green': (60, 210, 110)}
def tr_endcard(X, y, h, t0, t1):
    clip(X, y, h, 131.4, 136.0, t0, t1, (196, 150, 60), 'CTA end card (poster)')
    clip(X, y, h, 135.8, END, t0, t1, (110, 70, 220), 'UMM Growth logo')
def tr_mg(X, y, h, t0, t1):
    for a, b, n in MG: clip(X, y, h, a, b, t0, t1, (80, 112, 190) if 'Website' not in n else (60, 150, 200), n)
def tr_hero(X, y, h, t0, t1):
    for a, b, n, big in heroes:
        st = big[0][2] if big else 'gold'
        clip(X, y, h, a, b, t0, t1, HERO_COL.get(st, (240, 190, 70)), n, tcol=(20, 20, 20))
def tr_caps(X, y, h, t0, t1):
    for a, b, s in caps: clip(X, y, h, a, b, t0, t1, (205, 208, 216), s, tcol=(25, 25, 25))
def tr_fx(X, y, h, t0, t1):
    for b in BURNS: clip(X, y, h, b - 0.3, b + 0.5, t0, t1, (230, 110, 40), 'film burn')
    for c in DISS: clip(X, y, h, c - 0.11, c + 0.11, t0, t1, (150, 150, 170), '')
    clip(X, y, h, 30.9, 31.5, t0, t1, (120, 160, 200), 'card → full')
def tr_broll_factory(th):
    def tr(X, y, h, t0, t1):
        for it in plan:
            r = clip(X, y, h, it['start'], it['end'], t0, t1, (40, 150, 140) if is_real(it) else (110, 116, 130))
            if r and th:
                xa, xb = r; tm = thumb((max(it['start'], t0) + min(it['end'], t1)) / 2, h - 8)
                k = 0; x = xa + 3
                while x < xb - 6:
                    cw = min(tm.width, int(xb - 4 - x));
                    if cw < 6: break
                    im.paste(tm.crop((0, 0, cw, tm.height)), (int(x), y + 4)); x += tm.width + 2
                d.rounded_rectangle((xa + 1, y + 3, xb - 1, y + h - 3), 5, outline=(40, 150, 140) if is_real(it) else (130, 136, 150), width=3)
    return tr
def tr_aroll(X, y, h, t0, t1):
    clip(X, y, h, 0, 30.9, t0, t1, (70, 90, 150), 'A-roll · card frame + smooth zooms')
    clip(X, y, h, 30.9, 131.4, t0, t1, (60, 80, 140), 'A-roll · roughcut.mp4 · zooms + dissolves on jump cuts')
def tr_voice(X, y, h, t0, t1): waveform(X, y, h, t0, t1, voice, vsr, (110, 200, 255))
def tr_music(X, y, h, t0, t1): waveform(X, y, h, t0, t1, music, msr, (150, 120, 255))
def tr_sfx(X, y, h, t0, t1):
    waveform(X, y, h, t0, t1, fxw, fsr, (255, 170, 90))

# ---------------- header ----------------
d.text((30, 22), 'UMM Lifestyle reel  ·  v9 edit timeline', font=f_t, fill=TXT)
d.text((32, 64), f'{END:.1f} s  ·  1080×1920  ·  50 fps  ·  {len(plan)} B-roll shots  ·  {len(heroes)} hero captions  ·  {len(MG)} motion graphics  ·  {len(sfx)} sound effects',
       font=f_l, fill=DIM)
# legend
lx = 1500
for col, n in (((40, 150, 140), 'his own footage'), ((110, 116, 130), 'stock'), ((80, 112, 190), 'motion graphic'), ((240, 190, 70), 'hero caption'), ((255, 214, 110), 'keyframe')):
    if n == 'keyframe': diamond(lx + 11, 78, r=9)
    else: d.rounded_rectangle((lx, 70, lx + 22, 86), 4, fill=col)
    d.text((lx + 30, 66), n, font=f_s, fill=DIM); lx += f_s.getlength(n) + 70

# ---------------- overview ----------------
ov = [('V6  End / logo', 30, tr_endcard), ('V5  Graphics', 30, tr_mg), ('V4  Hero text', 30, tr_hero), ('V3  Captions', 26, tr_caps),
      ('V2  B-roll', 58, tr_broll_factory(True)), ('V1  A-roll', 32, tr_aroll), ('FX  Transitions', 24, tr_fx),
      ('A1  Voice', 34, tr_voice), ('A2  Music', 30, tr_music), ('A3  SFX', 30, tr_sfx)]
yb = section(20, 104, W - 20, 0, END, ov, 'Full reel', 5, playhead=59.9)

# ---------------- detail: THE PROBLEM panel ----------------
Z0, Z1 = 50.0, 62.5
rows = [('No access', 51.78), ('No ideas', 56.58), ("Don't know how to start", 59.68)]
def tr_panel(X, y, h, t0, t1):
    clip(X, y, h, 51.45, 61.0, t0, t1, (80, 112, 190), '   Glass panel + "THE PROBLEM" · fade + slide up 16 px')
    for k in (51.45, 51.80, 60.75, 61.0): diamond(X(k), y + 5)
def row_tr(i):
    def tr(X, y, h, t0, t1):
        n, ts = rows[i]; clip(X, y, h, ts, 61.0, t0, t1, (95, 125, 200), f'   {n} · fade + rise 10 px')
        for k in (ts, ts + 0.3, 60.75, 61.0): diamond(X(k), y + 5)
    return tr
def tr_sfx_detail(X, y, h, t0, t1):
    waveform(X, y, h, t0, t1, fxw, fsr, (255, 170, 90))
    last = -1e9
    for t, r in sfx:
        if t0 <= t <= t1 and X(t) - last > 60: d.text((X(t) + 4, y + 2), r, font=f_xs, fill=(255, 200, 150)); last = X(t)
det = [('V5  Panel', 34, tr_panel), ('V5  Row 1', 30, row_tr(0)), ('V5  Row 2', 30, row_tr(1)), ('V5  Row 3', 30, row_tr(2)),
       ('V4  Hero text', 30, tr_hero), ('V3  Captions', 30, tr_caps), ('V2  B-roll', 70, tr_broll_factory(True)),
       ('V1  A-roll', 30, tr_aroll), ('A1  Voice', 40, tr_voice), ('A3  SFX', 40, tr_sfx_detail)]
PX = W - 20 - 300
yd = section(20, yb + 18, PX - 20, Z0, Z1, det, 'Detail 0:50 – 0:62.5  ·  "THE PROBLEM" panel: each row keyed to the word he says', 0.5, playhead=59.9)
# preview monitor
pv = thumb(59.9, 520); pw = pv.width
d.rounded_rectangle((PX, yb + 18, W - 20, yb + 18 + 36), 6, fill=PANEL); d.text((PX + 12, yb + 24), 'Viewer · 0:59.9', font=f_h, fill=TXT)
im.paste(pv, (int(PX + (300 - pw) / 2), yb + 62))
im = im.crop((0, 0, W, max(yd, yb + 62 + 520) + 20))
im.save(OUT); print(im.size)
