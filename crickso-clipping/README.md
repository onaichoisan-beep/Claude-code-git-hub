# Crickso clipping campaign

| Edit | Source (Drive folder) | Length | Notes |
|---|---|---|---|
| `01-clickit-10min` | Influencer / `1021 (1)(1) (2).mp4` | 19.5s | Hinglish captions, hook box, punch-ins |
| `meta-01-2-rupaye` | Crickso / `IMG_2620.MOV` | 20.7s | Meta Glasses POV, reference style |
| `meta-02-pay-for-me` | Crickso / `VID-20261124-WA0013` + `WA0014` | 29.3s | Meta Glasses POV, reference style |

Meta Glasses edits are built from `edit-data/spec.json` with `tools/meta_edit.py` (3:4 footage on black,
lowercase title + emoji in the top bar, white captions, punch-ins + emoji stickers + SFX on meme beats,
original BGM from `tools/bgm.py` ducked under the voice). Clip paths in the specs point at the session
scratchpad; change them to wherever the Drive files are.

    python3 tools/meta_edit.py meta-01-2-rupaye/edit-data/spec.json out.mp4 /tmp/work

Every post needs `#crickso #clipping`.
