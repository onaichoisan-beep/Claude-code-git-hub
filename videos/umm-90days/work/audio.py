"""Audio mix: voice (light comp) + ducked music + SFX, normalised to -14 LUFS / -1 dBTP."""
import json, subprocess, numpy as np, soundfile as sf
P = json.load(open("plan.json")); SR = 48000; DUR = P["duration"]; N = int(DUR * SR)
def load(path, extra=[]):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *extra, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()
def db(x): return 20 * np.log10(x + 1e-9)
def rms_env(x, win):        # mono rms per hop of `win` samples
    m = x.mean(1); n = len(m) // win; return np.sqrt((m[:n * win].reshape(n, win) ** 2).mean(1))

# voice: high-pass + light compression
voice = load("../media/aroll_dl/A roll/roughcut.mp4", ["-af", "highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150:makeup=1.5"])[:N]
voice = np.pad(voice, ((0, N - len(voice)), (0, 0)))
HOP = 480                                     # 10 ms
venv = rms_env(voice, HOP); vdb = db(venv)
speech_lvl = np.percentile(vdb[vdb > np.percentile(vdb, 30)], 60)
speaking = vdb > speech_lvl - 20
# fill gaps shorter than 0.35 s (no lift inside normal word gaps)
k = int(0.35 / 0.01); sp = speaking.copy(); i = 0
while i < len(sp):
    if not sp[i]:
        j = i
        while j < len(sp) and not sp[j]: j += 1
        if j - i < k and i > 0 and j < len(sp): sp[i:j] = True
        i = j
    else: i += 1

music_all = load("/root/.claude/uploads/5fc17ff5-78cc-5c2c-b2ff-090df44894d6/e06a916e-nastelbom-hiphop-409090.mp3")
music = music_all[int(P["music_offset"] * SR):][:N]; music = np.pad(music, ((0, N - len(music)), (0, 0)))
mlvl = db(np.sqrt((music ** 2).mean()))
base = speech_lvl - 22 - mlvl                 # music sits ~22 dB under the voice while he speaks
t = np.arange(len(sp)) * 0.01
target = base + np.where(sp, 0.0, 4.0)        # slight lift in gaps
p0, p1 = P["problem_section"]
target += np.interp(t, [p0 - 0.5, p0 + 1.0, p1 - 0.05, p1], [0, -5, -5, 0])           # dip in PROBLEM section
bar = 4 * 60 / 89.1
target += np.interp(t, [p1 - 0.01, p1, p1 + bar, p1 + 2 * bar], [0, 3, 3, 0])            # hits hard at the 90 DAYS reveal
# smooth: attack 60 ms (down), release 350 ms (up) -> no pumping
g = np.empty_like(target); g[0] = target[0]
aa, ar = np.exp(-0.01 / 0.06), np.exp(-0.01 / 0.35)
for i in range(1, len(target)):
    a = aa if target[i] < g[i - 1] else ar
    g[i] = a * g[i - 1] + (1 - a) * target[i]
g[np.searchsorted(t, p1):np.searchsorted(t, p1) + 2] = target[np.searchsorted(t, p1)]   # instant hit
gain = 10 ** (np.interp(np.arange(N) / SR, t, g) / 20)
fade = np.ones(N); fi = int(0.15 * SR); fo = int(1.5 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
music *= (gain * fade)[:, None]

# SFX
REL = dict(impact=-18, whoosh=-18, riser=-20, pop=-20, tick=-21, thud=-19)
sfx_bus = np.zeros_like(voice); report = []
cache = {}
def sfx(kind):
    if kind in cache: return cache[kind]
    x = load(f"../media/sfx/{kind}.mp3"); e = rms_env(x, 480); pk = int(np.argmax(e)); thr = e.max() * 10 ** (-30 / 20)
    on = int(np.argmax(e > thr)) * 480
    if kind in ("tick", "pop", "thud"):
        x = x[on:on + int(0.45 * SR)].copy(); x[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))[:, None]; on = 0
    peak_short = db(rms_env(x, 2400).max())
    cache[kind] = (x, on, pk * 480, peak_short); return cache[kind]
A = P["anchors_out"]
for s in P["sfx"]:
    x, on, pk, lvl = sfx(s["kind"]); gdb = speech_lvl + REL[s["kind"]] - lvl
    if s["kind"] == "riser":                  # riser peaks exactly on the event it leads into
        tgt = s["t"] + (1.6 if "China" in s["why"] else 1.8); start = int(tgt * SR) - pk
    else:
        start = int(s["t"] * SR) - on
    y = x * 10 ** (gdb / 20); a, b = max(start, 0), min(start + len(y), N)
    sfx_bus[a:b] += y[a - start:b - start]; report.append((s["kind"], round(s["t"], 3), s["why"], round(REL[s["kind"]], 1)))

mix = voice + music + sfx_bus
sf.write("mix_raw.wav", mix, SR, subtype="FLOAT"); sf.write("../renders/sfx_track.wav", sfx_bus, SR, subtype="FLOAT")
sf.write("../renders/music_track.wav", music, SR, subtype="FLOAT")
# loudness: two-pass loudnorm to -14 LUFS / -1 dBTP
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
js = json.loads(r.stderr[r.stderr.rindex("{"):])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix_raw.wav", "-af",
                f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000",
                "-c:a", "pcm_s24le", "mix.wav"], check=True)
json.dump(report, open("sfx_report.json", "w"), ensure_ascii=False, indent=1)
gs = g[sp]; print("speech level dBFS", round(speech_lvl, 1), "music base gain", round(base, 1))
print("music gain while speaking: median", round(float(np.median(gs)), 1), "spread(5-95%)", round(float(np.percentile(gs, 95) - np.percentile(gs, 5)), 1), "dB")
print("sfx events", len(report))
