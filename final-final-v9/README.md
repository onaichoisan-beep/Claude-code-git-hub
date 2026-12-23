# Final_Final_v9 – 10 s style test
Painted-noir animated short, made entirely in code (no AI video generator). 1920x1080, 24 fps.

1. `src/sculpt.py` sculpts the two characters as 3D shapes -> `assets/mesh/`
2. `src/scene.html` room, lamp, acting and camera (three.js). `draw(t)` holds the five shots
3. `src/audio.py` voice, lip-sync shapes and sound mix (reuses SFX from `../pixel-apocalypse-ep*`)
4. `src/capture.cjs` renders raw frames, `src/paint.py` adds brushwork, grade and subtitles

Build: `npm i three` in any folder, then `src/build.sh WORKDIR path/to/node_modules/three` (about 3 min).
Python needs numpy, scikit-image, opencv-python-headless, pillow. The subtitle font is Inter SemiBold.

| Time | Shot |
|---|---|
| 0–2.5 | Wide: interrogation table, swinging lamp, wall of rejected versions, 3:47 |
| 2.5–4.7 | Editor: "It's perfect." Hope |
| 4.7–7.45 | Client leans in, one finger: "Just one… small change." |
| 7.45–8.55 | Editor's pupils shrink |
| 8.55–10 | v9 is renamed v10, cut to black |
