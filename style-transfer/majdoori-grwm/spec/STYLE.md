# STYLE — "Blinkit hack" reel system

## Palette
| role | hex |
|---|---|
| caption white | #FAF9F8 |
| accent yellow (cream lemon) | #F9F7AE |
| title pink | #F3C9E9 |
| pinstripe light / blue | #E4E1DE / #BBC5CF (96 px period @1080) |
| notebook paper / pen line | #F9F1E3 / #A7AECE (111 px period @1080) |
| star sticker red / stitch | #B3242E / #FFFFFF dashed |
| brand chip yellow | #F8CB46 (black + green #2E9E3C wordmark) |
| shadow | rgba(0,0,0,.5) 4/10 px blur 9 @1080 |

## Typography (Chromium NCC vs reference ink)
| role | reference look | our font (Google) | NCC | size @1080 |
|---|---|---|---|---|
| plain word | heavy grotesk, tight | **Inter 800**, −0.04 em | 0.71 (happy) | cap 60–80 (single word), 34–45 (stack small) |
| accent word | rounded heavy, ball terminals | **Paytone One**, −0.03 em | 0.69 (goodness) | x-h 50–95 |
| elegant word | bouncy condensed Didone + ✦ | **DM Serif Display** scaleX .82 + per-letter baseline jitter ±4 px | 0.29 (no free match; flagged) | h 150–160 |
| script overlay | formal script | **Birthstone** | 0.38 | h 90–140 |
| title serif | bold transitional serif | **Playfair Display 700** | 0.69 | cap 65 |
| title heavy | wide heavy geometric | **Rubik 800** | 0.65 | cap 74 |
The reference's rounded and Didone faces are commercial/Canva fonts with no exact Google twin: we use the closest by NCC and look. Swap in the originals in `kit.js > FONTS` if the client owns them.

## Components (canonical motion = HARD pop, no tween)
1. **Word** — single word, centred, white Inter 800. Page swap per spoken word.
2. **Stack** — 2–4 lines staircase (left- or right-anchored), mixed sizes; each line pops on its word.
3. **Accent** — yellow rounded heavy word (Paytone One) inside a stack or alone.
4. **Didone + ✦** — cream-yellow condensed Didone, 4-point sparkle on the i-dot / after the period.
5. **Script overlay** — white script word overlapping the bold line above/below by 15–40 %.
6. **Title lockup** — serif small (pink) / heavy wide (yellow) / script (white) overlapped. Hook only.
7. **Inset frame** — footage scales to 0.77–0.877, centred, linear ramp 19–31 f, over a pattern BG (pinstripe or notebook); reverse grow 41 f.
8. **Brand chip** — yellow rounded rect with wordmark.
9. **Star sticker** — red stitched 5-point star overlapping a title word's left edge.
10. **Arrow + sticker** — hand-drawn dashed curved arrow from a word to an object/sticker.
11. **UI card** — white app card (radius 10) bottom-centre over the inset, under the face.
12. **Big number** — huge thin Didone number + small stacked unit words.

## Global rules
- Caption zone: top band y 130–420 @1080 above the head; hook words low (y ≈ 1035–1440) over the torso. NEVER over the face (engine `faceSafe` moves a page under the chin / above the head).
- IG safe zone x 84–900, y ≤ 1520.
- 1–4 words per page; a page lives 5–45 f; text pops on the word (+1 f).
- Framed inset ≈ 32 % of runtime, never more than ~5.7 s without the inset/b-roll change.
- No camera zoom on the footage; no animated exits; every transition is a hard cut.
