"""Music bed from Suno take A (69.6 s) for the 76.6 s cut.
Take A resolves on a D pedal from 56.1 s. The dialogue ran longer than planned, so the D-pedal swell is extended on the beat grid
(period 0.4877 s): a[0:62.46] + a[56.12:62.46] + a[59.05:end], 0.25 s crossfades at beat points. Then an 7 dB dip (0.4 s ramps)
under Leah's "That's... really hard to hear." (lines.json k=10), the quiet before the payoff."""
import json, pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
src = str(P / "assets/gen/music_a.mp3")
h = .125
fc = (f"[0]atrim=0:{62.46 + h},asetpts=N/SR/TB[a];[0]atrim={56.12 - h}:{62.46 + h},asetpts=N/SR/TB[b];"
      f"[0]atrim={59.05 - h},asetpts=N/SR/TB[c];[a][b]acrossfade=d={2 * h}:c1=tri:c2=tri[ab];[ab][c]acrossfade=d={2 * h}:c1=tri:c2=tri[m];")
a, b = L[10]["s"] - .3, L[10]["e"] + .6
g = 10 ** (-7 / 20)
env = (f"if(lt(t,{a - .4:.2f}),1,if(lt(t,{a:.2f}),1-(1-{g:.3f})*(t-{a - .4:.2f})/0.4,if(lt(t,{b:.2f}),{g:.3f},"
       f"if(lt(t,{b + .4:.2f}),{g:.3f}+(1-{g:.3f})*(t-{b:.2f})/0.4,1))))")
fc += f"[m]volume='{env}':eval=frame[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2",
                str(P / "assets/music_bed.wav")], check=True)
d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "assets/music_bed.wav")],
                   capture_output=True, text=True).stdout.strip()
print("bed", d, "s; dip", round(a, 2), round(b, 2))
