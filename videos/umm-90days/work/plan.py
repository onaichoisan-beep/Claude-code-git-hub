"""Build the edit decision list (plan.json) for the UMM 90 Days reel.
All anchors are given in aroll_clean (source) seconds; everything is converted to output time."""
import json, subprocess, numpy as np, soundfile as sf

FPS = 30
MUSIC_OFFSET = 5.72          # music start offset (s) chosen to land most jump cuts on beats
A = json.load(open("analysis.json"))
CUTS = A["cuts"]
BEATS_SRC = np.array(A["beats"]) - MUSIC_OFFSET
BEATS_SRC = BEATS_SRC[BEATS_SRC >= 0]
DUR_SRC = 131.40

# ---- anchors (source time, from ANCHORS.md) ----
AN = dict(soap=0.38, myprod=2.24, tooth=5.40, toothend=6.54, how=15.92, howend=19.14, china=22.58, supplier=23.46,
          factory=24.46, branding=26.90, brandingend=27.32, amazon=29.82, switch=31.68, mangwata=38.08, khudbrand=41.38,
          khudbrandend=43.22, problem=49.28, access=51.80, ideas=56.58, dontknow=59.44, days90=64.56, days90end=66.54,
          oneoff=67.76, guided=71.54, fortnightly=79.58, roadmap=82.36, supconnect=83.68, marketing=86.04,
          budgeting=87.38, pricing=88.56, doorstep=90.76, brandlaunch=93.98, brandlaunchend=96.80, months3=103.66,
          months3end=105.62, apply=118.62, applyend=120.70, ideasdimaag=123.16, ideasdimaagend=125.00, last=128.98)

# ---- beat-cut: trim up to 3 frames of silent air before a jump cut so it lands on a beat ----
y, sr = sf.read("aroll16k.wav", dtype="float32")
def silent(a, b):
    seg = y[int(a * sr):int(b * sr)]
    return len(seg) == 0 or 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9) < -42
trims = []   # audio is never trimmed: the cut is already clean and tight
cut_report, pic_cuts = [], []
for c in CUTS:
    near = BEATS_SRC[np.argmin(np.abs(BEATS_SRC - c))]
    off = c - near; n = int(round(off * FPS))
    if abs(off) <= 0.5 / FPS:
        cut_report.append((c, "on beat", 0)); pic_cuts.append(c)
    elif abs(n) <= 3:
        # picture-only nudge: hold the edge frame |n| frames so the picture cut lands on the beat
        cut_report.append((c, f"picture nudged {-n:+d}f onto beat", -n)); pic_cuts.append(float(near))
    else:
        cut_report.append((c, "off beat (>3f, left as is)", n)); pic_cuts.append(c)
def out_t(s):
    o = s
    for a, b in trims:
        if s >= b: o -= (b - a)
        elif s > a: o -= (s - a)
    return o
DUR = out_t(DUR_SRC)
BEATS = [float(b) for b in BEATS_SRC if b <= DUR + 0.5]
def snap(t, tol=0.22):
    b = min(BEATS, key=lambda x: abs(x - t))
    return (round(b, 4), True) if abs(b - t) <= tol else (round(t, 4), False)
T = {k: out_t(v) for k, v in AN.items()}
CUTS_O = [out_t(c) for c in pic_cuts]

# ---- face position per source segment (median of detections) ----
faces = np.array(A["faces"])
seg_bounds = [0.0] + pic_cuts + [DUR_SRC]
face_seg = []
for a, b in zip(seg_bounds[:-1], seg_bounds[1:]):
    m = faces[(faces[:, 0] >= a) & (faces[:, 0] < b)]
    if len(m) == 0: m = faces
    face_seg.append([out_t(a), out_t(b), float(np.median(m[:, 1])), float(np.median(m[:, 2])), float(np.median(m[:, 4]))])

# ---- zoom plan: list of keyframes per output segment ----
# base: alternate 1.0 / 1.15 at each jump cut; specific moments override.
zoom = []   # (t0, t1, z0, z1, kind) kind: hold | linear | ease
levels = [1.0, 1.15]
for i, (a, b, *_rest) in enumerate(face_seg):
    zoom.append([a, b, levels[i % 2], levels[i % 2], "hold"])
