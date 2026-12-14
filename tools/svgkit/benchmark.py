#!/usr/bin/env python3
"""Measure videos the same way (via rea-video breakdowns) and hold ours to the reference standard.

  benchmark.py profile <breakdown_dir>                     the numbers for one video
  benchmark.py build <out.json> <breakdown_dir>...         reference benchmark from several reference videos
  benchmark.py compare <breakdown_dir> [benchmark.json]    our video vs the benchmark -> compare.md next to the breakdown

A breakdown dir comes from: tools/rea/.venv/bin/rea-video decompose <video.mp4> -o <dir> --lang en --ocr-lang en
"""
import json, pathlib, statistics as st, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEFAULT_BENCH = ROOT / "video-studio/style/benchmark.json"

# what each metric means, which way is better, and what to change in svgkit when we are outside the range
METRICS = {
    "shots_per_min":     ("shot changes per minute", "Add or remove shots in the story file (one per narration beat)."),
    "median_shot_s":     ("median shot length, s", "Split long shots into a wide + a close-up, or merge very short ones."),
    "hard_cut_share":    ("share of hard cuts (vs dissolves)", "Cross-fade length is 0.25 s in engine.js render(); use hard cuts on energy beats."),
    "first_cut_s":       ("first cut, s", "The hook shot should change within the first 2-3 s."),
    "first_text_s":      ("first on-screen text, s", "Put a hook sticker on the first spoken line."),
    "subs_per_min":      ("caption lines per minute", "Caption phrase length is set in compile.py (3 words or punctuation)."),
    "words_per_sub":     ("words per caption line", "Change the 3-word phrase limit in compile.py captions."),
    "sub_height_px":     ("caption text height, px", "#caption font size in compile.py CSS."),
    "labels_per_min":    ("text labels / styled text per minute", "Add or trim stickers per shot."),
    "sfx_per_min":       ("sound effects per minute", "Add sfx lines per shot (pops are automatic on stickers)."),
    "sfx_on_text_share": ("share of text pop-ins that have a sound", "Every sticker already pops; add sounds on caption-free beats."),
    "voice_share":       ("share of the video with voice", "Tighten pauses in the script, or ask & answer pauses are too long."),
    "wpm":               ("narration words per minute", "Speed of the TTS voice (speed in work/kie/vo.json) or script length."),
    "music_bpm":         ("music tempo, BPM", "Music moods in the story file (synth.py)."),
    "music_under_voice_db": ("voice above music, dB", "music.volume in the story file."),
    "cuts_on_beat":      ("cuts on the beat", "Move shot 'from' cues by a few frames onto beats."),
}


HIGHER_OK = {"cuts_on_beat"}   # being above the range is not a problem for these


