"""Append a black end-card frame (still image, fades in from black) to a finished video.
python add_endcard.py main.mp4 endcard.png out.mp4 [seconds]"""
import sys, subprocess
main, card, out = sys.argv[1:4]; dur = float(sys.argv[4]) if len(sys.argv) > 4 else 2.2
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", main,
    "-loop", "1", "-framerate", "30", "-t", str(dur), "-i", card,
    "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
    "-filter_complex",
    f"[1:v]scale=1080:1920,format=yuv420p,fade=t=in:st=0:d=0.5,setsar=1,fps=30[e];"
    f"[0:v]setsar=1,fps=30,format=yuv420p[m];[0:a]aresample=48000,aformat=channel_layouts=stereo[ma];"
    f"[m][ma][e][2:a]concat=n=2:v=1:a=1[v][a]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print("done", out)
