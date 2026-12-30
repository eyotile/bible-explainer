"""Music bed: Suno take B with an 8 dB dip (0.4 s ramps) under Jesus's John 8:7 line (lines.json k=7)."""
import json, pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
a, b = L[7]["s"] - .5, L[7]["e"] + .4
g = 10 ** (-8 / 20)
env = (f"if(lt(t,{a - .4:.2f}),1,if(lt(t,{a:.2f}),1-(1-{g:.3f})*(t-{a - .4:.2f})/0.4,if(lt(t,{b:.2f}),{g:.3f},"
       f"if(lt(t,{b + .4:.2f}),{g:.3f}+(1-{g:.3f})*(t-{b:.2f})/0.4,1))))")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "assets/gen/music_b.mp3"), "-af", f"volume='{env}':eval=frame",
                "-ar", "48000", "-ac", "2", str(P / "assets/music_bed.wav")], check=True)
print("bed dip", round(a, 2), round(b, 2))
