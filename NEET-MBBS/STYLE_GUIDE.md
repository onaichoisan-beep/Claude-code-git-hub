# @hey.rishish style guide (learned the hard way, follow it)

## Audience and goal
- NEET aspirants (main) and MBBS students. Build the **creator's brand**: his face must appear in every video.
- No narration. Music is added by the creator in the app. Videos carry text + soft SFX only.

## What the data showed (subscribers per video, 28 days)
| Rank | Video | Subs | Why it worked |
|---|---|---|---|
| 1 | "This Is What Clearing NEET Feels Like" (POV) | 50 | calm cinematic build → drop → achievement shots |
| 2 | "After NEET, This Is MBBS" (conference + presentation) | 18 | aspirational achievement moments |
| 3 | "NEET Aspirant, One Day This Will Be You" (podium) | 16 | creator on stage, aspirational |
| low | first doctor, 3 subjects, bad days | 2–4 | close chin-up selfies, stress themes, text-heavy |

**Rules from this:**
- Hooks that **start with "NEET aspirant…"** get the most views.
- **Wide, aspirational, cinematic shots** (college, hospital at golden hour, corridors, conference, podium, lab) beat close selfies.
- **Achievement > struggle.** Show the dream, not the pain.
- Structure: calm opening → turn/drop (≈ 3–6 s) → achievement montage → **end on the creator's face** (smile, face to camera, coat walk, podium).
- Length **10–14 s**. Short text. Every caption different (no repeating "your first…, your first…").

## Visual rules (the creator corrected each of these)
- **Captions:** small, **centred (middle of the screen)**, plain white text with soft shadow, **no black box**,
  max 2 lines, inside a safe zone (`MID_CAPTIONS = True`, `CAPTION_BOX = False`).
- **Watermark:** `@hey.rishish`, small, **top-left corner**: `WATERMARK = ("@hey.rishish", 0.075, "left")`.
- **No end frame / subscribe card** (removed by the creator). No "MBBS student · NMCH Patna" tag.
- **Transitions:** smooth crossfade only, `XFADE = "fade"`, 0.3 s. **Never `"dissolve"`**: ffmpeg's dissolve uses random
  pixel noise and looks grainy and cheap. No slides, no white flashes, no zoom/push-in.
- **No zoom/crop-in.** Landscape or sideways clips use `"fit": True` (whole frame over a blurred background).
- **Steady footage only.** Pick windows with `calm.py`-style measurement; handheld clips get `"smooth": True` (vid.stab).
  Verify output: 0 frozen frames, 0 jerky frames. Never let a clip run out (frozen frames). No freeze-frame endings.
- **Video clips only**, no photos (the creator asked).
- **Flattering shots of the creator only:** no chin-up low angles, no goofy or stressed faces as the main shot.
- **Accuracy:** don't label daytime notes as "2 AM"; don't say "your own lab bench" (it's shared with batchmates).
- **Patients:** blur faces (`tools/blur_heads.py`). Classmates (including girls) in crowd shots are OK. Avoid featured
  solo shots of girls and never use IMG_4703, IMG_9246, or the dissection-hall clip (78758578).

## Sound
- Max 2–3 soft SFX per video: a soft heartbeat near the start and a quiet whoosh at the turn.
  No action punches, booms, fake synthesized ticks or pops (they sounded bad).

## Captions and copy
- **Copy is for YouTube only** (title, description, tags, pinned comment). The creator doesn't post on Instagram or Facebook.
- **Titles: short** (3-6 words + #shorts), taken from the video's own hook line. Never long titles.
- **Script voice (most important):** write as the creator ("main"), with confessions, funny true details and specific
  moments only someone who lived it knows. Never describe what the clip already shows, never use poster words
  ("jhalak", "sapna", "ek din ye tumhara hoga"), never end on advice ("kitaab band mat karna"). End on a feeling or a laugh.
- **Clips:** prefer MBBS and hospital elements (wards, practicals, lab, microscopes, white coats); aspirants watch to see inside MBBS.
- **Format:** the old style (small centred captions, fade transitions, top-left watermark). Reel Builder text styles did not perform.
- Hinglish is fine in titles and comments. Titles short, starting with "NEET" or "MBBS".
- Hashtags lowercase. Description: keyword-rich first lines, then hashtags.
- Don't write fake "aspirant" comments. Write creator comments and pinned questions instead.

## Ideas that are already used (don't repeat)
POV clearing NEET, part 2 ("remember the day your NEET result came?"), conference/beyond books, picture this,
bad days, 2 AM then vs now, how it started vs how it's going, tour of your future 📍, study plan (too long, flopped),
batch10 (one year from now, rank unlocks, call home, low mock, months decide, every doctor started, quiet grind,
first day, remember why, your sign), batch_dec (become a doctor, hospital waiting, 2 years, don't know,
padhai khatam, first posting, day in life, pharmacology, textbooks to wards, study with me).
