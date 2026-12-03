#!/usr/bin/env python3
"""SFJ dosa reel - beat cut. Every cut lands on a beat of Lungi Dance.
Usage: python3 beatcut.py [--nomusic]
Needs: ffmpeg, numpy, scipy, opencv-python-headless(<5), librosa (beat grid, cached in beats.json)."""
import json, os, subprocess, sys
import numpy as np, cv2
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "media", "raw")
SONG = os.path.join(HERE, "..", "media", "music", "lungi_dance.mp3")
OUT = os.path.join(HERE, "..", "media", "renders")
os.makedirs(OUT, exist_ok=True)
NOMUSIC = "--nomusic" in sys.argv
W, H, FPS, SR = 1080, 1920, 30, 48000
ORANGE = (32, 123, 244)  # BGR of #F47B20

# ---------------- beat grid ----------------
BEATS = os.path.join(HERE, "beats.json")
if not os.path.exists(BEATS):
    import librosa
    y, sr = librosa.load(SONG, sr=22050)
    _, b = librosa.beat.beat_track(y=y, sr=sr, units="time", tightness=200)
    json.dump([float(x) for x in b], open(BEATS, "w"))
beats = np.array(json.load(open(BEATS)))
half = beats   # v2: cuts on FULL beats only (half-beat cuts put later shots on the off-beat)
DROP_SONG = 104.977                       # bass returns after the breakdown: chorus drop
i0 = int(np.argmin(abs(half - DROP_SONG)))
HOOK_H = 4                                # beats of the cook's reply before the drop
PRE = 4.76                                # hook shot length (s): ends right after the line, cut on a beat
OFFSET = half[i0 - HOOK_H] - PRE          # song time at timeline 0
def T(k):                                 # timeline time of beat k (k=0 -> end of hook = first cut)
    return half[i0 - HOOK_H + k] - OFFSET
D = T(HOOK_H)

# ---------------- edit ----------------
# (clip, h, src_in, kind, audio) ; sync shots play 1x, others are speed-fitted to src_out
# kind: person | food | walk | still ; audio: amb | mute | (sync handled by LINES)
SHOTS = [   # lengths in BEATS (~0.73 s); the first shot is cut to the end of the hook line (PRE s), not to a beat count
 ("IMG_8381", 0, (0.00,None), "person","mute"),   # hook (line A), cut as he finishes 'khavdavu'
 ("IMG_8107", 4, (0.76,None), "person","mute"),   # cook reply (line B) -> straight into the drop
 # ---- DROP ----
 ("IMG_8108", 1, (0.00,1.10), "food","amb"),      # tawa sizzle
 ("IMG_8104", 1, (2.90,4.36), "food","amb"),      # batter pour
 ("IMG_8110", 4, (7.20,None), "food","mute"),     # spiral (line C, sync)
 ("IMG_8112", 1, (0.00,1.38), "food","mute"),     # crisping (line C ends)
 ("IMG_8114", 2, (0.00,1.78), "food","mute"),     # crisp texture - plain dosa, no masala yet
 ("IMG_8118", 3, (0.25,None), "food","mute"),     # line D 'Aur aa gaya Mysore masala' - first time masala is seen
 ("IMG_8115", 1, (0.00,1.00), "food","mute"),     # masala spread
 ("IMG_8116", 1, (0.25,1.71), "food","mute"),     # masala spread top-down
 ("IMG_8119", 1, (1.90,3.36), "food","mute"),     # cheese grate (line E starts)
 ("IMG_8122", 2, (0.731,None),"food","mute"),     # cheese falling, line E in sync
 ("IMG_8121", 1, (0.00,1.46), "food","amb"),
 ("IMG_8123", 1, (0.00,1.10), "food","mute"),     # coriander
 ("IMG_8124", 1, (0.00,1.46), "food","amb"),      # chilli
 ("IMG_8126", 1, (4.25,5.71), "food","mute"),     # fold hand
 ("IMG_8127", 1, (0.90,2.36), "food","amb"),      # fold spatula
 ("IMG_8128", 3, (0.00,None), "food","mute"),     # roll, line F Bahubali
 ("IMG_8130", 4, (0.40,6.25), "food","mute"),     # off tawa -> carried to plate
 ("IMG_8131", 1, (0.00,0.58), "food","amb"),      # on the plate
 ("IMG_8139", 3, (0.75,None), "person","mute"),   # aunty, line G
 ("IMG_8137", 1, (0.60,2.06), "food","mute"),
 ("IMG_8136", 1, (0.00,1.46), "food","mute"),
 ("IMG_8142", 1, (1.80,3.07), "food","amb"),      # ladle pour
 ("IMG_8132", 1, (0.60,2.06), "food","mute"),     # sambar into cups
 ("IMG_8134", 1, (1.30,2.76), "food","amb"),      # chutney
 ("IMG_8135", 1, (0.90,2.36), "food","mute"),     # onion, full plate
 ("IMG_8363", 3, (5.094,None),"food","mute"),     # line H 'Aiyo anna, dosa ready' (1x)
 ("IMG_8369", 1, (2.00,3.46), "food","mute"),     # push-in on tray
 ("IMG_8374",10, (1.00,None), "person","mute"),   # closing line I
 ("END",      3, (0,0),       "end","mute"),      # SFJ logo end card
]
# spoken lines: (clip, src_in, src_out, anchor_shot_index, speech_on, speech_off, gain_db)
LINES = [
 ("IMG_8381", 0.00, 4.76,  0, 0.00, 4.72, 0),
 ("IMG_8107", 0.76, 3.72,  1, 0.80, 3.65, 0),
 ("IMG_8110", 7.20, 11.90, 4, 7.28, 11.65, 0),
 ("IMG_8118", 0.25, 2.44,  7, 0.34, 2.20, 0),
 ("IMG_8122", 0.00, 2.194,10, 0.00, 1.86, 0),
 ("IMG_8128", 0.00, 2.926,17, 0.00, 2.75, 0),
 ("IMG_8139", 0.75, 4.407,20, 0.90, 4.10, 0),
 ("IMG_8363", 5.094,7.288,27, 5.12, 7.08, 0),
 ("IMG_8374", 1.00, 8.314,29, 1.20, 8.08, 3),   # final line +3 dB
]
FACES = {  # src time -> face centre (x,y) as fraction of frame, read off gridded frames
 "IMG_8381": [(0,.56,.55),(1,.48,.51),(2,.46,.50),(3,.52,.50),(4,.45,.50),(5.2,.45,.50)],
 "IMG_8107": [(0.5,.76,.26),(1.5,.62,.30),(2.5,.73,.30),(3.5,.84,.30),(5.0,.84,.30)],
 "IMG_8139": [(0.7,.67,.29),(1.7,.69,.29),(2.7,.69,.30),(3.7,.66,.29),(4.5,.66,.29)],
 "IMG_8374": [(1,.53,.33),(2,.55,.31),(3,.66,.27),(4,.66,.24),(5,.70,.23),(6,.80,.22),(7,.88,.30),(8.4,.85,.30)],
}

