#!/usr/bin/env python3
"""Original playful BGM loop (marimba + bouncy bass + light beat), no licensing issues.
Usage: bgm.py out.wav seconds [seed]"""
import sys, numpy as np, wave
out, dur = sys.argv[1], float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
SR = 48000; BPM = 104; beat = 60 / BPM; step = beat / 4
N = int(dur * SR) + SR; mix = np.zeros(N)
rng = np.random.default_rng(seed)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def place(sig, t, g=1.0):
    s = int(t * SR); e = min(N, s + len(sig)); 
    if s < N: mix[s:e] += g * sig[:e - s]
def marimba(f, n=0.5):
    k = int(n * SR); t = np.arange(k) / SR
    return (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*f*4*t)*np.exp(-t/0.03)) * env(k, 0.002, 0.18)
def bass(f, n=0.25):
    k = int(n * SR); t = np.arange(k) / SR
    return np.tanh(2*np.sin(2*np.pi*f*t)) * env(k, 0.004, 0.12)
def kick():
    k = int(0.3 * SR); t = np.arange(k) / SR
    return np.sin(2*np.pi*(50 + 90*np.exp(-t*30))*t) * env(k, 0.001, 0.09)
def clap():
    k = int(0.18 * SR); return rng.uniform(-1, 1, k) * env(k, 0.001, 0.04)
def hat():
    k = int(0.05 * SR); n = rng.uniform(-1, 1, k); n = np.diff(n, prepend=0); return n * env(k, 0.0005, 0.012)
# C major pentatonic-ish, cheeky 2-bar riff (in 16ths, None = rest)
C4 = 261.63; semis = lambda s: C4 * 2 ** (s / 12)
riffs = [[0,None,4,None,7,None,4,9, None,7,4,None,2,None,0,None],
         [0,None,4,None,7,None,9,None, 12,None,9,7,None,4,None,None]]
bassline = [0,0,5,7]   # per beat-pair: C C F G
bar = 16 * step; nbars = int(dur / bar) + 1
for b in range(nbars):
    t0 = b * bar
    for i, s in enumerate(riffs[b % 2]):
        if s is not None: place(marimba(semis(s + 12)), t0 + i * step, 0.28)
    for q in range(4):
        place(kick(), t0 + q * beat, 0.55 if q in (0, 2) else 0.0)
        if q in (1, 3): place(clap(), t0 + q * beat, 0.22)
        for h in range(2): place(hat(), t0 + q * beat + (h * 2 + 1) * step, 0.12)
        place(bass(semis(bassline[q] - 24)), t0 + q * beat, 0.35)
        place(bass(semis(bassline[q] - 12)), t0 + q * beat + 2.5 * step, 0.18)
mix = mix[:int(dur * SR)]
fade = int(0.6 * SR); mix[-fade:] *= np.linspace(1, 0, fade); mix[:int(0.05*SR)] *= np.linspace(0, 1, int(0.05*SR))
mix = mix / np.max(np.abs(mix)) * 0.8
with wave.open(out, "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
print("wrote", out)