def profile(d):
    d = pathlib.Path(d)
    b = json.loads((d / "breakdown.json").read_text())
    dur = b["source"]["duration"] or 1
    mins = dur / 60
    shots = b["shots"]
    lens = [s["duration"] for s in shots]
    tr = b["summary"].get("transitions", {})
    cuts = sum(v for k, v in tr.items() if k not in ("start",))
    hard = tr.get("cut", 0) + tr.get("hard_cut", 0)
    P = b.get("packaging", {})
    cues = P.get("text_cues", [])
    subs = [c for c in cues if c.get("kind") == "subtitle"]
    labels = [c for c in cues if c.get("kind") in ("label", "huazi", "title")]
    words = [len(" ".join(c.get("lines") or [c.get("text", "")]).split()) for c in subs]
    A = b.get("audio", {})
    voice = A.get("voice", {})
    lv = b.get("stems", {}).get("level_db", {})
    ev = P.get("sfx_alignment", {}).get("events_with_sfx", {})
    tin = sum(v.get("total", 0) for k, v in ev.items() if k in ("subtitle_in", "label_in", "huazi_in", "sticker_in"))
    tws = sum(v.get("with_sfx", 0) for k, v in ev.items() if k in ("label_in", "huazi_in", "sticker_in"))
    tlab = sum(v.get("total", 0) for k, v in ev.items() if k in ("label_in", "huazi_in", "sticker_in"))
    voiced = voice.get("ratio", 0) * dur
    return {
        "name": d.name, "duration": round(dur, 1), "shots": len(shots),
        "shots_per_min": round(len(shots) / mins, 1),
        "median_shot_s": round(st.median(lens), 2) if lens else None,
        "hard_cut_share": round(hard / cuts, 2) if cuts else None,
        "first_cut_s": round(shots[1]["start"], 2) if len(shots) > 1 else None,
        "first_text_s": round(min((c["t0"] for c in cues), default=dur), 2),
        "subs_per_min": round(len(subs) / mins, 1),
        "words_per_sub": round(st.mean(words), 1) if words else None,
        "sub_height_px": round(st.median([c.get("line_h", 0) for c in subs]) * b["source"]["height"]) if subs else None,
        "labels_per_min": round((len(labels) + len(P.get("stickers", []))) / mins, 1),
        "sfx_per_min": round(len(A.get("sfx", {}).get("events", [])) / mins, 1),
        "sfx_on_text_share": round(tws / tlab, 2) if tlab else None,
        "voice_share": round(voice.get("ratio", 0), 2),
        # words per minute over the span the captions cover (the voice stem share under-counts quiet speech)
        "wpm": round(sum(words) / ((subs[-1]["t1"] - subs[0]["t0"]) / 60)) if len(subs) > 1 else None,
        "music_bpm": A.get("music", {}).get("tempo_bpm") if A.get("music", {}).get("present") else None,
        "music_under_voice_db": round(lv["vocals"] - lv["music"], 1) if "vocals" in lv and "music" in lv else None,
        "cuts_on_beat": A.get("cuts_on_beat_ratio"),
        "sub_band": st.mode([c.get("band", "?") for c in subs]) if subs else None,
        "text_pop_ins": tin,
    }


def build(out, dirs):
    profs = [profile(d) for d in dirs]
    bench = {"videos": [p["name"] for p in profs], "metrics": {}}
    for k in METRICS:
        vals = [p[k] for p in profs if p.get(k) is not None]
        if vals:
            bench["metrics"][k] = {"min": min(vals), "max": max(vals), "median": round(st.median(vals), 2)}
    bench["profiles"] = profs
    pathlib.Path(out).write_text(json.dumps(bench, indent=1))
    print(f"benchmark from {len(profs)} videos -> {out}")
    for k, v in bench["metrics"].items():
        print(f"  {METRICS[k][0]:42s} {v['min']} .. {v['max']} (median {v['median']})")


def compare(d, bench_path=DEFAULT_BENCH):
    bench = json.loads(pathlib.Path(bench_path).read_text())
    me = profile(d)
    rows, fixes = [], []
    for k, (label, fix) in METRICS.items():
        b = bench["metrics"].get(k)
        v = me.get(k)
        if not b or v is None:
            continue
        lo, hi = b["min"], b["max"]
        pad = abs(b["median"]) * .05                      # small tolerance (5% of the reference median)
        ok = lo - pad <= v <= hi + pad or (k in HIGHER_OK and v > hi)
        rows.append(f"| {label} | {v} | {lo} .. {hi} (median {b['median']}) | {'ok' if ok else ('LOW' if v < lo else 'HIGH')} |")
        if not ok:
            fixes.append(f"- **{label}**: ours {v}, references {lo}..{hi}. {fix}")
    md = (f"# {me['name']} vs reference benchmark\n\nReferences: {', '.join(bench['videos'])}\n\n"
          "| metric | ours | references | |\n|---|---|---|---|\n" + "\n".join(rows)
          + "\n\n## Outside the reference range\n\n" + ("\n".join(fixes) or "- none: every measured number sits inside the reference range") + "\n")
    (pathlib.Path(d) / "compare.md").write_text(md)
    print(md)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "profile":
        print(json.dumps(profile(sys.argv[2]), indent=1))
    elif cmd == "build":
        build(sys.argv[2], sys.argv[3:])
    elif cmd == "compare":
        compare(sys.argv[2], *(sys.argv[3:4]))