# timeline positions
starts = []; k = 0
for s in SHOTS:
    starts.append(k); k += s[1]
TOTAL_H = k
tl = [(T(a), T(a + s[1])) for a, s in zip(starts, SHOTS)]
tl[0] = (0.0, T(0))
TOTAL = tl[-1][1]
print(f"drop at {D:.3f}s  total {TOTAL:.2f}s  song {OFFSET:.3f}-{OFFSET+TOTAL:.3f}")

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def beats_in(a, b):   # full-beat times (timeline) inside [a,b)
    bt = beats - OFFSET
    return [t for t in bt if a + 0.05 <= t < b - 0.05]

ZOOMS = False   # v2: client asked for no punch-ins for now
def zoom_at(idx, tloc, dur, src_t):
    if not ZOOMS: return 1.0, None
    clip, h, _, kind, _ = SHOTS[idx]
    a = tl[idx][0]
    if kind == "food":
        return 1.0 + 0.12 * (1 - ease(tloc / 0.3)), None
    if kind == "walk":
        return 1.0 + 0.06 * tloc / dur, None
    if kind == "person":
        bs = beats_in(a, a + dur)
        z = 1.0
        if bs:
            p1 = bs[0] - a
            z += 0.15 * ease((tloc - p1) / 0.08)
            if dur > 3.0 and len(bs) >= 3:
                p2 = bs[len(bs) // 2] - a          # second punch on a beat mid-line
                z += 0.12 * ease((tloc - p2) / 0.08)
        if clip == "IMG_8381" and src_t > 4.0:  # he walks away: ease back out
            z = 1 + (z - 1) * (1 - ease((src_t - 4.0) / 1.0))
        if clip == "IMG_8374" and src_t > 5.4:  # he leans into camera: ease out so the face stays whole
            z = 1 + (z - 1) * (1 - 0.8 * ease((src_t - 5.4) / 0.9))
        pts = np.array(FACES[clip])
        cx = float(np.interp(src_t, pts[:, 0], pts[:, 1])); cy = float(np.interp(src_t, pts[:, 0], pts[:, 2]))
        return z, (cx, cy)
    return 1.0, None

def apply_zoom(img, z, c):
    if z <= 1.0005: return img
    h_, w_ = img.shape[:2]
    cw, ch = w_ / z, h_ / z
    if c is None: cx, cy = w_ / 2, h_ / 2; x0, y0 = cx - cw / 2, cy - ch / 2
    else: x0, y0 = c[0] * w_ - cw / 2, c[1] * h_ - 0.38 * ch     # face at ~38% height
    x0 = min(max(x0, 0), w_ - cw); y0 = min(max(y0, 0), h_ - ch)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(img, M, (w_, h_), flags=cv2.INTER_CUBIC)

def src_range(idx):
    clip, h, (a, b), kind, _ = SHOTS[idx]
    dur = tl[idx][1] - tl[idx][0]
    if b is None: b = a + dur
    return a, b, dur

def read_frames(clip, a, b, n, big):
    sp = (b - a) / (n / FPS)
    ww, hh = (1350, 2400) if big else (W, H)
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a + 0.3:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
           "-vf", f"setpts=(PTS-STARTPTS)/{sp:.5f},fps={FPS},scale={ww}:{hh}:flags=lanczos", "-frames:v", str(n),
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, hh, ww, 3)
    if len(fr) < n: fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr, sp

