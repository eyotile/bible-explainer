#!/usr/bin/env python3
"""Rig check for rig v2 puppets: pose each puppet's cut parts at its extreme poses and look for holes and cracks.

  python3 tools/rig_check.py <puppet ...> | --all-rigged | --cast <story.yaml>   [--out sheet.jpg] [--quiet]
  python3 tools/rig_check.py --grid <puppet> [x0 y0 x1 y1]     gridded crop of art.png to measure landmarks for rig2.json
  python3 tools/rig_check.py --vector <puppet ...>              vector arms (rig3.json, cast `arms: vector`): the code-drawn
                                                                arms at extreme poses at FULL size (--cast checks them too)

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


def vector_poses(R):
    """Extreme poses for vector arms: (label, {shA, elA, shB, elB, hand}) in engine angles (0 = down, + = screen-left)."""
    out = [("rest", {})]
    for K, a in sorted(R["arms"].items()):
        sg = 1 if K == "A" else -1
        L = a["L1"] + a["L2"]
        S = a["s"]
        far = ik(S, a["L1"], a["L2"], (S[0] - sg * .9 * L * .77, S[1] - .9 * L * .64), a["side"], a["emax"])
        chest = ik(S, a["L1"], a["L2"], (R["n"][0] - sg * 12, S[1] + .42 * a["L1"]), "down", a["emax"])
        grip = ik(S, a["L1"], a["L2"], (S[0] - sg * .75 * L, S[1] + .1 * L), "down", a["emax"])
        for lab, (u, e), h in [("point", (sg * 82, 0), "point"), ("raise", (sg * 165, 0), "open"), ("wave", (sg * 150, sg * 40), "open"),
                               ("reach far", far, "open"), ("grip chest-high", grip, "grip"), ("hand to chest", chest, "flat"),
                               ("across body", (-sg * 20, -sg * 100), "point"), ("in + down", (-sg * 12, -sg * 25), "rest")]:
            out.append((f"{K} {lab}", {f"sh{K}": u, f"el{K}": e, "hand": {K: h}, "arm": K}))
    out.append(("both up (bless)", {"shA": 135, "elA": -50, "shB": -135, "elB": 50, "hand": {"A": "palm", "B": "palm"}}))
    return out


def check_vector(name, quiet=False):
    """Vector arms: pose the code-drawn arms (tools/svgkit/arms3.js, run by tools/fastrender/arms3_pose.mjs and drawn by
    the native renderer's rasterizer) at extreme poses over magenta at FULL size (1.5 px per art px) and FAIL when
    background shows at a shoulder: a pinhole or a crack between the arm, its socket and the torso that the rest pose
    doesn't have. Tiles: a 600 px crop around the moving arm's shoulder for every pose."""
    import subprocess
    import tempfile
    import numpy as np
    from PIL import Image
    from scipy import ndimage as ndi
    import puppets as pp
    pp.RIG2, pp.ARMS3 = True, pp.ARMS3 | {name}
    pp.ensure_rasters([name])
    if name not in pp._parts3:
        return False, [], [f"{name}: no vector arms (rig3.json missing or rig v2 parts missing)"]
    o = {"puppet": name, "arms": "vector"}
    markup, pup = pp.instance("c", o), pp.js(o)
    rig = pp.load(name)
    R = pup["r2"]
    k = rig.get("height", 560) / (rig["feet"] - rig["top"])
    W, H = rig["size"]
    m = 220                                                       # art px of margin: raised arms leave the art's box
    view = [(-m - rig["cx"]) * k, (-m - rig["feet"]) * k, (W + 2 * m) * k, (H + 2 * m) * k]
    Wp, Hp = int((W + 2 * m) * S_), int((H + 2 * m) * S_)
    to_px = lambda p: ((p[0] / k + rig["cx"] + m) * S_, (p[1] / k + rig["feet"] + m) * S_)
    poses = vector_poses(R)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="vcheck-"))
    pp.copy_rasters(tmp)
    plist = []
    for lab, pz in poses:
        P = {f"sh{K}": a["u0"] for K, a in R["arms"].items()} | {f"el{K}": a["f0"] for K, a in R["arms"].items()}
        P.update({kk: v for kk, v in pz.items() if kk not in ("arm",)})
        plist.append(P)
    job = {"dir": str(tmp), "W": Wp, "H": Hp, "markup": markup, "pup": pup, "view": view, "poses": plist}
    (tmp / "job.json").write_text(json.dumps(job))
    r = subprocess.run(["node", str(ROOT / "tools/fastrender/arms3_pose.mjs"), str(tmp / "job.json"), str(tmp / "p_%03d.png")],
                       capture_output=True, text=True)
    if r.returncode:
        return False, [], [f"{name}: vector pose render failed: {r.stderr[-300:]}"]
    disk = np.hypot(*np.mgrid[-3:4, -3:4]) <= 3.2
    Y, X = np.mgrid[0:Hp, 0:Wp]
    zone = np.zeros((Hp, Wp), bool)
    for K, a in R["arms"].items():
        sx, sy = to_px(a["s"])
        zone |= np.hypot(X - sx, Y - sy) < 1.7 * max(pup["r3"]["arms"][K]["r"]) / k * S_
    ok, tiles, notes, base = True, [], [], None
    for i, (lab, pz) in enumerate(poses):
        im = np.asarray(Image.open(tmp / f"p_{i:03d}.png").convert("RGB")).astype(np.int16)
        O = np.abs(im - np.array([255, 0, 255])).sum(-1) > 60
        holes = ndi.binary_fill_holes(O) & ~O
        lab_, nl = ndi.label(holes)
        if nl:                                                    # big enclosed areas are real (an arm away from the body)
            sz = ndi.sum(holes, lab_, range(1, nl + 1)) / S_ ** 2
            holes = np.isin(lab_, 1 + np.flatnonzero(sz < 40))
        cracks = ndi.binary_closing(O, structure=disk) & ~O & ~holes
        bad = ndi.binary_opening((holes | cracks) & zone, iterations=1)
        if base is None:
            base = ndi.binary_dilation(bad, iterations=3)         # gaps the painting has at rest don't count
        bad &= ~base
        n = int(bad.sum() / S_ ** 2)
        if n > 6:
            ok = False
            notes.append(f"{name} vector {lab}: {n} art px of background at a shoulder (gap/crack)")
        if not quiet:
            out = im.astype(np.uint8).copy()
            out[bad] = [0, 255, 0]
            K = pz.get("arm", "A" if "A" in R["arms"] else "B")
            sx, sy = to_px(R["arms"][K]["s"])
            x0, y0 = int(max(0, min(Wp - 600, sx - 300))), int(max(0, min(Hp - 600, sy - 330)))
            if lab.startswith("both") or lab == "rest":
                x0 = int(max(0, min(Wp - 600, to_px(R["n"])[0] - 300)))
            t = Image.fromarray(out[y0:y0 + 600, x0:x0 + 600])
            tiles.append((f"{lab}{' !' if n > 6 else ''}", t))
    return ok, tiles, notes


def sheet(rows, out):
    from PIL import Image, ImageDraw
    if not rows:
        return
    # rows of 260 px tiles (rig v2 parts) or 600 px full-size tiles (vector arms), wrapped at 6 tiles per line
    lines = []
    for name, ts in rows:
        for i in range(0, max(1, len(ts)), 6 if ts and ts[0][1].width > 300 else 99):
            lines.append((name if i == 0 else "", ts[i:i + (6 if ts and ts[0][1].width > 300 else 99)]))
    hs = [max([t.height for _, t in ts] or [0]) + 20 for _, ts in lines]
    sh = Image.new("RGB", (max(sum(t.width for _, t in ts) for _, ts in lines) + 120, sum(hs)), (24, 24, 28))
    d = ImageDraw.Draw(sh)
    y = 0
    for (name, ts), h in zip(lines, hs):
        d.text((6, y + 20), name, fill=(255, 230, 120))
        x = 120
        for lab, t in ts:
            sh.paste(t, (x, y + 18))
            d.text((x + 4, y + 3), lab, fill=(255, 120, 120) if lab.endswith("!") else (220, 220, 220))
            x += t.width
        y += h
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


def vector_cast_of(spec):
    import yaml
    S = yaml.safe_load(open(spec))
    return sorted({c["puppet"] for c in (S.get("cast") or {}).values() if isinstance(c, dict) and c.get("arms") == "vector"})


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
    vec = set()
    if "--vector" in argv:   # every name after --vector gets the vector-arms check as well
        for a in argv[argv.index("--vector") + 1:]:
            if a.startswith("--"):
                break
            vec.add(a)
    if "--all-rigged" in argv:
        names = sorted(p.parent.name for p in pp.ROOT.glob("*/rig2.json"))
    elif "--cast" in argv:
        names = [n for n in cast_of(opt("--cast")) if not pp.load(n).get("static")]
        vec |= set(vector_cast_of(opt("--cast")))
    else:
        names = [a for a in argv if not a.startswith("--") and a not in (opt("--out"), opt("--cast"))]
        if "--vector" in argv:
            names = [a for a in argv[:argv.index("--vector")] if not a.startswith("--") and a not in (opt("--out"),)] or sorted(vec)
    rows, all_ok, notes = [], True, []
    for n in names:
        ok, tiles, nt = check(n, quiet)
        all_ok &= ok
        notes += nt
        rows.append((n, tiles))
        print(f"rig_check: {n}: {'PASS' if ok else 'FAIL'}")
    for n in sorted(vec):
        ok, tiles, nt = check_vector(n, quiet)
        all_ok &= ok
        notes += nt
        rows.append((f"{n}\nvector", tiles))
        print(f"rig_check: {n} (vector arms): {'PASS' if ok else 'FAIL'}")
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
