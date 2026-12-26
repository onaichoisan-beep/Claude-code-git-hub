# History shorts

Forty-five 1080x1920 videos (40 true stories and 5 "what if" science shorts), drawn and scored entirely by code. No stock footage, no paid tools.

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
| `eps/nomoon` | What if the Moon disappeared? | 37 s | music-box waltz with a mouse bossa nova |
| `eps/stopspin` | What if Earth stopped spinning for one second? | 32 s | disco that slams to a stop |
| `eps/vanish` | What if every human vanished? | 38 s | doo-wop on an old record |
| `eps/landfill` | The hard drive with 8,000 bitcoin in the dump, 2013 | 36 s | New Orleans street band |
| `eps/pizza` | 10,000 bitcoin for two pizzas, 2010 | 33 s | Italian tarantella |
| `eps/wayne` | The man who sold 10% of Apple for $800, 1976 | 36 s | 70s soft rock |
| `eps/paperclip` | One red paperclip traded up to a house, 2005 | 39 s | whistled folk stomp |

Also here: `eps/incursion`, a 52 s fiction short with no voice (a second Earth appears; the world reacts; the two touch). Original 12/8 ballad. Its `score.py` also writes `mix-sfx.wav`, effects only, for posting with a licensed song added in the app. Cuts sit on a 0.9 s beat, 3.6 s bars. The Earth itself is `lib/earth.js`.

`eps/incursion2` is the darker remake: six long shots, an upside-down city overhead, no text. It uses the optional `grade` (contrast, teal shadows, amber highlights) and `rays` (light beams) a shot can return to `lib/main.js`; videos that don't return them look the same as before.

`eps/worlds` ("Leave the light on", 27 s) has its own engine, because it is one unbroken shot through textured block worlds: `vox.js` (block terrain, pixel textures, lantern light), `lands.js` (harbour and snow village), `planet.js` (block planets that split into plates), `people.js`, `words.js` (words built from glowing blocks) and `main.js` (camera, timing, picture finish). `build.sh` uses an episode's own `main.js` when it has one. `QS='&nowords=1'` renders it without the words, and `score.py` also writes `mix-sfx.wav`, for posting with a licensed song added in the app.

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

Nomoon: tides, turtles and the tilt are from [Live Science](https://www.livescience.com/55477-what-if-the-moon-disappeared.html), [Astronomy](https://www.astronomy.com/science/what-if-the-moon-disappeared-tomorrow/) and [Space.com](https://space.com/33513-what-if-the-moon-disappeared.html); the owl and mice, and ice reaching the jungle, are illustration. Stopspin: speeds, wind and ocean are from [Astronomy](https://www.astronomy.com/science/what-happens-if-earth-stops-rotating/) and [Discover](https://www.discovermagazine.com/what-would-happen-if-the-earth-stopped-spinning-42324); those articles cover a full stop, so the one-second version and the safe-ish pole are reasoning, and the penguin is a joke. Vanish follows [The World Without Us](https://en.wikipedia.org/wiki/The_World_Without_Us) (also [NPR](https://www.npr.org/2007/09/08/14194915/nobody-home-earth-without-man-would-recover)); "day 3", "year 1", "year 50" and "year 300" are round figures for its ranges, and one summary of the book gives pet dogs worse odds than the pack here.

Landfill ([Wikipedia](https://en.wikipedia.org/wiki/Bitcoin_buried_in_Newport_landfill)): the $700,000,000 stamp is a round figure near the late-2024 price and moves with bitcoin; he said in August 2025 that he had given up the dig. Pizza ([Fortune](https://fortune.com/article/pizza-bitcoin-day-story-laszlo-hanyecz-papa-johns-pizzas-value/), [Nasdaq](https://www.nasdaq.com/articles/bitcoin-pizza-day-15-years-10000-btc-bought-two-pizzas-and-changed-everything)): "$60 million a slice" assumes 16 slices and a total just over $1 billion. Wayne ([Wikipedia](https://en.wikipedia.org/wiki/Ronald_Wayne), [Fortune](https://fortune.com/2025/12/12/apple-cofounder-ronald-wayne-sold-10-percent-stake-early-today-worth-400-billion-steve-jobs-steve-wozniak/)): he got another $1,500 a year later, and Wozniak disputes the 12 days; the contract made $1.59 million in 2011 and $2.5 million in 2026. The drawing of the first logo is a simplified redraw. Paperclip ([Wikipedia](https://en.wikipedia.org/wiki/One_red_paperclip)): the video skips four of the 14 trades. These four are about real, living people: keep edits respectful.

`lib/extra.js` holds props shared by these seven: starfield, coins, courtroom and gavel, penguin, dog, smiling Moon.

## Licences

Kokoro voice: Apache-2.0. FluidR3 soundfont: MIT. Fonts: OFL. three.js: MIT. The music and sound effects are made by the code here. Silent Night (1818) is public domain.
