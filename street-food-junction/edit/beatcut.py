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
 ("IMG_8114", 2, (0.00,1.78), "food","mute"),     # MATCH CUT: raw spiral -> cooked spiral (no masala yet)
 ("IMG_8112", 1, (0.00,1.38), "food","mute"),     # crisping side view (line C ends)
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

# ---------------- smooth zooms (no punch-ins) + transitions ----------------
def ease_io(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x) if x < 1 else 1.0
def eio(x):     x = min(max(x, 0.0), 1.0); return 0.5 - 0.5 * np.cos(np.pi * x)
def lerp(a, b, x): return a + (b - a) * x

def face_track(clip, src_t):
    pts = np.array(FACES[clip])
    return float(np.interp(src_t, pts[:, 0], pts[:, 1])), float(np.interp(src_t, pts[:, 0], pts[:, 2]))

def zoom_at(idx, tloc, dur, src_t):
    """(zoom, (cx, cy) centre in source fractions, face_mode). Slow eased moves only."""
    clip = SHOTS[idx][0]
    if clip == "IMG_8381":   # hook: slow push in while he talks, ease back a touch as he turns
        z = 1 + 0.16 * eio(tloc / 3.6) if tloc < 3.6 else lerp(1.16, 1.06, eio((tloc - 3.6) / (dur - 3.6)))
        return z, (0.48, 0.50), True
    if clip == "IMG_8107":   # cook reply: start close, smooth pull-out into the drop
        return lerp(1.18, 1.0, eio(tloc / dur)), (0.80, 0.30), True
    if clip == "IMG_8139":   # aunty: slow push in
        return 1 + 0.14 * eio(tloc / dur), (0.67, 0.30), True
    if clip == "IMG_8374":   # closing: push in, then ease out before he leans into camera, hold
        if src_t < 4.6:   z = 1 + 0.15 * eio((src_t - 1.0) / 3.6)
        elif src_t < 5.2: z = 1.15
        else:             z = lerp(1.15, 1.0, eio((src_t - 5.2) / 1.2))
        return z, face_track(clip, src_t), True
    if clip == "IMG_8110":   # match-cut out: push into the centre of the spiral on the last 0.45 s
        return 1 + 0.35 * eio((tloc - (dur - 0.45)) / 0.45) ** 1.5, (0.48, 0.60), False
    if clip == "IMG_8114":   # match-cut in: start on the same scale/centre, settle out
        return lerp(1.30, 1.0, ease_io(tloc / 0.55)), (0.45, 0.47), False
    if clip == "IMG_8142":   # match on action out: follow the ladle pour
        return 1 + 0.15 * eio((tloc - (dur - 0.35)) / 0.35), (0.37, 0.35), False
    if clip == "IMG_8132":   # match on action in: pour continues into the cups
        return lerp(1.30, 1.0, ease_io(tloc / 0.55)), (0.72, 0.20), False
    return 1.0, None, False

