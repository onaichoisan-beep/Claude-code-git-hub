"""Long-form talking-head editor (16:9): tight cuts, B-roll cut-ins, big slam text, motion-graphic cards, keyword captions,
music + SFX. Reference style: cinematic B-roll hook with giant words, then talking head with highlighted-word captions and
clean off-white animated cards.

python longedit.py <edl.py> <talking-head dir> <b-roll assets dir> <fonts dir> <music.wav> <sfx dir> <work dir> <out.mp4>

edl.py defines:
  SEGS = [(id, clip, t_in, t_out, caption_text), ...]   talking-head pieces in order (pauses inside are trimmed via WORDS)
  WORDS = path to words.json (faster-whisper word timings per clip) used to trim internal pauses > GAP
  OVER  = [(seg_id, kind, params, start, end), ...]      overlays; start/end in s relative to the segment (end None = segment end,
                                                          negative start = begin before the segment, i.e. straddle the cut)
          kind: broll {clip, in, by, text?}  |  black {text}  |  mg {type, ...}  |  lower {title, sub}
  HIGHLIGHT = set of lowercase words to highlight in captions
  SFX = [(seg_id, offset, name, db)]
  AUTO_BROLL = list of (clip, in, by) used to cover jump cuts between two plain talking-head segments
"""
import os, sys, json, csv, glob, math, runpy, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EDL, TH, A, FD, MUSIC, SFXD, WD, OUT = sys.argv[1:9]
E = runpy.run_path(EDL); os.makedirs(WD, exist_ok=True)
W, H, FPS = 1920, 1080, 30
GAP = E.get("GAP", 0.55); KEEP = 0.16
HERE = os.path.dirname(os.path.abspath(__file__))
ALIAS = {r["new_name"]: r["original"] for r in csv.DictReader(open(os.path.join(HERE, "..", "clip_names.csv")))}
ROT180 = {r["original"] for r in csv.DictReader(open(os.path.join(HERE, "..", "clip_names.csv"))) if "UPSIDE DOWN" in r["notes"]}
def run(c): subprocess.run(c, check=True)
def F(name, size): return ImageFont.truetype(os.path.join(FD, name), size)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def find(name):
    stem = ALIAS.get(name, name)
    for pat in (stem, name):
        hits = sorted(glob.glob(os.path.join(A, "**", pat + ".*"), recursive=True) + glob.glob(os.path.join(A, "**", pat + "-*"), recursive=True))
        if hits: return hits[0], stem
    raise FileNotFoundError(name)

# ------------------------------------------------------------------ 1. talking head: cut pauses, assemble
WJ = json.load(open(E["WORDS"]))
pieces, segmap, T = [], {}, 0.0
for sid, clip, a, b, cap in E["SEGS"]:
    ws = [w for w in WJ[clip] if w[0] >= a - 0.05 and w[1] <= b + 0.3]
    runs, cur = [], None
    for s, e, _ in ws:
        if cur and s - cur[1] > GAP: runs.append(cur); cur = None
        cur = [s, e] if cur is None else [cur[0], e]
    if cur: runs.append(cur)
    if not runs: runs = [[a, b]]
    t0 = T
    for k, (s, e) in enumerate(runs):
        s = max(a, s - 0.08); e = min(b, e + KEEP) if k == len(runs) - 1 else e + KEEP
        pieces.append((clip, s, e)); T += e - s
    segmap[sid] = (t0, T, cap)
