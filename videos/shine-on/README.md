# "Shine On You Crazy Diamond" reel: first 10 seconds

Blocky 3D song-story reel built in Blender (`pip install bpy edge-tts`), 24 fps.

1. Voice: in `vo/`, run `python3 tts.py`, then copy the two takes to `A.mp3` and `B.mp3`.
2. Sound: make the effects named in `vo/mix.py` with `earshot make`, run `python3 mix.py`, then
   `ffmpeg -i mix_raw.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=9 -ar 48000 mix.wav`.
3. Fonts: put Gelasio and Gelasio Italic (Google Fonts) in `fonts/` as `Gelasio.ttf` and `Gelasio-Italic.ttf`.
4. Picture: in `film/`, `SM=8 python3 shots.py N anim 0 FRAMES` for shots 1-4 (65, 37, 52, 101 frames).
   `python3 shots.py N still` renders two check frames.
5. Finish: `python3 finish.py full out.mp4` adds captions, grain and glow, and muxes the sound.

## Full 61-second film (`full/`)

20 shots, 1467 frames. `base.py` has the studio and Abbey Road sets, `sets.py` the stage, street and record,
`shots.py` the animation and shot list, `photo.png` the picture inside the frame.

1. `vo/`: `python3 tts_full.py` for the extra lines, then in `vo/full/`: `python3 mix.py` and the loudnorm step above.
2. `full/`: `python3 shots.py anim 1 2 ... 20` (resumes where it stopped), or `python3 shots.py still 12:.8` for a check frame.
3. `full/`: `python3 finish.py full out.mp4`.
