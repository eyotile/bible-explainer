#!/usr/bin/env python3
"""One command per step, small output (cheap to read).

  story.py build  <story.yaml> [--full]    compile (cached steps) + fast lint + preview sheet (one image); --full: browser check
  story.py check  <story.yaml>             full browser check (layout/runtime, ~50 s) when a layout looks wrong
  story.py ship   <story.yaml> [--engine native|hf]   build + final render + QA + keyframe sheet in one call (the normal last step);
                                           native renders are checked against HyperFrames (parity, 6 frames) and redone with hf on a FAIL
  story.py sheet  <story.yaml> [n]         preview sheet only (n frames, default 12)
  story.py render <story.yaml> [--draft] [--engine native|hf]   draft: fast low-res check; default: delivery mp4 + post copy
                                           native (default when built): tools/fastrender, no browser per frame; hf: HyperFrames
  story.py parity <story.yaml> [n]         render n frames (default 8) with both engines; FAIL if any full-frame SSIM < 0.98
  story.py bench  <story.yaml> [t0 t1]     time a short window with 1 and 3 workers (frames per second)
  story.py qa     <story.yaml>             checks on the rendered post: loudness, black/frozen, flashes, safe zones,
                                           cut rate, authoring log; writes qa_report.md + qa_keyframes.jpg to look at
  story.py guard  <story.yaml>             variation guard: compare this episode with recent ones (repeat risk)
  story.py register <story.yaml>           add this episode to the channel log after posting
  story.py study <video.mp4> <name>        break down a reference video with rea-video (research/breakdowns/<name>)
  story.py standard <story.yaml>           break down our rendered post with rea-video and compare it with the
                                           reference benchmark (video-studio/style/benchmark.json) -> compare.md
"""
import datetime, json, pathlib, re, subprocess, sys, time
KIT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))
from compile import compile_story, load, look_vf   # noqa: E402

VS = "/home/user/video-studio-claude-plugin/plugins/video-studio/bin"


