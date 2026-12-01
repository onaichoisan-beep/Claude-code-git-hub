"""Motion graphics for the SFJ Hakka Noodles reel: hook text, London map, final-line stickers.
All functions return RGBA uint8 arrays (1080x1920) for a given time; nothing here touches video.
"""
import json, math, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = pathlib.Path(__file__).parent
M = HERE / "media"
W, H = 1080, 1920

FONT = str(M / "fonts/LuckiestGuy-Regular.ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
YELLOW = (255, 210, 63)          # dish name
RED = (179, 38, 30)              # outline (Indo-Chinese menu red)
WHITE = (255, 255, 255)
ORANGE = (244, 123, 32)          # SFJ orange
CREAM = (255, 243, 214)
INK = (43, 20, 7)


def ease(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def back(x, s=2.2):
    """overshoot ease-out (pop)."""
    x = min(1.0, max(0.0, x)) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def _with_alpha(im, a):
    if a >= 1: return im
    arr = np.array(im); arr[..., 3] = (arr[..., 3] * max(0, a)).astype(np.uint8)
    return Image.fromarray(arr)


def _paste(layer, im, cx, cy, sc=1.0, rot=0.0, alpha=1.0):
    if sc <= 0.01 or alpha <= 0: return
    im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if rot: im2 = im2.rotate(rot, resample=Image.BICUBIC, expand=True)
    im2 = _with_alpha(im2, alpha)
    layer.alpha_composite(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)))


