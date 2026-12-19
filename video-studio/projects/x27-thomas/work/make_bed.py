"""x27 music bed: synth score that follows the story beats, ducked under the voice (vo.wav padded to the full
length, so the bed keeps playing under the verse card). Run from the repo root: python3 video-studio/projects/x27-thomas/work/make_bed.py"""
import pathlib, subprocess, sys
P = pathlib.Path(__file__).resolve().parents[1]
ROOT = P.parents[2]
DUR = 96.4
ITEMS = ["0:hook_minor:0.8", "6.2:sad:0.7", "16.5:rise:0.7", "23.2:tears:0.6", "27.6:dream:0.6", "33.8:tense:0.6",
         "41.0:void:0.6", "43.3:rise:0.8", "46.1:glory:0.9", "52.8:tender:0.8", "66.4:slowmo:0.8", "71.8:promise:0.9",
         "76.0:warm:0.9", "84.2:tender:0.9", "90.4:promise:1.0"]
score = P / "assets/score_x27.wav"
subprocess.run(["/root/.cache/video-studio/venv/bin/python", "-I", str(ROOT / "tools/svgkit/synth.py"), "score", str(score), str(DUR), *ITEMS], check=True)
# smooth dip of DIP dB under each spoken line (0.25 s ramps), never to silence (the rule: dip 5-10 dB, keep playing)
import json
DIP, R = 8.0, 0.25
lines = json.load(open(P / "work/lines.json"))
duck = "+".join(f"clip(min((t-{l['s'] - R:.2f})/{R},({l['e'] + R:.2f}-t)/{R}),0,1)" for l in lines)
g = f"pow(10,-{DIP}/20*min(1,{duck}))"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(score), "-af",
                f"aresample=48000,aformat=channel_layouts=stereo,volume='{g}':eval=frame",
                str(P / "assets/bed_x27.wav")], check=True)
print("bed:", P / "assets/bed_x27.wav")
