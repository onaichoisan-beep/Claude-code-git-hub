# AUDIO — reference DgcJT6mSFwZ
- Integrated loudness (ebur128): mix -14.2 LUFS, LRA 3.0 LU. A-roll: -15.3 LUFS, LRA 6.6.
- Voice RMS -17.2 dB vs gap RMS -18.7 dB → a continuous music bed sits only ~2-6 dB under the voice, no ducking.
- Spectral-flux onsets not on a word: 11 in 71 s (f520, 579, 650, 819, 1036, 1081, 1329, 1512, 1622, 2005, 2038) → SFX are sparse and sit on card entries / sticker pops; light-leaks have a bright (centroid 4.5 kHz) swish.
- Words: whisper medium.en word timestamps (ref/P/words.json). Text appears ON the onset (median 0 f).
- Demucs not run (not installed in this environment); bed/SFX split estimated from gaps + onsets.
- Templates/builder carry ONLY the speaker's voice (skill ch. 7). Sound design comes with the full edit.
