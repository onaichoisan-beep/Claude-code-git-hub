# It Only Rains on Her Side (Ep 1)

2:29 vertical 3D story reel, 1080x1920, 30 fps. Rendered file: `rain-side-ep1.mp4` (not committed, rebuild below).
Original story, characters, music and sound, all built in code.

## Why the reference reels work (the formula)
| Beat | 11:11 radio reel | Sun and Night Pt 3 | This film |
|---|---|---|---|
| One impossible rule, in the first 3 s | Radios go silent at 11:11 | Sun people / night people | It only rains on one side of the street |
| Exactly one minute a day | 11:11 | Dusk | 6:06, the rain freezes in mid-air |
| Couple kept apart | 1966 / 2026 | Day / night | Dry side / rain side |
| A warning | Never touch the dial | Let go before the minute ends | Never cross the line, or everyone forgets you |
| Physical proof | J+T carving, photo | The loaf of bread | The tag inside the red umbrella |
| An older echo of the couple | Old June | June and the baker | Mr. Bell and Rose |
| Loophole in the rule | Change the newspaper | "It never says whose hand" | "It takes the people, not the paper" |
| Last-line payoff | "Theo, is that you?" | "The night is yours and mine" | The narration was a letter to himself. "Say hi." |

Also copied from them: first-person voice, short sentences, a cut about every 2-3 s,
1-3 word captions with the spoken word lit, warm colour vs cold colour for the two worlds, no intro.

## Edit and rebuild
| Want to change | File |
|---|---|
| Words, who says them, pauses | `src/script.json` |
| Voices | `src/make_vo.py` (Kokoro, offline) |
| Shots, acting, camera | `src/shots.js` (one entry per shot, timed to words) |
| Street, houses, cast, props | `src/world.js` |
| Music and sound effects | `src/make_audio.py` |

```bash
npm i && ./build.sh
python src/make_vo.py <dir with kokoro-v1.0.onnx + voices-v1.0.bin>   # then
python src/align.py                                                   # word timings
python src/make_audio.py                                              # needs fluidsynth + fluid-soundfont-gm
node src/render.mjs still out 540 3,28,104                            # check frames
node src/render.mjs clip part.mp4 1080 30 0 4479                      # render (split into ranges to go faster)
ffmpeg -i part.mp4 -i assets/audio/mix.wav -c:v copy -c:a aac rain-side-ep1.mp4
```

Licences: Kokoro voices Apache-2.0, FluidR3 soundfont MIT, Baloo 2 and Patrick Hand fonts OFL.
