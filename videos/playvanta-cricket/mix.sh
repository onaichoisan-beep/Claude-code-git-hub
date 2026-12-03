#!/bin/bash
# audio mix: VO + ducked BGM + 4 whooshes (peaks on cuts 14.56 19.62 29.32 37.30)
ffmpeg -v error -y -i vo_fixed.wav -i bgm.mp3 -i sfx/whoosh1.mp3 -i sfx/whoosh2.mp3 -i sfx/whoosh1.mp3 -i sfx/whoosh2.mp3 -filter_complex "
[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000,apad=whole_dur=43,asplit=2[vo][sc];
[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.34,afade=t=out:st=41.9:d=1.1,apad=whole_dur=43[bg0];
[bg0][sc]sidechaincompress=threshold=0.05:ratio=3:attack=25:release=400[bg];
[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.28,adelay=13630:all=1[w0];
[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0,adelay=18670:all=1[w1];
[4:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.28,adelay=28390:all=1[w2];
[5:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0,adelay=36350:all=1[w3];
[vo][bg][w0][w1][w2][w3]amix=inputs=6:normalize=0:duration=first,atrim=0:43,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad=whole_dur=43,atrim=0:43[a]" -map "[a]" -c:a pcm_s16le mix.wav
ffmpeg -v error -y -i playvanta_final.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 43 playvanta_v6.mp4
