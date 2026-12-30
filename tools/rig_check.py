#!/usr/bin/env python3
"""Rig check for rig v2 puppets: pose each puppet's cut parts at its extreme poses and look for holes and cracks.

  python3 tools/rig_check.py <puppet ...> | --all-rigged | --cast <story.yaml>   [--out sheet.jpg] [--quiet]
  python3 tools/rig_check.py --grid <puppet> [x0 y0 x1 y1]     gridded crop of art.png to measure landmarks for rig2.json

Poses (same math as engine.js rig v2): rest, head -tilt / +tilt (the rig's limit), and for every rigged arm: raise,
point, reach far up and out (2-bone IK), hand to chest (IK) and swung in. Each pose is composited over magenta.
FAIL when, in any pose, the figure shows background INSIDE itself: an enclosed hole, or a crack narrower than ~3 art px
(a morphological closing of the silhouette that the pose itself doesn't have), or when the rest pose differs from the
painted art (a visible seam: more than 0.5% of the figure's pixels off by more than 25/255).
Writes a contact sheet (problems in green) to video-studio/research/rig_check_<date>.jpg (or --out). Exit code 1 on FAIL.
"""
import datetime
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools/svgkit"))
S_ = 1.5          # composite scale (art px -> check px)


def ik(S, L1, L2, T, pref="down", emax=150):
    """2-bone IK (engine.js R2.ik): engine angles (upper, elbow) that put the hand on T, elbow on the preferred side."""
    dx, dy = T[0] - S[0], T[1] - S[1]
    d = math.hypot(dx, dy)
    dmin = math.sqrt(max(1e-6, L1 * L1 + L2 * L2 - 2 * L1 * L2 * math.cos(math.radians(180 - emax))))
    d = min(L1 + L2 - 1e-3, max(dmin, d, abs(L1 - L2) + 1e-3))
    phi = math.degrees(math.atan2(-dx, dy))
    al = math.degrees(math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)))))
    be = math.degrees(math.acos(max(-1, min(1, (L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2)))))
    best = None
    for sg in (1, -1):
        up = phi + sg * al
        el = -sg * (180 - be)
        ex, ey = S[0] - L1 * math.sin(math.radians(up)), S[1] + L1 * math.cos(math.radians(up))
        score = ey if pref == "down" else (abs(ex - S[0]) if pref == "out" else -abs(ex - S[0]))
        if best is None or score > best[0]:
            best = (score, up, el)
    return best[1], best[2]


def _rot(cx, cy, deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    return [c, s, -s, c, cx - c * cx + s * cy, cy - s * cx - c * cy]


def _mul(m, n):
    return [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3],
            m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]]


def compose(name, parts, rig, pose, ims):
    """pose: {head: deg, arms: {K: (upper_deg_delta, elbow_deg_delta)}} -> RGBA numpy (check px)."""
    import numpy as np
    from PIL import Image
    W, H = rig["size"]
    canvas = Image.new("RGBA", (int(W * S_), int(H * S_)), (0, 0, 0, 0))
    nx, ny = rig["head"]["neck"]

    def put(pt, m):
        im = ims[pt["src"]]
        # part pixel (u, v) -> art (pt.x + u*w/iw, ...) -> m -> check px
        sx, sy = pt["w"] / im.width, pt["h"] / im.height
        P = _mul([S_, 0, 0, S_, 0, 0], _mul(m, [sx, 0, 0, sy, pt["x"], pt["y"]]))
        det = P[0] * P[3] - P[1] * P[2]
        iv = [P[3] / det, -P[1] / det, -P[2] / det, P[0] / det]
        ivt = [-(iv[0] * P[4] + iv[2] * P[5]), -(iv[1] * P[4] + iv[3] * P[5])]
        layer = im.transform(canvas.size, Image.AFFINE, (iv[0], iv[2], ivt[0], iv[1], iv[3], ivt[1]), resample=Image.BICUBIC)
        canvas.alpha_composite(layer)

    I = [1, 0, 0, 1, 0, 0]
    put(parts["body"], I)
    g = rig.get("_g", {})
    for K, ap in sorted(parts.get("arms", {}).items()):
        a = g["arms"][K]
        du, de = pose.get("arms", {}).get(K, (0, 0))
        mu = _rot(*a["shoulder"], du)
        put(ap["upper"], mu)
        put(ap["fore"], _mul(mu, _rot(*a["elbow"], de)))
    th = pose.get("head", 0)
    for b in sorted(parts["bands"], key=lambda b: -b["i"]):
        put(b, _rot(nx, ny, th * b["wt"]))
    put(parts["head"], _rot(nx, ny, th))
    return np.asarray(canvas, np.float32) / 255


