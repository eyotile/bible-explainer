"""Place the three lines on the timeline (gaps per playbook v2), write assets/vo.wav + work/vo_tx.json + work/lines.json."""
import json, subprocess
LINES = [("martha", 0.0), ("jesus1", 7.45), ("jesus2", 22.2)]
WHO = {"martha": "martha", "jesus1": "jesus", "jesus2": "jesus"}
FIX = {"martha": {1: "dost", 13: "alone?", 20: "me."}}
words, lines, inputs, filt = [], [], [], []
for k, (n, at) in enumerate(LINES):
    d = json.load(open(f"work/tx_{n}.json"))
    ws = d["words"]
    for i, w in enumerate(ws):
        txt = FIX.get(n, {}).get(i, w["w"])
        words.append({"w": txt, "s": round(w["s"] + at, 3), "e": round(w["e"] + at, 3), "p": 0.9, "who": WHO[n]})
    lines.append({"who": WHO[n], "s": round(at + ws[0]["s"], 3), "e": round(at + ws[-1]["e"], 3), "text": " ".join(FIX.get(n, {}).get(i, w["w"]) for i, w in enumerate(ws))})
    inputs += ["-i", f"assets/vo_{n}.wav"]
    filt.append(f"[{k}]adelay={int(at*1000)}:all=1[a{k}]")
dur = 24.4
fc = ";".join(filt) + ";" + "".join(f"[a{k}]" for k in range(len(LINES))) + f"amix=inputs={len(LINES)}:normalize=0,apad=whole_dur={dur},atrim=0:{dur},alimiter=limit=0.85[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "1", "assets/vo.wav"], check=True)
json.dump({"source": "dialogue", "duration": dur, "words": words}, open("work/vo_tx.json", "w"), indent=0)
json.dump(lines, open("work/lines.json", "w"), indent=1)
for l in lines: print(l)
