"""Music bed: Suno take A (quiet hook, peak through the parable, dip under 'Me?', rise under the card), +5 dB over the card
(39.6 s to the end), short fade-out at the end."""
import pathlib, subprocess
P = pathlib.Path(__file__).resolve().parent.parent
G = 10 ** (5 / 20)
def win(a, b, r=.5):
    return (f"if(lt(t,{a - r:.2f}),0,if(lt(t,{a:.2f}),(t-{a - r:.2f})/{r},if(lt(t,{b:.2f}),1,if(lt(t,{b + r:.2f}),1-(t-{b:.2f})/{r},0))))")
env = f"1+({G:.3f}-1)*min(1,{win(39.6, 60)})"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "assets/gen/music_a.mp3"), "-af", f"volume='{env}':eval=frame,afade=t=out:st=44.9:d=2.5",
                "-ar", "48000", "-ac", "2", str(P / "assets/music_bed.wav")], check=True)
print("bed ok")
