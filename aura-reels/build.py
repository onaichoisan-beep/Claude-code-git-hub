#!/usr/bin/env python3
"""Build the 10 aura text reels: one photo background + static on-screen text + reference sound.

usage: python3 build.py <work_dir> [list.json]   (default list: videos.json)
  <work_dir>/jpg/NN.jpg       photos (numbered as in photos.json order)
  <work_dir>/audio/<id>.mp3   sounds pulled from the reference reels
  <work_dir>/fonts/*.ttf
Writes <work_dir>/out/NN-<slug>.mp4 and a frame per video in <work_dir>/out/frames/.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1]
OUT = os.path.join(WORK, "out")
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
FONTS = os.path.join(WORK, "fonts")
videos = json.load(open(os.path.join(HERE, sys.argv[2] if len(sys.argv) > 2 else "videos.json")))


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def cover(path, focus_y=0.5, dim=0.85, zoom=1.0, focus_x=0.5):
    im = ImageOps.fit(Image.open(path).convert("RGB"), (int(W * zoom), int(H * zoom)), Image.LANCZOS,
                      centering=(focus_x, focus_y))
    if zoom != 1.0:  # punch in: crop a W x H window around the focus point
        x = int((im.width - W) * focus_x); y = int((im.height - H) * focus_y)
        im = im.crop((x, y, x + W, y + H))
    return ImageEnhance.Brightness(im).enhance(dim)


def shadow_text(base, lines, fnt, top, line_h, align_center=W // 2):
    """White text with the soft dark shadow Instagram's text tool gives."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    y = top
    for ln in lines:
        if ln:
            w = d.textlength(ln, font=fnt)
            x = align_center - w / 2
            ds.text((x, y + 2), ln, font=fnt, fill=(0, 0, 0, 200))
            d.text((x, y), ln, font=fnt, fill=(255, 255, 255, 255))
        y += line_h
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    base = Image.alpha_composite(base.convert("RGBA"), sh)
    base = Image.alpha_composite(base, sh)  # twice = denser shadow, like the refs
    return Image.alpha_composite(base, layer)


def ups_downs_card(base):
    """Own redraw of the white 'ups & downs / will open doors' card (no third-party art)."""
    cx, cy, cw, ch = 60, 290, 380, 470
    card = Image.new("RGBA", (cw, ch), (250, 250, 252, 255))
    d = ImageDraw.Draw(card)
    f = font("inter-latin-600-normal.ttf", 24)
    small = font("inter-latin-400-normal.ttf", 12)
    blue, grey = (70, 110, 190), (214, 216, 222)
    for txt, y in (("YOUR UPS & DOWNS", 88), ("WILL OPEN DOORS", 272)):
        d.text(((cw - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=(25, 25, 25))
    # life graph
    import math
    pts = [(50 + i, 165 - 14 * abs(math.sin(i / 14.5))) for i in range(0, 280)]
    d.polygon(pts + [(330, 188), (50, 188)], fill=grey)
    d.line(pts, fill=blue, width=3)
    d.line([(46, 128), (46, 190), (338, 190)], fill=(150, 150, 150), width=2)
    d.text((46, 196), "LIFE", font=small, fill=(150, 150, 150))
    # key: bow + blade, teeth follow the same wave
    d.ellipse([46, 318, 150, 422], fill=grey)
    d.ellipse([70, 358, 92, 380], fill=(250, 250, 252))
    d.rectangle([140, 350, 320, 378], fill=grey)
    d.polygon([(320, 350), (342, 364), (320, 378)], fill=grey)
    teeth = [(165 + i, 380 + 9 * abs(math.sin(i / 10))) for i in range(0, 150)]
    d.polygon([(165, 376)] + teeth + [(315, 376)], fill=grey)
    d.line(teeth, fill=blue, width=3)
    base = base.convert("RGBA")
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([cx + 6, cy + 8, cx + cw + 6, cy + ch + 8], fill=(0, 0, 0, 120))
    base = Image.alpha_composite(base, shadow.filter(ImageFilter.GaussianBlur(10)))
    base.paste(card, (cx, cy))
    return base


for v in videos:
    bg = cover(os.path.join(WORK, "jpg", f"{v['photo']}.jpg"), v.get("focus_y", 0.5), v.get("dim", 0.85),
               v.get("zoom", 1.0), v.get("focus_x", 0.5))
    if v.get("card"):
        frame = ups_downs_card(bg)
    else:
        fnt = font(v.get("font", "roboto-condensed-latin-500-normal.ttf"), v.get("size", 56))
        frame = shadow_text(bg, v["text"].split("\n"), fnt, v.get("top", 520), v.get("line_h", 66))
    png = os.path.join(OUT, "frames", f"{v['n']:02d}-{v['slug']}.png")
    frame.convert("RGB").save(png)
    mp4 = os.path.join(OUT, f"{v['n']:02d}-{v['slug']}.mp4")
    dur = v["dur"]
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", png,
        "-ss", str(v.get("sound_start", 0)),
        "-i", os.path.join(WORK, "audio", f"{v['sound']}.mp3"),
        "-t", str(dur), "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
        "-af", (f"afade=t=in:d=0.05," if v.get("sound_start") else "")
        + f"afade=t=out:st={dur - 0.4}:d=0.4,loudnorm=I=-14:TP=-1:LRA=11",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", mp4,
    ], check=True)
    print("built", mp4)
