#!/usr/bin/env python3
"""Old-rig head seam fix v2: bake a static copy of the puppet's own head raster UNDER its body raster, so the hole the rig cuts
for the moving head is filled with the head itself at rest. A tilt then shows matching hair/outline at the rim, never background,
and never a silhouette from a different source (x49's art.png-based fill left a ragged fringe on a traced puppet).
Run on a fresh raster (after puppets.ensure_rasters, before the sway strips are cut).
usage: python3 work/underlay_head.py <puppet>     (venv python)"""
import json, pathlib, sys
from PIL import Image

name = sys.argv[1]
D = pathlib.Path(__file__).resolve().parents[3] / "brand/puppets" / name / "raster"
parts = json.load(open(D / "parts.json"))
K = 3
b, h = parts["body"], parts["head"]
body = Image.open(D / "body.png").convert("RGBA")
head = Image.open(D / "head.png").convert("RGBA")
under = Image.new("RGBA", body.size, (0, 0, 0, 0))
under.paste(head, (round((h["x"] - b["x"]) * K), round((h["y"] - b["y"]) * K)))
out = Image.alpha_composite(under, body)
out.save(D / "body.png", optimize=False, compress_level=3)
print(name, "head underlay baked into body.png", body.size)
