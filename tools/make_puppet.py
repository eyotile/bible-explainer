#!/usr/bin/env python3
"""Turn one generated character image into a cut-out puppet (video-studio/brand/puppets/<name>/).

  make_puppet.py <src.png> <name> [--size 768x1152] [--keep x0,y0,x1,y1]

Steps: resize to the puppet canvas, remove the white background by flood fill from the edges, then remove enclosed
pure-white pockets (gaps between arms and body) except inside the --keep box (the head: eye whites stay), save
art.png (RGBA) and trace art.svg with vtracer. rig.json is written only if missing, with rough landmarks to edit
by eye (head ellipse, neck, eyes, mouth, skin_at); add "static": true for props and animals.
"""
import json, pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage
import vtracer

ROOT = pathlib.Path(__file__).resolve().parents[1] / "video-studio/brand/puppets"


def main():
    a = sys.argv[1:]
    opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d)
    src, name = a[0], a[1]
    W, H = map(int, opt("--size", "768x1152").split("x"))
    keep = [int(v) for v in opt("--keep", "0,0,0,0").split(",")]
    im = Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS)
    px = np.asarray(im).astype(int)
    white = (px.min(axis=2) >= 232) & (px.max(axis=2) - px.min(axis=2) <= 18)
    lab, _ = ndimage.label(white)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    # enclosed pure-white pockets bigger than a few pixels, outside the keep box
    pure = (px.min(axis=2) >= 245) & ~bg
    plab, n = ndimage.label(pure)
    sizes = ndimage.sum(pure, plab, range(1, n + 1))
    x0, y0, x1, y1 = keep
    for i, s in enumerate(sizes, 1):
        if s < 150:
            continue
        ys, xs = np.nonzero(plab == i)
        cx, cy = xs.mean(), ys.mean()
        if x0 <= cx <= x1 and y0 <= cy <= y1:
            continue
        bg |= plab == i
    bg = ndimage.binary_dilation(bg, iterations=1)
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    out = ROOT / name
    out.mkdir(parents=True, exist_ok=True)
    rgba = np.dstack([px.astype(np.uint8), alpha])
    Image.fromarray(rgba, "RGBA").save(out / "art.png")
    vtracer.convert_file(str(out / "art.png"), str(out / "art.svg"))   # vtracer defaults (same as the existing cast)
    ys, xs = np.nonzero(alpha)
    rig = out / "rig.json"
    if not rig.exists():
        top, feet, cx = int(ys.min()), int(ys.max()), int(xs.mean())
        json.dump({"name": name, "size": [W, H], "feet": feet, "top": top, "cx": cx,
                   "head": {"cx": cx, "cy": top + 120, "rx": 110, "ry": 120, "neck": [cx, top + 220]},
                   "eyes": [[cx - 30, top + 120], [cx + 30, top + 120]], "eye_r": [12, 11],
                   "mouth": {"cx": cx, "cy": top + 170, "rx": 20, "ry": 8, "beard": True},
                   "skin_at": [cx, top + 80], "height": 550}, open(rig, "w"), indent=1)
    print(f"{name}: art {W}x{H}, figure y {ys.min()}-{ys.max()}, x {xs.min()}-{xs.max()}, svg {(out / 'art.svg').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
