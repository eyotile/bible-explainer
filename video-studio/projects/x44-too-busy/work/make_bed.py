"""Music bed: Suno take B re-cut to the picture. 0-18.9 s as composed (busy pulse -> tension), a hard drop on the punch
cut to the collapse (18.9 s), near-silence (the same take at -22 dB) under "I can't do this anymore", then the take's warm
entrance (from 20.3 s) re-enters at 22.3 s just before Jesus speaks, so its bloom lands on the hug (~30 s); fade at the end."""
import pathlib, subprocess, sys
P = pathlib.Path(__file__).resolve().parent.parent
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 37.3
SRC = P / "assets/gen/music_b.mp3"
A, B, C0 = 18.9, 22.3, 20.3
fc = (f"[0]atrim=0:{A + .05},afade=t=out:st={A - .1:.2f}:d=0.15[a];"
      f"[0]atrim={A}:{B + .4},asetpts=PTS-STARTPTS,volume=-22dB,afade=t=in:d=0.3,afade=t=out:st={B - A:.2f}:d=0.4,adelay={int(A * 1000)}|{int(A * 1000)}[b];"
      f"[0]atrim={C0}:{C0 + DUR - B},asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st={DUR - B - 2.2:.2f}:d=2.2,adelay={int(B * 1000)}|{int(B * 1000)}[c];"
      f"[a][b][c]amix=inputs=3:normalize=0,atrim=0:{DUR}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2",
                str(P / "assets/music_bed.wav")], check=True)
print("bed ok", DUR)
