# STYLE — monsoon.dey "Creator 101" talking-head style (4 consistent refs; primary DgcJT6mSFwZ)

Ref Dgh2GSJyfHb is an event vlog with a different (bubble-caption) system — excluded from this spec.
Each reference picks ONE accent colour from the outfit (red / blue+cream / pink / mint). The A-roll (pink striped pyjamas, pink curtain) matches the PINK reference → primary = DgcJT6mSFwZ.

## Palette (measured medians, sRGB)
| role | hex |
|---|---|
| caption white | #FFFFFF (big) / #FFF8EE (small, slight warm) |
| accent pink | #FBD1F8 (measured #fccdf9 / #fcd3f8 / #fad5f8) |
| hard accent red | #C7000D (one word, "you") |
| step label pink | #F8D4EF |
| card polka bg | #F6DDF6 dots #7A5A50 |
| starburst | #F7B3D9 / #FBCFE6 |
| cork | #C79A62 frame #E7C690 |

## Typography (sizes at 1080x1920; source 720 x1.5)
| use | font (closest free match, NCC) | weight | size | tracking | colour |
|---|---|---|---|---|---|
| small caption | Inter (0.85; Helvetica Neue Medium look) | 600 | 88-93 px | -0.08em | white |
| two-tier accent | Inter | 600 | 175 px | -0.08em | pink |
| caps accent ("LOCK IT") | Inter | 600 | 220 px | -0.08em | pink |
| big stack | Inter | 600 | 337-378 px (≈355) | -0.08em, line-height ≈1.0 | white + 1 pink/red word |
| tilted word | Inter | 600 | ~124 px, rotate -6° / +14° | -0.08em | white |
| serif line / small tier | Playfair Display Italic (0.58, best of 9; ref is a more condensed high-contrast italic) | 400 | 66 px (width-matched) | -0.01em | #FFF8EE |
| step label | Inter | 600 | 73 px | -0.08em | pink |
| corkboard label | Inter | 600 | 171 px | -0.08em | pink |

## Components and canonical motion
1. **Word caption (small)** — 1-3 words, centred x=540, sits ABOVE the head (y≈330-470) or below chin; HARD CUT on, exactly on the word onset (median lead 0 f, IQR -2..+2), hard swap to next page; median page 21 f. No exit animation.
2. **Two-tier** — serif italic small line (e.g. "end", "It's almost") + big pink Inter line ("milestones", "2027") directly under it (gap ≈ 0.05 em). Each line cuts on at its own word.
3. **Big stack** — one word per line, ≈355 px, words cut on one by one on their onsets, distributed in the free zones around the face (above head / beside / below chin). One word in accent (pink; red for the strongest word). Page lasts the phrase (1-2.5 s).
4. **Typed serif + Step label** — "Step N:" pink Inter 73 px, then serif italic typed char-by-char at ≈0.6 char/f (measured f700-709). Comes right after a light-leak.
5. **Tilted words** — 2 words rotated (-6°, +14°) flanking the head, hard cut on.
6. **Sticker** — corkboard / calendar / photo stuck above head or over the chest, rotation ±4-8°, appears with a 2-frame scale pop (0.85→1).
7. **Full-screen card** — polka-dot paper + typed sheet, plaid with scalloped tags (list items pop one per word), pink starburst + corkboard note, pink swirl. Held still (no camera), elements animate.
8. **Light-leak transition** — 10-14 f warm wash (orange #FF8A3D → yellow #FFE27A, screen blend), peaks at f+6.
9. **B&W punch** — speaker desaturated (grayscale 1, contrast 1.05) with a punch-in, 1-2 s, for a dramatic line.
10. **Background replace** — speaker cut out over a photo (Paris). (Not used here: needs client photos.)

## Camera (spec/_tools/camera.py → camera_raw.txt)
- Inside a shot: slow drift, alternating in/out, median |1.6|%/s, max 7 %/s (one shot 16 %/s on "LOCK IT").
- At jump cuts: scale jumps ×1.30 / ×1.47 / ×1.60 / ×1.88 (punch in) and ×0.53-0.73 (back out). Punch-ins last 0.7-1.8 s.

## Global rules
- Text never has an exit animation; all changes are hard cuts on the beat of the voice.
- Captions centred on x=540, top of frame zone (y 300-520) when the face is mid-frame.
- Screen time: speaker 72 %, cards 20 %, stylised speaker (B&W/bg) 8 %. A graphic change every ~0.7 s.
