"""Loudnorm each ElevenLabs line to -16 LUFS and join per role with 1 s gaps -> assets/vo_<who>.wav; writes work/el_segs.json."""
import json, runpy, subprocess, pathlib, sys
P = pathlib.Path(sys.argv[1]); L = runpy.run_path(str(P / "work/lines_final.py"))["L"]
segs, roles = {}, {}
for who, i, t, ref in L:
    out = P / f"work/.n_{i}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / f"assets/gen/L_{i}.mp3"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "1", str(out)], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout)
    roles.setdefault(who, []).append((i, out, d))
for who, items in roles.items():
    t, inp, fc = 0.5, [], []
    for k, (i, f, d) in enumerate(items):
        segs[i] = [who, round(t, 3), round(t + d, 3)]
        inp += ["-i", str(f)]; fc.append(f"[{k}]adelay={int(t*1000)}[d{k}]"); t += d + 1.0
    fc.append("".join(f"[d{k}]" for k in range(len(items))) + f"amix=inputs={len(items)}:normalize=0,apad=whole_dur={t:.2f},atrim=0:{t:.2f}[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-ar", "48000", "-ac", "1", str(P / f"assets/vo_{who}.wav")], check=True)
    print(who, len(items), "lines", round(t, 1), "s")
json.dump(segs, open(P / "work/el_segs.json", "w"), indent=1)
for f in (P / "work").glob(".n_*.wav"): f.unlink()
