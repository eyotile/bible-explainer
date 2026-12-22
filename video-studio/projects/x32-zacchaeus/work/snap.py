#!/usr/bin/env python3
"""Snapshot chosen times of the built story into one labelled sheet (HyperFrames snapshot, no render).

  python3 work/snap.py shots            # the middle of every shot (+ shot ids)
  python3 work/snap.py 12.5,13.0,40     # these times
Writes svg/build/snap_sheet.jpg.
"""
import json, pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "tools/svgkit"))
import story  # noqa: E402

P = pathlib.Path(__file__).resolve().parents[1]
OUT = P / "svg/build"
arg = sys.argv[1]
labels = []
if arg == "shots":
    html = (OUT / "compositions/story.html").read_text()
    i = html.index('"shots":[{"id":')
    shots = json.JSONDecoder().raw_decode(html[i + 8:])[0]
    ts = [round((s["t0"] + s["t1"]) / 2, 2) for s in shots]
    labels = [s["id"] for s in shots]
else:
    ts = [float(x) for x in arg.split(",")]
r = story.sh(f"{story.HF} snapshot --at {','.join(str(t) for t in ts)} --json", cwd=OUT)
d = sorted((OUT / ".hyperframes/artifacts/snapshots").iterdir(), key=lambda p: p.stat().st_mtime)[-1]
frames = sorted(d.glob("frame-*.png"))[: len(ts)]
from PIL import Image, ImageDraw  # noqa: E402
W, H, cols = 270, 480, 6
rows = (len(frames) + cols - 1) // cols
sheet = Image.new("RGB", (W * cols, H * rows), "black")
for i, f in enumerate(frames):
    im = Image.open(f).convert("RGB").resize((W, H))
    g = ImageDraw.Draw(im)
    g.rectangle([0, 0, W, 22], fill="black")
    g.text((4, 4), f"{ts[i]:.2f} {labels[i] if labels else ''}", fill="yellow")
    sheet.paste(im, ((i % cols) * W, (i // cols) * H))
sheet.save(OUT / "snap_sheet.jpg", quality=85)
print(OUT / "snap_sheet.jpg", len(frames), "frames")
