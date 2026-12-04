# TMKOC Auction: challenge-Short edit

Raw: `Tmkoc auction.mp4` (4K 60 fps vertical, 2:25), on Drive. Edited in the style of `reference-analysis/challenge-shorts-breakdown.md` (mainly the "Closest to Net Worth" reference).

## Rebuild
```
pip install pillow numpy          # ffmpeg must be on PATH
WORK=/tmp/tmkoc_work python3 build.py "Tmkoc auction.mp4" out/tmkoc-auction-edit.mp4
```
`--plan` prints the cut list and event times. `--still 3.2,12.9` renders graphics stills into `$WORK`. `--preview` encodes faster.

## Real character photos
Drop square-ish photos into `assets/chars/` named `jethalal`, `bagha`, `hathi`, `nattu`, `abdul` (`.png` or `.jpg`) and re-run. They replace the coloured name badges automatically (circle crop, white ring, shadow).

## What the edit does
- Cuts silences over 0.55 s down to about 0.3 s; reaction and "sold" beats are protected (2:19 raw → 1:34).
- Top of frame: `TMKOC AUCTION` title, a green round line (`CHARACTER n OF 5` → `FINAL TEAMS`), and name tags with a live purse ($12 each).
- Each round: the character circle pops in over the table, then a live bid ticker, a gold `SOLD TO …` banner and a gavel sound; the circle flies into the buyer's team grid with its price, and the purse drops.
- Zoom-ins on Vishal's reactions (Bagha?, "I want it bro", "maintain the purse", plus a B&W out-of-money beat).
- Synthesized sound effects (ding, pop, bid tick, gavel, whoosh, buzzer, ta-da). Mixed to −11 LUFS, true peak −1 dB.
- End card: final teams and "WHO WON THE AUCTION? / COMMENT BELOW".

Edit decisions (times, bids, zooms) are at the top of `build.py`. Fonts: Montserrat (SIL OFL) in `fonts/`.
