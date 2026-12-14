#!/usr/bin/env python3
"""Split a character layer into body + limb so the limb can rotate at its joint (free puppet rig).
Polygons and pivots are in plate pixels (1260x2240). Writes cut_<img>_<layer>_body.png / _arm.png
and work/rigs.json (pivot as % for CSS transform-origin)."""
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RIGS = {
    "s08_david/main": {"poly": [(840, 820), (870, 470), (1010, 470), (1010, 640), (965, 725), (930, 960), (890, 1660),
                                 (815, 1660), (825, 995), (835, 900)], "pivot": (880, 925)},
    "s09_run/main": {"poly": [(110, 520), (800, 520), (800, 640), (560, 690), (470, 750), (455, 990), (400, 990),
                              (330, 900), (260, 790), (110, 700)], "pivot": (430, 980)},
    "s07_laugh/goliath": {"poly": [(360, 620), (590, 580), (612, 720), (545, 900), (475, 1125), (380, 1135),
                                   (330, 1040), (360, 860)], "pivot": (560, 655)},
}
out = {}
for key, r in RIGS.items():
    img, layer = key.split("/")
    src = Image.open(f"film/assets/img/cut_{img}_{layer}.png").convert("RGBA")
    m = Image.new("L", src.size, 0)
    ImageDraw.Draw(m).polygon(r["poly"], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))          # soft seam
    a = np.array(src)
    mm = np.array(m).astype(np.float32) / 255
    arm = a.copy(); arm[..., 3] = (a[..., 3] * mm).astype(np.uint8)
    body = a.copy(); body[..., 3] = (a[..., 3] * (1 - mm)).astype(np.uint8)
    Image.fromarray(arm).save(f"film/assets/img/cut_{img}_{layer}_arm.png")
    Image.fromarray(body).save(f"film/assets/img/cut_{img}_{layer}_body.png")
    out[key] = {"px": round(100 * r["pivot"][0] / 1260, 2), "py": round(100 * r["pivot"][1] / 2240, 2)}
json.dump(out, open("work/rigs.json", "w"), indent=1)
print(out)
