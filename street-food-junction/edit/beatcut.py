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
NOECHO = "--noecho" in sys.argv    # dry voice, no echo repeat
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
 ("IMG_8381", 0, (0.00,None), "person","mute"),   # hook (line A)
 ("IMG_8107", 4, (0.76,None), "person","mute"),   # cook reply (line B)  [whip in: outside -> kitchen]
 # ---- DROP ----
 ("IMG_8108", 1, (0.00,1.10), "food","amb"),      # tawa sizzle
 ("IMG_8104", 1, (3.34,4.80), "food","amb"),      # batter pour, framed so the round puddle sits where the dosa will be
 ("IMG_8110", 4, (7.25,None), "food","mute"),     # MATCH CUT: puddle -> spiral dosa (line C, sync)
 ("IMG_8114", 2, (0.00,1.78), "food","mute"),     # cooked spiral, no masala yet
 ("IMG_8112", 1, (0.00,1.38), "food","mute"),     # crisping side view
 ("IMG_8118", 3, (0.25,None), "food","mute"),     # line D 'Aur aa gaya Mysore masala' - first time masala is seen
 ("IMG_8116", 1, (0.25,1.71), "food","mute"),     # masala spread top-down
 ("IMG_8115", 1, (0.00,1.00), "food","mute"),     # masala spread - ends on the glove filling frame
 ("IMG_8119", 1, (1.50,2.96), "food","mute"),     # HIDDEN CUT: starts on the glove, reveals cheese grating (line E starts)
 ("IMG_8122", 2, (0.00,0.00), "food","mute"),     # SPEED RAMP: cheese rain in slow-mo, snaps fast on the beat
 ("IMG_8123", 1, (0.00,1.10), "food","mute"),     # coriander
 ("IMG_8124", 1, (0.00,1.46), "food","amb"),      # chilli
 ("IMG_8126", 1, (4.00,5.46), "food","mute"),     # HIDDEN CUT: starts behind the glove, reveals the fold
 ("IMG_8127", 1, (0.90,2.36), "food","amb"),      # fold spatula
 ("IMG_8128", 3, (0.00,0.00), "food","mute"),     # SPEED RAMP: fast along the roll, slow-mo on 'Bahubali' (line F)
 ("IMG_8130", 4, (0.40,6.25), "food","mute"),     # off tawa -> carried to plate
 ("IMG_8139", 3, (0.75,None), "person","mute"),   # aunty, line G  [whip in: into the sambar section]
 ("IMG_8136", 1, (0.00,1.46), "food","mute"),     # curry leaves stir
 ("IMG_8142", 2, (0.00,0.00), "food","mute"),      # SPEED RAMP: ladle dips fast, slow-mo pour on the beat
 ("IMG_8137", 1, (1.00,2.10), "food","mute"),     # stir - ends on the round ladle
 ("IMG_8132", 1, (0.60,2.06), "food","mute"),     # MATCH CUT: round ladle -> round sambar cup in the same spot
 ("IMG_8134", 1, (1.30,2.76), "food","amb"),      # chutney
 ("IMG_8135", 2, (0.00,2.60), "food","mute"),     # HIDDEN CUT: starts behind the glove, reveals the full plate
 ("IMG_8363", 3, (5.094,None),"food","mute"),     # line H 'Aiyo anna, dosa ready' (1x)
 ("IMG_8369", 1, (2.00,3.46), "food","mute"),     # push-in on tray
 ("IMG_8374",10, (1.00,None), "person","mute"),   # closing line I
 ("END",      3, (0,0),       "end","mute"),      # SFJ logo end card
]
# speed ramps: clip -> (beat inside the shot where the speed changes, source time at that beat, speed before, speed after)
RAMPS = {
 "IMG_8122": (1, 0.90, 0.5, 2.4),   # slow-mo cheese rain -> fast
 "IMG_8128": (1, 2.00, 2.4, 0.55),  # fast pan along the roll -> slow-mo
 "IMG_8142": (1, 2.00, 2.4, 0.5),   # fast dip -> slow-mo pour
}
# static framing (zoom, x0, y0 of the crop, as fractions) used to line up the match cuts - no zoom moves
FRAMING = {"IMG_8104": (1.30, 0.07, 0.0), "IMG_8132": (1.30, 0.063, 0.154)}
# spoken lines: (clip, src_in, src_out, anchor clip, speech_on, speech_off, gain_db)
LINES = [
 ("IMG_8381", 0.00, 4.76,  "IMG_8381", 0.00, 4.72, 0),
 ("IMG_8107", 0.76, 3.72,  "IMG_8107", 0.80, 3.65, 0),
 ("IMG_8110", 7.25, 11.90, "IMG_8110", 7.28, 11.65, 0),
 ("IMG_8118", 0.25, 2.44,  "IMG_8118", 0.34, 2.20, 0),
 ("IMG_8122", 0.00, 2.194, "IMG_8119", 0.00, 1.86, 0),
 ("IMG_8128", 0.00, 2.926, "IMG_8128", 0.00, 2.75, 0),
 ("IMG_8139", 0.75, 4.407, "IMG_8139", 0.90, 4.10, 0),
 ("IMG_8363", 5.094,7.288, "IMG_8363", 5.12, 7.08, 0),
 ("IMG_8374", 1.00, 8.314, "IMG_8374", 1.20, 8.08, 3),   # final line +3 dB
]
_names = [x[0] for x in SHOTS]
LINES = [(c, a_, b_, _names.index(an), on, off, g) for c, a_, b_, an, on, off, g in LINES]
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

