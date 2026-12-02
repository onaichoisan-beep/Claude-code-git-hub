# Blur people's heads in a clip using hand-placed keyframes (time -> list of (x, y) in 1080x1920 source px),
# linearly interpolated per frame; soft elliptical gaussian blur.
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
W, H, FPS = 1080, 1920, 30
# keyframes measured on the 540x960 grid (x2 = source px): standing woman, seated patient, woman in red
K = {0.0: [(128, 290), (101, 398), (500, 398)],
     0.2: [(108, 290), (81, 398), (473, 398)],
     0.4: [(74, 344), (34, 439), (432, 432)],
     0.6: [(47, 378), (20, 472), (413, 459)],
     0.8: [(34, 405), (14, 506), (398, 472)]}
ks = sorted(K)
def at(t):
    t = min(max(t, ks[0]), ks[-1])
    for a, b in zip(ks, ks[1:]):
        if a <= t <= b:
            u = (t - a) / (b - a)
            return [((1 - u) * p[0] + u * q[0], (1 - u) * p[1] + u * q[1]) for p, q in zip(K[a], K[b])]
    return K[ks[-1]]
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", src,
                        "-vf", f"scale={W}:{H},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = Image.frombuffer("RGB", (W, H), b).copy()
    blurred = fr.filter(ImageFilter.GaussianBlur(28))
    mask = Image.new("L", (W, H), 0); d = ImageDraw.Draw(mask)
    for (x, y) in at(n / FPS):
        X, Y = x * 2, y * 2
        d.ellipse((X - 115, Y - 135, X + 115, Y + 135), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(12))
    fr.paste(blurred, (0, 0), mask)
    enc.stdin.write(fr.tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("frames", n)
