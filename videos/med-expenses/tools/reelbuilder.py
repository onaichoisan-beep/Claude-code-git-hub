"""Reel Builder: animated on-screen text in many styles, laid over a clip-only base video.

python reelbuilder.py <spec.py> <base.mp4 (from textedit.py, no text)> <fonts_dir> <out.mp4>

The spec's TEXTS list holds text blocks: dict(style=..., t0=start, t1=end, y=0-1 vertical centre, ...).
Styles:
  punch      big condensed caps, lines pop in; lines listed in hl= get a yellow highlight bar      (lines=[...], hl=[...])
  notes      phone Notes-app card, text typed in with a cursor                                     (text="a\\nb")
  imessage   chat: name, typing dots, grey bubbles, blue reply or 'Seen'   (name=, text= or msgs=[(sender,text,at)], reply=, seen=, heart=)
  soft       clean white lines fading in one after another                                         (lines=[...])
  typewriter typed letter by letter in a typewriter font                                            (text=)
  strike     lines appear, the last one is crossed out in red and corrected in yellow                (lines=[...], fix=)
  serif      cinematic italic serif, lines rise in                                                  (lines=[...])
  marker     a highlighter sweeps across and reveals the words                                      (text=)
  plain      plain caption, cuts on/off with the voice (font=, size=)                              (text=)
  words      bold words appear one at a time, emoji pops at the end                                 (text=, emoji=)
RB_WATERMARK = ("@hey.rishish", y) draws the handle small in the top-left corner throughout.
"""
import os, sys, math, runpy, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SPEC, BASE, FD, OUT = sys.argv[1:5]
spec = runpy.run_path(SPEC)
FW, FH, FPS = 1080, 1920, 30
END = spec["END"]
EMOJI = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
_F = {}
def F(name, size):
    k = (name, size)
    if k not in _F: _F[k] = ImageFont.truetype(os.path.join(FD, name), size)
    return _F[k]

SAFE = 880   # max text width (px of 1080): keeps every line inside the frame and clear of the side buttons
def fitF(name, size, lines, maxw=SAFE):
    """Largest font size <= size at which every line fits within maxw."""
    while size > 30 and max(F(name, size).getlength(l.replace("\ufe0f", "")) for l in lines) > maxw: size -= 2
    return F(name, size)

def ease(x):  # ease-out cubic, clamped
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def is_emoji(ch): return ord(ch) >= 0x2600 and ch not in "…₹"

def emoji_img(e, h):
    im = Image.new("RGBA", (220, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), e, font=EMOJI, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)

_T = {}
def text_img(s, font, fill="white", shadow=True, stroke=0, stroke_fill=(0, 0, 0, 0)):
    """Text (with emoji) on a transparent image, soft drop shadow. Cached."""
    k = (s, id(font), fill, shadow, stroke)
    if k in _T: return _T[k]
    asc, desc = font.getmetrics(); h = asc + desc; pad = 30
    parts, cur = [], ""
    for ch in s:
        if ch == "️": continue
        if is_emoji(ch):
            if cur: parts.append((cur, False)); cur = ""
            parts.append((ch, True))
        else: cur += ch
    if cur: parts.append((cur, False))
    w = sum(emoji_img(p, int(h * 0.8)).width + 10 if e else font.getlength(p) for p, e in parts)
    im = Image.new("RGBA", (int(w) + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); x = pad
        for p, e in parts:
            if e: x += emoji_img(p, int(h * 0.8)).width + 10
            else: ImageDraw.Draw(sh).text((x + 2, pad + 4), p, font=font, fill=(0, 0, 0, 170)); x += font.getlength(p)
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    x = pad
    for p, e in parts:
        if e:
            ei = emoji_img(p, int(h * 0.8)); im.alpha_composite(ei, (int(x) + 5, pad + int(h * 0.08))); x += ei.width + 10
        else:
            ImageDraw.Draw(im).text((x, pad), p, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill); x += font.getlength(p)
    _T[k] = im; return im

def fade(img, a):
    if a >= 0.999: return img
    if a <= 0: return None
    r = img.copy(); r.putalpha(r.getchannel("A").point(lambda v: int(v * a))); return r

def put(fr, img, cx, cy, a=1.0, scale=1.0):
    if img is None: return
    if scale != 1.0: img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BICUBIC)
    img = fade(img, a)
    if img is not None: fr.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))

