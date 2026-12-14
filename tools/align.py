#!/usr/bin/env python3
"""Word times for a TTS read when the exact script is known (no Whisper needed).

  align.py <project_dir> <who> <script.txt|kie_input.json> [--maxgap 0.55] [--tempo 1.0]

Reads assets/gen/vo_<who>.wav, shortens every pause longer than --maxgap to --maxgap, optionally speeds
the read up (--tempo, pitch kept), and writes assets/vo_<who>.wav (48 kHz mono) + work/tx_<who>.json in the
same format as `vs transcribe` (words: w, s, e, p), so tools/dialogue.py works unchanged.
Alignment: pauses found by silencedetect are matched (monotone DP) to punctuation in the script by
expected position; words between two matched pauses share the voiced time by length.
"""
import json, pathlib, re, subprocess, sys

NOISE, MIND = "-38dB", 0.18


def silences(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", f"silencedetect=noise={NOISE}:d={MIND}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(st, en))


def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                                capture_output=True, text=True).stdout)


def main():
    a = sys.argv[1:]
    opt = {"--maxgap": 0.55, "--tempo": 1.0}
    for k in list(opt):
        if k in a:
            i = a.index(k); opt[k] = float(a[i + 1]); del a[i:i + 2]
    P, who, src = pathlib.Path(a[0]), a[1], a[2]
    text = open(src).read()
    if src.endswith(".json"):
        d = json.loads(text)
        text = d.get("text") or " ".join(t["text"] for t in d["dialogue_turns"])
    raw = P / f"assets/gen/vo_{who}.wav"
    D = dur(raw)
    sil = [(s, e) for s, e in silences(raw)]
    # 1) shorten long pauses: build an ffmpeg concat of kept spans, and a time map raw -> new
    keep, t = [], 0.0
    for s, e in sil:
        if e - s > opt["--maxgap"]:
            cut0 = s + opt["--maxgap"] / 2; cut1 = e - opt["--maxgap"] / 2
            keep.append((t, cut0)); t = cut1
    keep.append((t, D))
    fc = "".join(f"[0]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS[k{i}];" for i, (x, y) in enumerate(keep))
    fc += "".join(f"[k{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1"
    if opt["--tempo"] != 1.0:
        fc += f",atempo={opt['--tempo']}"
    fc += "[o]"
    out = P / f"assets/vo_{who}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "1", str(out)], check=True)
    # 2) align on the new file
    N = dur(out)
    sil = [(s, e) for s, e in silences(out) if s > 0.05 and e < N - 0.05]
    lead = next((e for s, e in silences(out) if s <= 0.05), 0.0)
    tail = next((s for s, e in silences(out) if e >= N - 0.05), N)
    words = text.split()
    wt = [len(re.sub(r"[^\w']", "", w)) + 1.2 for w in words]
    punct = [i for i, w in enumerate(words[:-1]) if re.search(r"[.,:;!?…]$", w)]
    total_w = sum(wt)
    voiced = lambda x: x - lead - sum(max(0, min(e, x) - s) for s, e in sil if s < x)   # voiced time before x
    V = voiced(tail)
    cw = [sum(wt[:i + 1]) for i in range(len(words))]
    exp = [cw[j] / total_w * V for j in punct]
    g = [voiced(s) for s, e in sil]
    m, n, SKIP = len(g), len(punct), 0.6
    INF = 1e18
    # dp[i][j]: best cost using first i gaps and first j boundaries
    dp = [[INF] * (n + 1) for _ in range(m + 1)]; bk = [[None] * (n + 1) for _ in range(m + 1)]
    for j in range(n + 1):
        dp[0][j] = 0
    for i in range(1, m + 1):
        for j in range(0, n + 1):
            c = dp[i - 1][j] + SKIP + (sil[i - 1][1] - sil[i - 1][0]) * 0          # gap is a breath, not a boundary
            if c < dp[i][j]:
                dp[i][j], bk[i][j] = c, ("skip", j)
            if j > 0:
                if dp[i][j - 1] < dp[i][j]:
                    dp[i][j], bk[i][j] = dp[i][j - 1], ("nob", j - 1)
                c = dp[i - 1][j - 1] + (g[i - 1] - exp[j - 1]) ** 2
                if c < dp[i][j]:
                    dp[i][j], bk[i][j] = c, ("pair", j - 1)
    pairs, i, j = [], m, n
    while i > 0:
        kind, pj = bk[i][j]
        if kind == "pair":
            pairs.append((i - 1, j - 1)); i, j = i - 1, pj
        elif kind == "skip":
            i, j = i - 1, pj
        else:
            j = pj
    pairs.reverse()
    # anchors: (word index ending a chunk, chunk end time, next chunk start time)
    chunks, w0, t0 = [], 0, lead
    for gi, bj in pairs:
        chunks.append((w0, punct[bj], t0, sil[gi][0])); w0, t0 = punct[bj] + 1, sil[gi][1]
    chunks.append((w0, len(words) - 1, t0, tail))
    res = []
    for a0, a1, s0, s1 in chunks:
        inner = [(s, e) for s, e in sil if s0 < s and e < s1]
        spans, x = [], s0
        for s, e in inner:
            spans.append((x, s)); x = e
        spans.append((x, s1))
        L = sum(e - s for s, e in spans); W = sum(wt[a0:a1 + 1])

        def at(v):          # voiced offset -> real time inside this chunk
            for s, e in spans:
                if v <= e - s + 1e-9:
                    return s + v
                v -= e - s
            return s1
        acc = 0.0
        for k in range(a0, a1 + 1):
            d = wt[k] / W * L
            res.append({"w": words[k], "s": round(at(acc), 3), "e": round(at(acc + d) - .02, 3), "p": 0.9})
            acc += d
    json.dump({"source": str(out.relative_to(P)), "duration": round(N, 3), "language": "en", "backend": "align.py",
               "words": res}, open(P / f"work/tx_{who}.json", "w"), indent=1)
    # readable index for writing the dialogue plan
    lines, cur = [], []
    for k, w in enumerate(res):
        cur.append(k)
        if re.search(r"[.!?…:]$", w["w"]) or k == len(res) - 1:
            lines.append(f"[w{cur[0]}–w{cur[-1]}] {res[cur[0]]['s']:6.2f}-{res[cur[-1]]['e']:6.2f}  " + " ".join(res[c]["w"] for c in cur)); cur = []
    (P / f"work/tx_{who}.md").write_text(f"# {who}: {N:.2f}s (was {D:.2f}s), {len(sil)} pauses, {len(pairs)} matched to punctuation\n\n" + "\n".join(lines) + "\n")
    print(f"{who}: {D:.2f}s -> {N:.2f}s, {len(words)} words, {len(pairs)}/{len(sil)} pauses matched")


if __name__ == "__main__":
    main()
