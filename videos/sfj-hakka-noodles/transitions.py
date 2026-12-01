"""Cut transitions for the SFJ reel (v5). Every function works on float32 RGB frames (H, W, 3).
Kept deliberately subtle: short (3-6 frames), light blur, small offsets.
"""
import math
import numpy as np, cv2

W, H = 1080, 1920
WARM = np.array([255, 150, 45], np.float32)


def ease(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def ease_io(x):
    x = min(1.0, max(0.0, x)); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def _warp(img, M):
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def zoom_blur(img, scale, blur, centre=(540, 900)):
    cx, cy = centre
    def at(sc): return _warp(img, np.float32([[sc, 0, cx - sc * cx], [0, sc, cy - sc * cy]]))
    if blur < 0.004: return at(scale)
    return sum(at(scale * (1 + blur * k / 5)) for k in range(6)) / 6


def shift_blur(img, dx, dy, blur_px):
    out = _warp(img, np.float32([[1, 0, dx], [0, 1, dy]]))
    L = int(blur_px)
    if L < 3: return out
    if abs(dx) >= abs(dy):
        k = np.ones((1, L), np.float32) / L
    else:
        k = np.ones((L, 1), np.float32) / L
    return cv2.filter2D(out, -1, k, borderType=cv2.BORDER_REFLECT)


def spin_blur(img, ang, blur_deg, centre=(540, 960)):
    def at(a): return _warp(img, cv2.getRotationMatrix2D(centre, a, 1.06))
    if blur_deg < 0.3: return at(ang)
    return sum(at(ang + blur_deg * k / 4) for k in range(5)) / 5


def glow(img, a):
    """warm fire bloom (screen blend)."""
    if a <= 0: return img
    blur = cv2.GaussianBlur(img, (0, 0), 25)
    lit = 255 - (255 - img) * (255 - blur * 0.6) / 255
    return img * (1 - a) + (lit * 0.6 + WARM * 0.4) * a


DIRS = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}   # content motion direction


def out_fx(kind, img, k_out):
    """outgoing shot, k_out = frames left before the cut (0 = last frame)."""
    if kind == "zoom" and k_out < 3:
        u = (3 - k_out) / 3; return zoom_blur(img, 1 + 0.16 * u * u, 0.07 * u)
    if kind.startswith("whip") and k_out < 3:
        u = (3 - k_out) / 3; vx, vy = DIRS[kind.split("_")[1].split("+")[0]]
        d = 220 * u * u
        img = shift_blur(img, vx * d, vy * d, 70 * u)
        if "+flash" in kind: img = glow(img, 0.25 * u)
        return img
    if kind == "flash" and k_out < 4:
        return glow(img, 0.45 * (4 - k_out) / 4)
    if kind == "spin" and k_out < 3:
        u = (3 - k_out) / 3; return spin_blur(img, 14 * u * u, 6 * u)
    return img


def in_fx(kind, img, i, prev_tail=None):
    """incoming shot, i = frames since the cut. prev_tail = outgoing shot's continuation frames."""
    if kind == "zoom" and i < 4:
        u = 1 - i / 4; return zoom_blur(img, 1 + 0.16 * u * u, 0.07 * u)
    if kind.startswith("whip") and i < 4:
        u = 1 - i / 4; vx, vy = DIRS[kind.split("_")[1].split("+")[0]]
        d = 220 * u * u
        img = shift_blur(img, -vx * d, -vy * d, 70 * u)
        if "+flash" in kind: img = glow(img, 0.45 * u)
        return img
    if kind == "flash" and i < 5:
        return glow(img, 0.45 * (1 - i / 5))
    if kind == "spin" and i < 4:
        u = 1 - i / 4; return spin_blur(img, -14 * u * u, 6 * u)
    if kind == "shake" and i < 7:
        a = 16 * (1 - i / 7)
        dx = a * math.sin(i * 2.7 + 0.5); dy = a * math.cos(i * 3.3)
        return _warp(img, np.float32([[1.03, 0, dx - 0.015 * W], [0, 1.03, dy - 0.015 * H]]))
    if kind == "push" and i < 6 and prev_tail is not None:
        e = ease_io((i + 1) / 7)
        old = shift_blur(prev_tail[min(i, len(prev_tail) - 1)], -W * e, 0, 30 * (1 - abs(2 * e - 1)))
        new = shift_blur(img, W * (1 - e), 0, 30 * (1 - abs(2 * e - 1)))
        x = int(round(W * (1 - e)))
        out = old.copy(); out[:, x:] = new[:, x:]
        return out
    if kind == "match" and i < 5 and prev_tail is not None:
        a = ease((i + 1) / 6)
        return prev_tail[min(i, len(prev_tail) - 1)] * (1 - a) + img * a
    return img


def ramp_index(i, n, ramp_in, ramp_out, c=4, R=8):
    """speed ramp: source frame index for output frame i. Uses up to c extra frames each side."""
    idx = float(i)
    if ramp_in:
        idx += c * ease(min(1.0, i / R))            # starts fast, eases to normal speed
    if ramp_out and i > n - 1 - R:
        r = (i - (n - 1 - R)) / R
        idx += c * r * r                            # speeds up into the cut
    return idx