END = T
print(f"talking head: {len(E['SEGS'])} segments, {len(pieces)} pieces, {END:.1f}s")
aroll = os.path.join(WD, "aroll.mp4")
ins, fc = [], []
for i, (clip, s, e) in enumerate(pieces):
    ins += ["-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", os.path.join(TH, clip + ".MOV")]
    fc.append(f"[{i}:v]scale={W}:{H},fps={FPS},setsar=1,eq=contrast=1.04:saturation=1.06[v{i}];"
              f"[{i}:a]aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(0, e - s - 0.03):.3f}:d=0.03[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(pieces))) + f"concat=n={len(pieces)}:v=1:a=1[v][a]")
run(["ffmpeg", "-loglevel", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", aroll.replace(".mp4", ".mov")])
aroll = aroll.replace(".mp4", ".mov")

# ------------------------------------------------------------------ 2. overlays on the timeline
OV = []
for sid, kind, p, st, en in E["OVER"]:
    t0, t1, _ = segmap[sid]; a = t0 + st if st >= 0 else t0 + st; b = t1 if en is None else (t0 + en if en >= 0 else t1 + en)
    OV.append([max(0, a), min(END, b), kind, p])
# cover jump cuts between plain talking-head segments with short B-roll
covered = lambda t: any(o[0] - 0.05 <= t <= o[1] + 0.05 and o[2] in ("broll", "black", "mg") for o in OV)
pool = list(E.get("AUTO_BROLL", [])); random.Random(3).shuffle(pool); k = 0
ids = [s[0] for s in E["SEGS"]]
for i in range(1, len(ids)):
    t = segmap[ids[i]][0]
    if pool and not covered(t) and ids[i] not in E.get("NO_AUTO", []):
        c, sin, by = pool[k % len(pool)]; k += 1
        OV.append([max(0, t - 0.55), min(END, t + 0.95), "broll", {"clip": c, "in": sin, "by": by}])
# pieces inside one segment (trimmed pauses) also jump: cover them if long segments got cut
OV.sort(key=lambda o: o[0])

def broll_file(p, d, key):
    src, stem = find(p["clip"]); out = os.path.join(WD, f"br_{key}.mp4")
    rot = ["transpose=1,transpose=1"] if stem in ROT180 else []
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation",
                        "-of", "json", src], capture_output=True, text=True); j = json.loads(r.stdout)["streams"][0]
    w, h = j["width"], j["height"]; rt = abs(int(float(next((x.get("rotation", 0) for x in j.get("side_data_list", [])), 0))))
    if rt in (90, 270): w, h = h, w
    geo = [f"scale={W}:-2", f"crop={W}:{H}:0:(ih-{H})*{p.get('by', 0.5)}"] if w / h < W / H else [f"scale={W}:{H}:force_original_aspect_ratio=increase", f"crop={W}:{H}"]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    sin = p.get("in", 0.0); sp = 1.0
    if dur - 0.05 < d: sp = max(0.5, (dur - 0.1) / d); sin = 0
    elif sin + d > dur - 0.05: sin = max(0, dur - 0.05 - d)
    tempo = [f"setpts=PTS/{sp}", f"minterpolate=fps={FPS}:mi_mode=mci" if sp < 0.97 else f"fps={FPS}"]
    run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{sin:.3f}", "-t", f"{d * sp + 0.3:.3f}", "-i", src, "-vf",
         ",".join(rot + geo + tempo + ["eq=saturation=1.05:contrast=1.04", "setsar=1"]), "-an", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-pix_fmt", "yuv420p", "-t", f"{d:.3f}", out])
    return out
for i, o in enumerate(OV):
    if o[2] == "broll": o.append(broll_file(o[3], o[1] - o[0], i))

# ------------------------------------------------------------------ 3. drawing: big text, cards, motion graphics, captions
BG = (244, 241, 234); INK = (20, 20, 20); Y = (255, 212, 0); RED = (226, 59, 48); BLUE = (40, 110, 220); MUT = (120, 116, 108)
def shadow_text(im, xy, s, font, fill, anchor="mm", blur=10, sh=190):
    l = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(l).text((xy[0] + 4, xy[1] + 8), s, font=font, fill=(0, 0, 0, sh), anchor=anchor)
    im.alpha_composite(l.filter(ImageFilter.GaussianBlur(blur))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor=anchor)
def fit(name, size, s, maxw):
    while size > 30 and F(name, size).getlength(s) > maxw: size -= 4
    return F(name, size)
def bigtext(fr, s, r, color=(255, 255, 255)):
    x = ease(r / 0.18); sc = 1.35 - 0.35 * x
    f = fit("Anton.ttf", int(230 * sc), s, W * 0.86 * sc)
    dark = Image.new("RGBA", (W, H), (0, 0, 0, int(95 * x))); fr.alpha_composite(dark)
    shadow_text(fr, (W // 2, H // 2), s, f, color + (int(255 * min(1, x * 1.5)),))
def card_bg(): return Image.new("RGBA", (W, H), BG + (255,))
def title(im, s, y=150, size=64, color=INK): ImageDraw.Draw(im).text((W // 2, y), s, font=F("Inter-Bold.ttf", size), fill=color, anchor="mm")

def mg_journey(r, p):  # six boxes on a road; `open` boxes unlocked, `new` unlocks now, `ticks` get a tick
    im = card_bg(); d = ImageDraw.Draw(im); n = 6; open_ = p.get("open", 0); new = p.get("new"); ticks = p.get("ticks", 0)
    ImageDraw.Draw(im).text((W // 2, 190), p.get("title", "NEET 2027 · 120 DIN PLAN"), font=fit("Anton.ttf", 150, p.get("title", ""), W - 200), fill=INK, anchor="mm")
    if p.get("sub"): ImageDraw.Draw(im).text((W // 2, 320), p["sub"], font=F("Inter-Bold.ttf", 54), fill=MUT, anchor="mm")
    y = 600; x0, x1 = 230, W - 230; d.line((x0, y, x1, y), fill=(60, 60, 60), width=14)
    for i in range(n):
        cx = x0 + i * (x1 - x0) / (n - 1); appear = ease((r - 0.08 * i) / 0.3)
        sz = int(120 * (0.6 + 0.4 * appear)); box = (cx - sz / 2, y - sz / 2, cx + sz / 2, y + sz / 2)
        unlocked = i < open_ or (new == i + 1 and r > 0.9)
        col = Y if unlocked else (40, 40, 40)
        if new == i + 1 and r > 0.9: pulse = 1 + 0.12 * max(0, 1 - (r - 0.9) / 0.4); box = (cx - sz * pulse / 2, y - sz * pulse / 2, cx + sz * pulse / 2, y + sz * pulse / 2)
        d.rounded_rectangle(box, 18, fill=col)
        lab = str(i + 1) if unlocked else "🔒"
        if unlocked: d.text((cx, y), lab, font=F("Anton.ttf", 64), fill=INK, anchor="mm")
        else:
            d.rounded_rectangle((cx - 20, y - 6, cx + 20, y + 26), 5, fill=(230, 230, 230)); d.arc((cx - 14, y - 32, cx + 14, y + 4), 180, 360, fill=(230, 230, 230), width=6)
        if i < ticks and r > 0.3 + 0.35 * i: d.text((cx, y - 110), "✓", font=F("Inter-Bold.ttf", 70), fill=(30, 150, 70), anchor="mm")
        if p.get("labels") and unlocked: d.text((cx, y + 110), p["labels"][i], font=F("Inter-Bold.ttf", 30), fill=INK, anchor="mm")
    return im
def mg_counter(r, p):  # lines appear one by one; numbers count up
    im = card_bg(); d = ImageDraw.Draw(im); title(im, p.get("title", ""), 170, 52, MUT)
    ys = [400, 560, 720][:len(p["lines"])]
    for i, (txt, num) in enumerate(p["lines"]):
        a = ease((r - i * p.get("gap", 0.9)) / 0.35)
        if a <= 0: continue
        val = txt
        if num is not None:
            v = int(num * ease((r - i * p.get("gap", 0.9)) / 0.6)); val = txt.replace("{n}", f"{v}")
        big = i == len(p["lines"]) - 1
        f = F("Anton.ttf", 150 if big else 110); col = INK if not big else INK
        if big:
            tw = f.getlength(val); d.rounded_rectangle((W / 2 - tw / 2 - 30, ys[i] - 95, W / 2 + tw / 2 + 30, ys[i] + 85), 20, fill=Y)
        d.text((W // 2, ys[i] + 30 * (1 - a)), val, font=f, fill=col, anchor="mm")
    return im
def mg_quote(r, p):
    im = Image.new("RGBA", (W, H), (18, 18, 18, 255)); d = ImageDraw.Draw(im)
    lines = p["lines"]; f = F("Anton.ttf", 120); y0 = H / 2 - (len(lines) - 1) * 75
    for i, ln in enumerate(lines):
        a = ease((r - 0.25 * i) / 0.3)
        if a > 0: d.text((W // 2, y0 + i * 150 + 20 * (1 - a)), ln, font=f, fill=(Y if i == p.get("hl", len(lines) - 1) else (255, 255, 255)), anchor="mm")
    return im
def mg_rx(r, p):  # prescription pad writing itself
    im = card_bg(); d = ImageDraw.Draw(im)
    pad = (W / 2 - 520, 120, W / 2 + 520, H - 90); d.rounded_rectangle(pad, 26, fill=(255, 255, 255), outline=(225, 220, 210), width=3)
    d.text((pad[0] + 70, pad[1] + 50), "Rx", font=F("InstrumentSerif.ttf", 150), fill=(30, 60, 140))
    d.text((pad[2] - 70, pad[1] + 95), p.get("head", "NEET 2027 · 120 din"), font=F("Inter-Medium.ttf", 34), fill=MUT, anchor="rm")
    d.line((pad[0] + 60, pad[1] + 230, pad[2] - 60, pad[1] + 230), fill=(225, 220, 210), width=3)
    for i, ln in enumerate(p["lines"]):
        st = p.get("from", 0) + i * p.get("gap", 0.8); a = max(0.0, min(1.0, (r - st) / 0.7))
        if i < p.get("shown", 0): a = 1.0
        if a <= 0: continue
        n = int(len(ln) * a); f = F("Inter-Bold.ttf", 58 if i == 0 else 50)
        d.text((pad[0] + 90, pad[1] + 300 + i * 120), ln[:n], font=f, fill=INK)
    return im
def mg_vitals(r, p):  # ECG monitor line + label
    im = Image.new("RGBA", (W, H), (8, 14, 12, 255)); d = ImageDraw.Draw(im)
    for gx in range(0, W, 80): d.line((gx, 0, gx, H), fill=(18, 36, 30), width=1)
    for gy in range(0, H, 80): d.line((0, gy, W, gy), fill=(18, 36, 30), width=1)
    pts = []; head = int((r / 1.6) % 1 * W) if p.get("loop", True) else int(min(1, r / 1.6) * W)
    for x in range(0, W, 6):
        ph = (x % 480) / 480; yy = 0
        if 0.40 < ph < 0.44: yy = -40
        elif 0.44 < ph < 0.47: yy = 230
        elif 0.47 < ph < 0.50: yy = -300
        elif 0.50 < ph < 0.53: yy = 90
        elif 0.62 < ph < 0.70: yy = -50 * math.sin((ph - 0.62) / 0.08 * math.pi)
        pts.append((x, 560 + yy))
    vis = [q for q in pts if q[0] <= head]
    if len(vis) > 1: d.line(vis, fill=(60, 255, 150), width=7)
    d.text((W // 2, 220), p.get("text", "MOCK = VITALS"), font=F("Anton.ttf", 150), fill=(255, 255, 255), anchor="mm")
    if p.get("sub"): d.text((W // 2, 880), p["sub"], font=F("Inter-Medium.ttf", 44), fill=(150, 220, 190), anchor="mm")
    return im
def mg_tags(r, p):  # three coloured reason tags
    im = card_bg(); d = ImageDraw.Draw(im); title(im, p.get("title", "Galat kyun hua?"), 200, 70)
    tags = p.get("tags", [("Concept", RED), ("Silly mistake", Y), ("Time", BLUE)])
    for i, (t, c) in enumerate(tags):
        a = ease((r - 0.5 - 0.55 * i) / 0.25)
        if a <= 0: continue
        cx = W / 2 + (i - 1) * 560; w_, h_ = 470 * (0.7 + 0.3 * a), 190 * (0.7 + 0.3 * a)
        d.rounded_rectangle((cx - w_ / 2, 560 - h_ / 2, cx + w_ / 2, 560 + h_ / 2), 28, fill=c)
        d.text((cx, 560), t, font=F("Inter-Bold.ttf", 60), fill=(255, 255, 255) if c != Y else INK, anchor="mm")
    return im
def mg_phone(r, p):  # phone with reels flying past (no real screenshots)
    im = Image.new("RGBA", (W, H), (14, 14, 18, 255)); d = ImageDraw.Draw(im)
    ph = (W / 2 - 230, 90, W / 2 + 230, H - 90); d.rounded_rectangle(ph, 60, fill=(30, 30, 36), outline=(90, 90, 100), width=8)
    scr = (ph[0] + 24, ph[1] + 60, ph[2] - 24, ph[3] - 60); rng = random.Random(9); off = (r * 1900) % 900
    cols = [(230, 80, 120), (80, 160, 240), (250, 180, 60), (120, 210, 140), (170, 110, 230)]
    for k in range(-2, 4):
        top = scr[1] + k * 450 - off + 450
        d.rounded_rectangle((scr[0], top, scr[2], top + 430), 22, fill=cols[(k + int(r * 4)) % 5])
    d.rectangle((0, 0, W, scr[1]), fill=(14, 14, 18)); d.rectangle((0, scr[3], W, H), fill=(14, 14, 18))
    d.rounded_rectangle(ph, 60, outline=(90, 90, 100), width=8)
    shadow_text(im, (W / 2, H / 2), p.get("text", "RAAT 2 BAJE"), F("Anton.ttf", 170), (255, 255, 255))
    return im
def mg_calendar(r, p):
    im = card_bg(); d = ImageDraw.Draw(im); a = ease(r / 0.5)
    cw, ch = 620, 640; x0, y0 = W / 2 - cw / 2, H / 2 - ch / 2 + 30
    d.rounded_rectangle((x0, y0, x0 + cw, y0 + ch), 40, fill=(255, 255, 255), outline=(220, 215, 205), width=4)
    d.rounded_rectangle((x0, y0, x0 + cw, y0 + 170), 40, fill=RED); d.rectangle((x0, y0 + 120, x0 + cw, y0 + 170), fill=RED)
    d.text((W / 2, y0 + 88), p.get("month", "JANUARY 2027"), font=F("Inter-Bold.ttf", 58), fill=(255, 255, 255), anchor="mm")
    d.text((W / 2, y0 + 170 + (ch - 170) / 2 + 40 * (1 - a)), p.get("day", "1"), font=F("Anton.ttf", 330), fill=INK, anchor="mm")
    if p.get("sub"): d.text((W / 2, y0 + ch + 60), p["sub"], font=F("Inter-Bold.ttf", 48), fill=INK, anchor="mm")
    return im
def mg_end(r, p):
    im = Image.new("RGBA", (W, H), (14, 14, 14, 255)); d = ImageDraw.Draw(im)
    a = ease(r / 0.4); d.text((W // 2, 420 + 30 * (1 - a)), p.get("text", "PART 2"), font=F("Anton.ttf", 260), fill=Y, anchor="mm")
    d.text((W // 2, 610), p.get("sub", "jald aa raha hai"), font=F("Inter-Bold.ttf", 60), fill=(255, 255, 255), anchor="mm")
    b = ease((r - 0.8) / 0.3)
    if b > 0:
        bw = 420 * b; d.rounded_rectangle((W / 2 - bw / 2, 760, W / 2 + bw / 2, 860), 50, fill=RED)
        if b > 0.9: d.text((W // 2, 810), "SUBSCRIBE", font=F("Inter-Bold.ttf", 46), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 950), "@hey.rishish", font=F("Inter-Medium.ttf", 40), fill=(200, 200, 200), anchor="mm")
    return im
def mg_result(r, p):
    im = Image.new("RGBA", (W, H), (14, 14, 18, 255)); d = ImageDraw.Draw(im)
    box = (W / 2 - 560, 170, W / 2 + 560, H - 170); d.rounded_rectangle(box, 30, fill=(255, 255, 255))
    d.text((W / 2, box[1] + 90), "NEET (UG) 2027 · RESULT", font=F("Inter-Bold.ttf", 54), fill=INK, anchor="mm")
    d.text((box[0] + 80, box[1] + 200), "Roll No.  27 ●●●● ●●●●", font=F("Inter-Medium.ttf", 46), fill=MUT)
    a = ease((r - 0.5) / 0.25)
    if a > 0:
        st = F("Anton.ttf", int(150 * (1.4 - 0.4 * a))); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.text((W / 2, box[1] + 470), "NOT QUALIFIED", font=st, fill=RED + (int(255 * a),), anchor="mm")
        im.alpha_composite(lay.rotate(-6, center=(W / 2, box[1] + 470)))
    return im
MG = dict(journey=mg_journey, counter=mg_counter, quote=mg_quote, rx=mg_rx, vitals=mg_vitals, tags=mg_tags, phone=mg_phone,
          calendar=mg_calendar, end=mg_end, result=mg_result)

def lower(fr, r, p):
    a = ease(r / 0.35); x = int(-700 + 760 * a)
    d = ImageDraw.Draw(fr); sw = max(640, int(F("Inter-Medium.ttf", 32).getlength(p["sub"])) + 90)
    d.rounded_rectangle((x, 640, x + sw, 780), 18, fill=(20, 20, 20, 230)); d.rectangle((x, 640, x + 14, 780), fill=Y)
    d.text((x + 44, 655), p["title"], font=F("Inter-Bold.ttf", 52), fill=(255, 255, 255)); d.text((x + 44, 725), p["sub"], font=F("Inter-Medium.ttf", 32), fill=(210, 210, 210))

# captions: short chunks, one highlighted word in a yellow box (reference style)
HL = {w.lower() for w in E.get("HIGHLIGHT", [])}
CAPS = []
for sid, (t0, t1, cap) in segmap.items():
    words = cap.split(); chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 5 or w[-1] in ".?!,:": chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    tot = sum(len(" ".join(c)) for c in chunks); t = t0
    for c in chunks:
        d_ = (t1 - t0) * len(" ".join(c)) / tot; CAPS.append((t, t + d_, c)); t += d_
CF = F("Inter-Bold.ttf", 50)
_cc = {}
def caption_img(words):
    key = tuple(words)
    if key in _cc: return _cc[key]
    hi = next((i for i, w in enumerate(words) if w.strip(".,?!:\"'…").lower() in HL or any(ch.isdigit() for ch in w)), None)
    sp = CF.getlength(" "); ws = [CF.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    im = Image.new("RGBA", (int(tw) + 80, 110), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); x = 40
    for i, w in enumerate(words):
        if i == hi: ImageDraw.Draw(im).rounded_rectangle((x - 10, 18, x + ws[i] + 10, 92), 12, fill=Y)
        ImageDraw.Draw(sh).text((x + 2, 26), w, font=CF, fill=(0, 0, 0, 220)); x += ws[i] + sp
    x = 40; out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5))); out.alpha_composite(im)
    for i, w in enumerate(words):
        ImageDraw.Draw(out).text((x, 22), w, font=CF, fill=INK if i == hi else (255, 255, 255)); x += ws[i] + sp
    _cc[key] = out; return out

# ------------------------------------------------------------------ 4. audio: voice + music (ducked) + SFX
mix = os.path.join(WD, "mix.wav"); sfx_in, sfx_f = [], []
for i, (sid, off, name, db) in enumerate(E.get("SFX", [])):
    t = segmap[sid][0] + off; p = glob.glob(os.path.join(SFXD, name + ".*"))[0]
    sfx_in += ["-i", p]; sfx_f.append(f"[{i + 2}:a]aresample=48000,volume={db}dB,adelay={int(t * 1000)}|{int(t * 1000)}[s{i}]")
fc = ["[0:a]highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5,asplit=2[v][sc]",
      f"[1:a]aresample=48000,aloop=loop=-1:size=2e9,atrim=0:{END},volume=0.55[m]",
      "[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=500[md]"] + sfx_f
fc.append("[v][md]" + "".join(f"[s{i}]" for i in range(len(sfx_f))) + f"amix=inputs={2 + len(sfx_f)}:normalize=0,atrim=0:{END},"
          f"afade=t=out:st={END - 1.5}:d=1.5,alimiter=limit=0.9[a]")
run(["ffmpeg", "-loglevel", "error", "-y", "-i", aroll, "-i", MUSIC] + sfx_in + ["-filter_complex", ";".join(fc), "-map", "[a]", "-ar", "48000", "-ac", "2", mix])

# ------------------------------------------------------------------ 5. composite frame by frame
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", aroll, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-preset", "medium", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{END:.3f}", OUT], stdin=subprocess.PIPE)
readers = {}; fsz = W * H * 3; n = 0; WMF = F("Inter-Medium.ttf", 30); NF = int(round(END * FPS))
while n < NF:
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz: break
    t = n / FPS; fr = Image.frombuffer("RGB", (W, H), buf).convert("RGBA"); full = False
    for i, o in enumerate(OV):
        a, b, kind, p = o[0], o[1], o[2], o[3]
        if not (a <= t < b):
            if i in readers and t >= b: readers.pop(i).kill()
            continue
        r = t - a; fade = min(1.0, r / 0.12, (b - t) / 0.12)
        if kind == "broll":
            if i not in readers: readers[i] = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", o[4], "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            bb = readers[i].stdout.read(fsz)
            layer = Image.frombuffer("RGB", (W, H), bb).convert("RGBA") if len(bb) == fsz else None
            if layer is not None:
                if p.get("text"): bigtext(layer, p["text"], r, tuple(p.get("color", (255, 255, 255))))
                fr = layer if fade >= 1 else Image.blend(fr, layer, fade); full = True
        elif kind == "black":
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 255)); bigtext(layer, p["text"], r, tuple(p.get("color", (255, 255, 255)))); fr = layer; full = True
        elif kind == "mg":
            layer = MG[p["type"]](r, p); fr = layer if fade >= 1 else Image.blend(fr, layer.convert("RGBA"), fade); full = True
        elif kind == "lower":
            lower(fr, r, p)
    if not full or E.get("CAPTIONS_ON_BROLL"):
        cur = [c for c in CAPS if c[0] <= t < c[1]]
        if cur and not full:
            ci = caption_img(cur[-1][2]); fr.alpha_composite(ci, ((W - ci.width) // 2, H - 190))
    ImageDraw.Draw(fr).text((40, 30), "@hey.rishish", font=WMF, fill=(255, 255, 255, 170))
    enc.stdin.write(fr.convert("RGB").tobytes()); n += 1
    if n % 900 == 0: print(f"  {n / FPS:.0f}s / {END:.0f}s", flush=True)
for r_ in readers.values(): r_.kill()
enc.stdin.close(); enc.wait(); dec.kill(); dec.wait()
print("done", OUT, f"{END:.1f}s")