def ease_cubic(x):
    x = min(max(x, 0.0), 1.0)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

FACE_LEVELS = [1.00, 1.18, 1.05, 1.22, 1.02, 1.16, 1.06, 1.20]
FACE_CENTRE = {"IMG_8381": (0.50, 0.47), "IMG_8107": (0.80, 0.30), "IMG_8139": (0.67, 0.30)}
MOVE = 0.38   # seconds per zoom move: quick enough to feel alive, slow enough to never read as a cut

def face_zoom(idx, tloc, dur):
    """zoom keeps moving in and out on every 2nd beat, each move eased over MOVE s, slow creep in between."""
    t0 = tl[idx][0]
    keys = [b - t0 for b in beats_in(t0 + 0.25, t0 + dur - 0.2)][::2]
    lv = FACE_LEVELS[idx % 2:] + FACE_LEVELS[:idx % 2]
    z = lv[0]; last = 0.0
    for i, k in enumerate(keys):
        if tloc < k: break
        a_, b_ = lv[i % len(lv)], lv[(i + 1) % len(lv)]
        z = a_ + (b_ - a_) * ease_cubic((tloc - k) / MOVE); last = k + MOVE
    return z * (1 + 0.012 * max(0.0, tloc - last))      # gentle creep so it never sits dead still

def zoom_at(idx, tloc, dur, src_t):
    """(zoom, (cx, cy) centre in source fractions, face_mode)."""
    clip = SHOTS[idx][0]
    if clip in FACE_CENTRE:
        return face_zoom(idx, tloc, dur), FACE_CENTRE[clip], True
    if clip == "IMG_8374":   # closing: same beat zooms, kept wide once he leans into camera
        z = face_zoom(idx, tloc, dur)
        if src_t > 5.0: z = 1 + (z - 1) * (1 - 0.85 * eio((src_t - 5.0) / 0.6))
        return z, face_track(clip, src_t), True
    if clip in FRAMING:      # static crop that lines up a match cut
        z, x0, y0 = FRAMING[clip]
        return z, (x0 + 0.5 / z, y0 + 0.5 / z), False
    return 1.0, None, False

# ---------------- hook text behind the host ----------------
HOOK_TEXT = [("GARMA GARAM", (255, 255, 255), 0.115), ("DOSA", (32, 123, 244), 0.30)]   # (text, BGR, cap height / frame width)
TEXT_TOP = 0.255          # top of the text block as a fraction of frame height
TEXT_IN = 0.20            # seconds into the hook when the text lands
_matte_sess = None; _text_layer = {}
def person_matte(img):
    global _matte_sess
    if _matte_sess is None:
        import onnxruntime as ort
        _matte_sess = ort.InferenceSession(os.path.join(HERE, "..", "media", "models", "modnet.onnx"), providers=["CPUExecutionProvider"])
    hh, ww = img.shape[:2]
    x = cv2.resize(img, (288, 512), interpolation=cv2.INTER_AREA)[:, :, ::-1].astype(np.float32) / 127.5 - 1
    m = _matte_sess.run(None, {"input": x.transpose(2, 0, 1)[None]})[0][0, 0]
    m = cv2.GaussianBlur(cv2.resize(m, (ww, hh), interpolation=cv2.INTER_LINEAR), (0, 0), 2)
    return np.clip(m, 0, 1)[..., None]

