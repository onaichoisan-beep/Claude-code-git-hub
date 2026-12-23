# Old style, Hinglish: insecurity hook -> first-attempt story -> follow CTA. v2: only unused medical clips, medical from second one,
# ending on a fresh shot of the creator (selfie with a batchmate, both in coats). 15.6 s.
END = 15.6
DROP = None
FADE_OUT = 0.4
MID_CAPTIONS = True
CAPTION_BOX = False
XFADE = "fade"
XFADE_DUR = 0.3
WATERMARK = ("@hey.rishish", 0.075, "left")
SHOTS = [
    {"t": 0.00,  "src": "lab-spirit-lamp-topview", "in": 0.0, "transpose": "1,transpose=1", "text": "tumhe lagta hai tum NEET ke layak nahi ho? 😶"},
    {"t": 2.50,  "src": "lecture-blackboard-class", "in": 1.1, "text": "mock mein kam marks, aur lagta hai sab khatam"},
    {"t": 4.90,  "src": "practical-microscope-coat-glasses", "in": 4.27, "text": "main bhi wahi aspirant tha. same darr, same doubts"},
    {"t": 7.30,  "src": "hospital-building-sunny-pan", "in": 2.03, "smooth": True, "text": "aur maine NEET pehle attempt mein clear kiya 🤍"},
    {"t": 9.80,  "src": "lab-testtube-over-flame-1", "in": 0.5, "text": "tum bhi kar sakte ho. bas khud pe shak mat karo"},
    {"t": 12.30, "src": "friends-selfie-two-in-coats-landscape", "in": 0.0, "fit": True, "fz": 1.55, "cx": 0.62, "smooth": True, "text": "NEET motivation aur MBBS life ke liye channel follow karo 🤍"},
]
SFX = [("Lit_heartbeat1", 0.8, -13), ("Quick_whoosh", 4.9, -14)]
