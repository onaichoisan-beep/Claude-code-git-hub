# UMM 90 Days reel: edit v1

Render: `renders/UMM_90Days_Mentorship_v1.mp4` (gitignored). 1080x1920, 30 fps, H.264 + AAC 320k, 2:11.4.
Rebuild: `cd work && python3 plan.py && python3 render.py full && python3 audio.py`, then mux (see `check.py` for QA).

- Step 1 skipped: `roughcut.mp4` used as `aroll_clean`. No captions anywhere.
- Music starts 5.72 s into the track (lands the most jump cuts on beats; 89.1 BPM). −22 dB under voice, +4 dB lift in gaps >0.35 s, −5 dB in the PROBLEM section, +3 dB for one bar at the 90 DAYS reveal, 1.5 s fade out.
- Beat cut: the audio is untouched. 16/32 jump cuts on a beat (11 by a picture-only nudge of ≤3 frames, i.e. a held edge frame); 16 are >3 frames off and were left as is.
- Card → full-screen switch at 31.66 s (9 frames, ease-in-out, radius 34→0, whoosh + impact). Card returns 64.33–67.68 s for the 90 DAYS title.
- SFX: Epidemic Sound recordings via Higgsfield (`media/sfx/`): whoosh, impact, riser, pop, tick, thud. One sound per event type, −18 to −21 dB vs voice.
- Mix: −14.0 LUFS integrated, −1.0 dBTP.

## QA (check.py)
- Face on screen from frame 1; no B-roll/cutaway in the first 3 s.
- 0 graphic/face overlaps in 695 checked frames (every 5th frame with A-roll on screen).
- All 12 B-roll in/out cuts on a beat (soap pop-up 1 frame off, on its word).
- Zoom changes: on a beat, or at a jump cut / spoken anchor. The off-beat ones are at the off-beat jump cuts and at the anchors 15.92 (push), 41.38 (punch on the cut), 49.28 (push).
- SFX: on a beat or on the first frame of their graphic (spoken anchor). Risers end on their beat.

## Gap markers (footage missing)
| Out time | Placement | Needed |
|---|---|---|
| 29.67–31.66 | CARD | amazon_screen |
| 38.35–40.35 | FULL | shipping: cartons / product |
| 79.66–80.33 | FULL | call: video consult |
| 91.01–91.69 | FULL | shipping: doorstep / box |
| 93.68–95.68 | FULL | amazon_screen |

AI-generated stills used as approved: `Mot 33` and `Mot 38` (factory, 24.33–27.00).