def text_layer(ww, hh):
    if (ww, hh) in _text_layer: return _text_layer[(ww, hh)]
    from PIL import Image, ImageDraw, ImageFont
    font_path = os.path.join(HERE, "..", "media", "brand", "Anton-Regular.ttf")
    img = Image.new("RGBA", (ww, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    y = TEXT_TOP * hh
    for txt, bgr, cap in HOOK_TEXT:
        size = int(cap * ww * 1.35); f = ImageFont.truetype(font_path, size)
        while d.textlength(txt, font=f) > 0.74 * ww: size -= 4; f = ImageFont.truetype(font_path, size)
        x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f)
        x = (ww - (x1 - x0)) / 2 - x0
        d.text((x + ww * 0.006, y - y0 + ww * 0.008), txt, font=f, fill=(0, 0, 0, 140))       # soft drop shadow
        d.text((x, y - y0), txt, font=f, fill=(bgr[2], bgr[1], bgr[0], 255))
        y += (y1 - y0) + 0.012 * hh
    arr = np.array(img).astype(np.float32) / 255.0
    lay = (arr[..., [2, 1, 0]], arr[..., 3:4])
    _text_layer[(ww, hh)] = lay
    return lay

def text_behind(img, tloc):
    """text sits on the background, the host is composited back on top of it."""
    p = eio((tloc - TEXT_IN) / 0.35)
    if p <= 0: return img
    hh, ww = img.shape[:2]
    rgb, al = text_layer(ww, hh)
    s_ = 0.88 + 0.12 * p                                          # settles into place as it fades up
    if s_ < 0.999:
        M = cv2.getRotationMatrix2D((ww / 2, TEXT_TOP * hh + 0.15 * hh), 0, s_)
        rgb = cv2.warpAffine(rgb, M, (ww, hh)); al = cv2.warpAffine(al, M, (ww, hh))[..., None]
    al = al * p
    f = img.astype(np.float32) / 255.0
    m = person_matte(img)
    bg = f * (1 - al) + rgb * al
    return (np.clip(bg * (1 - m) + f * m, 0, 1) * 255).astype(np.uint8)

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

def ramp_times(idx):
    """source time for every output frame of a speed-ramped shot (smooth 0.2 s speed change on the beat)."""
    clip = SHOTS[idx][0]; k, hero, v0, v1 = RAMPS[clip]
    t0, t1 = tl[idx]; tr = T(starts[idx] + k) - t0
    n = round(t1 * FPS) - round(t0 * FPS)
    tt = np.arange(n) / FPS
    fine = np.linspace(0, n / FPS, 4000)
    v = v1 + (v0 - v1) * (1 - np.array([ease_io((x - (tr - 0.1)) / 0.2) for x in fine]))
    src = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(fine))])
    src += hero - np.interp(tr, fine, src)
    return np.interp(tt, fine, src)

def read_remap(clip, times, big):
    """generator: one frame per requested source time, from the native 60 fps source (real slow-mo)."""
    ww, hh = (1350, 2400) if big else (W, H)
    rate = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0",
                           os.path.join(RAW, clip + ".MOV")], capture_output=True, text=True).stdout.strip().split("\n")[0].strip(",")
    num, den = rate.split("/"); fps = float(num) / float(den)
    a = max(0.0, float(times[0]) - 0.02)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{times[-1] - a + 0.1:.3f}", "-i", os.path.join(RAW, clip + ".MOV"),
                          "-vf", f"setpts=PTS-STARTPTS,scale={ww}:{hh}:flags=lanczos", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    sz = ww * hh * 3; cur = None; ci = -1
    for t in times:
        want = int(round((t - a) * fps))
        while ci < want:
            buf = p.stdout.read(sz)
            if len(buf) < sz: break
            cur = np.frombuffer(buf, np.uint8).reshape(hh, ww, 3); ci += 1
        yield cur, 0
    p.stdout.close(); p.wait()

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
name = "SFJ_dosa_beatcut_v6" + ("_noecho" if NOECHO else "") + ("_nomusic" if NOMUSIC else "")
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
        big = clip.startswith("IMG_81") or clip in FACES
        if clip in RAMPS:
            rt = ramp_times(idx); a, b = float(rt[0]), float(rt[-1]); dur = t1 - t0
            gen = read_remap(clip, rt, big)
        else:
            a, b, dur = src_range(idx)
            gen = read_frames(clip, a, b, n, big)
    out = []
    for j, (fr, sp) in enumerate(gen):
        tloc = j / FPS
        if clip == "END":                                 # soft logo reveal: fade up from black + gentle settle
            q = eio(tloc / 0.45)
            fr = transform(fr, lerp(1.10, 1.0, eio(tloc / 0.8)), None, False)
            fr = (fr.astype(np.float32) * q).astype(np.uint8)
        else:
            if clip == "IMG_8381": fr = text_behind(fr, tloc)
            z, c, face = zoom_at(idx, tloc, t1 - t0, (rt[j] if clip in RAMPS else a + tloc * sp))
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
    d = st + int(0.35 * SR)
    if not NOECHO: voice[d:d + len(e)] += e[:max(0, N - d)]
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