def end_card(n):
    logo = os.path.join(HERE, "..", "media", "brand", "sfj_endcard.png")
    if os.path.exists(logo): return [cv2.resize(cv2.imread(logo), (W, H))] * n
    img = np.zeros((H, W, 3), np.uint8)
    f = cv2.FONT_HERSHEY_DUPLEX
    for txt, y, col in [("STREET FOOD", 900, (255, 255, 255)), ("JUNCTION", 1040, ORANGE)]:
        (tw, th), _ = cv2.getTextSize(txt, f, 3.2, 9)
        cv2.putText(img, txt, ((W - tw) // 2, y), f, 3.2, col, 9, cv2.LINE_AA)
    cv2.putText(img, "[placeholder - swap for SFJ logo]", (250, 1200), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (90, 90, 90), 2, cv2.LINE_AA)
    return [img] * n

# ---------------- video ----------------
name = "SFJ_dosa_beatcut_v3" + ("_nomusic" if NOMUSIC else "")
vtmp = os.path.join(OUT, "tmp_" + name + "_video.mp4")
grade = "eq=contrast=1.05:saturation=1.15:gamma=1.02,colorbalance=rs=0.035:gs=0.005:bs=-0.035:rm=0.03:bm=-0.03:rh=0.01:bh=-0.02"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", vtmp], stdin=subprocess.PIPE)
frame_no = 0
FLASH = False   # v2: no flash
report = []
for idx, s in enumerate(SHOTS):
    clip, h, _, kind, _ = s
    t0, t1 = tl[idx]
    f0, f1 = round(t0 * FPS), round(t1 * FPS); n = f1 - f0
    if clip == "END":
        frames = end_card(n); sp = 0; a = b = 0
    else:
        a, b, dur = src_range(idx)
        big = clip.startswith("IMG_81") or clip in FACES
        frames, sp = read_frames(clip, a, b, n, big)
    report.append(f"{idx:02d} {t0:6.2f}-{t1:6.2f} ({h}h) {clip} src {a:.2f}-{b:.2f} speed {sp:.2f}x {kind}")
    for j, fr in enumerate(frames):
        tloc = j / FPS; tg = (f0 + j) / FPS
        if clip != "END":
            z, c = zoom_at(idx, tloc, t1 - t0, a + tloc * sp)
            fr = apply_zoom(fr, z, c)
            if fr.shape[1] != W: fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA)
        fd = round(D * FPS) / FPS
        if FLASH and 0 <= tg - fd < 0.25:                     # white flash on the drop frame
            al = 0.9 * (1 - (tg - fd) / 0.25)
            fr = cv2.addWeighted(fr, 1 - al, np.full_like(fr, 255), al, 0)
        enc.stdin.write(np.ascontiguousarray(fr).tobytes()); frame_no += 1
enc.stdin.close(); enc.wait()
print("\n".join(report))

# ---------------- audio ----------------
N = int(round(TOTAL * SR)) + SR
def load(clip, a, b, speed=1.0):
    af = f"atempo={speed:.5f}," if abs(speed - 1) > 1e-3 else ""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
                          "-af", af + "aresample=48000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def fade(x, ms=12):
    k = min(len(x) // 2, int(SR * ms / 1000)); r = np.linspace(0, 1, k)
    x[:k] *= r; x[-k:] *= r[::-1]; return x
def rms_db(x):
    env = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, "same")) + 1e-9
    db = 20 * np.log10(env); thr = np.percentile(db, 95) - 15
    return 20 * np.log10(np.sqrt(np.mean(x[db > thr] ** 2)) + 1e-9)

