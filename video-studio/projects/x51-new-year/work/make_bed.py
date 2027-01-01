"""Music bed: Suno take A, +6 dB (0.5 s ramps) in the two wordless stretches (montage 5.6-12.1 s, sunrise + verse 18.9 s-end),
so the score carries the picture there while staying ducked under the dialogue."""
import pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent.parent
G = 10 ** (6 / 20)
def win(a, b, r=.5):
    return (f"if(lt(t,{a - r:.2f}),0,if(lt(t,{a:.2f}),(t-{a - r:.2f})/{r},if(lt(t,{b:.2f}),1,if(lt(t,{b + r:.2f}),1-(t-{b:.2f})/{r},0))))")
env = f"1+({G:.3f}-1)*min(1,{win(5.9, 12.0)}+{win(19.1, 40)})"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "assets/gen/music_a.mp3"), "-af", f"volume='{env}':eval=frame",
                "-ar", "48000", "-ac", "2", str(P / "assets/music_bed.wav")], check=True)
print("bed ok")
