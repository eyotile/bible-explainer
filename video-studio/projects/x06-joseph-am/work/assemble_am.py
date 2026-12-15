"""Assemble the Amharic dialogue track from one clip per line (assets/gen/Lnn_who.mp3).
Each clip is trimmed of edge silence, placed after a pause, and its words get times spread over the voiced
region by character count (Whisper can't time Amharic). Writes assets/vo.wav, work/vo_tx.json, work/lines.json."""
import json, subprocess, sys, pathlib, re
P = pathlib.Path(__file__).resolve().parents[1]
d = json.load(open(P / "work/script_am.json"))
import os
TEMPO = float(os.environ.get('TEMPO', '1.03'))   # natural pace (user found 15% too rushed); only a slight lift
PAUSE = [0, .3, .3, .35, .3, .35, .25, .3, .35, .3, .45, .45, .4, .3, .35, .3, .3, .5]
LEAD, TAIL = .3, .4
def voiced(f):
    """start/end of speech via silencedetect"""
    out = subprocess.run(["ffmpeg", "-i", str(f), "-af", "silencedetect=n=-50dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]; ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    s = ends[0] if starts and starts[0] < .05 and ends else 0.0
    e = starts[-1] if starts and (len(ends) < len(starts) or ends[-1] >= dur - .05) and starts[-1] > s else dur
    return max(0, s - .06), min(dur, e + .25), out   # keep the soft end of each sentence
t, parts, words, lines = LEAD, [], [], []
for k, ln in enumerate(d["lines"]):
    f = P / f"assets/gen/c/L{k:02d}_{ln['who']}.wav"
    s0, s1, sil = voiced(f)
    t += PAUSE[k]
    seg = P / f"work/.l{k:02d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}", "-i", str(f), "-af",
                    f"atempo={TEMPO},afade=t=in:d=0.02,afade=t=out:st={(s1 - s0) / TEMPO - .15:.3f}:d=0.15", "-ar", "48000", "-ac", "1", str(seg)], check=True)
    parts.append((seg, t))
    # inner pauses ("..." and sentence ends) from silencedetect inside the voiced region
    inner = [(float(a), float(b)) for a, b in zip(re.findall(r"silence_start: ([\d.]+)", sil), re.findall(r"silence_end: ([\d.]+)", sil)) if s0 + .05 < float(a) < s1 - .1]
    ws = ln["am"].split()
    span = (s1 - .08) - (s0 + .04) - sum(b - a for a, b in inner)
    w8 = [len(re.sub(r"[^\w]", "", w)) + 1 for w in ws]; tot = sum(w8)
    x = s0 + .04
    for w, n in zip(ws, w8):
        for a, b in inner:            # jump over a pause we are standing on
            if a - .02 <= x < b: x = b
        dd = span * n / tot
        words.append({"w": w, "s": round(t + (x - s0) / TEMPO, 3), "e": round(t + (x + dd - s0) / TEMPO, 3), "p": 1, "who": ln["who"]})
        x += dd
    lines.append({"k": k, "who": ln["who"], "s": round(t + .04 / TEMPO, 3), "e": round(t + (s1 - s0 - .08) / TEMPO, 3), "text": ln["am"]})
    t += (s1 - s0) / TEMPO
dur = t + TAIL
inp, fc = [], []
for i, (seg, at) in enumerate(parts):
    inp += ["-i", str(seg)]; fc.append(f"[{i}]adelay={int(at * 1000)}|{int(at * 1000)}[d{i}]")
fc.append("".join(f"[d{i}]" for i in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", "-ac", "1", str(P / "assets/vo.wav")], check=True)
for seg, _ in parts: seg.unlink()
json.dump({"source": "dialogue-am", "duration": round(dur, 3), "words": words}, open(P / "work/vo_tx.json", "w"), ensure_ascii=False, indent=1)
json.dump(lines, open(P / "work/lines.json", "w"), ensure_ascii=False, indent=1)
for l in lines: print(f'{l["k"]:2d} {l["who"]:8s} {l["s"]:6.2f}-{l["e"]:6.2f}  {l["text"][:40]}')
c = sum(l["e"] - l["s"] for l in lines if l["who"] != "narrator"); a = sum(l["e"] - l["s"] for l in lines)
print("total", round(dur, 2), "character share %.0f%%" % (100 * c / a))
