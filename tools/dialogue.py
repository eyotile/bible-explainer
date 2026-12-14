#!/usr/bin/env python3
"""Build one dialogue track from per-voice recordings.

usage: dialogue.py <project_dir> <plan.json>
plan: {"lines": [{"who": "leah", "w": [0, 4], "pause": 0.5}, ...], "lead": 0.6, "tail": 0.6, "fix": {"wanna": "want to"}}
Each voice has assets/vo_<who>.wav and work/tx_<who>.json (word times). Lines are cut on word boundaries
(a little room before the first word, breath trimmed after the last), placed in order with the given pause
before each, and written to assets/vo.wav + work/vo_tx.json (words carry "who") + work/lines.json.
"""
import json, pathlib, subprocess, sys

P = pathlib.Path(sys.argv[1]); plan = json.load(open(sys.argv[2]))
fix = plan.get("fix", {})
t, parts, words, lines = plan.get("lead", .6), [], [], []
for k, ln in enumerate(plan["lines"]):
    who = ln["who"]; tx = json.load(open(P / f"work/tx_{who}.json"))["words"]
    a, b = ln["w"]
    s0 = max(0, tx[a]["s"] - .06); s1 = tx[b]["e"] + .12
    t += ln.get("pause", .5)
    seg = P / f"work/.line{k:02d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}", "-i", str(P / f"assets/vo_{who}.wav"),
                    "-af", "afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.05" % (s1 - s0 - .05), "-ar", "48000", "-ac", "1", str(seg)], check=True)
    parts.append((seg, t))
    for w in tx[a:b + 1]:
        words.append({"w": fix.get(w["w"].strip(",.?!").lower(), None) and (fix[w["w"].strip(",.?!").lower()] + w["w"][len(w["w"].rstrip(",.?!")):]) or w["w"],
                      "s": round(t + w["s"] - s0, 3), "e": round(t + w["e"] - s0, 3), "p": w.get("p", 1), "who": who})
    lines.append({"k": k, "who": who, "s": round(t + tx[a]["s"] - s0, 3), "e": round(t + tx[b]["e"] - s0, 3),
                  "text": " ".join(w["w"] for w in words if w["s"] >= t - .01)})
    t += s1 - s0
dur = t + plan.get("tail", .6)
inp, fc = [], []
for i, (seg, at) in enumerate(parts):
    inp += ["-i", str(seg)]; fc.append(f"[{i}]adelay={int(at * 1000)}|{int(at * 1000)}[d{i}]")
fc.append("".join(f"[d{i}]" for i in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", "-ac", "1",
                str(P / "assets/vo.wav")], check=True)
for seg, _ in parts:
    seg.unlink()
json.dump({"source": "dialogue", "duration": round(dur, 3), "words": words}, open(P / "work/vo_tx.json", "w"), indent=1)
json.dump(lines, open(P / "work/lines.json", "w"), indent=1)
for ln in lines:
    print(f'{ln["k"]:2d} {ln["who"]:6s} {ln["s"]:6.2f}-{ln["e"]:6.2f}  {ln["text"]}')
print("total", round(dur, 2))
