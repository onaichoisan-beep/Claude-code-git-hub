import numpy as np, soundfile as sf, sys
SR = 44100
rng = np.random.default_rng(7)
out = sys.argv[1]

def env(n, a, d):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
    return e

def note(f, dur, amp, kind="keys"):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == "keys":   # soft electric-piano-ish
        s = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.4)
             + 0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.2))
        s *= env(n, 0.008, 1.1)
    elif kind == "pluck":  # bright pluck for arpeggio
        s = np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.15) + 0.2*np.sin(2*np.pi*4*f*t)*np.exp(-t/0.08)
        s *= env(n, 0.003, 0.28)
    elif kind == "pad":
        s = sum(np.sin(2*np.pi*f*(1+d)*t) for d in (-0.003, 0, 0.003)) / 3
        a = np.minimum(1, t/0.6) * np.minimum(1, (dur - t)/0.6).clip(0, 1)
        s *= a
    elif kind == "bass":
        s = np.sin(2*np.pi*f*t) + 0.25*np.sin(2*np.pi*2*f*t)
        s *= env(n, 0.005, 0.45)
    return amp * s

def hz(m): return 440 * 2 ** ((m - 69) / 12)

BPM = 104; beat = 60 / BPM; bar = 4 * beat
total = 42.0
N = int(total * SR)
mix = np.zeros(N + SR * 3)

def add(x, t0):
    i = int(t0 * SR); mix[i:i+len(x)] += x

# I - V - vi - IV in D major, bright and clean
chords = [[62, 66, 69, 74], [57, 61, 64, 69], [59, 62, 66, 71], [55, 59, 62, 67]]
roots = [38, 33, 35, 31]
nbars = int(total / bar) + 1
for b in range(nbars):
    c = chords[b % 4]; t0 = b * bar
    for m in c:
        add(note(hz(m), bar, 0.05, "pad"), t0)
    for k in (0, 2.5):   # syncopated keys stabs
        for m in c[:3]:
            add(note(hz(m + 12), 1.2, 0.045, "keys"), t0 + k * beat)
    add(note(hz(roots[b % 4]), beat * 1.5, 0.22, "bass"), t0)
    add(note(hz(roots[b % 4]), beat, 0.16, "bass"), t0 + 2.5 * beat)
    if b >= 1:   # arpeggio enters after first bar
        arp = [c[0]+12, c[1]+12, c[2]+12, c[3]+12, c[2]+12, c[1]+12, c[2]+12, c[3]+12]
        for i, m in enumerate(arp):
            add(note(hz(m), 0.5, 0.05, "pluck"), t0 + i * beat / 2)
    # light percussion: soft kick, shaker, clap
    for q in range(4):
        tk = t0 + q * beat
        n = int(0.25 * SR); t = np.arange(n) / SR
        kick = np.sin(2*np.pi*(50 + 90*np.exp(-t/0.03))*t) * np.exp(-t/0.12) * 0.35
        add(kick, tk)
        for h in range(2):
            n2 = int(0.06 * SR)
            sh = rng.standard_normal(n2) * np.exp(-np.arange(n2)/SR/0.015)
            sh = np.diff(sh, prepend=0) * (0.05 if h else 0.03)
            add(sh, tk + h * beat / 2)
        if q in (1, 3):
            n3 = int(0.18 * SR)
            cl = rng.standard_normal(n3) * np.exp(-np.arange(n3)/SR/0.05)
            cl = np.convolve(cl, np.ones(4)/4, "same") * 0.06
            add(cl, tk)

mix = mix[:N]
# simple stereo reverb-ish widening via short delays
L = mix + 0.25 * np.roll(mix, int(0.023 * SR)) + 0.15 * np.roll(mix, int(0.071 * SR))
R = mix + 0.25 * np.roll(mix, int(0.031 * SR)) + 0.15 * np.roll(mix, int(0.089 * SR))
st = np.stack([L, R], 1)
st /= np.abs(st).max() / 0.8
sf.write(out + "/bgm.wav", st, SR)

# whoosh: band-passed noise swelling to a peak at 0.35 s then decaying
n = int(0.8 * SR); t = np.arange(n) / SR
noise = rng.standard_normal(n)
peak = 0.35
amp = np.where(t < peak, (t / peak) ** 2.5, np.exp(-(t - peak) / 0.12))
# moving one-pole lowpass: cutoff rises then falls
fc = 400 + 4000 * np.exp(-((t - peak) / 0.15) ** 2)
y = np.zeros(n); a_prev = 0
for i in range(n):
    a = 1 - np.exp(-2 * np.pi * fc[i] / SR)
    a_prev = a_prev + a * (noise[i] - a_prev); y[i] = a_prev
y = y - np.convolve(y, np.ones(60)/60, "same")  # remove rumble
y *= amp
y /= np.abs(y).max() / 0.7
sf.write(out + "/whoosh.wav", np.stack([y, np.roll(y, 300)], 1), SR)
print("ok")
