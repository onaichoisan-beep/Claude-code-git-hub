# Reel Builder 01: "parchhai" (the shadow). No narration; a different text style for every beat.
# Base clips: textedit.py (no text). Text: tools/reelbuilder.py reads TEXTS below.
END = 21.1
DROP = None
FADE_OUT = 0.4
XFADE = "fade"
XFADE_DUR = 0.3
SHOTS = [
    {"t": 0.00,  "src": "sunset-over-field", "in": 0.0},                               # IMG_7872
    {"t": 3.00,  "src": "study-desk-night-silhouette", "in": 2.23, "fit": True},       # IMG_7565
    {"t": 5.80,  "src": "sky-birds-over-roof", "in": 0.0, "smooth": True},             # IMG_7952
    {"t": 8.25,  "src": "sky-building-bird", "in": 0.3, "smooth": True},                               # IMG_7951
    {"t": 10.85, "src": "ride-entering-college-gate", "in": 0.30},                     # IMG_7838
    {"t": 11.65, "src": "campus-tree-tunnel-path", "in": 0.7},                         # IMG_7969
    {"t": 14.90, "src": "me-shadow-in-coat-1", "in": 1.3},                             # IMG_7890
    {"t": 17.60, "src": "me-pov-walking-feet-coat", "in": 0.23},                       # IMG_7896
    {"t": 19.50, "src": "me-selfie-under-tree", "in": 0.0, "smooth": True, "smoothing": 60},            # IMG_7892
]
SFX = [("Lit_heartbeat1", 0.3, -13), ("Quick_whoosh", 10.85, -14)]

RB_WATERMARK = ("@hey.rishish", 0.075)
TEXTS = [
    dict(style="punch", t0=0.10, t1=3.00, y=0.42, lines=["is saal bhi", "nahi hua", "toh?"], hl=["nahi hua"]),
    dict(style="notes", t0=3.15, t1=5.85, y=0.40, text="ye sawaal raat ko\nsone nahi deta na?"),
    dict(style="imessage", t0=5.95, t1=8.30, y=0.42, name="Mumma", text="khana kha liya beta?", reply="haan mumma 🙂", reply_at=1.45),
    dict(style="soft", t0=8.40, t1=10.85, y=0.44, lines=["result kabhi nahi poochti.", "unhe bhi darr lagta hai."]),
    dict(style="typewriter", t0=10.95, t1=12.25, y=0.44, text="main bhi wahi tha."),
    dict(style="strike", t0=12.25, t1=14.90, y=0.40, lines=["same darr.", "same raatein.", "kya main kar paunga?"], fix="kar gaya."),
    dict(style="serif", t0=15.00, t1=17.60, y=0.40, lines=["aaj meri parchhai", "coat pehen ke chalti hai."]),
    dict(style="marker", t0=17.70, t1=19.50, y=0.44, text="tumhari bhi chalegi."),
    dict(style="words", t0=19.55, t1=21.10, y=0.70, text="bas kitaab band mat karna", emoji="🤍", hold=True),
]