def transform(img, z, c, face):
    hh, ww = img.shape[:2]
    if c is None: c = (0.5, 0.5)
    cw, ch = 1 / z, 1 / z
    x0 = c[0] - cw / 2
    y0 = c[1] - (0.38 if face else 0.5) * ch          # faces sit at ~38 % height
    x0 = min(max(x0, 0), 1 - cw); y0 = min(max(y0, 0), 1 - ch)
    sx, sy = z * W / ww, z * H / hh
    M = np.float32([[sx, 0, -x0 * ww * sx], [0, sy, -y0 * hh * sy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)

# transitions, keyed by the index of the INCOMING shot. Cut point stays exactly on the beat.
TRANS = {}
def set_trans():
    names = [s[0] for s in SHOTS]
    TRANS[names.index("IMG_8107")] = "whip"     # outside -> kitchen
    TRANS[names.index("IMG_8139")] = "whip"     # into the sambar section
    TRANS[names.index("IMG_8374")] = "zoomthru" # into the closing line
set_trans()
K = 4   # frames each side of a whip / zoom-through

def whip(fr, p, direction):
    """p 0..1 strength; direction -1 = moving left (outgoing), +1 = arriving from right (incoming)."""
    shift = direction * (p ** 2) * 0.55 * W
    M = np.float32([[1, 0, shift], [0, 1, 0]])
    out = cv2.warpAffine(fr, M, (W, H), borderMode=cv2.BORDER_REFLECT_101)
    k = int(6 + 150 * p)
    return cv2.blur(out, (k, 1))

def zoomblur(fr, p, sign):
    """sign +1 = outgoing (zooming into it), -1 = incoming (settling from zoomed)."""
    z0 = 1 + 0.7 * p
    acc = np.zeros(fr.shape, np.float32)
    zs = [z0 * (1 + 0.05 * i * p) for i in range(5)]
    for z in zs: acc += transform(fr, z, None, False).astype(np.float32)
    return (acc / len(zs)).astype(np.uint8)

def whip_pair(outs, ins):
    """real whip pan: outgoing slides out left while incoming slides in from the right, motion-blurred by speed."""
    n = len(outs) + len(ins); res = []
    for i in range(n):
        P = (i + 0.5) / n
        off = int(round(W * eio(P)))
        o = outs[min(i, len(outs) - 1)]; c = ins[max(i - len(outs), 0)]
        fr = np.empty_like(o)
        fr[:, :W - off] = o[:, off:]; fr[:, W - off:] = c[:, :off]
        k = 1 + int(160 * np.sin(np.pi * P))
        res.append(cv2.blur(fr, (k, 1)))
    return res

def apply_out(frames, kind):
    n = len(frames)
    for j in range(n):
        p = (j + 1) / (n + 1)
        frames[j] = whip(frames[j], p, -1) if kind == "whip" else zoomblur(frames[j], p, 1)
    return frames
def apply_in(fr, j, kind):
    p = 1 - (j + 1) / (K + 1)
    return whip(fr, p, 1) if kind == "whip" else zoomblur(fr, p, -1)

def src_range(idx):
    clip, h, (a, b), kind, _ = SHOTS[idx]
    dur = tl[idx][1] - tl[idx][0]
    if b is None: b = a + dur
    return a, b, dur

def read_frames(clip, a, b, n, big):
    """generator: n frames, speed-fitted, at 1350x2400 (headroom for zooms) or 1080x1920."""
    sp = (b - a) / (n / FPS)
    ww, hh = (1350, 2400) if big else (W, H)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a + 0.3:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
           "-vf", f"setpts=(PTS-STARTPTS)/{sp:.5f},fps={FPS},scale={ww}:{hh}:flags=lanczos", "-frames:v", str(n),
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    last = None; got = 0; sz = ww * hh * 3
    while got < n:
        buf = p.stdout.read(sz)
        if len(buf) < sz: break
        last = np.frombuffer(buf, np.uint8).reshape(hh, ww, 3); got += 1
        yield last, sp
    while got < n: got += 1; yield last, sp
    p.wait()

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
name = "SFJ_dosa_beatcut_v4" + ("_nomusic" if NOMUSIC else "")
vtmp = os.path.join(OUT, "tmp_" + name + "_video.mp4")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", vtmp], stdin=subprocess.PIPE)
def put(fr): enc.stdin.write(np.ascontiguousarray(fr).tobytes())
held = []          # last K frames of the previous shot, held back in case the next cut has a transition
report = []
for idx, s_ in enumerate(SHOTS):
    clip, h, _, kind, _ = s_
    t0, t1 = tl[idx]
    f0, f1 = round(t0 * FPS), round(t1 * FPS); n = f1 - f0
    tr = TRANS.get(idx)
    if tr == "zoomthru": held = apply_out(held, tr)
    whip_outs = held if tr == "whip" else None
    if tr != "whip":
        for fr in held: put(fr)
    held = []; whip_ins = []
    if clip == "END":
        logo = end_card(1)[0]; a = b = sp = 0
        gen = ((logo, 0) for _ in range(n))
    else:
        a, b, dur = src_range(idx)
        big = clip.startswith("IMG_81") or clip in FACES
        gen = read_frames(clip, a, b, n, big)
    out = []
    for j, (fr, sp) in enumerate(gen):
        tloc = j / FPS
        if clip == "END":                                 # soft logo reveal: fade up from black + gentle settle
            q = eio(tloc / 0.45)
            fr = transform(fr, lerp(1.10, 1.0, eio(tloc / 0.8)), None, False)
            fr = (fr.astype(np.float32) * q).astype(np.uint8)
        else:
            z, c, face = zoom_at(idx, tloc, t1 - t0, a + tloc * sp)
            fr = transform(fr, z, c, face)
            if tr == "zoomthru" and j < K: fr = apply_in(fr, j, tr)
            if tr == "whip" and j < K:
                whip_ins.append(fr)
                if j == K - 1:
                    for g in whip_pair(whip_outs, whip_ins): put(g)
                continue
        if j >= n - K and idx + 1 < len(SHOTS): held.append(fr)
        else: put(fr)
    report.append(f"{idx:02d} {t0:6.2f}-{t1:6.2f} ({h}b) {clip} src {a:.2f}-{b:.2f} speed {sp:.2f}x {kind} {tr or ''}")
for fr in held: put(fr)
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
