"""Soft ambient piano bed for narrated / talking-head videos (no samples, synthesized).
python ambient_music.py <out.wav> <seconds> [intense_until_s]
Quiet piano + pad in Am-F-C-G; a fuller section up to intense_until (the hook), then calm and steady."""
import sys, numpy as np, soundfile as sf, subprocess, os
out, T = sys.argv[1], float(sys.argv[2]); hook = float(sys.argv[3]) if len(sys.argv) > 3 else 0
sr = 44100; N = int(T * sr); mix = np.zeros(N, np.float32); rng = np.random.default_rng(11)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(s, t0):
    i = int(t0 * sr); n = max(0, min(len(s), N - i)); mix[i:i + n] += s[:n]
def piano(m, dur, vel):
    n = int(dur * sr); t = np.arange(n) / sr; f = hz(m); s = np.zeros(n)
    for h, a in [(1, 1), (2, .45), (3, .22), (4, .12), (5, .06)]: s += a * np.sin(2 * np.pi * f * h * (1 + 0.0004 * h * h) * t) * np.exp(-t * (1.6 + 0.9 * h))
    return (s * np.minimum(1, t / 0.006) * vel).astype(np.float32)
def pad(ms, dur, vol):
    n = int(dur * sr); t = np.arange(n) / sr; s = sum(np.sin(2 * np.pi * hz(m) * (1 + d / 100) * t) for m in ms for d in (-0.12, 0.12))
    return (s * np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 1.5) * vol / len(ms)).astype(np.float32)
prog = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55, 60]), (55, [55, 59, 62])]
t = 0.0; k = 0; bar = 4.0
while t < T - 1:
    root, ch = prog[k % 4]; intense = t < hook
    lvl, step, hi = (0.15, 0.5, 1) if intense else (0.09, 1.0, 0)
    put(pad([m - 12 for m in ch[:3]], bar + 1, lvl * 0.9), t); put(piano(root - 12, 5, lvl * 1.3), t)
    seq = ch + [ch[1] + 12] if hi else ch; tt = t; j = 0
    while tt < t + bar - 0.01:
        put(piano(seq[j % len(seq)] + (12 if hi and j % 4 == 3 else 0), 4, lvl * (0.8 if j % 2 else 1.0)), tt + rng.uniform(0, 0.02)); tt += step; j += 1
    t += bar; k += 1
fl = int(3 * sr); mix[-fl:] *= np.linspace(1, 0, fl); mix = mix / np.abs(mix).max() * 0.8
sf.write(out + ".dry.wav", mix, sr)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", out + ".dry.wav", "-af",
                "lowpass=f=5200,aecho=0.8:0.75:70|140|280|560:0.32|0.24|0.16|0.10,highpass=f=40,loudnorm=I=-20:TP=-2", "-ar", "48000", out], check=True)
os.remove(out + ".dry.wav"); print("music", out, T)
