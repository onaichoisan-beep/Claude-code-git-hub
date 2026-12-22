# "Shine On You Crazy Diamond" reel: first 10 seconds

Blocky 3D song-story reel built in Blender (`pip install bpy edge-tts`), 24 fps.

1. Voice: in `vo/`, run `python3 tts.py`, then copy the two takes to `A.mp3` and `B.mp3`.
2. Sound: make the effects named in `vo/mix.py` with `earshot make`, run `python3 mix.py`, then
   `ffmpeg -i mix_raw.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=9 -ar 48000 mix.wav`.
3. Fonts: put Gelasio and Gelasio Italic (Google Fonts) in `fonts/` as `Gelasio.ttf` and `Gelasio-Italic.ttf`.
4. Picture: in `film/`, `SM=8 python3 shots.py N anim 0 FRAMES` for shots 1-4 (65, 37, 52, 101 frames).
   `python3 shots.py N still` renders two check frames.
5. Finish: `python3 finish.py full out.mp4` adds captions, grain and glow, and muxes the sound.
