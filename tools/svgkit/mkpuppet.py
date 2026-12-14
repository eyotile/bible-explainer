#!/usr/bin/env python3
"""Make a cut-out puppet from one GPT Image 2 artwork (plain white background).

  mkpuppet.py <src.png> <name> [--keep x0,y0,x1,y1 ...]

Writes video-studio/brand/puppets/<name>/art.png (768 px wide, transparent) and art.svg (vtracer).
Background: flood fill of near-white from the image edges, then any enclosed pure-white pocket is
cleared too (gaps between arms and body), except inside --keep boxes (in output pixels: eyes, teeth,
swaddling cloth...). rig.json is written by hand afterwards (head, eyes, mouth landmarks).
"""
import pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parents[2] / "video-studio/brand/puppets"


def main():
    a = sys.argv[1:]
    keep = []
    if "--keep" in a:
        i = a.index("--keep"); keep = [tuple(int(v) for v in s.split(",")) for s in a[i + 1:]]; a = a[:i]
    src, name = a
    im = Image.open(src).convert("RGB")
    w = 768; h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    px = np.asarray(im).astype(int)
    white = (px.min(axis=2) > 232) & (px.max(axis=2) - px.min(axis=2) < 18)
    lab, _ = ndimage.label(white)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    pure = (px.min(axis=2) > 246)
    plab, n = ndimage.label(pure & ~bg)
    for k in range(1, n + 1):
        m = plab == k
        ys, xs = np.nonzero(m)
        if any(x0 <= xs.mean() <= x1 and y0 <= ys.mean() <= y1 for x0, y0, x1, y1 in keep):
            continue
        if m.sum() > 40:
            bg |= m
    bg = ndimage.binary_opening(bg, iterations=1)
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    alpha = ndimage.grey_erosion(alpha, size=2)
    out = ROOT / name
    out.mkdir(parents=True, exist_ok=True)
    rgba = np.dstack([px.astype(np.uint8), alpha])
    Image.fromarray(rgba, "RGBA").save(out / "art.png")
    import vtracer
    if hasattr(vtracer, "convert_image_to_svg_py"):
        vtracer.convert_image_to_svg_py(str(out / "art.png"), str(out / "art.svg"), colormode="color", hierarchical="stacked", mode="spline")
    else:
        vtracer.convert_file(str(out / "art.png"), str(out / "art.svg"), vtracer.Config())
    ys = np.nonzero(alpha.max(axis=1))[0]
    print(f"{name}: {w}x{h}, top {ys.min()}, feet {ys.max()}, svg {(out / 'art.svg').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