def _emoji(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((int(size * im.width / im.height), size), Image.LANCZOS)


# ------------------------------------------------------------------ hook text
class HookText:
    """Big words, yellow dish name + white, thick red outline. Pops word-by-word."""
    def __init__(self, words, line_y, max_size=300, max_w=960):
        self.words = words                       # (word, t, line, colour 'y'|'w')
        lines = {}
        for wd, _, ln, _ in words: lines.setdefault(ln, []).append(wd)
        self.sprites = {}
        for ln, ws in lines.items():
            size = max_size
            while ImageFont.truetype(FONT, size).getlength(" ".join(ws)) > max_w: size -= 4
            f = ImageFont.truetype(FONT, size)
            sw = max(8, size // 16)
            cap = f.getbbox("H")
            sp = f.getlength(" ")
            x = (W - f.getlength(" ".join(ws))) / 2
            for wd in ws:
                col = [c for w_, _, _, c in words if w_ == wd][0]
                wl = f.getlength(wd); pad = 50
                im = Image.new("RGBA", (int(wl) + 2 * pad, cap[3] + 2 * pad), (0, 0, 0, 0))
                sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(sh).text((pad, pad), wd, font=f, fill=(0, 0, 0, 150),
                                        stroke_width=sw, stroke_fill=(0, 0, 0, 150))
                im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (0, 10))
                ImageDraw.Draw(im).text((pad, pad), wd, font=f,
                                        fill=(*(YELLOW if col == "y" else WHITE), 255),
                                        stroke_width=sw, stroke_fill=(*RED, 255))
                # anchor = word centre (x) / cap centre (y)
                self.sprites[wd] = (im, pad + wl / 2, pad + (cap[1] + cap[3]) / 2,
                                    x + wl / 2, line_y[ln])
                x += wl + sp

    def layer(self, t, layer=None, compact_at=None, compact=None):
        """compact: {line: (scale, y)} - lines shrink/slide there from compact_at (to make room for the map)."""
        layer = layer or Image.new("RGBA", (W, H), (0, 0, 0, 0))
        u = ease((t - compact_at) / 0.3) if compact_at is not None and t > compact_at else 0.0
        for wd, ts, ln, _ in self.words:
            dt = t - ts
            if dt < 0: continue
            sc = 0.4 + 0.6 * back(dt / 0.22)
            im, ax, ay, cx, cy = self.sprites[wd]
            if u and compact and ln in compact:
                ts_, ty = compact[ln]
                k = 1 + (ts_ - 1) * u
                sc *= k; cx = W / 2 + (cx - W / 2) * k; cy = cy + (ty - cy) * u
            im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
            layer.alpha_composite(_with_alpha(im2, min(1, dt / 0.05)),
                                  (int(cx - ax * sc), int(cy - ay * sc)))
        return layer


# ------------------------------------------------------------------ London map
SOUTH_HARROW = (-0.3523, 51.5647)


class LondonMap:
    """Borough map that ripples in from Harrow, then a pin drops on South Harrow."""
    def __init__(self, centre=(540, 520), width=940):
        gj = json.load(open(M / "geo/london.json"))
        k = math.cos(math.radians(51.5))
        polys = []
        for f in gj["features"]:
            g = f["geometry"]
            rings = [g["coordinates"][0]] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
            for r in rings:
                polys.append((f["properties"]["LAD13NM"], np.array([(x * k, -y) for x, y in r])))
        allp = np.vstack([p for _, p in polys])
        mn, mx = allp.min(0), allp.max(0)
        s = width / (mx[0] - mn[0])
        off = np.array(centre) - (mn + mx) / 2 * s
        self.polys = [(n, p * s + off) for n, p in polys]
        self.pin = np.array([SOUTH_HARROW[0] * k, -SOUTH_HARROW[1]]) * s + off
        hc = np.vstack([p for n, p in self.polys if n == "Harrow"]).mean(0)
        dmax = max(np.linalg.norm(p.mean(0) - hc) for _, p in self.polys)
        self.delay = [0.30 * np.linalg.norm(p.mean(0) - hc) / dmax for _, p in self.polys]
        self.centre = np.array(centre)
        # pin + label sprites
        pin = Image.new("RGBA", (120, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(pin)
        d.polygon([(60, 156), (18, 70), (102, 70)], fill=(*RED, 255))
        d.ellipse((12, 8, 108, 104), fill=(*RED, 255), outline=(*WHITE, 255), width=6)
        d.ellipse((42, 38, 78, 74), fill=(*WHITE, 255))
        self.pin_im = pin
        f = ImageFont.truetype(FONT, 46)
        txt = "SOUTH HARROW"; tw = f.getlength(txt)
        lab = Image.new("RGBA", (int(tw) + 60, 84), (0, 0, 0, 0)); d = ImageDraw.Draw(lab)
        d.rounded_rectangle((3, 3, lab.width - 3, 80), 38, fill=(*WHITE, 255), outline=(*RED, 255), width=5)
        d.text((30, 18), txt, font=f, fill=(*RED, 255))
        self.label = lab

    def layer(self, t, layer=None, ss=2):
        layer = layer or Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if t < 0: return layer
        big = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
        whole = 0.9 + 0.1 * ease(t / 0.35)
        for (name, p), dl in zip(self.polys, self.delay):
            u = (t - dl) / 0.25
            if u <= 0: continue
            sc = whole * (0.6 + 0.4 * back(u))
            c = p.mean(0)
            q = ((c + (p - c) * sc - self.centre) * whole / max(whole, 1e-3) + self.centre) * ss
            a = min(1.0, u * 2)
            fill = (*ORANGE, int(235 * a)) if name == "Harrow" else (25, 18, 14, int(170 * a))
            d.polygon([tuple(x) for x in q], fill=fill, outline=(*CREAM, int(220 * a)), width=2 * ss)
        layer.alpha_composite(big.resize((W, H), Image.LANCZOS))
        tp = t - 0.40                              # pin drop with bounce
        if tp > 0:
            y = self.pin[1] - 70 - 260 * (1 - back(tp / 0.35, 1.6))
            _paste(layer, self.pin_im, self.pin[0], y, 0.8, alpha=min(1, tp / 0.08))
        tl = t - 0.62
        if tl > 0:
            _paste(layer, self.label, self.pin[0] + 60, self.pin[1] + 45, 0.5 + 0.5 * back(tl / 0.25),
                   rot=-3, alpha=min(1, tl / 0.06))
        return layer


# ------------------------------------------------------------------ stickers
class Sticker:
    def __init__(self, text, emoji, colour, size=92):
        f = ImageFont.truetype(FONT, size)
        tw = f.getlength(text); em = _emoji(emoji, int(size * 1.15))
        pad = 34
        w = int(tw + em.width + pad * 2 + 22); h = int(size * 1.05 + pad * 2)
        im = Image.new("RGBA", (w + 40, h + 50), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((20, 30, 20 + w, 30 + h), h // 2, fill=(0, 0, 0, 120))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 18, 20 + w, 18 + h), h // 2, fill=(*WHITE, 255), outline=(*INK, 255), width=7)
        d.text((20 + pad, 18 + pad + 4), text, font=f, fill=(*colour, 255))
        im.alpha_composite(em, (int(20 + pad + tw + 18), int(18 + (h - em.height) / 2)))
        self.im = im
        self.colour = colour

    def draw(self, layer, dt, x, y, rot):
        if dt < 0: return
        sc = back(dt / 0.28, 2.6)
        r = rot + (1 - ease(dt / 0.3)) * -14 * np.sign(rot or 1) + 2.0 * math.sin(dt * 2 * math.pi * 1.6) * min(1, dt / 0.3)
        _paste(layer, self.im, x, y, sc, r, min(1, dt / 0.05))
        # sparkle burst
        if dt < 0.5:
            d = ImageDraw.Draw(layer)
            for k in range(7):
                ang = k / 7 * 2 * math.pi + 0.4
                rad = 40 + 330 * ease(dt / 0.45)
                px, py = x + math.cos(ang) * rad * 1.3, y + math.sin(ang) * rad * 0.7
                s = 16 * (1 - dt / 0.5)
                col = (*(self.colour if k % 2 else YELLOW), int(255 * (1 - dt / 0.5)))
                d.polygon([(px, py - s * 1.8), (px + s * 0.45, py - s * 0.45), (px + s * 1.8, py),
                           (px + s * 0.45, py + s * 0.45), (px, py + s * 1.8), (px - s * 0.45, py + s * 0.45),
                           (px - s * 1.8, py), (px - s * 0.45, py - s * 0.45)], fill=col)
