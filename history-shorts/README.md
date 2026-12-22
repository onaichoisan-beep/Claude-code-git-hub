# History shorts

Five 1080x1920 history videos, drawn and scored entirely by code. No stock footage, no paid tools.

| Folder | Topic | Length | Music |
|---|---|---|---|
| `eps/emu` | Australia's emu war, 1932 | 32 s | comic military march |
| `eps/syrup` | Boston molasses flood, 1919 | 38 s | pizzicato creep, then a chase |
| `eps/jessop` | Violet Jessop, three ship disasters | 36 s | ragtime waltz |
| `eps/dance` | Strasbourg dancing plague, 1518 | 33 s | medieval pipe and drum |
| `eps/yamaguchi` | Tsutomu Yamaguchi, survivor of both bombs | 51 s | slow piano, near silence |

Finished videos go to `out/` and are not committed.

## Change something

- **Words:** edit `eps/<ep>/script.json`, then run `./voice.sh <ep>`. It needs Kokoro: set `KPY` to a Python with `kokoro_onnx` and `KDIR` to the folder with its model files.
- **Picture:** edit `eps/<ep>/ep.js`, preview with `./sheet.sh <ep>`, then `./render.sh <ep>` (about 6 minutes on 4 cores).
- **Music or sound:** edit `eps/<ep>/score.py`, then `./remix.sh <ep>`. This keeps the rendered picture.
- **Check:** `./lib/check.sh <ep>` prints size, loudness, black frames and what a speech recogniser hears. `lib/hear.py` does only the last part.

Needs: Node with Playwright, `npm install`, ffmpeg, fluidsynth with a FluidR3 soundfont, and Python with numpy, scipy, soundfile, mido and faster-whisper.

## Wording to keep

These phrases are hedged because the sources are: "reportedly painted the tank brown", "claimed 986 kills", "may have been as many as 400 people", "some later accounts say", "historians still argue". The certificate in the Yamaguchi video is an illustration, not a real document.

## Licences

Kokoro voice: Apache-2.0. FluidR3 soundfont: MIT. Fonts: OFL. three.js: MIT. The music and sound effects are made by the code here.
