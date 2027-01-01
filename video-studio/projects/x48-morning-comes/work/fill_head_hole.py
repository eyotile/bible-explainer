#!/usr/bin/env python3
"""Fill the old rig's head hole in a puppet's body.png with the nearest body colours (hair, neck), so a head tilt never
shows background through the hole (the thin pale crescents in long hair). Only pixels inside the painted silhouette are
filled; the outline is unchanged. Run after ensure_rasters and BEFORE the sway strips are cut (they are cut from body.png).

usage: python3 work/fill_head_hole.py <puppet>     (venv python; e.g. leah_still)
"""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

name = sys.argv[1]
D = pathlib.Path(__file__).resolve().parents[3] / "brand/puppets" / name
rig = json.load(open(D / "rig.json"))
parts = json.load(open(D / "raster/parts.json"))
K = 3                                             # RASTER_SCALE
bp = parts["body"]
body = np.array(Image.open(D / "raster/body.png").convert("RGBA"))
H, W = body.shape[:2]
# the painted silhouette in body.png coordinates
art = Image.open(D / "art.png").convert("RGBA")
art = art.resize((rig["size"][0] * K, rig["size"][1] * K), Image.LANCZOS)
ox, oy = round(bp["x"] * K), round(bp["y"] * K)
sa = np.array(art)[oy:oy + H, ox:ox + W, 3]
sil = sa > 8
# the hole: head ellipse (a little larger than the 0.96 cut) in body coordinates
h = rig["head"]
m = Image.new("L", (W, H), 0)
g = 1.0
ImageDraw.Draw(m).ellipse([(h["cx"] - h["rx"] * g) * K - ox, (h["cy"] - h["ry"] * g) * K - oy,
                           (h["cx"] + h["rx"] * g) * K - ox, (h["cy"] + h["ry"] * g) * K - oy], fill=255)
hole = (np.array(m) > 0) & sil & (body[..., 3] < 250)
src = body[..., 3] >= 250
_, (iy, ix) = ndimage.distance_transform_edt(~src, return_indices=True)
fill = body[iy, ix]
out = body.copy()
out[hole, :3] = fill[hole, :3]
out[hole, 3] = np.maximum(body[hole, 3], sa[hole])   # antialiased silhouette edge, no jaggies
Image.fromarray(out).save(D / "raster/body.png", optimize=False, compress_level=3)
print(name, "filled", int(hole.sum()), "px of", int(((np.array(m) > 0) & sil).sum()))
