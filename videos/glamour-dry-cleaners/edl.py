U="/root/.claude/uploads/35837df5-9a2e-5b6b-bb28-a36563be93ef/"
import glob
def wa(n): return glob.glob(U+f"*WA00{n}.mp4")[0]
G="/tmp/claude-0/s/582187147400/scratchpad/dl/unique-gaya.mp4"
# (timeline_start, src, src_in)  ; each shot runs to the next start
T_END=76.8
SHOTS=[
 (0.00,'G',0.0),     # shop front -> title
 (3.31,'G',24.2),    # Gaya street
 (5.80,'G',28.0),    # shop seen from street (pehchaan)
 (8.10,'G',35.0),    # saree racks
 (10.10,'G',18.0),   # sarees on hangers
 (12.20,'G',2.5),    # entry -> GR logo -> signboard (Glamour Dry Cleaners)
 (14.72,'G',5.0),    # owner at counter (76 saal se bharosa)
 (16.67,'G',23.0),   # decorated shop front
 (17.60,wa('07'),0.2),  # packed customer clothes
 (19.48,'G',31.0),   # cleaning machine (safai)
 (22.45,wa('05'),0.3),  # steam press (vishesh dhyaan)
 (24.70,'G',47.0),   # packed lehenga
 (25.95,wa('09'),0.0),  # saree
 (27.60,wa('15'),1.0),  # suit
 (28.40,'G',11.4),   # coat-pant
 (29.20,'G',13.0),   # lehenga
 (29.90,wa('14'),2.0),  # sherwani (embroidered)
 (30.80,wa('13'),0.5),  # everyday clothes
 (32.10,wa('18'),0.0),  # professional dry cleaning (packed)
 (35.60,'G',14.0),   # green saree
 (37.50,'G',43.0),   # rack
 (38.85,wa('18'),3.3),  # embroidered beauty
 (43.05,'G',39.0),   # packed lehenga (76 saal anubhav)
 (45.00,'G',41.0),   # navy coat (behtar seva)
 (46.80,wa('15'),2.2),  # blazers
 (49.40,'G',20.0),   # sarees + lehenga
 (51.75,'G',16.0),   # sarees
 (53.75,'G',44.0),   # rack walk
 (55.30,wa('13'),1.6),  # clothes on hangers
 (57.20,'G',4.0),    # signboard (Glamour Dry Cleaners)
 (58.20,'G',29.0),   # shop from street
 (60.15,'G',0.0),    # shop front
 (61.60,wa('09'),2.4),  # sarees under contact card
 (64.90,'G',46.5),   # packed clothes
 (68.20,'G',26.0),   # street walk to shop (address)
 (72.60,'G',0.0),    # shop front end
]
