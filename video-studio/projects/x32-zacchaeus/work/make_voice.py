#!/usr/bin/env python3
"""x32 voices: generated takes -> levelled role files -> word times -> plan.json -> assets/vo.wav (dialogue.py).

  python3 work/make_voice.py prep [--tempo narr=1.1,jesus=1.05,...]   # assets/gen/vo_<job>.wav -> assets/vo_<job>.wav (-16 LUFS) + transcribe
  python3 work/make_voice.py plan                                      # match script lines to word ranges, write plan.json, run dialogue.py
  python3 work/make_voice.py fake                                      # silent stand-ins with evenly spaced words (pipeline test only)

Story order (script.md): narrator lines are spread over three jobs; the crowd job holds two takes of one line (take 1 is used).
"""
import difflib, json, pathlib, re, subprocess, sys

P = pathlib.Path(__file__).resolve().parents[1]
ROOT = P.parents[2]
SRC = json.load(open(P / "work/lines_src.json"))
N, J, Z, C = SRC["narrator"], SRC["jesus"], SRC["zacchaeus"], SRC["crowd"]
# (job, text, pause before) in story order
ORDER = [("narr1", N[0], 0.0), ("narr1", N[1], 2.3), ("narr1", N[2], .6), ("narr1", N[3], .5),
         ("narr2", N[4], .7), ("jesus", J[0], .7), ("narr2", N[5], .6), ("crowd", C[0], .3),
         ("narr2", N[6], .6), ("narr2", N[7], 5.2), ("zac", Z[0], .5), ("jesus", J[1], .7),
         ("narr3", N[8], .9), ("narr3", N[9], .6)]
JOBS = ["narr1", "narr2", "narr3", "jesus", "zac", "crowd"]
TAKES = {}


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


def job_text(job):
    return TAKES.get(job) or [t for j, t, _ in ORDER if j == job]


def prep(tempos):
    for j in JOBS:
        src = next(P.glob(f"assets/gen/vo_{j}.mp3"), P / f"assets/gen/vo_{j}.wav")
        t = tempos.get(j, tempos.get(j.rstrip("123"), 1.0))
        af = (f"atempo={t}," if t != 1.0 else "") + "loudnorm=I=-16:TP=-1.5:LRA=11"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-ar", "48000", "-ac", "1", str(P / f"assets/vo_{j}.wav")], check=True)
    procs = [subprocess.Popen(["vs", "transcribe", str(P / f"assets/vo_{j}.wav"), "-o", str(P / f"work/tx_{j}"),
                               "--prompt", " ".join(job_text(j))], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) for j in JOBS]
    for j, p in zip(JOBS, procs):
        if p.wait():
            sys.exit(f"transcribe {j} failed: {p.stderr.read()[-400:]}")
    for j in JOBS:
        d = json.load(open(P / f"work/tx_{j}.json"))["words"]
        print(j, f"{d[-1]['e']:.1f}s", " ".join(w["w"] for w in d)[:160])


def ranges(job):
    """Word-index range [a, b] in tx_<job>.json for each line of the job (difflib alignment of script vs transcript)."""
    tx = json.load(open(P / f"work/tx_{job}.json"))["words"]
    have = [norm(w["w"]) for w in tx]
    want, owner = [], []
    for k, line in enumerate(job_text(job)):
        for w in line.split():
            if norm(w):
                want.append(norm(w)); owner.append(k)
    m = {}
    for blk in difflib.SequenceMatcher(None, want, have, autojunk=False).get_matching_blocks():
        for i in range(blk.size):
            m[blk.a + i] = blk.b + i
    out = []
    for k in range(len(job_text(job))):
        idx = [m[i] for i, o in enumerate(owner) if o == k and i in m]
        if not idx:
            sys.exit(f"{job}: line {k} not found in transcript")
        out.append([min(idx), max(idx)])
    return out


def plan():
    rng = {j: ranges(j) for j in JOBS}
    used = {j: 0 for j in JOBS}
    lines = []
    for j, text, pause in ORDER:
        a, b = rng[j][used[j]]; used[j] += 1
        lines.append({"who": j, "w": [a, b], "pause": pause})
    fix = {"zaccheus": "Zacchaeus", "zacheus": "Zacchaeus", "zakeus": "Zacchaeus", "forsomuch": "forsomuch", "today": "to day"}
    pl = {"lead": 0.05, "tail": 4.4, "fix": fix, "lines": lines}
    json.dump(pl, open(P / "work/plan.json", "w"), indent=1)
    subprocess.run(["python3", str(ROOT / "tools/dialogue.py"), str(P), str(P / "work/plan.json")], check=True)
    L = json.load(open(P / "work/lines.json"))
    for l in L:
        print(f"{l['s']:6.2f}-{l['e']:6.2f} {l['who']:6s} {l['text'][:90]}")
    tx = json.load(open(P / "work/vo_tx.json"))
    sp = sum(l["e"] - l["s"] for l in L)
    ch = sum(l["e"] - l["s"] for l in L if not l["who"].startswith("narr"))
    print(f"duration {tx['duration']:.1f}s, characters speak {ch / sp:.0%} of the speech")


def fake():
    import numpy as np
    for j in JOBS:
        words, t = [], .3
        for line in job_text(j):
            for w in line.split():
                words.append({"w": w, "s": round(t, 3), "e": round(t + .3, 3), "p": 1}); t += .36
            t += .6
        json.dump({"words": words}, open(P / f"work/tx_{j}.json", "w"))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=mono", "-t", f"{t + .5:.2f}",
                        str(P / f"assets/vo_{j}.wav")], check=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prep":
        tem = {}
        if "--tempo" in sys.argv:
            tem = {k: float(v) for k, v in (x.split("=") for x in sys.argv[sys.argv.index("--tempo") + 1].split(","))}
        prep(tem)
    elif cmd == "plan":
        plan()
    elif cmd == "fake":
        fake(); plan()
