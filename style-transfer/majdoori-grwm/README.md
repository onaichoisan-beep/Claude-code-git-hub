# Majdoori GRWM — Blinkit-hack style transfer
Reference: chiraggg.11 "Secret BLINKIT Hack" reel (26.1 s). A-roll: kunchlo "honest grwm for majdoori" (62.5 s → 38.6 s edit).
- `spec/` measurements (CUTS, S_ALL, STYLE, AUDIO) + measuring scripts.
- `web/` the reel style builder (engine `kit.js`, 13 beats × 3 designs `beats.js`). Needs `aroll.mp4` (from `tools/rough.py` + delogo, see README below) and fonts Inter 800, Paytone One, DM Serif Display, Birthstone, Playfair Display 700, Rubik 800 in `web/fonts/` (`tools/gfont.py`).
- Rough cut pieces of the original: 0–13.067, 14.2–19.8, 22.767–35.533, 54.4–61.567 s. Burned-in caption removed with `delogo=x=200:y=158:w=316:h=132:enable='lte(t,3.05)'`.
Video files are not committed (see repo CLAUDE.md).