def override(t0, t1, z0, z1, kind):
    global zoom
    new = []
    for s in zoom:
        a, b = s[0], s[1]
        if b <= t0 or a >= t1: new.append(s); continue
        if a < t0: new.append([a, t0, s[2], s[2], s[4]])
        if b > t1: new.append([t1, b, s[3], s[3], s[4]])
    new.append([t0, t1, z0, z1, kind]); zoom = sorted(new)
def next_cut_after(t):
    return min([c for c in CUTS_O if c > t + 0.3] + [DUR])
zp = {}
t, _ = snap(T["myprod"]); zp["myprod"] = t; override(t, next_cut_after(t), 1.3, 1.3, "hold")
override(T["how"], T["howend"], 1.0, 1.10, "linear"); override(T["howend"], next_cut_after(T["howend"]), 1.10, 1.10, "hold")
t, _ = snap(T["khudbrand"]); zp["khudbrand"] = t; override(t, next_cut_after(t), 1.3, 1.3, "hold")
t, _ = snap(T["problem"]); zp["problem"] = t; t90, _ = snap(T["days90"] - 0.05, 0.3)
override(t, t90, 1.0, 1.10, "linear")
zp["days90"] = t90; override(t90, next_cut_after(t90 + 1.0), 1.3, 1.3, "hold")
t, _ = snap(T["ideasdimaag"]); zp["ideasdimaag"] = t; override(t, next_cut_after(t), 1.3, 1.3, "hold")
t, _ = snap(T["last"]); zp["last"] = t; override(t, DUR, 1.3, 1.0, "ease")
# merge neighbours so a jump cut always changes level (avoid same-level cut): bump to 1.15/1.0 if equal
zoom = sorted(zoom)
for i in range(1, len(zoom)):
    p, s = zoom[i - 1], zoom[i]
    if s[4] == "hold" and p[4] == "hold" and abs(p[3] - s[2]) < 1e-6:
        s[2] = s[3] = 1.15 if s[2] != 1.15 else 1.0

# ---- framing: card until switch, card-return around 90 DAYS reveal ----
sw, _ = snap(T["switch"]);
ret_in = zp["days90"]; ret_out, _ = snap(T["oneoff"] - 0.1, 0.35)
framing = dict(switch=sw, switch_frames=9, card_return=[ret_in, ret_out], card_return_frames=8)

# ---- B-roll ----
B = "../media/broll_dl/"
broll = []
def add(kind, place, t0, t1, src=None, ss=0.0, focus=(0.5, 0.5), label=None, kb=False):
    a, _ = snap(t0, 0.35); b, _ = snap(t1, 0.35)
    broll.append(dict(kind=kind, place=place, t0=a, t1=b, src=src, ss=ss, focus=focus, label=label, kb=kb))
# 1-2 TOP products
broll.append(dict(kind="image", place="TOP", t0=T["soap"], t1=snap(T["tooth"], 0.35)[0], src="../media/aroll_dl/Brolls/IMG-20261213-WA0014.jpg", label="soap"))
broll.append(dict(kind="image", place="TOP", t0=snap(T["tooth"], 0.35)[0], t1=snap(T["tooth"] + 3.0, 0.35)[0], src="../media/aroll_dl/Brolls/IMG-20261213-WA0013.jpg", label="tooth"))
# 3-6 CARD China run
add("video", "CARD", T["china"], T["supplier"], B + "Clip 10 .MOV", 0.4, (0.5, 0.45))
add("video", "CARD", T["supplier"], T["factory"], B + "Mot 11.MOV", 22.0, (0.55, 0.5))
fmid = (T["factory"] + T["brandingend"]) / 2
add("image", "CARD", T["factory"], fmid, B + "Mot 33 .PNG", focus=(0.5, 0.45), kb=True)
add("image", "CARD", fmid, T["brandingend"], B + "Mot 38 .PNG", focus=(0.6, 0.45), kb=True)
add("gap", "CARD", T["amazon"], sw, label="amazon_screen")
# 7-11 FULL
add("gap", "FULL", T["mangwata"], T["mangwata"] + 2.0, label="shipping (cartons / product)")
add("gap", "FULL", T["fortnightly"], T["fortnightly"] + 1.0, label="call (video consult)")
add("video", "FULL", T["supconnect"], T["supconnect"] + 1.0, B + "Mot 11.MOV", 140.0, (0.45, 0.5))
add("gap", "FULL", T["doorstep"], T["doorstep"] + 1.0, label="shipping (doorstep / box)")
add("gap", "FULL", T["brandlaunch"], T["brandlaunch"] + 1.5, label="amazon_screen")
# make card-run contiguous (each clip ends where next starts)
card = [b for b in broll if b["place"] == "CARD"]
for p, n in zip(card[:-1], card[1:]):
    if abs(p["t1"] - n["t0"]) < 0.3: p["t1"] = n["t0"]

