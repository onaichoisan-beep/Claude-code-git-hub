# Beatcut: client A-roll + motivational BGM (v2: no zooms, no vocals)

- A-roll: `roughcut.mp4` (client Drive folder), 131.4s, 2160x3840 @ 50fps; picture untouched
- BGM: Mixkit "What About Action?" (https://assets.mixkit.co/music/1183/1183.mp3), free for commercial use.
  Instrumental: a Demucs vocal-separation scan of the whole track found no vocals (max vocal/mix -26 dB).
- Tempo: 128 BPM exactly; beat 0.46875s; first beat 0.025s; downbeat every 1.875s (bar n at 0.025 + 1.875*(n-1))
- Fit to 131.4s: bars 53-58 (97.525-108.775s) repeated at 108.775s (6 bars, cut on the bar so the beat stays in time);
  fade out 130.6-131.4s; music starts at video 0s, so song time = timeline time
- Mix: voice highpass 70Hz + light compression; music -4dB, sidechain ducked (thr 0.05, ratio 2.5); master -14 LUFS / -1.5 dBTP
- Files (media not committed): `roughcut_with_bgm.mp4` (original video stream + mix), `bgm_what_about_action_aligned.wav` (music only, drop at 0s)
- Beat map: `beatmap.csv` (all 281 beats, seconds / frame / timecode at 50fps, downbeats flagged);
  `beatmap_premiere_resolve.xml` (FCP7 XML sequence: A-roll + BGM with a marker on each of the 71 downbeats; relink media on import)
