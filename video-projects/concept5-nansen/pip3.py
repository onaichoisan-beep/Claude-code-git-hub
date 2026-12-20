import subprocess
from PIL import Image
S='/tmp/claude-0/s/046934335451/scratchpad/c5'
im=Image.open(S+'/shots/full.png').convert('RGB')
def ken(name,r0,r1,dur):
    n=round(dur*30)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x720','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{S}/pip2/{name}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/max(n-1,1); t=t*t*(3-2*t)
        cx,cy,w=[a+(b-a)*t for a,b in zip(r0,r1)]; h=w*2/3
        p.stdin.write(im.transform((1080,720),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC).tobytes())
    p.stdin.close(); p.wait()
# (center x, center y, width) full-res px
ken('b01_hero',   (1200,620,2300),(1150,600,1900),1.433)  # First, download this app called Nansen (logo + Download App + store buttons)
ken('b02_appstore',(1035,900,720),(1035,900,600),1.300)   # it's free on the App Store
ken('b03_gplay',  (1362,900,640),(1362,900,580),0.733)    # and Google Play
ken('b04_lbhead', (1240,2390,640),(1240,2390,580),1.034)  # go to the leaderboard
ken('b05_rows',   (1320,2770,600),(1320,2800,560),3.200)  # these are the wallets that consistently win...
ken('b06_cbb',    (1320,2745,560),(1320,2745,440),0.933)  # this guy right here
ken('b08_follow', (1225,2845,460),(1225,2845,340),1.233)  # hit the follow button on him
ken('b09_move',   (450,3120,760),(450,3130,640),2.334)    # as soon as he makes a move, you get notified
ken('b10_token',  (530,3300,820),(530,3300,720),1.700)    # tap into the token that he's buying
ken('b11_nano',   (1975,2560,620),(1975,2470,560),2.300)  # ask its AI Nano why he's in it
ken('b12_buy',    (540,3500,780),(540,3610,620),2.466)    # trade alongside him on the exact page