def rounded(w, h, r, fill):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill); return im

def card_shadow(img, blur=26, alpha=110):
    pad = blur * 2; out = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); m = img.getchannel("A").point(lambda v: alpha if v else 0)
    sh.paste((0, 0, 0, 255), (pad, pad + 10), m); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    out.alpha_composite(img, (pad, pad)); return out

# ---------------------------------------------------------------- styles (r = seconds since the block started)
def s_punch(fr, b, r, cy):
    f = fitF("Anton.ttf", 150, [l.upper() for l in b["lines"]], SAFE - 40); lh = int(f.size * 1.19); n = len(b["lines"]); y0 = cy - (n - 1) * lh / 2
    for i, ln in enumerate(b["lines"]):
        st = 0.12 + i * 0.32; x = (r - st) / 0.16
        if x < 0: continue
        sc = 1.0 + 0.28 * (1 - ease(x))
        if ln in b.get("hl", []):
            ti = text_img(ln.upper(), f, fill=(10, 10, 10), shadow=False)
            bar = rounded(ti.width - 20, lh - 6, 14, (255, 212, 0, 245)); bar.alpha_composite(ti, (-10, (bar.height - ti.height) // 2 - 4))
            put(fr, bar, FW / 2, y0 + i * lh, min(1, x * 2), sc)
        else:
            put(fr, text_img(ln.upper(), f), FW / 2, y0 + i * lh, min(1, x * 2), sc)

def s_notes(fr, b, r, cy):
    W_ = 880; fb = fitF("Inter-Bold.ttf", 58, b["text"].split("\n"), 880 - 100); fs = F("Inter-Medium.ttf", 34); gold = (224, 161, 0)
    lines = b["text"].split("\n"); body_h = len(lines) * 78
    H_ = 60 + 50 + 40 + body_h + 60
    card = rounded(W_, H_, 38, (255, 255, 255, 248)); d = ImageDraw.Draw(card)
    d.text((44, 40), "‹ Notes", font=fs, fill=gold); d.text((W_ - 44 - fs.getlength("Done"), 40), "Done", font=fs, fill=gold)
    d.text((44, 104), b.get("sub", "aaj"), font=F("Inter-Medium.ttf", 28), fill=(150, 150, 150))
    total = sum(len(l) for l in lines); typed = int(max(0, r - 0.3) * 34); y = 160; left = typed
    for ln in lines:
        show = ln[:max(0, min(len(ln), left))]; left -= len(ln)
        d.text((44, y), show, font=fb, fill=(18, 18, 18))
        if 0 <= left + len(ln) <= len(ln) and (typed < total or int(r * 2.4) % 2 == 0):
            cx = 44 + fb.getlength(show) + 4; d.rectangle((cx, y + 6, cx + 5, y + 66), fill=gold)
        y += 78
    k = ease(r / 0.3); put(fr, card_shadow(card), FW / 2, cy + 40 * (1 - k), k)

def bubble(text, mine):
    f = fitF("Inter-Medium.ttf", 50, [text], 700); tw = f.getlength(text.replace("️", "")); asc, desc = f.getmetrics()
    ti = text_img(text, f, fill="white" if mine else (12, 12, 12), shadow=False)
    w, h = int(ti.width - 60 + 64), asc + desc + 50
    im = rounded(w, h, h // 2 if h < 120 else 40, (10, 132, 255, 255) if mine else (233, 233, 235, 255))
    im.alpha_composite(ti, (32 - 30, (h - ti.height) // 2)); return im

def s_imessage(fr, b, r, cy):
    """Chat: contact/group header, typing dots, incoming bubbles (optional sender labels), optional blue reply or 'Seen'."""
    k = ease(r / 0.25)
    av = Image.new("RGBA", (110, 110), (0, 0, 0, 0)); ImageDraw.Draw(av).ellipse((0, 0, 109, 109), fill=(160, 166, 180, 255))
    ini = text_img(b["name"][0].upper(), F("Inter-Bold.ttf", 54), shadow=False); av.alpha_composite(ini, ((110 - ini.width) // 2, (110 - ini.height) // 2 - 3))
    top = cy - 250
    put(fr, av, FW / 2, top, k); put(fr, text_img(b["name"] + (" ❤️" if b.get("heart", True) else ""), F("Inter-Medium.ttf", 40)), FW / 2, top + 95, k)
    L = 110; y = top + 170
    msgs = b.get("msgs") or [(None, b["text"], 0.8)]
    if 0.25 <= r < msgs[0][2]:   # typing dots
        dots = rounded(150, 84, 42, (233, 233, 235, 255)); d = ImageDraw.Draw(dots)
        for i in range(3):
            on = (int(r * 6) % 3) == i; c = (120, 120, 125) if on else (175, 175, 180)
            d.ellipse((30 + i * 34, 30 - (5 if on else 0), 52 + i * 34, 52 - (5 if on else 0)), fill=c)
        fr.alpha_composite(dots, (L, int(y)))
    for who, txt, at in msgs:
        if r < at: break
        x = ease((r - at) / 0.18); sc = 0.85 + 0.15 * x
        if who:
            lab = text_img(who, F("Inter-Bold.ttf", 36)); put(fr, lab, L + lab.width / 2 - 24, y + 4, x); y += 48
        bu = bubble(txt, False); put(fr, bu, L + bu.width * sc / 2, y + bu.height / 2, x, sc); y += bu.height + 22
    y += 18
    if b.get("reply") and r >= b.get("reply_at", 1.5):
        rb = bubble(b["reply"], True); x2 = ease((r - b.get("reply_at", 1.5)) / 0.18)
        put(fr, rb, FW - L - rb.width / 2, y + rb.height / 2, x2, 0.85 + 0.15 * x2)
    if b.get("seen") and r >= b.get("seen_at", 2.0):
        sn = text_img(b["seen"], F("Inter-Bold.ttf", 36)); put(fr, sn, FW - L - sn.width / 2 + 30, y + 10, ease((r - b.get("seen_at", 2.0)) / 0.3))

def s_soft(fr, b, r, cy):
    f = fitF("Inter-Medium.ttf", 60, b["lines"]); lh = int(f.size * 1.4); n = len(b["lines"]); y0 = cy - (n - 1) * lh / 2
    for i, ln in enumerate(b["lines"]):
        x = ease((r - i * b.get("gap", 0.9)) / 0.45); put(fr, text_img(ln, f), FW / 2, y0 + i * lh + 14 * (1 - x), x)

def s_typewriter(fr, b, r, cy):
    f = fitF("CourierPrime-Bold.ttf", 72, [b["text"] + "_"]); s = b["text"]; n = int(max(0, r - 0.1) * b.get("cps", 24))
    full = text_img(s + "_", f); shown = s[:n]
    cur = "_" if (n < len(s) or int(r * 2.5) % 2 == 0) else ""
    ti = text_img(shown + cur if shown or cur else " ", f)
    fr.alpha_composite(ti, (int(FW / 2 - full.width / 2), int(cy - full.height / 2)))

def s_strike(fr, b, r, cy):
    f = fitF("Inter-Bold.ttf", 64, b["lines"]); lh = int(f.size * 1.44); n = len(b["lines"]); y0 = cy - n * lh / 2
    for i, ln in enumerate(b["lines"]):
        x = ease((r - i * 0.45) / 0.3)
        im = text_img(ln, f)
        dim = i == n - 1 and r > 1.45
        put(fr, fade(im, 0.55) if dim else im, FW / 2, y0 + i * lh + 12 * (1 - x), x)
    yL = y0 + (n - 1) * lh
    if r > 1.45:
        im = text_img(b["lines"][-1], f); w = (im.width - 60) * ease((r - 1.45) / 0.3)
        d = ImageDraw.Draw(fr); x0 = FW / 2 - (im.width - 60) / 2
        d.line((x0 - 8, yL + 4, x0 - 8 + w + 16, yL - 2), fill=(255, 59, 48, 255), width=7)
    if r > 1.85:
        hf = fitF("Anton.ttf", 110, [b["fix"].upper()]); hi = text_img(b["fix"].upper(), hf, fill=(255, 212, 0))
        p = ease((r - 1.85) / 0.5); cw = max(1, int(hi.width * p))
        crop = Image.new("RGBA", hi.size, (0, 0, 0, 0)); crop.paste(hi.crop((0, 0, cw, hi.height)), (0, 0))
        fr.alpha_composite(crop, (int(FW / 2 - crop.width / 2), int(yL + 60)))

def s_serif(fr, b, r, cy):
    f = fitF("Playfair-SemiBold.ttf", 84, b["lines"]); lh = int(f.size * 1.33); n = len(b["lines"]); y0 = cy - (n - 1) * lh / 2
    for i, ln in enumerate(b["lines"]):
        x = ease((r - i * 0.55) / 0.6); put(fr, text_img(ln, f), FW / 2, y0 + i * lh + 24 * (1 - x), x)

def s_marker(fr, b, r, cy):
    f = fitF("Inter-Bold.ttf", 70, [b["text"]], SAFE - 40); ti = text_img(b["text"], f, fill=(12, 12, 12), shadow=False)
    w, h = ti.width - 20, 110; p = ease((r - 0.1) / 0.4)
    if p <= 0: return
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); cw = max(1, int(w * p))
    ImageDraw.Draw(lay).rounded_rectangle((0, 8, cw, h - 8), 12, fill=(255, 212, 0, 240))
    tl = Image.new("RGBA", (w, h), (0, 0, 0, 0)); tl.alpha_composite(ti, (-10, (h - ti.height) // 2 - 3))
    tl = tl.crop((0, 0, cw, h)); lay.alpha_composite(tl, (0, 0))
    fr.alpha_composite(lay, (int(FW / 2 - w / 2), int(cy - lay.height / 2)))

def s_words(fr, b, r, cy):
    """Words appear one at a time (straight, bold), emoji pops at the end."""
    f = fitF("Inter-Bold.ttf", 66, [b["text"]], SAFE - (110 if b.get("emoji") else 0)); ws = b["text"].split()
    full = text_img(b["text"], f); x0 = FW / 2 - full.width / 2 - (50 if b.get("emoji") else 0); per = b.get("per", 0.16)
    n = min(len(ws), int(r / per) + 1); ti = text_img(" ".join(ws[:n]), f)
    fr.alpha_composite(ti, (int(x0), int(cy - ti.height / 2)))
    te = len(ws) * per
    if b.get("emoji") and r > te:
        e = emoji_img(b["emoji"], 76); x = ease((r - te) / 0.2); put(fr, e, x0 + full.width + 40, cy + 4, x, 1 + 0.35 * (1 - x))

def s_plain(fr, b, r, cy):
    """Plain centred caption that cuts on and off with the words (no animation), e.g. a serif voiceover caption."""
    f = fitF(b.get("font", "InstrumentSerif.ttf"), b.get("size", 80), [b["text"]])
    put(fr, text_img(b["text"], f, fill=(255, 255, 255)), FW / 2, cy)

STYLES = dict(punch=s_punch, notes=s_notes, imessage=s_imessage, soft=s_soft, typewriter=s_typewriter, strike=s_strike,
              serif=s_serif, marker=s_marker, words=s_words, plain=s_plain)

wm = spec.get("RB_WATERMARK")
wm_img = text_img(wm[0], F("Inter-Medium.ttf", 36), fill=(255, 255, 255, 215)) if wm else None
TEXTS = spec["TEXTS"]

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", BASE, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS),
                        "-i", "-", "-i", BASE, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
fsz = FW * FH * 3; n = 0
while True:
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz: break
    t = n / FPS
    fr = Image.frombuffer("RGB", (FW, FH), buf).convert("RGBA")
    lay = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    for b in TEXTS:
        if b["t0"] <= t < b["t1"]:
            STYLES[b["style"]](lay, b, t - b["t0"], FH * b.get("y", 0.42))
            out_a = 1.0 if b.get("hold") else min(1.0, (b["t1"] - t) / 0.18)
            if out_a < 1: lay = fade(lay, out_a) or Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    if wm_img is not None: lay.alpha_composite(wm_img, (46 - 30, int(FH * wm[1]) - wm_img.height // 2))
    fr.alpha_composite(lay)
    enc.stdin.write(fr.convert("RGB").tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("done", OUT, n, "frames")
