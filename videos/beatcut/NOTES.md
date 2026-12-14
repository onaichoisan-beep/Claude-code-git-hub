# Beatcut: client A-roll + motivational BGM

- A-roll: `roughcut.mp4` (client Drive folder), 131.4s, 2160x3840 @ 50fps
- BGM: Mixkit "Thunder" (https://assets.mixkit.co/music/876/876.mp3), free for commercial use, 105 BPM
- Beat grid: first beat 0.0407s, beat 0.5713s, downbeat every 2.2853s (music starts at video 0s)
- Music extended by 2 bars: bars before 59.46s repeated at 59.46s, fade out from 129.6s
- Beatcut: zoompan level changes every downbeat, cycling 1.00 / 1.22 / 1.08 / 1.36,
  plus a +0.07 zoom pop decaying over 0.2s on each downbeat; anchor (0.52, 0.30); last 1.5 bars at 1.00
- Mix: voice highpass 70Hz + light compression; music -6dB, sidechain ducked (thr 0.05, ratio 2.5);
  music ~ -22.8 LUFS vs voice -14 LUFS; master loudnorm -14 LUFS / -1.5 dBTP
- Output: `roughcut_beatcut_thunder.mp4`, 1080x1920, H.264 CRF 19, AAC 192k (not committed)
