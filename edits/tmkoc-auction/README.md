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

## What the edit does (v7)
- Teams (checked against the raw audio): Vishal is on the LEFT (white shirt) and Ayush on the RIGHT (blue jersey). $10 purse each. Jethalal goes to Ayush for $5, Bagha to Vishal for $5, Dr. Hathi to Ayush for $1, and Nattu Kaka to Vishal for $5. Final purses: Ayush $4, Vishal $0.
- The edit ends after Nattu Kaka. The Abdul round is cut. The tail after "Ok, sold" is muted, blurred and dimmed, which also drops the raw "...for $4" line.
- Cuts silences over 0.55 s down to about 0.3 s, with reaction and "sold" beats protected. 2:19 of raw becomes 1:03.
- Opening hook caption: "WHO BUILDS THE BETTER TEAM? 🤔".
- Top of frame: `TMKOC AUCTION` title, a round line (`CHARACTER n OF 4` → `FINAL TEAMS`), and name tags with a live purse that turns red at $0.
- Each round: the character circle pops in, bids pop up on whoever made them (green = leading), I'M OUT appears under whoever drops, then a gold SOLD banner, and the circle flies into the buyer's grid.
- Punch-ins with captions: "BAGHA?! 😭", "BAGHA GAYA HAATH SE 😭", "KOI BOLI NAHI? 🦗", "$1 MEIN DR. HATHI?! 😂".
- Meme sound layer:
  - every reveal: dun-dun-dun plus a bass impact
  - every "I'm out": bonk and bruh
  - $5 bids: "wow"
  - the $1 lowball: slide whistle
  - every SOLD: gavel, ka-ching and a win jingle
  - punch-ins: crickets, giggle and sad trombone
  - Vishal hitting $0: a brass sting
  - the end card: sad violin and applause
- End card: FINAL TEAMS with both teams, prices, money left ("BUDGET ZERO 💀" / "STILL RICH 😎"), and a "WHO HAS THE BETTER TEAM? 👇" comment prompt.
- SFX credits are in `assets/sfx/CREDITS.md`. Put the CC BY lines in the video description.

Edit decisions (times, bids, zooms) are at the top of `build.py`. Fonts: Montserrat (SIL OFL) in `fonts/`.