# ---- graphics ----
G = []
def g(name, t0, t1, **kw): G.append(dict(name=name, t0=round(t0, 4), t1=round(t1, 4), **kw))
g("label_umm", T["soap"], T["tooth"] + 3.0)
g("how", T["how"], T["china"] - 0.15)
steps = [snap(T[k], 0.35)[0] for k in ("china", "supplier", "factory", "amazon")]
g("path", steps[0], sw, steps=steps)
g("execution", T["khudbrand"], T["khudbrand"] + 3.6)
pc = [snap(T[k], 0.15)[0] for k in ("access", "ideas", "dontknow")]
g("problems", pc[0], zp["days90"] - 0.25, steps=pc)
g("title90", zp["days90"], ret_out)
oc = [snap(T[k], 0.15)[0] for k in ("oneoff", "guided")]
g("compare", oc[0], T["guided"] + 4.2, steps=oc)
ck = [snap(T[k], 0.35)[0] for k in ("fortnightly", "roadmap", "supconnect", "marketing", "budgeting", "pricing", "doorstep", "brandlaunch")]
g("checklist", ck[0] - 0.0, T["brandlaunchend"] + 1.2, steps=ck)
g("progress", T["months3"], T["months3"] + 5.0, fill=[T["months3"], T["months3end"] + 0.6])
g("apply", T["apply"], T["ideasdimaag"] - 0.3)
g("ideas", zp["ideasdimaag"], T["ideasdimaagend"] + 1.6)

# ---- SFX (one sound per event type) ----
S = []
def s(kind, t, why): S.append(dict(kind=kind, t=round(t, 4), why=why))
s("pop", T["soap"], "soap pop-up + label"); s("pop", snap(T["tooth"], 0.35)[0], "toothbrush pop-up")
s("pop", T["how"], "HOW? label")
s("riser", steps[0] - 1.6, "into China section")
for k, t in zip(("China", "Supplier", "Factory", "Amazon"), steps): s("tick", t, f"path step {k}")
s("whoosh", sw, "framing switch"); s("impact", sw, "framing switch")
s("pop", T["khudbrand"], "Execution label")
for t in pc: s("thud", t, "problem card")
s("riser", zp["days90"] - 1.8, "into 90 DAYS reveal"); s("impact", zp["days90"], "90 DAYS reveal")
s("whoosh", ret_out, "card back to full screen")
for t in oc: s("pop", t, "compare card")
for t in ck: s("tick", t, "checklist item")
s("pop", T["months3"], "progress bar")
s("pop", T["apply"], "APPLY NOW button")
s("impact", zp["ideasdimaag"], "Ideas दिमाग में नहीं रखना")
s("impact", zp["last"], "final zoom-out (final hit)")

plan = dict(src_cuts=CUTS, pic_cuts=pic_cuts, fps=FPS, duration=round(DUR, 4), music_offset=MUSIC_OFFSET, trims=trims, beats=BEATS, cuts_out=CUTS_O,
            cut_report=cut_report, anchors_out={k: round(v, 3) for k, v in T.items()}, face_seg=face_seg, zoom=zoom,
            framing=framing, broll=broll, graphics=G, sfx=S, zoom_points=zp,
            problem_section=[zp["problem"], zp["days90"]])
json.dump(plan, open("plan.json", "w"), ensure_ascii=False, indent=1)
print("duration", round(DUR, 3), "trims", trims)
print("cuts on beat:", sum(1 for c in cut_report if not c[1].startswith("off")), "/", len(cut_report)); [print(" ",c) for c in cut_report]
print("switch", sw, "card return", ret_in, ret_out)
for b in broll: print("BROLL", b["place"], b["kind"], round(b["t0"], 2), round(b["t1"], 2), (b["src"] or b["label"] or "")[-24:])
for z in zoom: print("ZOOM", [round(v, 2) if isinstance(v, float) else v for v in z])
