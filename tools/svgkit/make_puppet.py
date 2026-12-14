#!/usr/bin/env python3
"""Turn one generated character image (GPT Image 2, plain white background) into a cut-out puppet.
  make_puppet.py <image.png> <name> <rig.json>
Writes video-studio/brand/puppets/<name>/{art.png, art.svg, rig.json}:
  - the image is scaled to 768x1152 (the size of the other puppets),
  - the background is removed by flood fill from the edges (near-white pixels connected to the border),
  - enclosed pure-white pockets (gaps between arm and body) are removed too, except inside the head ellipse
    (eye whites and teeth stay),
  - art.svg is traced from the cut-out with vtracer.
The rig file holds the landmarks in 768x1152 pixels (head ellipse + neck, eyes, mouth, skin_at, cover_at, feet, top, cx,
height); see puppets.py for the fields.
"""
import json, pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parents[2] / "video-studio/brand/puppets"
W, H = 768, 1152


def cutout(src, head):
    im = Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(int)
    near_white = (a.min(axis=2) >= 236) & (a.max(axis=2) - a.min(axis=2) <= 14)
    lab, _ = ndimage.label(near_white)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    # enclosed pure-white pockets outside the head
    pure = (a.min(axis=2) >= 248)
    plab, n = ndimage.label(pure & ~bg)
    yy, xx = np.mgrid[0:H, 0:W]
    in_head = ((xx - head["cx"]) / head["rx"]) ** 2 + ((yy - head["cy"]) / head["ry"]) ** 2 <= 1
    for i in range(1, n + 1):
        m = plab == i
        if m.sum() >= 30 and not (m & in_head).any():
            bg |= m
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    rgba = np.dstack([np.asarray(im), alpha])
    return Image.fromarray(rgba, "RGBA")


def main(src, name, rig_path):
    rig = json.load(open(rig_path))
    d = ROOT / name
    d.mkdir(parents=True, exist_ok=True)
    art = cutout(src, rig["head"])
    art.save(d / "art.png")
    import vtracer
    kw = dict(colormode="color", hierarchical="stacked", mode="spline", filter_speckle=4, color_precision=6,
              layer_difference=16, corner_threshold=60, length_threshold=4.0, max_iterations=10, splice_threshold=45,
              path_precision=2)
    if hasattr(vtracer, "convert_image_to_svg_py"):
        vtracer.convert_image_to_svg_py(str(d / "art.png"), str(d / "art.svg"), **kw)
    else:                                     # newer vtracer API
        cfg = vtracer.Config()
        for k, v in kw.items():
            if k != "colormode" and hasattr(cfg, k):
                setattr(cfg, k, v)
        vtracer.convert_file(str(d / "art.png"), str(d / "art.svg"), cfg)
    rig.update({"name": name, "size": [W, H]})
    json.dump(rig, open(d / "rig.json", "w"), indent=1)
    print(d, (d / "art.svg").stat().st_size // 1024, "KB svg")


if __name__ == "__main__":
    main(*sys.argv[1:4])
