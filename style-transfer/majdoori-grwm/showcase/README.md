# Raw vs Edited showcase

- `sbs.html` + `shot.py`: stills (raw frame left/small, edited frame right/big, user background full-screen).
- `sbs_base.html` + `shot_base.py`: same layout with black boxes for the videos (base layer for the video).
- Raw = original A-roll cut at the v2 EDL pieces (no delogo, no hold); edited = `Video/Majdoori GRWM v2.mp4`.
- Compose: `ffmpeg -loop 1 -i base_<bg>.png -i raw_cut.mp4 -i v2.mp4` → raw scaled 410x729 at (0,740), edit 676x1202 at (441,519), audio from v2.
