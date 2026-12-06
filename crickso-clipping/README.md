# Crickso clipping campaign

| Edit | Source (Drive folder) | Length | Notes |
|---|---|---|---|
| `01-clickit-10min` | Influencer / `1021 (1)(1) (2).mp4` | 19.5s | Hinglish captions, hook box, punch-ins |
| `meta-01-2-rupaye` | Crickso / `IMG_2620.MOV` | 20.7s | Meta Glasses POV, reference style |
| `meta-02-pay-for-me` | Crickso / `VID-20261124-WA0013` + `WA0014` | 29.3s | Meta Glasses POV, reference style |
| `meta-03-wicket-ud-gayi` | Crickso / `VID-20261203-WA0010` + `WA0011` | 37.1s | Night-market flirt + caught by her friend; built from the two 90K-like reference reels
| `meta-04-appeal-not-out` | Crickso / `VID-20261203-WA0007` | 20.2s | "mera dost chapri hai" date ask, rejected; winnings lines cut |
| `meta-05-ek-bite` | Crickso / `VID-20261203-WA0101` | 16.1s | asks for a bite, she guards her plate |
| `meta-06-clean-bowled` | Crickso / `IMG_2623.MOV` | 14.9s | saree girls, "number?" -> "not interested" |
| `meta-07-sirf-5-second` | Crickso / `VID-20261201-WA0004` | 13.8s | "5 seconds of your time", literally 5 seconds |
| `meta-08-duck-pe-out` | Crickso / `VID-20261203-WA0014` | 20.7s | "I'm a magician" -> "game hi haar gaya"; ends before the cash-out |

Meta Glasses edits are built from `edit-data/spec.json` with `tools/meta_edit.py` (3:4 footage on black,
lowercase title + emoji in the top bar, white captions, punch-ins + emoji stickers + SFX on meme beats,
original BGM from `tools/bgm.py` ducked under the voice). Clip paths in the specs point at the session
scratchpad; change them to wherever the Drive files are.

    python3 tools/meta_edit.py meta-01-2-rupaye/edit-data/spec.json out.mp4 /tmp/work

Every post needs `#crickso #cricksoo` (growth guide) and `#clipping` (brief).