def poses(rig, g):
    import rig2
    out = [("rest", {})]
    tm = rig2.tilt_max(rig, g)
    out += [(f"head -{tm:g}", {"head": -tm}), (f"head +{tm:g}", {"head": tm})]
    for K, a in sorted((g.get("arms") or {}).items()):
        S, E, Hd, u0, f0, L1, L2 = rig2.arm_geom(a)
        sg = 1 if K == "A" else -1
        cxv = rig["head"]["neck"][0]
        want = {"raise": (sg * 165, 0), "point": (sg * 82, 0), "in": (-sg * 18, 0)}
        T = (S[0] - sg * .92 * (L1 + L2) * math.cos(math.radians(40)), S[1] - .92 * (L1 + L2) * math.sin(math.radians(40)))
        want["reach far"] = ik(S, L1, L2, T, a.get("elbow_side", "down"))
        want["hand to chest"] = ik(S, L1, L2, (cxv + sg * 25, S[1] + .35 * L1), "down")
        for nm, (u, e) in want.items():
            du = (u - u0 + 180) % 360 - 180
            de = (e - f0 + 180) % 360 - 180
            out.append((f"{K} {nm}", {"arms": {K: (du, de)}}))
    return out


def check(name, quiet=False):
    import numpy as np
    from PIL import Image
    from scipy import ndimage as ndi
    import puppets as pp
    import rig2
    rig = pp.load(name)
    if rig.get("static"):
        return True, [], []
    parts = rig2.ensure([name], pp.ROOT, pp.KIT, pp.load, pp.RASTER_SCALE)[name]
    g = rig2.load2(pp.ROOT / name)
    rig = dict(rig, _g=g)
    rd = pp.ROOT / name / "raster/v2"
    ims = {}
    for pt in [parts["body"], parts["head"], *parts["bands"], *[x for ap in parts.get("arms", {}).values() for x in ap.values()]]:
        ims[pt["src"]] = Image.open(rd / pt["src"]).convert("RGBA")
    src = Image.open(rd / "src.png").convert("RGBA")
    src = np.asarray(src.resize((int(rig["size"][0] * S_), int(rig["size"][1] * S_)), Image.LANCZOS), np.float32) / 255
    ok, tiles, notes = True, [], []
    yy, xx = np.nonzero(src[..., 3] > .5)
    top = int(max(0, yy.min() - 10))
    bot = int(min(src.shape[0], (rig["head"]["neck"][1] + 3.6 * rig["head"]["ry"]) * S_))
    So = src[..., 3] > .5
    src_holes = ndi.binary_dilation(ndi.binary_fill_holes(So) & ~So, iterations=2)
    disk = np.hypot(*np.mgrid[-3:4, -3:4]) <= 3.2
    src_cracks = ndi.binary_dilation(ndi.binary_closing(So, structure=disk) & ~So, iterations=2)
    for label, pz in poses(rig, g):
        im = compose(name, parts, rig, pz, ims)
        O = im[..., 3] > .5
        bad = np.zeros_like(O)
        if label == "rest":
            sil = src[..., 3] > .5
            bl = lambda x: ndi.gaussian_filter(x, (1.2, 1.2, 0))           # resampling noise on fine detail isn't a seam
            dif = np.abs(bl(im[..., :3] * im[..., 3:]) - bl(src[..., :3] * src[..., 3:])).max(-1)
            frac = float((dif[sil] > 25 / 255).mean())
            if frac > .005:
                ok = False
                notes.append(f"{name}: rest pose differs from the art on {frac:.2%} of the figure (seam)")
                bad |= sil & (dif > 25 / 255)
        ref_h = src_holes
        if pz.get("head"):   # ... also once they have turned with the head
            nx_, ny_ = (v * S_ for v in rig["head"]["neck"])
            m = Image.fromarray(src_holes.astype(np.uint8) * 255).rotate(-pz["head"], center=(nx_, ny_), resample=Image.BILINEAR)
            ref_h = ref_h | ndi.binary_dilation(np.asarray(m) > 60, iterations=1)
        holes = ndi.binary_fill_holes(O) & ~O & ~ref_h                # gaps the painting itself has don't count
        lab, nl = ndi.label(holes)                                    # big enclosed areas are real (an arm moved away
        if nl:                                                        # from the body); pinholes are defects
            sz = ndi.sum(holes, lab, range(1, nl + 1)) / S_ ** 2
            holes = np.isin(lab, 1 + np.flatnonzero(sz < 40))
        holes = ndi.binary_opening(holes, iterations=1)
        ref = src_cracks
        if pz.get("head"):   # the painting's own gaps (between hair strands) turn with the head: not defects
            nx_, ny_ = (v * S_ for v in rig["head"]["neck"])
            m = Image.fromarray(src_cracks.astype(np.uint8) * 255).rotate(-pz["head"], center=(nx_, ny_), resample=Image.BILINEAR)
            ref = ref | ndi.binary_dilation(np.asarray(m) > 60, iterations=1)
        cracks = ndi.binary_closing(O, structure=disk) & ~O & ~holes & ~ref & So
        cracks = ndi.binary_opening(cracks, iterations=1)
        n_h, n_c = int(holes.sum() / S_ ** 2), int(cracks.sum() / S_ ** 2)
        if n_h > 6 or n_c > 25:
            ok = False
            notes.append(f"{name} {label}: {n_h} art px of holes, {n_c} of cracks inside the figure")
        bad |= holes | cracks
        bg = np.zeros_like(im); bg[..., 0] = 1; bg[..., 2] = 1; bg[..., 3] = 1
        out = im[..., :3] * im[..., 3:] + bg[..., :3] * (1 - im[..., 3:])
        out[bad] = [0, 1, 0]
        if not quiet:
            t = Image.fromarray((out[top:bot] * 255).astype(np.uint8))
            t = t.resize((260, int(260 * t.height / t.width)))
            tiles.append((f"{label}{'' if not (bad.any() and (n_h > 6 or n_c > 25 or label == 'rest')) else ' !'}", t))
    return ok, tiles, notes


