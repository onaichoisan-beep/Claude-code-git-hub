"""Step 9 checks on the final render."""
import json, subprocess, numpy as np, cv2
P = json.load(open("plan.json")); LOG = json.load(open("render_log.json")); FPS = 30; W, H = 1080, 1920
VID = "../renders/UMM_90Days_Mentorship_v1.mp4"
cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", VID, "-vf", "select='not(mod(n\\,5))'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
overlaps, faces_first, n_faces = [], None, 0
for n, what, boxes in LOG:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    if what != "aroll": continue
    g = np.frombuffer(b, np.uint8).reshape(H, W)
    small = cv2.resize(g, (W // 2, H // 2)); r = cas.detectMultiScale(small, 1.1, 6, minSize=(60, 60))
    if not len(r): continue
    x, y, w, h = [v * 2 for v in max(r, key=lambda r: r[2] * r[3])]; n_faces += 1
    fb = (x, y - int(0.25 * h), x + w, y + h)            # face box incl. forehead/hair margin
    if faces_first is None: faces_first = (n, fb)
    for name, x0, y0, x1, y1 in boxes:
        ix = min(x1, fb[2]) - max(x0, fb[0]); iy = min(y1, fb[3]) - max(y0, fb[1])
        if ix > 0 and iy > 0: overlaps.append((round(n / FPS, 2), name, int(ix * iy)))
print("frames checked with a face:", n_faces)
print("first frame face box:", faces_first)
print("graphic/face overlaps:", overlaps[:20], "total", len(overlaps))
first3 = [w for n, w, _ in LOG if n < 90 and w != "aroll"]
print("non-aroll layers in first 3 s:", first3 or "none")
beats = np.array(P["beats"])
def ob(t): return float(np.min(np.abs(beats - t)) * FPS)
print("\nB-roll cuts (frames from nearest beat):")
for b in P["broll"]:
    print(f"  {b['place']:4s} {b['kind']:5s} in {b['t0']:7.2f} ({ob(b['t0']):.1f}f)  out {b['t1']:7.2f} ({ob(b['t1']):.1f}f)  {(b['src'] or b['label'] or '')[-28:]}")
print("\nZoom changes (frames from nearest beat):")
for z in P["zoom"]: print(f"  {z[0]:7.2f} {z[2]:.2f}->{z[3]:.2f} {z[4]:6s} beat-off {ob(z[0]):.1f}f")
print("\nSFX:")
for s in P["sfx"]: print(f"  {s['kind']:6s} {s['t']:7.2f} beat-off {ob(s['t']):.1f}f  {s['why']}")
