import numpy as np, subprocess, sys
# Film burn + white flash overlay, 720x1280, 30 fps, 0.9 s; cut lands at frame 13 (0.433 s).
W, H, FPS, NF, CUT = 720, 1280, 30, 27, 13
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = np.random.default_rng(seed)
out = sys.argv[1]
lw, lh = 45, 80
yy, xx = np.mgrid[0:lh, 0:lw].astype(float)
blobs = [(rng.uniform(-10, lw+10), rng.uniform(-10, lh+10), rng.uniform(12, 30),
          rng.uniform(-1.5, 1.5), rng.uniform(-2.5, 2.5)) for _ in range(6)]
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                      "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                      "-pix_fmt", "yuv420p", "-crf", "14", out], stdin=subprocess.PIPE)
import subprocess as sp
for f in range(NF):
    d = (f - CUT) / 6.0
    inten = np.exp(-d * d)                  # burn swells into the cut and fades out
    field = np.zeros((lh, lw))
    for (bx, by, r, vx, vy) in blobs:
        cx, cy = bx + vx * f, by + vy * f
        field += np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (r * (0.8 + 0.4 * inten)) ** 2))
    # edge-weighted: burns come in from the sides of the frame
    edge = np.clip(1.4 - np.minimum(np.minimum(xx, lw - 1 - xx) / lw, np.minimum(yy, lh - 1 - yy) / lh) * 3.2, 0, 1)
    v = np.clip(field * (0.55 + 0.45 * edge) * inten * 1.3, 0, 1.6)
    flicker = 0.85 + 0.3 * rng.random()
    v = v * flicker
    r = np.clip(v * 1.15, 0, 1); g = np.clip(v ** 1.6 * 0.75, 0, 1); b = np.clip(v ** 3 * 0.35, 0, 1)
    img = np.stack([r, g, b], -1)
    flash = max(0.0, 1 - abs(f - CUT) / 2.5) ** 1.5   # quick white flash right on the cut
    img = np.clip(img + flash, 0, 1)
    img = (img * 255).astype(np.uint8)
    big = np.kron(img, np.ones((16, 16, 1), np.uint8))   # 720x1280
    p.stdin.write(big.tobytes())
p.stdin.close(); p.wait()
# blur the blocky upscale
sp.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "gblur=sigma=30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", out.replace(".mp4", "_b.mp4")], check=True)
print("ok")
