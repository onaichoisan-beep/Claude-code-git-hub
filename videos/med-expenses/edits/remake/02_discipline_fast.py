# Remake v2: same voiceover and captions as the reference, 14 fast cuts (~1 s each) of the most beautiful clips,
# cut on the words, a few 16:9 bands like the reference, ending on the creator's hero lab shot.
END = 16.2
DROP = None
FADE_OUT = 0.3
SFX = []
SHOTS = [
    {"t": 0.00,  "src": "sunset-over-field", "in": 0.0, "band": True},                       # There is a
    {"t": 0.84,  "src": "lab-testtube-over-flame-2", "in": 3.33},                            # relationship between
    {"t": 1.98,  "src": "lab-lighting-spirit-lamp-wide", "in": 2.2, "band": True, "by": 0.82},         # discipline,
    {"t": 3.07,  "src": "lab-pouring-into-testtube", "in": 6.17},                            # motivation and
    {"t": 4.04,  "src": "lab-testtube-rack-colours", "in": 2.85, "speed": 0.65, "interp": True},  # obsession, right?
    {"t": 5.13,  "src": "campus-tree-tunnel-path", "in": 0.7},                               # So discipline is
    {"t": 6.24,  "src": "lecture-batch-in-coats-from-back", "in": 0.0, "smooth": True},      # I will make myself
    {"t": 7.34,  "src": "practical-hall-microscopes-crowd", "in": 0.0, "band": True},        # do the thing.
    {"t": 8.30,  "src": "library-shelves-1", "in": 0.63, "smooth": True},                    # Motivation
    {"t": 9.57,  "src": "campus-golden-hour-building", "in": 0.0},                           # is I want to do
    {"t": 10.72, "src": "lab-bench-glowing-box-batch", "in": 0.0, "band": True},             # the thing.
    {"t": 11.76, "src": "me-pov-walking-feet-coat", "in": 0.27},                             # And obsession is I
    {"t": 12.84, "src": "me-shadow-in-coat-1", "in": 1.73},                                  # can't not do
    {"t": 14.12, "src": "me-standing-lab-bench-hero", "in": 12.8},                            # the thing. (hero ending)
]

RB_WATERMARK = ("@hey.rishish", 0.075)
_W = [  # (start, text) from the voiceover's word timings
    (0.00, "There is a"), (0.84, "relationship"), (1.30, "between"), (1.98, "discipline,"),
    (3.32, "motivation"), (3.68, "and"), (4.04, "obsession,"), (4.78, "right?"),
    (5.22, "So discipline"), (5.78, "is"), (6.24, "I will make myself"), (7.34, "do the thing."),
    (9.10, "Motivation"), (9.54, "is"), (9.88, "I want to do"), (10.72, "the thing."),
    (11.76, "And obsession"), (12.24, "is"), (12.56, "I can't"), (13.34, "not do"), (13.96, "the thing."),
]
TEXTS = [dict(style="plain", t0=t0, t1=(_W[i + 1][0] if i + 1 < len(_W) else 15.4), y=0.50, text=txt, size=80, hold=True)
         for i, (t0, txt) in enumerate(_W)]
