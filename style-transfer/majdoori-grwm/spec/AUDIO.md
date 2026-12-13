# AUDIO — reference
- Mix integrated loudness −14.2 LUFS, LRA 3.5 LU (ffmpeg ebur128). Client A-roll: −14.1 LUFS.
- Speech RMS −16.4 dBFS; speech gaps −23 … −27 dBFS ⇒ a low bed ≈ 8–10 dB under the voice (continuous, no ducking).
- Transient scan (10 ms RMS rise > 14 dB): every onset coincides with a syllable start; no separate SFX hits isolated (Demucs not run — optional per skill; would need ~2 GB torch). ⇒ the reference is DRY: voice + soft bed, no whooshes/pops on the pops.
- Caption lead: text appears ≈ on the word (+1 f after whisper start).
- Client A-roll already carries its own continuous music bed under the voice (no −30 dB silences anywhere except 43.7 s), so pause-trimming by silence is not possible; joins are cut at local RMS minima (−28 … −40 dB) with 5 ms fades.