def _headless_shell():
    """chrome-headless-shell lets HyperFrames use BeginFrame capture (~25% faster than the screenshot fallback)."""
    import glob, os
    if os.environ.get("HYPERFRAMES_BROWSER_PATH"):
        return os.environ["HYPERFRAMES_BROWSER_PATH"]
    for pat in ("/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell",
                os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell")):
        hits = sorted(glob.glob(pat))
        if hits:
            return hits[-1]
    return ""


ENV = {**__import__("os").environ, "PATH": VS + ":" + __import__("os").environ["PATH"]}
if _headless_shell():
    ENV["HYPERFRAMES_BROWSER_PATH"] = _headless_shell()


def _hf_bin():
    """Stage 0: call the installed HyperFrames CLI directly; `npx --yes hyperframes` spends ~5 s per call on a registry lookup."""
    import glob, os, shutil
    if os.environ.get("VS_HF_CMD"):
        return os.environ["VS_HF_CMD"]
    hits = sorted(glob.glob(os.path.expanduser("~/.npm/_npx/*/node_modules/.bin/hyperframes")), key=os.path.getmtime)
    return hits[-1] if hits else (shutil.which("hyperframes") or "npx --yes hyperframes")


HF = _hf_bin()
ENV["VS_HF_CMD"] = HF                       # `vs hf render` uses it too
FAST = KIT.parent / "fastrender"


def native_ready():
    return (FAST / "node_modules/playwright-core").exists() and (FAST / "rs/target/release/fastraster").exists()


def engine_of(argv):
    """--engine native|hf; default native when tools/fastrender is built (tools/setup.sh), else hf. SVGKIT_ENGINE overrides the default."""
    import os
    if "--engine" in argv:
        return argv[argv.index("--engine") + 1]
    e = os.environ.get("SVGKIT_ENGINE")
    return e or ("native" if native_ready() else "hf")


def sh(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, env=ENV)


def lint(out):
    """Fast gate for every build (~4 s): static lint only. The full browser check is `story.py check` (~2 min)."""
    r = sh(f"{HF} lint --json", cwd=out)
    try:
        j = json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:
        print("lint: could not parse"); return
    bad = [f"{f.get('code')}: {(f.get('message') or '')[:120]}" for f in j.get("findings", []) if f.get("severity") == "error"]
    print("lint:", "OK (0 errors)" if not bad else "\n  ".join(["ERRORS"] + bad))


def check(out):
    r = sh(f"{HF} check --json --no-craft --no-contrast", cwd=out)
    try:
        j = json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:
        print("check: could not parse"); return
    bad = []
    for k, v in j.items():
        if isinstance(v, dict) and "errorCount" in v:
            for f in v.get("findings", []):
                if f.get("severity") == "error":
                    bad.append(f"{k}:{f.get('code')}: {(f.get('message') or '')[:120]}")
    print("check:", "OK (0 errors)" if not bad else "\n  ".join(["ERRORS"] + bad))


def sheet(out, dur, n=12):
    ts = ",".join(f"{dur * (i + .5) / n:.2f}" for i in range(n))
    sh(f"{HF} snapshot --at {ts} --json", cwd=out)
    d = sorted((out / ".hyperframes/artifacts/snapshots").iterdir(), key=lambda p: p.stat().st_mtime)[-1]
    frames = sorted(d.glob("frame-*.png"))[:n]
    ins = " ".join(f"-i {f}" for f in frames)
    fl = "".join(f"[{i}]scale=216:384,setsar=1[v{i}];" for i in range(len(frames)))
    lay = "|".join(f"{(i % 6) * 216}_{(i // 6) * 384}" for i in range(len(frames)))
    target = out / "preview_sheet.jpg"
    sh(f"ffmpeg -v error -y {ins} -filter_complex \"{fl}{''.join(f'[v{i}]' for i in range(len(frames)))}xstack=inputs={len(frames)}:layout={lay}\" {target}")
    print("sheet:", target, "| times:", ts)


def render(spec, S, out, draft=False, engine="hf"):
    name = pathlib.Path(spec).stem
    dst = out / (f"{name}_draft.mp4" if draft else f"{name}_master.mp4")
    t_start = time.time()
    r = None
    if engine == "native":
        if not native_ready():
            print("render: native engine not built (bash tools/setup.sh); using hf")
            engine = "hf"
        else:
            # delivery: grain composited per frame and the post encoded once (no second pass over the master)
            grain = out / "assets/paper_grain.png"
            post = out / f"{name}_post.mp4"
            extra = (f" --grain {grain}" if S.get("grain", False) and grain.exists() else "") + " --crf 19 --preset faster"
            if look_vf(S) and not draft:
                extra += f" --vf '{look_vf(S)}'"     # grade v2 (story `look:`), in the one delivery encode
            mb = S.get("motion_blur")       # opt-in (cinetic study): {samples: 4, shutter: 0.5}; native engine only
            if mb and not draft:
                # adaptive (motion_preset: cinematic): only frames whose camera/layers/puppet parts travel more than
                # `threshold` px over the shutter get sub-frames (about one per `step` px); without it every frame does
                extra += (f" --samples {int(mb.get('samples', 4))} --shutter {float(mb.get('shutter', .5))}"
                          f" --adapt {float(mb.get('threshold', 4)) if mb.get('adaptive') else 0} --step {float(mb.get('step', 3))}")
            target = dst if draft else post
            target.unlink(missing_ok=True)
            r = sh(f"node {FAST / 'render.mjs'} {out} {target} --fps {15 if draft else 30}{'' if draft else extra}")
            if r.returncode != 0 or not target.exists():
                print("render: native failed, falling back to hf:", (r.stderr or "")[-300:])
                engine = "hf"
            else:
                print("render: native |", (r.stderr.strip().splitlines() or [""])[-1])
                print("render:", target, "[native] ok", f"({time.time() - t_start:.0f}s)")
                return True
    if engine == "hf":
        if S.get("motion_blur") and not draft:
            print("render: motion_blur is native-only; the hf render has no sub-frame blur (whip blur, depth of field, handheld still apply)")
        r = sh(f"vs hf render -o {dst} --fps {15 if draft else 30} {'--quality draft' if draft else ''}", cwd=out)
    if not draft:
        post = out / f"{name}_post.mp4"
        # paper grain goes on here, in the encode: as a live overlay in the page it cost ~80 ms per frame
        grain = out / "assets/paper_grain.png"
        lk = look_vf(S)          # grade v2 (story `look:`): contrast/saturation, warm/cool split, gentle vignette
        gr = (f"-i {grain} -filter_complex \"[0:v][1:v]overlay=format=auto{',' + lk if lk else ''},format=yuv420p[v]\" -map [v] -map 0:a"
              if S.get("grain", False) and grain.exists() else (f"-vf '{lk},format=yuv420p'" if lk else "-pix_fmt yuv420p"))
        sh(f"ffmpeg -v error -y -i {dst} {gr} -c:v libx264 -crf 19 -preset faster -c:a aac -b:a 192k -movflags +faststart -map_metadata -1 {post}")
        dst = post
    print("render:", dst, f"[{engine}]", "ok" if dst.exists() else r.stderr[-400:], f"({time.time() - t_start:.0f}s)")
    return dst.exists()


def parity(out, n=8):
    """Native vs HyperFrames on n frames (full-frame SSIM, threshold 0.98). True on PASS."""
    r = sh(f"node {FAST / 'parity.mjs'} {out} --n {n}")
    print("\n".join(l for l in (r.stdout or "").splitlines() if l.startswith("parity:")) or (r.stderr or "")[-400:])
    return r.returncode == 0


REG = KIT.parent.parent / "video-studio/episodes.jsonl"
REA = KIT.parent / "rea/.venv/bin/rea-video"
BREAK = KIT.parent.parent / "research/breakdowns"


def rea_decompose(video, dst):
    """rea-video breakdown: shots, cuts, captions, stickers, sound effects, music, voice (no VLM; ~6 s per video second)."""
    r = subprocess.run([str(REA), "decompose", str(video), "-o", str(dst), "--lang", "en", "--ocr-lang", "en"], capture_output=True, text=True)
    if not (pathlib.Path(dst) / "breakdown.json").exists():
        raise SystemExit("rea-video failed: " + r.stderr[-500:])
    return dst


def bench(out, t0, t1):
    for w in (1, 3):
        s = time.time()
        sh(f"{HF} render -o /tmp/svgkit_bench.mp4 --start {t0} --end {t1} --workers {w}", cwd=out)
        dt = time.time() - s
        print(f"bench: workers={w} {t1 - t0:.1f}s of video ({(t1 - t0) * 30:.0f} frames) in {dt:.1f}s = {(t1 - t0) * 30 / dt:.1f} fps")


def probe(cmd):
    return sh(cmd).stderr


def qa(out, name):
    post = out / f"{name}_post.mp4"
    if not post.exists():
        print("qa: render first (no", post.name, ")"); return
    ep = json.loads((out / "episode.json").read_text())
    lay = json.loads((out / "qa_layout.json").read_text())
    rep, bad = [], 0

    def item(ok, text):
        nonlocal bad
        bad += 0 if ok else 1
        rep.append(f"- {'PASS' if ok else 'FIX '} {text}")
    dur = float(sh(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {post}").stdout or 0)
    item(abs(dur - ep["dur"]) < .5, f"duration {dur:.2f}s (story {ep['dur']}s)")
    # the four full-length decodes run at the same time (they were ~45 s one after another)
    from concurrent.futures import ThreadPoolExecutor
    lo = "scale=270:480"
    with ThreadPoolExecutor(4) as ex:
        jobs = [ex.submit(probe, f"ffmpeg -nostats -i {post} -af ebur128=peak=true -vn -f null -"),
                ex.submit(probe, f"ffmpeg -nostats -i {post} -vf {lo},blackdetect=d=0.3:pix_th=0.06 -an -f null -"),
                ex.submit(probe, f"ffmpeg -nostats -i {post} -vf {lo},freezedetect=n=0.002:d=2 -an -f null -"),
                ex.submit(lambda: sh(f"ffprobe -v error -f lavfi -i \"movie={post},scale=270:480,signalstats\" -show_entries frame_tags=lavfi.signalstats.YAVG -of csv=p=0").stdout)]
        e, b, f, y = [j.result() for j in jobs]
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); TP = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    item(-16 <= I <= -12 and TP <= -0.5, f"loudness {I} LUFS, true peak {TP} dBFS (target -14, peak <= -0.5)")
    nb = len(re.findall(r"black_start", b))
    item(nb == 0, f"black segments: {nb}")
    fr = re.findall(r"freeze_start: ([\d.]+)", f)
    late = [x for x in fr if float(x) < ep["dur"] - 6]
    item(not late, f"frozen picture > 2 s before the end card: {', '.join(late) or 'none'}")
    # flashes: big jumps in brightness between frames (photosensitivity guide: no more than 3 per second)
    y = y.split()
    ys = [float(v.strip(",")) for v in y if v.strip(",")]
    jumps = [i for i in range(1, len(ys)) if abs(ys[i] - ys[i - 1]) > 40]
    worst = max((sum(1 for j in jumps if i <= j < i + 30) for i in range(0, len(ys), 15)), default=0)
    item(worst <= 3, f"flashes: {len(jumps)} big brightness jumps, worst {worst} in one second (max 3)")
    cpm = len(lay["shots"]) / (ep["dur"] / 60)
    item(6 <= cpm <= 24, f"shot changes: {cpm:.1f} per minute (6-24: calm for kids, up to the reference median of 24)")
    if lay.get("caption_style") == "story":   # grown-up dialogue format: one place on purpose, light carries the change
        item(len(ep["moods"]) >= 2, f"visual change (story format): {len(ep['scenes'])} scene(s), {len(ep['moods'])} moods")
    else:
        item(len(ep["scenes"]) >= 3 and len(ep["moods"]) >= 2, f"visual variety: {len(ep['scenes'])} scenes, {len(ep['moods'])} moods")
        item(ep["asks"] >= 1, f"ask & answer beats: {ep['asks']}")
    # safe zones: overlays and text inside the area platform buttons don't cover
    page = (out / "compositions/story.html").read_text()
    off = []
    for m in re.finditer(r'<div id="(ov\d+)" class="ov ([a-z ]+)" style="left:(\d+)px;top:(\d+)px(?:;font-size:(\d+)px)?[^"]*"><span[^>]*>([^<]*)', page):
        oid, cls, x, yy, size, text = m.groups()
        x, yy, size = int(x), int(yy), int(size or 60)
        text = __import__('html').unescape(text)
        half = len(text) * size * .27 + 24   # bold caps ~0.58 em per letter, plus padding
        if x - half < 60 or x + half > 940 or yy < 230 or yy > 1480:
            off.append(f"{oid} '{text}'")
    item(not off, f"safe zones (stickers inside 60..940 x 230..1480, clear of Reels/TikTok/Shorts buttons): {', '.join(off) or 'all inside'}")
    # mix: voice must stay clearly on top (music + effects at least 15 LU under the voice)
    mx = lay.get("mix") or {}
    if "gap" in mx:
        item(mx["gap"] >= 15, f"voice over music: {mx['gap']} LU gap (voice {mx['voice']} / music+fx {mx['bed']} LUFS; need >= 15)")
    # ending: the whole script is read, then a held ending; nothing stops mid-thought
    st = json.loads((out / "compositions/story.html").read_text().split("const STORY = ")[1].split(";\n")[0])
    lw = max(w["e"] for c in st["caps"] for w in c["w"]) if st["caps"] else 0
    tx_last = lay.get("last_word", lw)
    item(dur - tx_last >= 1.8 and abs(lw - tx_last) < .05,
         f"complete ending: last word at {tx_last:.2f}s, {dur - tx_last:.2f}s held after it (>= 1.8), every word captioned")
    # captions: one style, at most 2 lines, inside the safe band
    style = lay.get("caption_style", "kids")
    size, width, lh = (56, 800, 68) if style == "story" else (68 * 1.1, 800, 76)   # kids: key words land 1.22x
    per = .56 if style == "story" else .6
    worst = max((sum(len(__import__("html").unescape(w["w"])) + 1 for w in c["w"]) for c in st["caps"]), default=0)
    lines = -(-int(worst * size * per) // width)
    bottom = lay["caption_top"] + lines * lh
    item(lines <= 2 and bottom <= 1480, f"captions ({style}): longest phrase {worst} chars = {lines} line(s), bottom at y {bottom} (<= 1480)")
    hdr = re.findall(r'class="ov hdr" style="left:\d+px;top:(\d+)px', page)
    item(all(int(h) >= 220 for h in hdr), f"header clear of the platform top bar: {', '.join(hdr) or 'no header'}")
    nst = len(re.findall(r'class="ov stk', page))
    item(nst <= max(1, round(ep["dur"] / 12)), f"on-screen stickers: {nst} (at most 1 per 12 s, nothing random)")
    if "const R2 = (" in page:   # rig v2 (cinematic): every puppet in the story posed at its extremes, no holes or cracks
        pups = sorted(set(re.findall(r'assets/pp/([a-z0-9_]+)-v2_', page)))
        vec = sorted(set(re.findall(r'assets/pp/([a-z0-9_]+)-v3_', page)))   # vector arms: their code arms at full size too
        rc = sh(f"{sys.executable} {KIT.parents[1] / 'tools/rig_check.py'} {' '.join(pups)}{' --vector ' + ' '.join(vec) if vec else ''} --out {out / 'rig_check.jpg'}")
        fails = [l.split(":")[1].strip() for l in rc.stdout.splitlines() if l.startswith("rig_check: ") and l.endswith(": FAIL")]
        item(rc.returncode == 0, f"rig check (rig v2, {len(pups)} puppets at extreme poses{'; vector arms: ' + ', '.join(vec) if vec else ''}): "
             f"{'no holes or cracks' if not fails else 'FAIL ' + ', '.join(fails)} ({out / 'rig_check.jpg'})")
    log = (out / "authoring_log.md").read_text()
    item("(none recorded" not in log, "authoring log has human decisions")
    item(True, f"KJV verse card {ep.get('verse')} (checked word-for-word at compile)" if ep.get("verse")
         else "no verse card (scripture spoken in the narration only)")
    # keyframes for a look: two per shot
    ts = []
    for s_ in lay["shots"]:
        ts += [s_["t0"] + (s_["t1"] - s_["t0"]) * k for k in (.33, .75)]
    sheet = out / "qa_keyframes.jpg"
    tmp = out / ".qa"; tmp.mkdir(exist_ok=True)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda it: sh(f"ffmpeg -v error -y -ss {it[1]:.2f} -i {post} -frames:v 1 -vf scale=180:320 {tmp}/k{it[0]:03d}.png"), enumerate(ts)))
    cols = 8
    sh(f"ffmpeg -v error -y -framerate 1 -i {tmp}/k%03d.png -vf tile={cols}x{(len(ts) + cols - 1) // cols} -frames:v 1 {sheet}")
    rep.append(f"\nKeyframes to look at (2 per shot): {sheet}")
    txt = f"# QA: {ep['title']}\n\n" + "\n".join(rep) + "\n"
    (out / "qa_report.md").write_text(txt)
    print(txt.strip()); print("qa:", "ALL PASS" if not bad else f"{bad} to fix")


def guard(out):
    ep = json.loads((out / "episode.json").read_text())
    past = [json.loads(l) for l in REG.read_text().splitlines() if l.strip()] if REG.exists() else []
    past = [p for p in past if p["id"] != ep["id"]][-10:]
    warn = []
    last5 = past[-5:]
    for p in last5:
        if ep.get("outcome") and p.get("outcome") == ep["outcome"]:
            warn.append(f"same outcome as '{p['title']}': {ep['outcome']}")
        a, b = set(ep["scenes"]), set(p["scenes"])
        if a and len(a & b) / len(a | b) >= .7:
            warn.append(f"same settings as '{p['title']}' ({', '.join(sorted(a & b))})")
        if ep.get("hook") and p.get("hook") == ep["hook"]:
            warn.append(f"same hook as '{p['title']}'")
        if ep.get("verse") and p.get("verse") == ep["verse"]:
            warn.append(f"same verse as '{p['title']}'")
    if len(past) >= 2 and ep.get("series") and all(p.get("series") == ep["series"] for p in past[-2:]):
        warn.append(f"third '{ep['series']}' in a row: rotate the series slot")
    if not ep.get("outcome") or not ep.get("hook"):
        warn.append("meta: add outcome and hook so repeats can be caught")
    print("guard:", "OK, nothing repeats the last episodes" if not warn else "\n  ".join(["REVIEW"] + warn))


def register(out):
    ep = json.loads((out / "episode.json").read_text())
    ep["date"] = datetime.date.today().isoformat()
    REG.parent.mkdir(parents=True, exist_ok=True)
    with open(REG, "a") as f:
        f.write(json.dumps(ep) + "\n")
    print("register:", ep["id"], "->", REG)


if __name__ == "__main__":
    cmd, spec = sys.argv[1], sys.argv[2]
    spec = str(pathlib.Path(spec).resolve())   # relative specs made the native renderer drop captions/callouts
    if cmd == "study":
        dst = rea_decompose(pathlib.Path(spec).resolve(), BREAK / sys.argv[3])
        from benchmark import profile
        print(json.dumps(profile(dst), indent=1)); sys.exit()
    S, base, out = load(spec)
    if cmd == "build":
        out = compile_story(spec)
        dur = json.loads((out / "compositions/story.html").read_text().split("const STORY = ")[1].split(";\n")[0])["dur"]
        (check if "--full" in sys.argv else lint)(out); sheet(out, dur)
    elif cmd == "check":
        check(out)
    elif cmd == "sheet":
        dur = json.loads((out / "compositions/story.html").read_text().split("const STORY = ")[1].split(";\n")[0])["dur"]
        sheet(out, dur, int(sys.argv[3]) if len(sys.argv) > 3 else 12)
    elif cmd == "render":
        render(spec, S, out, "--draft" in sys.argv, engine_of(sys.argv))
    elif cmd == "parity":
        if not native_ready():
            raise SystemExit("parity: native engine not built (bash tools/setup.sh)")
        sys.exit(0 if parity(out, int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 8) else 1)
    elif cmd == "ship":
        t0 = time.time()
        out = compile_story(spec); lint(out)
        S, base, out = load(spec)
        eng = engine_of(sys.argv)
        if render(spec, S, out, engine=eng):
            if eng == "native" and native_ready():
                # parity (HF snapshot of 6 frames) runs beside QA; a FAIL re-renders with HyperFrames
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(2) as ex:
                    p = ex.submit(parity, out, 6)
                    qa(out, pathlib.Path(spec).stem)
                    ok = p.result()
                if not ok:
                    print("ship: native parity FAILED, re-rendering with hf")
                    if render(spec, S, out, engine="hf"):
                        qa(out, pathlib.Path(spec).stem)
            else:
                qa(out, pathlib.Path(spec).stem)
        print(f"ship: {time.time() - t0:.0f}s total")
    elif cmd == "bench":
        a = float(sys.argv[3]) if len(sys.argv) > 4 else 10.0
        b = float(sys.argv[4]) if len(sys.argv) > 4 else 14.0
        bench(out, a, b)
    elif cmd == "qa":
        qa(out, pathlib.Path(spec).stem)
    elif cmd == "guard":
        guard(out)
    elif cmd == "register":
        register(out)
    elif cmd == "standard":
        post = out / f"{pathlib.Path(spec).stem}_post.mp4"
        dst = BREAK / f"own_{pathlib.Path(spec).stem}"
        if not (dst / "breakdown.json").exists() or dst.stat().st_mtime < post.stat().st_mtime:
            rea_decompose(post, dst)
        from benchmark import compare
        compare(dst)
