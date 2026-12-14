# Beatcut: client A-roll + original BGM (v3)

- A-roll: `roughcut.mp4` (client Drive folder), 131.4s, 2160x3840 @ 50fps; picture untouched (no zooms)
- Reference: client-supplied music-only reel. Analysis: 105.5 BPM, G minor, four-on-the-floor kick, off-beat hats,
  rolling bass, sustained minor chords; heard as "house / confident and cool / tech house".
- BGM: original instrumental composed for this edit (`source/compose.py`), no vocals.
  105 BPM, G minor, Gm-Eb-Bb-F, kick on every beat, claps on 2 and 4, off-beat open hats, rolling bass,
  sidechain-pumped pads, off-beat stabs, brass braam hits on section drops.
  Drum one-shots and impacts rendered with earshot (free for commercial use, no credit), spec in `source/earshot_kit_spec.json`.
  Tone matched to the reference with `source/matcheq.py` (1/3-octave match EQ, max +/-6 dB).
- Grid: beat 0.571429s, bar 2.285714s, first beat at 0.000s (music starts at video 0s). Kicks verified on grid (0 ms).
- Sections: bar 1 intro hit, bar 17 (36.571s) drop, bar 33 (73.143s) breakdown, bar 35 build, bar 37 (82.286s) drop.
- Mix: voice highpass 70Hz + light compression; music -3dB, sidechain ducked; music ~-23 LUFS vs voice -14; master -14 LUFS.
- Files (media not committed): `roughcut_with_bgm.mp4`, `bgm_original_105bpm_aligned.wav`.
- Beat map: `beatmap.csv` (230 beats, 58 bars, sections labelled), `beatmap_premiere_resolve.xml` (FCP7 XML: A-roll + BGM, marker per bar; relink media).
- Earlier versions (dropped): v1 Mixkit #876 "Like a Loop Machine" with punch-in zooms; v2 Mixkit #1183 "Karma".
