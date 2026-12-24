# History shorts

Thirty-eight 1080x1920 videos (36 true stories and 2 "what if" science shorts), drawn and scored entirely by code. No stock footage, no paid tools.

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
| `eps/mike` | Mike the headless chicken, 1945 | 37 s | harmonica barn dance |
| `eps/whale` | Oregon's exploding whale, 1970 | 34 s | 70s funk |
| `eps/beavers` | Idaho drops 76 beavers by parachute, 1948 | 39 s | scout march with bassoon |
| `eps/boxbrown` | Henry Box Brown mails himself to freedom, 1849 | 48 s | solo cello, then a hymn |
| `eps/popetrial` | The trial of a dead pope, 897 | 34 s | organ and harpsichord |
| `eps/juliane` | Juliane Koepcke falls two miles, 1971 | 48 s | piano and kalimba |
| `eps/onoda` | Hiroo Onoda keeps fighting until 1974 | 53 s | shakuhachi, koto and taiko |
| `eps/lawnchair` | Lawnchair Larry, 1982 | 43 s | 80s synth-pop |
| `eps/pigwar` | The Pig War, 1859 | 42 s | fife jig against an oboe minuet |
| `eps/poonlim` | Poon Lim, 133 days on a raft, 1942 | 42 s | bandoneon and ukulele |
| `eps/balloon` | East German balloon escape, 1979 | 43 s | dulcimer and pulsing bass |
| `eps/chicago` | Chicago lifts itself up, 1850s-60s | 44 s | parlour ragtime |
| `eps/batbomb` | The bat bomb, 1943 | 41 s | minor swing |
| `eps/lightning` | Roy Sullivan, struck seven times | 37 s | surf-western guitar |
| `eps/cooper` | D. B. Cooper, 1971 | 46 s | after-hours vibraphone jazz |
| `eps/goat` | The Gävle goat | 41 s | Swedish polska with sleigh bells |
| `eps/rabbits` | Napoleon and the rabbits, 1807 | 40 s | mock-Classical overture |
| `eps/deadspy` | Operation Mincemeat, 1943 | 51 s | spy film brass and strings |
| `eps/traincrash` | The Crash at Crush, 1896 | 45 s | Texas two-step with train rhythm |
| `eps/spycat` | Acoustic Kitty, 1960s | 40 s | lounge-spy bongos and flute |
| `eps/jet` | The Pepsi fighter jet, 1996 | 41 s | 90s slap-bass funk |
| `eps/nosun` | What if the Sun went out? | 45 s | steel drums that die, then celesta and choir |
| `eps/hole` | What if you fell through the Earth? | 38 s | 50s sci-fi cha-cha |

Also here: `eps/incursion`, a 52 s fiction short with no voice (a second Earth appears; the world reacts; the two touch). Original 12/8 ballad. Its `score.py` also writes `mix-sfx.wav`, effects only, for posting with a licensed song added in the app. Cuts sit on a 0.9 s beat, 3.6 s bars. The Earth itself is `lib/earth.js`.

`eps/incursion2` is the darker remake: six long shots, an upside-down city overhead, no text. It uses the optional `grade` (contrast, teal shadows, amber highlights) and `rays` (light beams) a shot can return to `lib/main.js`; videos that don't return them look the same as before.

Finished videos go to `out/` and are not committed.

## Change something

- **Words:** edit `eps/<ep>/script.json`, then run `./voice.sh <ep>`. It needs Kokoro: set `KPY` to a Python with `kokoro_onnx` and `KDIR` to the folder with its model files.
- **Picture:** edit `eps/<ep>/ep.js`, preview with `./sheet.sh <ep>`, then `./render.sh <ep>` (about 6 minutes on 4 cores).
  `./lib/peek.sh <ep> 1.2,3.4` draws only the moments you name.
- **Music or sound:** edit `eps/<ep>/score.py`, then `./remix.sh <ep>`. This keeps the rendered picture.
- **Fix a few seconds:** `./lib/patch.sh <ep> 5-8 24-26` re-renders only the chunks that cover those seconds.
- **New episode:** write the shots with the shared shelf in `lib/stock.js` and the score with `lib/band.py`; `lib/mkep.py` fills in the imports.
- **Check:** `./lib/check.sh <ep>` prints size, loudness, black frames and what a speech recogniser hears. `lib/hear.py` does only the last part.

Needs: Node with Playwright, `npm install`, ffmpeg, fluidsynth with a FluidR3 soundfont, and Python with numpy, scipy, soundfile, mido and faster-whisper.

## Wording to keep

These phrases are hedged because the sources are: "reportedly painted the tank brown", "claimed 986 kills", "may have been as many as 400 people", "some later accounts say", "historians still argue". The certificate in the Yamaguchi video is an illustration, not a real document.

Same for the second batch: truce "much of the front" and "some letters mention" football; marathon nap "reportedly"; Mona Lisa "partly because" and "reportedly hides her"; Lustig only "tries" the second sale; Ghost Army "about 30,000"; Wojtek "reportedly loves beer" and "soldiers said"; Erfurt king "reportedly" in the window; Petrov "may have"; Pepsi "made a deal for", the sixth-biggest-navy line is called a myth, and the boss "reportedly told". Newspapers, papers, ID cards and signs in the pictures are illustrations.

Main sources for the second batch: Imperial War Museums, Smithsonian, NPR, History.com, 64 Parishes, toureiffel.paris, ghostarmy.org, Foreign Policy, Wikipedia.

Third batch: whale "they say"; Larry's reason is his own quote; Poon Lim's record line is his own quote; lightning says nothing about how he later died; goat's arrow is "reportedly" by Santa; the rabbits end with "one of his generals told it" because the story comes from a memoir; "at least two" killed at Crush, and "reportedly" hired back; Acoustic Kitty gives both versions of the taxi story because former officers disagree. Letters, reports, ID cards and maps in the pictures are illustrations.

Looked up for the third batch: Wikipedia (Gävle goat, Crash at Crush, Raising of Chicago, beaver drop, balloon escape, Lawnchair Larry, bat bomb, Henry Box Brown), the Texas Historical Commission marker for Crush, Smithsonian, National Geographic, National Park Service. The other twelve were written from memory, then their main claims were checked against Wikipedia (rabbits: a web search of several articles). Two rest on thin evidence: nobody else saw Sullivan's strikes happen, and Onoda's islanders are "up to 30" and alleged in some accounts. A few small details, such as Koepcke's one sandal, were not found in that check.

Jet: the cheque was $700,008.50 and the jet about $37 million (Wikipedia, Leonard v. Pepsico). Nosun: temperatures from Popular Science, 2008; "most of the world is frozen" means the average is below 0°F; the Moon going dark a second or two later is light-travel arithmetic. Hole: "after 38 minutes" and "almost 18,000 miles an hour" are Klotz's figures (arXiv 1308.1342) and ignore air and heat, which the script says. The penguins, the quilt and the crabs' dinner are jokes.

## Licences

Kokoro voice: Apache-2.0. FluidR3 soundfont: MIT. Fonts: OFL. three.js: MIT. The music and sound effects are made by the code here. Silent Night (1818) is public domain.
