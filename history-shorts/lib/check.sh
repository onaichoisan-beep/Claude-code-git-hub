#!/bin/bash
# ./lib/check.sh <ep> : sanity checks on the finished files
D=$(mktemp -d); f=out/$1.mp4
for q in $f out/$1-small.mp4; do ffprobe -v error -select_streams v -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames,duration -of csv=p=0 $q; done
(ffmpeg -hide_banner -nostats -i $f -vf "scale=270:-2,blackdetect=d=0.15,freezedetect=n=-60dB:d=0.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ +I: |^ +Peak:") &
ffmpeg -v error -i $f -vf "fps=1.1,scale=200:-2,tile=12x5" -frames:v 1 $D/m.png &
python3 - $f <<'P' &
import sys
from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8',cpu_threads=2);import subprocess,numpy as np;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
print('HEARD:',' '.join(s.text.strip() for s in m.transcribe(a,beam_size=1)[0]))
P
wait; echo $D/m.png