def sheet(rows, out):
    from PIL import Image, ImageDraw
    if not rows:
        return
    cols = max(len(t) for _, t in rows)
    th = max(t.height for _, ts in rows for _, t in ts)
    sh = Image.new("RGB", (260 * cols + 120, (th + 20) * len(rows)), (24, 24, 28))
    d = ImageDraw.Draw(sh)
    for r, (name, ts) in enumerate(rows):
        y = r * (th + 20)
        d.text((6, y + 20), name, fill=(255, 230, 120))
        for c, (lab, t) in enumerate(ts):
            sh.paste(t, (120 + c * 260, y + 18))
            d.text((124 + c * 260, y + 3), lab, fill=(255, 120, 120) if lab.endswith("!") else (220, 220, 220))
    out.parent.mkdir(parents=True, exist_ok=True)
    sh.save(out, quality=86)


def grid(name, box=None):
    from PIL import Image, ImageDraw
    import puppets as pp
    im = Image.open(pp.ROOT / name / "art.png").convert("RGBA")
    x0, y0, x1, y1 = box or (0, 0, im.width, im.height)
    s = min(2.0, 1100 / (x1 - x0))
    bg = Image.new("RGBA", im.size, (255, 0, 255, 255)); bg.alpha_composite(im)
    c = bg.crop((x0, y0, x1, y1)).resize((int((x1 - x0) * s), int((y1 - y0) * s)), Image.LANCZOS).convert("RGB")
    d = ImageDraw.Draw(c)
    for x in range((x0 // 25) * 25, x1, 25):
        X = (x - x0) * s
        d.line([(X, 0), (X, c.height)], fill=(0, 255, 0) if x % 50 == 0 else (0, 110, 0))
        if x % 50 == 0:
            d.text((X + 2, 2), str(x), fill=(255, 255, 0))
    for y in range((y0 // 25) * 25, y1, 25):
        Y = (y - y0) * s
        d.line([(0, Y), (c.width, Y)], fill=(0, 255, 0) if y % 50 == 0 else (0, 110, 0))
        if y % 50 == 0:
            d.text((2, Y + 2), str(y), fill=(255, 255, 0))
    out = ROOT / f"video-studio/research/rig_grid_{name}.jpg"
    c.save(out, quality=88)
    print(out)


def cast_of(spec):
    import yaml
    S = yaml.safe_load(open(spec))
    return sorted({c["puppet"] for c in (S.get("cast") or {}).values() if isinstance(c, dict) and "puppet" in c})


def main(argv):
    import puppets as pp
    if argv and argv[0] == "--grid":
        grid(argv[1], tuple(map(int, argv[2:6])) if len(argv) >= 6 else None)
        return 0
    opt = lambda k: argv[argv.index(k) + 1] if k in argv else None
    quiet = "--quiet" in argv
    if "--all-rigged" in argv:
        names = sorted(p.parent.name for p in pp.ROOT.glob("*/rig2.json"))
    elif "--cast" in argv:
        names = [n for n in cast_of(opt("--cast")) if not pp.load(n).get("static")]
    else:
        names = [a for a in argv if not a.startswith("--") and a not in (opt("--out"), opt("--cast"))]
    rows, all_ok, notes = [], True, []
    for n in names:
        ok, tiles, nt = check(n, quiet)
        all_ok &= ok
        notes += nt
        rows.append((n, tiles))
        print(f"rig_check: {n}: {'PASS' if ok else 'FAIL'}")
    for x in notes:
        print("  " + x)
    if not quiet:
        out = pathlib.Path(opt("--out") or ROOT / f"video-studio/research/rig_check_{datetime.date.today().isoformat()}.jpg")
        sheet(rows, out)
        print(f"rig_check: sheet {out}")
    print(f"rig_check: {'PASS' if all_ok else 'FAIL'} ({len(names)} puppets)")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