voice = np.zeros(N, np.float32); amb = np.zeros(N, np.float32)
hp = butter(2, 90, "highpass", fs=SR, output="sos")
bp = butter(2, [300, 3000], "bandpass", fs=SR, output="sos")
speech = []
for clip, a, b, si, on, off, gdb in LINES:
    x = sosfilt(hp, load(clip, a, b)).astype(np.float32)
    x *= 10 ** ((-14 - rms_db(x) + gdb) / 20)                       # level-match every line, final +3 dB
    x = fade(x, 8 if a > 0 else 2)
    st = int(round(tl[si][0] * SR))
    voice[st:st + len(x)] += x
    e = sosfilt(bp, x).astype(np.float32) * 10 ** (-14 / 20)         # ONE clean repeat, 350 ms, -14 dB, lows/highs cut
    d = st + int(0.35 * SR); voice[d:d + len(e)] += e[:max(0, N - d)]
    speech.append((tl[si][0] + on - a, tl[si][0] + off - a))
for idx, s in enumerate(SHOTS):
    if s[4] != "amb": continue
    a, b, dur = src_range(idx)
    x = sosfilt(hp, load(s[0], a, b, (b - a) / dur)).astype(np.float32)
    x *= min(10 ** ((-31 - rms_db(x)) / 20), 4.0)                    # faint natural sizzle
    x = fade(x, 15); st = int(round(tl[idx][0] * SR)); amb[st:st + len(x)] += x

# music gain envelope: duck under every line, fast back up, gradual 1 s fade before the final line
t = np.arange(N) / SR
duck, base = 10 ** (-14 / 20), 1.0
pts = [(0, duck * 0.0), (0.35, duck)]   # start under the hook line, fade-in
env_t, env_v = [], []
g = np.full(N, base, np.float32)
def ramp(x): x = np.clip(x, 0, 1); return 0.5 - 0.5 * np.cos(np.pi * x)   # smooth S-curve
for i, (s0, s1) in enumerate(speech):
    att = 1.0 if i == len(speech) - 1 else 0.5                        # music fades down over 0.5 s before each line
    rel = 0.6                                                         # and fades back up over 0.6 s after it
    s1e = s1                                                          # music starts rising the moment the line ends
    m = np.ones(N, np.float32)
    r1 = (t >= s0 - att) & (t < s0); m[r1] = 1 - (1 - duck) * ramp((t[r1] - (s0 - att)) / att)
    m[(t >= s0) & (t < s1e)] = duck
    r2 = (t >= s1e) & (t < s1e + rel); m[r2] = duck + (1 - duck) * ramp((t[r2] - s1e) / rel)
    g = np.minimum(g, m)
g[t < 0.4] *= t[t < 0.4] / 0.4
fo = (t > TOTAL - 1.4); g[fo] *= np.clip((TOTAL - t[fo]) / 1.4, 0, 1)   # smooth fade-out over the end card
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{OFFSET:.4f}", "-t", f"{TOTAL + 1:.3f}", "-i", SONG, "-ac", "2", "-ar", str(SR),
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
mus = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N].copy()
mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus *= (10 ** (-7 / 20)) * g[:, None]
mix = np.stack([voice + amb] * 2, 1)
if not NOMUSIC: mix = mix + mus
mix = mix[:int(TOTAL * SR)]
atmp = os.path.join(OUT, "tmp_" + name + ".wav")
import wave
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
with wave.open(atmp, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
# two-pass loudnorm to -14 LUFS
st = subprocess.run(["ffmpeg", "-hide_banner", "-i", atmp, "-af", "loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
js = json.loads(st[st.rfind("{"):st.rfind("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
      f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
final = os.path.join(OUT, name + ".mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vtmp, "-i", atmp, "-af", ln + ",aresample=48000", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", final], check=True)
os.remove(vtmp); os.remove(atmp)
json.dump({"drop": D, "total": TOTAL, "song_offset": OFFSET, "shots": report, "speech": speech},
          open(os.path.join(HERE, name + "_timeline.json"), "w"), indent=1)
print("DONE", final)
