# Composite one before/after reel from ba_layers.js output. Audio is the finished edit's (v4).
# usage: ba_build.py DESIGN OUT.(mp4|png) [--still T]
import json, math, subprocess, sys
B='/home/user/proj/ba2'; RAW='/home/user/proj/aroll/rough.mp4'   # raw = same cut, no graphics/sound design, so both stay in sync
EDIT='/home/user/Claude-code-git-hub/edita-venus-diwali/Video/Venus Diwali v4.mp4'
k, out = sys.argv[1], sys.argv[2]; T = float(sys.argv[sys.argv.index('--still')+1]) if '--still' in sys.argv else None
D = json.load(open(f'{B}/layouts.json'))[k]; DUR = 39.4
img = lambda f: ['-loop','1','-framerate','30','-i',f]
vid = lambda f: (['-ss',str(T)] if T is not None else []) + ['-i',f]
inp = img(f'{B}/{k}/bg.png') + vid(RAW) + vid(EDIT) + img(f'{B}/{k}/fg.png')   # 0 bg, 1 raw, 2 edit, 3 fg
fc=[]
if D['kind']=='rot':
    last='0:v'
    for i,p in enumerate(D['panels']):
        src = 1 if p['id']=='raw' else 2; a = math.radians(p['a'])
        fc.append(f"[{src}:v]scale={p['w']}:{p['h']}:flags=lanczos,pad={p['fw']}:{p['fh']}:{p['side']}:{p['side']}:color={D['frame']},format=rgba,"
                  f"rotate={a:.5f}:c=none:ow=rotw({a:.5f}):oh=roth({a:.5f})[p{i}]")
        fc.append(f"[{last}][p{i}]overlay=x={p['cx']}-overlay_w/2:y={p['cy']}-overlay_h/2:shortest=1[o{i}]"); last=f'o{i}'
else:
    P=D['panel']; w,h=P['w'],P['h']; pos=f"(0.5+{D['amp']}*sin(2*PI*{{t}}/{D['period']}))"
    t0 = T or 0
    inp += img(f'{B}/{k}/mask.png') + img(f'{B}/{k}/handle.png')                 # 4 mask, 5 handle
    fc.append(f"[1:v]scale={w}:{h}:flags=lanczos,format=rgba[r];[2:v]scale={w}:{h}:flags=lanczos,format=rgba[e]")
    fc.append(f"nullsrc=s={w}x{h}:r=30:d={DUR},format=gray,geq=lum='if(lt(X,W*{pos.format(t=f'(T+{t0})')}),255,0)'[wm]")
    fc.append(f"[r][wm]alphamerge[ra];[e][ra]overlay=0:0:shortest=1[w];[4:v]scale={w}:{h},format=gray[rm];[w][rm]alphamerge[wr]")
    fc.append(f"[0:v][wr]overlay={P['x']}:{P['y']}:shortest=1[o0];[o0][5:v]overlay=x='{P['x']}+{w}*{pos.format(t=f'(t+{t0})')}-50':y={P['y']}[o1]")
    last='o1'
fc.append(f"[{last}][3:v]overlay=0:0,format=yuv420p[out]")
cmd=['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[out]']
if T is not None: cmd += ['-frames:v','1',out]
else: cmd += ['-map','2:a','-c:v','libx264','-crf','16','-preset','slow','-r','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
              '-c:a','copy','-t',str(DUR),'-movflags','+faststart',out]
subprocess.run(cmd, check=True); print('ok', out)
