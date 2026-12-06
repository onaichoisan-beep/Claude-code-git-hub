# Creator 1: editing style guide (monsoon.dey)

**Source:** the 5 reels in the Drive folder `1qpciwCYXFYvtgoJc780g0K2CK-R2802s`, all 720×1280 at 30 fps.

| id | file | length | format |
|---|---|---|---|
| v1 | `Df_wNT_yvUZ` | 100.4 s | Talking-head explainer, "Creator 101" ep 1 (niche / content pillars) |
| v2 | `DgIYcohSQ-y` | 85.9 s | Talking-head explainer, "my October income" |
| v3 | `DgQB7fYS9OL` | 92.4 s | Talking-head explainer, "Creator 101" ep 2 (personal brand) |
| v4 | `DgcJT6mSFwZ` | 71.4 s | Talking-head explainer, "vision board" how-to |
| v5 | `Dgh2GSJyfHb` | 45.2 s | Brand-event vlog recap (Plum BodyLovin'). B-roll only, no talking head |

**Scope.** v1–v4 share one format: a seated talking head in the same bedroom, heavily designed. That format is the main style described here. v5 is a second format, the brand vlog recap, covered in its own section at the end. The goal is to learn the style, not copy content, so this guide records parameters and no scripts.

**Method.**
- Cuts: ffmpeg scene detection at threshold 0.3. Jump cuts within the same setup barely register there, so I added a second detector that compares only the frame-edge strips, where captions don't reach. I checked every weak candidate by looking at the frames before and after it.
- Frames: one every 0.25 s, all 1,578 of them reviewed as contact sheets.
- Speech: Whisper (small model) with word-level timestamps.
- Zoom: estimated from face size per shot (Haar face detection).
- Audio: librosa for beats and onsets, plus earshot's listening timeline for music genre, SFX and music drops.
- Data: everything is in `refs/creator1_data/`: per-video event timelines (`timeline_v*.csv`), shot lists, metrics, transcripts and the frame-review notes.

---

## 1. HARD RULES (in every talking-head video)

**Pacing**
1. **One cut every ~1.5 s on average.** Mean shot is 1.50–1.71 s and the median 1.13–1.71 s, which works out to **35–40 cuts per minute**. 80% of shots fall between 0.5 s and 3.1 s. The shortest is 0.27 s and the longest 5.3 s.
2. **No dead air.** All pauses are cut out. Speech runs at **4.1–4.45 words/s**, and only about 10% of the runtime is non-speech, mostly graphics.
3. **The first word is spoken at 0.00 s.** There is no intro, logo or silent beat before the hook.
4. **Cuts follow the speech, not the music.** A cut lands at a phrase boundary. In earshot's sync check, cuts hit a music onset at chance level (36–48% within one frame against 42–44% for random points), so they are not beat-cut.

**Framing and zoom**
5. **Jump cuts alternate wide and tight.** About 70% of jump cuts between A-roll shots also change the scale by more than 8%. These are **snap reframes on the cut, never animated zooms**: face size stays flat within a shot.
   - Scale relative to the widest framing: median **1.18×**, interquartile range 1.05–1.37×, 90th percentile 1.5×.
   - A punch-in is a median **+19%** (range +10% to +50%). Punch-outs mirror it (×0.67–0.89).
   - **There is a scale change every 3.9–5.1 s.**
6. **Base framing:**
   - Seated medium shot, camera slightly below eye level, phone locked off.
   - About 40% headroom: the top 35% of the frame is wall and ceiling fan, kept clear for captions.
   - Face sits at about 45% of frame height. Bedding or a duvet fills the bottom 20%.
   - Face height in the wide shot is about 13–14% of frame height.

**Captions**
7. **Captions run continuously.** Every spoken word gets a caption, synced to the word onset within about one frame.
8. **Default caption:**
   - 1–3 words at a time, white, lowercase or sentence case exactly as spoken.
   - A clean grotesk sans, medium weight, tight tracking.
   - Glyph box about **2–3% of frame height**.
   - Centred horizontally, top of the text at **about 18–19% from the top of the frame**, which puts it above the head.
   - No box. A faint soft shadow.
   - Each caption swaps instantly to the next. There is no karaoke highlight.
9. **Emphasis is a type change, not a colour fill.** The key word or phrase becomes the big second tier under a small lead-in, for example "you're a / **human being**". The big tier's glyph box is about **4.5–5% of frame height**, and the whole two-tier block is about 7%.
10. **One accent colour per video, matched to the outfit.** It is used for emphasis words, labels, stars and sublines:

    | video | accent | colour |
    |---|---|---|
    | v1, teal turtleneck | teal | `#a4efed` |
    | v2, blue stripes | royal blue | `#064cbd` |
    | v3, maroon dress | red | `#d4242f` / `#df0103` |
    | v4, black top | pastel pink | estimated `#f5c2ea` |

    A second constant accent is **cream/butter**: about `#fffda7` for emphasis words and `#ebddb3` for serif titles. White carries everything else.
11. **Profanity is spoken uncensored but starred in captions** ("sh\*t", "f\*ck", "bull\*hit").

**Structure**
12. Each video follows the same arc:
    - **Hook (0–3 s):** a big stacked or number title.
    - **Promise or series card (3–7 s):** for example "welcome to CREATOR 101".
    - **Numbered sections:** Pillar 1/2/3, NUMBER 1–4, Step 1–4, or "1. SEASON…".
    - **CTA or next-lesson tease.**
    - **Sign-off line:** "Class is dismissed." / "Go make that visionboard".
    - **Fade to black over the last ~0.5–0.7 s.**
13. **Every section opens with a header graphic** in the accent colour: a small label ("Pillar 1:", "Step 2:") followed by a **typewriter reveal** of the title. It holds about 1–2 s.

**Audio**
14. **A music bed runs under the whole video.** It's a light house / chill-pop beat with celesta or vocal-chop textures, low energy, and earshot found no strong pulse. The voice sits on top.
    - The bed is roughly **6–10 dB under the voice**: median RMS during speech is −17 to −19 dB, against −22 to −28 dB in the gaps.
    - The master is **−14 LUFS integrated** with a very flat 1.2–4.6 LU loudness range.

## 2. TENDENCIES (often, not always)

**Hook and pacing shape**
- **The hook uses a physical prop or activity:**
  - v1 holds a mini whiteboard reading "CONTENT → $$$" right at the lens.
  - v2 is peeling oranges.
  - v3 holds a red mug.
  - v4 is an extreme close selfie at 1.66× scale.
- **The hook has 2–3 shots in the first 3 s.** The first 15 s run slower (mean shot 2.0–2.6 s) because the title graphics need reading time. The middle is the fastest stretch (mean shot 1.24–1.56 s). The last 20% relaxes again (2.2–2.8 s per shot, mostly A-roll with plain captions).

**B-roll and full-screen inserts**
- **A-roll takes 74–82% of screen time.** The rest is designed inserts.
- **True B-roll is 2–9% of screen time** and is used for one job: **illustrating a list of nouns**.
  - Examples: "food / fashion / culture / favourite places / relationships", "my family / my household / my culture", "interests / opinions / experiences".
  - Each clip lands on its noun and stays **0.33–1.13 s (mean 0.7 s)**.
  - The caption keeps running on top in the same position. Clips are personal phone footage, often reused across videos.
- B-roll is not used to hide jump cuts. Jump cuts are left visible as a stylistic choice.
- **"Receipts" inserts show proof** of an earlier claim:
  - Earlier reels sit in a frame about 65% of frame width, centred on cream textured paper with small doodle stars. The star colour follows the accent: navy, dark red or yellow.
  - A small accent-coloured caption above the frame changes with each phrase.
  - These run 1.3–3.2 s, plus up to 10 s for longer example sections, and take 5–11% of screen time.
- **Full-screen designed cards** are used for lists, definitions and section breaks (1.0–3.6 s, mean about 1.6 s). Card styles:
  - gingham plus paper
  - polka-dot plus pink typewriter
  - corkboard
  - lined blue notebook paper
  - chalkboard
  - pale-yellow 2×2 grid

  On a list card, **items type or pop in one at a time, about 0.4 s apart**.
- **Background replacement ("composite A-roll"):** the creator cutout stays live over a new background.
  - Paper with a grid of reel thumbnails that pop in one at a time ("16 brand deals", "30 videos").
  - A literal meme background on a punchline: heavenly clouds for "my soul left my body", Paris for "dream life".

**Caption variants (use 3–6 times a minute)**
- **STACKED build:**
  - Huge white words, glyph box **~10–12% of frame height** each.
  - Up to 5 lines built word by word as spoken, spanning 60–80% of frame width.
  - Allowed to cover the face.
  - Used on the punchline sentence of a beat ("you / don't / need / a / niche", "this / is / HUGE").
  - About once every 15–20 s, held 0.5–1.6 s.
- **Image-textured last word:** the payoff word of a stack is filled with a photo or gradient texture instead of white ("money", "niche", "bull\*hit", "rent").
- **Arc text:** a phrase curved around the head, about 0.75 s, roughly once a video section ("that's making me", "worked in my favour", "that gives you room to grow").
- **Colour-alternating stack:** stacked words in alternating colours, for example red / white / cream / white / red for "Christmas came early in my house".
- **Scattered list captions:** list items accumulate at offset or tilted positions instead of replacing each other ("college student? / working a job? / unemployed?").
- **Italic quote captions:** reported speech or clichés in italic or slanted type.
- **Last-word swap:** the lead stays and only the final word changes on each beat ("use your – age / city / college / profession").
- **Font switches for flavour:**
  - condensed display serif in cream: CREATOR 101, "3 content pillars", "content pillars"
  - calligraphic script: "Durga Puja", "Pujo", "& Pretty"
  - italic serif: the v4 Step titles
- **Captions move down** to the lower third (about 65–70% from the top) when stickers occupy the top.

**Stickers and graphics**
- **Literal stickers on the noun:**
  - onion, falling money, a Christmas kit, logos (YouTube, Instagram, Pinterest), landmarks, mansion, Porsche, ring, calendar, a "STOP" sign
  - They pop in on the word with no visible easing at 0.25 s sampling, usually top third or at frame corners, about 15–35% of frame width, held 0.5–3 s.
- **Small doodle accents** sit around the title: sparkle stars, red or white 4-point stars, jasmine flowers, sometimes drifting slowly.
- **A hand-drawn white "thinking" doodle overlay** (constellation, chemistry marks) animates around the head on "think / brain" moments, about 1 s. It appears in v1 and v3.
- **Screenshot cards** show proof or definitions: a Google definition, a spreadsheet of deals, an IG profile. They hold up to 3 s, with tape, cursor or arrow doodles.
- **Animated number counters** for big stats (751,334 → 1,000,000), in red.

**Transitions**
- **Almost all transitions are hard cuts.**
- Before a section header there's a **light-leak flash**: a yellow/orange-white burn lasting 3–5 frames (0.1–0.17 s). This happens 4–5 times per video, i.e. once per section break.
- The video ends with a **fade to black** (about 0.6 s).
- I found no whips, slides or zoom transitions.

**Colour**
- **Grade (A-roll):** warm and soft.
  - Average R−B ≈ +37 to +47 (out of 255), so a warm amber cast from daylight on a cream wall.
  - Median luma 127–151/255: bright but not blown.
  - Contrast is moderate (luma SD about 55–66). Saturation is moderate (78–121/255) and boosted when the outfit is saturated.
  - Skin is warm and glowy. There's no visible grain, vignette or heavy blur.
- **Black & white switch** for sarcastic or "reality check" beats, about 0.75–1.25 s, often paired with a **silent punch-in reaction** and a **music drop**. Examples: v3 33.0 s "I'll wait for the answer…", v4 38.75 s and 42.1 s.

**SFX and music moves**
- **SFX are sparse and soft.** earshot tags a handful of possible soft pops, dings or whooshes near graphic entries, but most cuts have no added sound. The voice and the bed carry everything.
- **Music stop-down (0.3–0.7 s drop) on comedic or sarcastic beats:**
  - v1 10.9 s ("…not just go viral")
  - v3 33.95 s (the B&W "I'll wait")
  - v4 42.55 s (the B&W reaction)
  - plus a drop right before the end in v1, v2 and v4

## 3. SIGNATURE MOVES (what makes it recognisable)

1. **"Classroom" series packaging:**
   - "welcome to **CREATOR 101**" in a cream condensed serif with a letter-by-letter reveal
   - "Today's lesson:", then "Pillar 1:" or "NUMBER 1:" headers
   - "Next lesson: …" typed out at the end, then **"Class is dismissed."**
2. **Outfit-matched accent colour** across labels, emphasis words, stars and doodles.
3. **Big stacked word builds with a textured last word**, on the punchline of each beat.
4. **Arc text curved around the head.**
5. **Cream textured paper with small stars and a framed old reel** as the "receipts" insert.
6. **Rapid noun-list B-roll montage** (about 0.5 s per clip) while the caption keeps running.
7. **Wide/tight snap-reframe rhythm** on nearly every jump cut, with no animated zooms.
8. **B&W + music drop + silent punch-in** for the sarcastic beat.
9. **Light-leak flash** into every section header.
10. **Prop or activity in the hook** (whiteboard, oranges, mug) and a direct, cheeky first line spoken at 0.00 s.

---

## 4. Event density per minute (v1–v4 average)

| event | per minute | typical duration |
|---|---|---|
| cuts (all) | 35–40 | — |
| snap reframes (zoom) | 12–15 | lasts the shot (≈1.6 s) |
| B-roll clips | 0–10 (only during noun lists) | 0.33–1.13 s, mean 0.7 s |
| full-screen card / receipts insert | 4–8 | 1.0–3.6 s |
| stacked or arc caption moves | 5–10 | 0.5–1.6 s |
| section headers (label + typewriter) | 3–6 | 1–2 s |
| stickers / literal graphics | 2–8 | 0.5–3 s |
| light-leak flash | 3–4 | 0.1–0.17 s |
| B&W beat | 0–2 per video | 0.75–1.25 s |
| music stop-down | 1–3 per video | 0.3–0.7 s |

## 5. Format B: brand event vlog recap (v5)

- **No talking head.** All footage is POV or handheld. There's a voiceover, or a voice-memo style narration, at about 4.4 words/s.
- **Cuts every 1.5 s** (mean 1.51 s, range 0.57–2.77 s, about 40 per minute). The hook has 3 shots in 3 s and the end slows to about 2.2 s per shot.
- **One sentence = one shot.** The caption changes with the shot.
- **Captions:** small bold white sentence-case sans, centred at about 65% from the top (lower third, clear of faces). They're 2 lines, with a slight shadow.
- **Hook title:** cream bold sans mixed with a cursive script ("We went on hunt *Bangalore*"), plus red star and bow stickers, top third, held about 3 s.
- **Accents:**
  - cream big words for reactions ("why helmets?", "VANILLA!")
  - meme stickers: cat in sunglasses, a pink STOP sign
  - selfie face-cam PIP top-right over POV clips
- **Product hero shot** with the product name in bold italic, and an application shot on skin.
- Ends with "Go grab yours!" on a casual sitting shot.
- **Colour:** bright, saturated daylight.
- **Music:** a light, upbeat bed. No beat-cutting was detected.

## 6. Self-check and open questions

**Checked and corrected:**
- **ffmpeg at 0.3 missed many jump cuts.** It caught 36 cuts in v1, against 67 real shots. The edge-strip detector plus visual checks recovered them.
- **Five weak candidates were caption changes, not cuts,** and were rejected after viewing: v2 5.80, v3 3.37, 44.23 and 91.43, and v4 43.10.
- **I re-checked zoom values against the frames:**

  | video | time | measured scale | what the frames show |
  |---|---|---|---|
  | v1 | 10.97 s | 1.53× | tight whiteboard shot |
  | v2 | 18.7 s | 1.72× | "Ok serious" tight |
  | v4 | 42.1 s | 2.08× | B&W tight reaction |
  | v4 | 0.0 s | 1.66× | selfie hook |

  All four match.

**Unsure or approximate:**
- **Zoom percentages** come from Haar face height, which is noisy (±5–8%), and a prop held near the face inflates them (the v1 whiteboard). Treat them as ranges.
- **No animated zooms detected** means none above about 2–3% over a shot. Very slow push-ins could exist and be missed.
- **Caption font names are guessed:**
  - default sans looks like SF Pro or Helvetica Neue Medium
  - serif looks like a condensed Didone
  - script is a calligraphic wedding-style script

  The **v4 pink is estimated** (the pixel sampler didn't isolate it).
- **SFX:** earshot finds some soft pops, dings and whooshes near graphics, but they're hard to separate from the music bed and voice. Whether the editor adds pop sounds on sticker entries is **unconfirmed**; there are at most a few per video.
- **Voice vs music level** (6–10 dB) is inferred from speech vs gap RMS without stem separation. The music could be ducked under speech, but I couldn't confirm ducking.
- **Music genre labels** come from a listening model ("house / corporate / vocal chop"). The tracks are probably trending IG audio at low volume. I couldn't identify the songs.
- **Some section-card and composite boundaries were hand-labelled** from 0.25 s sheets, so they're ±0.25 s.
- **Whisper misheard some words** ("2020" for "2027", "Coven Park" for Cubbon Park). That doesn't affect timing.
- **v5 is one sample**, so its rules are weaker than the v1–v4 rules (4 samples).
