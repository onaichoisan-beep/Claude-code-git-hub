# Reel Builder 02: "attempt". Friends got in, you didn't (yet). 15 s, no narration, a different text style per beat.
END = 15.0
DROP = None
FADE_OUT = 0.4
XFADE = "fade"
XFADE_DUR = 0.3
SHOTS = [
    {"t": 0.00,  "src": "campus-tree-lined-road", "in": 2.7},                          # IMG_7974
    {"t": 2.60,  "src": "lecture-hall-empty-pan", "in": 3.7},                          # IMG_7858
    {"t": 5.70,  "src": "library-shelves-1", "in": 0.63, "smooth": True},              # IMG_7932
    {"t": 7.70,  "src": "friends-walking-in-coats", "in": 0.0, "smooth": True},        # IMG_7975
    {"t": 9.30,  "src": "lecture-batch-in-coats-from-back", "in": 0.0, "smooth": True},  # IMG_7902
    {"t": 11.90, "src": "lab-lighting-spirit-lamp-wide", "in": 4.7},                   # IMG_7976
    {"t": 13.60, "src": "me-shadow-in-coat-2", "in": 2.37},                            # IMG_7891
]
SFX = [("Lit_heartbeat1", 0.3, -13), ("Quick_whoosh", 7.70, -14)]

RB_WATERMARK = ("@hey.rishish", 0.075)
TEXTS = [
    dict(style="punch", t0=0.10, t1=2.60, y=0.42, lines=["sab aage", "nikal gaye…"], hl=["nikal gaye…"]),
    dict(style="imessage", t0=2.70, t1=5.70, y=0.42, name="School Group 🎓", heart=False,
         msgs=[("Aman", "bhai college mil gaya 🎉", 0.6), ("Neha", "finally doctor saab 😂", 1.3)], seen="Seen", seen_at=2.0),
    dict(style="soft", t0=5.80, t1=7.70, y=0.44, lines=["aur tum chup-chaap", "phone ulta rakh dete ho."], gap=0.7),
    dict(style="typewriter", t0=7.80, t1=9.30, y=0.44, text="ek baat sun."),
    dict(style="serif", t0=9.40, t1=11.90, y=0.40, lines=["yahan koi nahi poochta", "kaunse attempt mein aaye."]),
    dict(style="marker", t0=12.00, t1=13.60, y=0.44, text="sab ek hi coat pehente hain."),
    dict(style="words", t0=13.65, t1=15.00, y=0.44, text="bas aana zaroor", emoji="🤍", per=0.14, hold=True),
]
