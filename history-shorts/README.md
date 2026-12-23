# History shorts

Fifteen 1080x1920 history videos, drawn and scored entirely by code. No stock footage, no paid tools.

| Folder | Topic | Length | Music |
|---|---|---|---|
| `eps/emu` | Australia's emu war, 1932 | 32 s | comic military march |
| `eps/syrup` | Boston molasses flood, 1919 | 38 s | pizzicato creep, then a chase |
| `eps/jessop` | Violet Jessop, three ship disasters | 36 s | ragtime waltz |
| `eps/dance` | Strasbourg dancing plague, 1518 | 33 s | medieval pipe and drum |
| `eps/yamaguchi` | Tsutomu Yamaguchi, survivor of both bombs | 51 s | slow piano, near silence |
| `eps/truce` | Christmas Truce, 1914 | 41 s | Silent Night, own arrangement |
| `eps/marathon` | Olympic marathon, 1904 | 43 s | banjo and fiddle hoedown |
| `eps/lake` | Lake Peigneur, 1980 | 38 s | swamp blues |
| `eps/mona` | Mona Lisa theft, 1911 | 37 s | sneaky heist jazz |
| `eps/lustig` | Victor Lustig sells the Eiffel Tower, 1925 | 41 s | con-man tango |
| `eps/ghost` | The Ghost Army, 1944-45 | 40 s | big-band swing |
| `eps/wojtek` | Wojtek the soldier bear, 1942 | 38 s | Polish village band |
| `eps/erfurt` | Erfurt latrine disaster, 1184 | 32 s | mock-solemn medieval court |
| `eps/petrov` | Stanislav Petrov, 1983 | 52 s | cold synth pulse, then dawn |
| `eps/pepsi` | Pepsi's submarine deal, 1989 | 38 s | surf guitar and balalaika |

Also here: `eps/incursion`, a 52 s fiction short with no voice (a second Earth appears; the world reacts; the two touch). Original 12/8 ballad. Its `score.py` also writes `mix-sfx.wav`, effects only, for posting with a licensed song added in the app. Cuts sit on a 0.9 s beat, 3.6 s bars. The Earth itself is `lib/earth.js`.

`eps/incursion2` is the darker remake: six long shots, an upside-down city overhead, no text. It uses the optional `grade` (contrast, teal shadows, amber highlights) and `rays` (light beams) a shot can return to `lib/main.js`; videos that don't return them look the same as before.

Finished videos go to `out/` and are not committed.

## Change something

- **Words:** edit `eps/<ep>/script.json`, then run `./voice.sh <ep>`. It needs Kokoro: set `KPY` to a Python with `kokoro_onnx` and `KDIR` to the folder with its model files.
- **Picture:** edit `eps/<ep>/ep.js`, preview with `./sheet.sh <ep>`, then `./render.sh <ep>` (about 6 minutes on 4 cores).
  `./lib/peek.sh <ep> 1.2,3.4` draws only the moments you name.
- **Music or sound:** edit `eps/<ep>/score.py`, then `./remix.sh <ep>`. This keeps the rendered picture.
- **Check:** `./lib/check.sh <ep>` prints size, loudness, black frames and what a speech recogniser hears. `lib/hear.py` does only the last part.

Needs: Node with Playwright, `npm install`, ffmpeg, fluidsynth with a FluidR3 soundfont, and Python with numpy, scipy, soundfile, mido and faster-whisper.

## Wording to keep

These phrases are hedged because the sources are: "reportedly painted the tank brown", "claimed 986 kills", "may have been as many as 400 people", "some later accounts say", "historians still argue". The certificate in the Yamaguchi video is an illustration, not a real document.

Same for the second batch: truce "much of the front" and "some letters mention" football; marathon nap "reportedly"; Mona Lisa "partly because" and "reportedly hides her"; Lustig only "tries" the second sale; Ghost Army "about 30,000"; Wojtek "reportedly loves beer" and "soldiers said"; Erfurt king "reportedly" in the window; Petrov "may have"; Pepsi "made a deal for", the sixth-biggest-navy line is called a myth, and the boss "reportedly told". Newspapers, papers, ID cards and signs in the pictures are illustrations.

Main sources for the second batch: Imperial War Museums, Smithsonian, NPR, History.com, 64 Parishes, toureiffel.paris, ghostarmy.org, Foreign Policy, Wikipedia.

## Licences

Kokoro voice: Apache-2.0. FluidR3 soundfont: MIT. Fonts: OFL. three.js: MIT. The music and sound effects are made by the code here. Silent Night (1818) is public domain.
