"""Music bed: Suno take A, +5 dB (0.5 s ramps) in the breath (12.7-15.0 s) and under the hold + verse card (28.1 s-end),
so the score carries the wordless beats while staying ducked under the voice; trimmed to the video with a 1.8 s fade."""
import pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent.parent
DUR = 33.64
G = 10 ** (5 / 20)
def win(a, b, r=.5):
    return (f"if(lt(t,{a - r:.2f}),0,if(lt(t,{a:.2f}),(t-{a - r:.2f})/{r},if(lt(t,{b:.2f}),1,if(lt(t,{b + r:.2f}),1-(t-{b:.2f})/{r},0))))")
env = f"1+({G:.3f}-1)*min(1,{win(12.75, 14.95)}+{win(28.2, 40)})"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "assets/gen/music_a.mp3"), "-af",
                f"volume='{env}':eval=frame,atrim=0:{DUR},afade=t=out:st={DUR - 1.8:.2f}:d=1.8",
                "-ar", "48000", "-ac", "2", str(P / "assets/music_bed.wav")], check=True)
print("bed ok")
