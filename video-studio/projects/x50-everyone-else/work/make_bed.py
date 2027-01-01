"""Music bed from Suno take A (75.5 s). Take A's near-silence sits at 48-51.5 s and its tender swell starts on the beat at 52.31 s.
Our K5 ("already failed?") + the wordless hold run 53.8-58.2 s and J5 starts at 58.25 s, so 8 beats (period 0.766 s = 6.13 s) of the
firm section are repeated: a[0:40.10] + a[33.99:end], 0.25 s crossfade at a beat point. The dip then lands at 54-57.6 s and the swell
at 58.44 s (on "Neither")."""
import pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent.parent
src = str(P / "assets/gen/music_a.mp3")
h = .125
fc = (f"[0]atrim=0:{40.10 + h},asetpts=N/SR/TB[a];[0]atrim={33.99 - h},asetpts=N/SR/TB[b];"
      f"[a][b]acrossfade=d={2 * h}:c1=tri:c2=tri[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2",
                str(P / "assets/music_bed.wav")], check=True)
d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "assets/music_bed.wav")],
                   capture_output=True, text=True).stdout.strip()
print("bed", d, "s")
