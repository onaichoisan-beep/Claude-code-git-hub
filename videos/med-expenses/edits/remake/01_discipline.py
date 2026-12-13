# Remake of the creator's reference ("discipline / motivation / obsession") with their own clips.
# Same voiceover (reference audio), same cut points, same centred serif word captions, same 16:9 bands.
END = 16.2
DROP = None
FADE_OUT = 0.3
SFX = []
SHOTS = [   # reference cuts: 3.07, 5.13, 6.40, 9.57, 11.63
    {"t": 0.00,  "src": "lab-testtube-over-flame-2", "in": 3.33, "band": True},        # hands + instrument (ref: surgeon hands, band)
    {"t": 3.07,  "src": "lab-pouring-into-testtube", "in": 6.17},                      # pouring (ref: scrub sink water)
    {"t": 5.13,  "src": "hospital-empty-ward-beds", "in": 0.0, "smooth": True},        # ceiling lights / ward (ref: OT lights)
    {"t": 6.40,  "src": "practical-bp-measurement", "in": 8.9},                        # your focused face (ref: surgeon focused)
    {"t": 9.57,  "src": "study-ipad-brain-notes-highlighter", "in": 0.0, "band": True},  # hand writing (ref: hand with pen, band)
    {"t": 11.63, "src": "study-late-night-me-reading", "in": 8.7, "band": True},       # night study (ref: hands at work, band)
]

RB_WATERMARK = ("@hey.rishish", 0.075)
_W = [  # (start, text) from the voiceover's word timings; each caption shows until the next one
    (0.00, "There is a"), (0.84, "relationship"), (1.30, "between"), (1.98, "discipline,"),
    (3.32, "motivation"), (3.68, "and"), (4.04, "obsession,"), (4.78, "right?"),
    (5.22, "So discipline"), (5.78, "is"), (6.24, "I will make myself"), (7.34, "do the thing."),
    (9.10, "Motivation"), (9.54, "is"), (9.88, "I want to do"), (10.72, "the thing."),
    (11.76, "And obsession"), (12.24, "is"), (12.56, "I can't"), (13.34, "not do"), (13.96, "the thing."),
]
_ENDS = {"do the thing.": 9.10, "the thing.": None}
TEXTS = []
for i, (t0, txt) in enumerate(_W):
    t1 = _W[i + 1][0] if i + 1 < len(_W) else 15.2
    TEXTS.append(dict(style="plain", t0=t0, t1=t1, y=0.50, text=txt, size=80, hold=True))
