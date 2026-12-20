import subprocess,sys
from PIL import Image
S='/tmp/claude-0/s/046934335451/scratchpad/c5'
im=Image.open(S+'/shots/full.png').convert('RGB')
def ken(name,r0,r1,dur):
    n=round(dur*30)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x720','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{S}/pip/{name}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/max(n-1,1); t=t*t*(3-2*t)
        x,y,w=[a+(b-a)*t for a,b in zip(r0,r1)]; h=w*2/3
        p.stdin.write(im.transform((1080,720),Image.EXTENT,(x,y,x+w,y+h),Image.BICUBIC).tobytes())
    p.stdin.close(); p.wait()
# (x,y,width) in full-res px (small*4)
ken('p1_hero',(600,420,1200),(680,470,1040),1.80)        # download this app called Nansen
ken('p2_stores',(830,800,740),(860,815,680),1.72)        # free on App Store / Google Play
ken('p3_lbhead',(1030,2250,580),(1040,2270,560),1.23)    # go to the leaderboard
ken('p4_lbrows',(1040,2560,560),(1050,2600,520),3.27)    # wallets that win
ken('p6_follow',(1060,2720,520),(1100,2760,420),3.60)    # follow -> notified (Follow/Following labels)
ken('p7_token',(220,2900,760),(250,2960,660),2.10)       # tap into the token he's buying
ken('p8_nano',(1680,2280,600),(1700,2330,560),2.00)      # ask its AI Nano
ken('p9_buy',(200,3080,760),(230,3160,640),4.23)         # trade alongside on the exact page
