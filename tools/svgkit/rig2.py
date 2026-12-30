"""Rig v2 for cut-out puppets (motion_preset: cinematic; `rig2: false` restores the old rig exactly).

The old rig cut a rigid ELLIPSE head out of the body and rotated it: hair and veils outside the ellipse stayed on the body,
so a head tilt opened a background-coloured crescent and broke the hair edge. Rig v2 cuts each puppet (once, cached in
<puppet>/raster/v2/) into:

  head    the rigid top (rows above `bend[0]`, the row run through the neck column: head + all its hair/veil/headwear)
  bands   NB horizontal bands from `bend[0]` down to `bend[1]` (chin, neck, hanging hair, collar, shoulders). engine
          rotates band i about the neck pivot by head_tilt x w_i, w falling smoothly from 1 to 0, so the head BENDS into
          the shoulders: no hard edge anywhere and no hole (bands overlap by OV art px).
  arms    optional, per arm (rig2.json `arms`): upper arm and forearm+hand as separate parts, split at the elbow with a
          round joint (both parts hold a disc of radius `joint` around the elbow), so the elbow bends without a gap.
  body    everything else, with the holes behind the head/bands and the arms FILLED (push-pull colour diffusion from the
          surrounding body pixels; under an arm the torso side of `torso_edge` is filled solid, elsewhere a band of
          FILL_D art px), so even a large tilt or a raised arm never shows the background inside the figure.

At rest the parts recompose to the painted art (only feathered cut pixels differ by a blend with the fill colour).

rig2.json (art pixels, optional; beside rig.json so the old rig's raster stamp never changes):
  {"bend": [y_full, y_zero], "tilt": 5, "head_x": [x0, x1],
   "arms": {"A": {"shoulder": [x, y], "elbow": [x, y], "wrist": [x, y], "hand": [x, y], "joint": 30,
                  "poly": [[x, y], ...], "torso_edge": [[x, y], [x, y]], "elbow_side": "down"}}}
  A = the arm on the screen-left of the art (x < cx), B = screen-right (the old rig's convention).
  poly: the whole arm (loose on the outside where it borders the background, exact where it borders the torso);
        optional "upper"/"fore" polygons override the automatic elbow split.
"""
import hashlib
import json
import math
import pathlib

VERSION = "g8"
NB = 10            # bend bands between bend[0] and bend[1]
OV = 3             # band overlap, art px (hides the sub-pixel steps between bands that turn by different angles)
GAP = 6            # opaque bits within GAP art px of the head's row run belong to it (curly hair, loose strands)
FILL_D = (6, 14)   # head/arm hole fill: solid within 6 art px of the body, fading out by 14 art px
LONG_TILT = 5      # default tilt limit (deg) for rigs whose bend zone is long (long hair, veils)


def load2(d):
    p = pathlib.Path(d) / "rig2.json"
    return json.loads(p.read_text()) if p.exists() else {}


def zones(r, g):
    """(y_full, y_zero) in art px: rigid above y_full, bands fading to no turn at y_zero."""
    h, m = r["head"], r.get("mouth", {})
    b = g.get("bend") or [None, None]
    mb = m.get("cy", h["cy"]) + max(m.get("ry", 8) * 1.9, 14) + 6      # under the mouth cover: the face stays rigid
    yf = b[0] if b[0] is not None else max(mb, min(h["neck"][1], h["cy"] + .75 * h["ry"]))
    yz = b[1] if b[1] is not None else h["neck"][1] + .38 * h["ry"]
    return float(yf), float(max(yz, yf + 24))


def weight(y, yf, yz):
    u = min(1.0, max(0.0, (yz - y) / max(1e-6, yz - yf)))
    return u * u * (3 - 2 * u)


def tilt_max(r, g):
    if "tilt" in g:
        return float(g["tilt"])
    yf, yz = zones(r, g)
    return LONG_TILT if (yz - r["head"]["neck"][1]) > .55 * r["head"]["ry"] else 8.0


def stamp(d, scale):
    d = pathlib.Path(d)
    h = hashlib.sha1((d / "art.svg").read_bytes() + (d / "rig.json").read_bytes()
                     + ((d / "rig2.json").read_bytes() if (d / "rig2.json").exists() else b""))
    return f"{VERSION}-{scale}-{NB}-" + h.hexdigest()[:16]


def _up2(col, H, W):
    """Bilinear 2x upsample (pixel centres aligned), cropped to H x W: smooth fills, no blocks."""
    import numpy as np
    h, w = col.shape[:2]
    ys = np.clip((np.arange(H) + .5) / 2 - .5, 0, h - 1)
    xs = np.clip((np.arange(W) + .5) / 2 - .5, 0, w - 1)
    y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int)
    y1 = np.minimum(y0 + 1, h - 1); x1 = np.minimum(x0 + 1, w - 1)
    fy = (ys - y0)[:, None, None]; fx = (xs - x0)[None, :, None]
    a = col[y0][:, x0] * (1 - fx) + col[y0][:, x1] * fx
    b = col[y1][:, x0] * (1 - fx) + col[y1][:, x1] * fx
    return (a * (1 - fy) + b * fy).astype(np.float32)


def _pushpull(rgb, w):
    """Fill colours everywhere from the pixels where w > 0 (weights 0..1): a mip pyramid of weighted averages,
    filled back down level by level. Smooth, no streaks."""
    import numpy as np
    levels = []
    c, ww = rgb * w[..., None], w.copy()
    while max(ww.shape) > 1:
        levels.append((c, ww))
        H, W = ww.shape
        H2, W2 = (H + 1) // 2, (W + 1) // 2
        cp = np.zeros((H2 * 2, W2 * 2, 3), np.float32); cp[:H, :W] = c
        wp = np.zeros((H2 * 2, W2 * 2), np.float32); wp[:H, :W] = ww
        c = cp.reshape(H2, 2, W2, 2, 3).sum((1, 3))
        ww = wp.reshape(H2, 2, W2, 2).sum((1, 3))
    col = c / np.maximum(ww, 1e-6)[..., None]
    for c, ww in reversed(levels):
        H, W = ww.shape
        up = _up2(col, H, W)
        own = c / np.maximum(ww, 1e-6)[..., None]
        k = np.clip(ww, 0, 1)[..., None]
        col = own * k + up * (1 - k)
    return col


def _poly_mask(shape, pts, k, ss=4):
    """Antialiased polygon mask (0..1) at raster resolution (art px x k)."""
    import numpy as np
    from PIL import Image, ImageDraw
    H, W = shape
    m = Image.new("L", (W * ss // 2, H * ss // 2), 0)
    f = ss * k / 2
    ImageDraw.Draw(m).polygon([(x * f, y * f) for x, y in pts], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255


def _ang(dx, dy):
    """Engine angle of a direction: 0 = hanging straight down, +90 = pointing to screen-left (the old code-drawn rig's
    convention: a part drawn hanging down, rotated by `rotate(a)`, points along (-sin a, cos a))."""
    return math.degrees(math.atan2(-dx, dy))


def arm_geom(a):
    S, E = a["shoulder"], a["elbow"]
    Hd = a.get("hand") or [a["wrist"][0] + .35 * (a["wrist"][0] - E[0]), a["wrist"][1] + .35 * (a["wrist"][1] - E[1])]
    u0 = _ang(E[0] - S[0], E[1] - S[1])
    f0 = _ang(Hd[0] - E[0], Hd[1] - E[1]) - u0
    f0 = (f0 + 180) % 360 - 180
    return S, E, Hd, u0, f0, math.dist(S, E), math.dist(E, Hd)


def cut(name, d, r, src_png, scale):
    """Cut raster/v2/src.png (the art at `scale`) into body, head, bands and arm parts. Returns parts dict."""
    import numpy as np
    from PIL import Image
    from scipy import ndimage as ndi
    d = pathlib.Path(d)
    g = load2(d)
    rd = d / "raster/v2"
    k = scale
    im = np.asarray(Image.open(src_png).convert("RGBA"), np.float32) / 255
    rgb, a = im[..., :3], im[..., 3]
    Hr, Wr = a.shape
    A = a > .5
    h = r["head"]
    nx, ny = h["neck"]
    yf, yz = zones(r, g)
    parts = {"zones": [round(yf, 2), round(yz, 2)], "nb": NB}

    # ---- arms: whole-arm masks, split at the elbow with a round joint
    arms, arm_union = {}, np.zeros_like(a)
    Y, X = np.mgrid[0:Hr, 0:Wr].astype(np.float32)
    X /= k; Y /= k                                               # art px of every raster pixel
    for key, ar in sorted((g.get("arms") or {}).items()):
        P = _poly_mask(a.shape, ar["poly"], k)
        S, E, Hd, u0, f0, L1, L2 = arm_geom(ar)
        if ar.get("upper") and ar.get("fore"):
            up, fo = _poly_mask(a.shape, ar["upper"], k), _poly_mask(a.shape, ar["fore"], k)
        else:
            d1 = np.array([E[0] - S[0], E[1] - S[1]], float); d1 /= np.linalg.norm(d1)
            d2 = np.array([Hd[0] - E[0], Hd[1] - E[1]], float); d2 /= np.linalg.norm(d2)
            n = d1 + d2; n /= np.linalg.norm(n)
            side = (X - E[0]) * n[0] + (Y - E[1]) * n[1]           # < 0: shoulder side of the elbow line
            sm = np.clip(.5 - side * k, 0, 1)
            up, fo = P * sm, P * (1 - sm)
        R = ar.get("joint") or .45 * min(L1, L2)
        disc = np.clip((R - np.hypot(X - E[0], Y - E[1])) * k + .5, 0, 1)
        up, fo = np.maximum(up, P * disc), np.maximum(fo, P * disc)
        arms[key] = (P, up, fo, ar)
        arm_union = np.maximum(arm_union, P)

    # ---- head + bend region: per row, the run of opaque (non-arm) pixels through the neck column
    Ar = A & (arm_union < .5)
    xc = int(round(nx * k))
    hx = g.get("head_x") or [h["cx"] - 2.4 * h["rx"], h["cx"] + 2.4 * h["rx"]]
    Hm = np.zeros_like(A)
    yzr, yfr = int(math.ceil(yz * k)), int(round(yf * k))
    reach = int(.5 * h["rx"] * k)
    gap = int(GAP * k)
    Ard = ndi.binary_dilation(Ar, structure=np.ones((1, 2 * gap + 1), bool)) if gap else Ar   # curls/strands with small gaps join
    for y in range(0, min(Hr, yzr)):
        row = Ard[y]
        c0 = xc
        if not row[c0]:
            cand = np.flatnonzero(row[max(0, xc - reach): xc + reach + 1])
            if not len(cand):
                continue
            c0 = max(0, xc - reach) + cand[np.argmin(np.abs(cand + max(0, xc - reach) - xc))]
        l = c0
        while l > 0 and row[l - 1]:
            l -= 1
        rr = c0
        while rr < Wr - 1 and row[rr + 1]:
            rr += 1
        if y < yfr:
            l, rr = max(l, int(hx[0] * k)), min(rr, int(hx[1] * k))
        Hm[y, l:rr + 1] = Ar[y, l:rr + 1]
    if g.get("hair"):
        Hm &= (_poly_mask(a.shape, g["hair"], k) > .5) | (Y >= yf)
    Hm = ndi.binary_closing(Hm, iterations=2) & Ar
    # soft head mask: feathered only where it borders body pixels (grown into the background first)
    Hx = Hm | (ndi.binary_dilation(Hm, iterations=4) & ~A)
    mh = np.clip(ndi.gaussian_filter(Hx.astype(np.float32), 1.0) * 1.15, 0, 1) * ndi.binary_dilation(Hx, iterations=2)

    # ---- body with filled holes
    hole = np.maximum(mh, arm_union)
    B = A & (hole < .02)
    lum = rgb @ np.array([.299, .587, .114], np.float32)
    kn = (B & (lum > .24)).astype(np.float32)
    if kn.sum() < 100:
        kn = B.astype(np.float32)
    ys, xs = np.nonzero(hole > .01)
    pad = int(30 * k)
    y0_, y1_ = max(0, ys.min() - pad), min(Hr, ys.max() + pad)
    x0_, x1_ = max(0, xs.min() - pad), min(Wr, xs.max() + pad)
    fcol = rgb.copy()
    fcol[y0_:y1_, x0_:x1_] = _pushpull(rgb[y0_:y1_, x0_:x1_], kn[y0_:y1_, x0_:x1_])
    dist = ndi.distance_transform_edt(~B) / k                       # art px to the nearest kept body pixel
    fa = np.clip((FILL_D[1] - dist) / (FILL_D[1] - FILL_D[0]), 0, 1) * np.clip(1 - 2 * arm_union, 0, 1)
    for key, (P, up, fo, ar) in arms.items():
        te = ar.get("torso_edge")
        if te:                                                       # torso side of the line under the arm: solid
            (ax, ay), (bx, by) = te
            nxv, nyv = by - ay, -(bx - ax)
            cxp = (r["cx"] - ax) * nxv + ((ay + by) / 2 - ay) * nyv        # the torso centre is on the inside
            sgn = 1 if cxp >= 0 else -1
            ins = np.clip(((X - ax) * nxv + (Y - ay) * nyv) * sgn / math.hypot(nxv, nyv) * k + .5, 0, 1)   # antialiased
            fa = np.maximum(fa, (ins * (P > .01)).astype(np.float32))
        # the shoulder cap stays on the body (a raised arm leaves a shoulder, not a notch under the veil or collar)
        S_, E_, Hd_, u0_, f0_, L1_, L2_ = arm_geom(ar)
        Rs = ar.get("cap") or .7 * L1_
        cap = np.clip((Rs - np.hypot(X - S_[0], Y - S_[1])) * k / 3, 0, 1) * (Y < S_[1] + .15 * L1_)
        fa = np.maximum(fa, (cap * (P > .01)).astype(np.float32))
    fa = np.minimum(fa, a)                                           # only inside the painted silhouette
    # the hole of the head can't be filled where nothing of the body is near (top of the head: background shows,
    # which is right, the head moved away). Premultiplied blend: body pixels, fill under the holes.
    pa = (1 - hole) * a
    pf = hole * fa
    al = pa + pf
    col = (rgb * pa[..., None] + fcol * pf[..., None]) / np.maximum(al, 1e-6)[..., None]

    def save(key, c_, a_, extra=None):
        bb = (a_ > 1 / 255)
        if not bb.any():
            return None
        yy, xx = np.nonzero(bb)
        y0, y1, x0, x1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1
        out = np.dstack([c_[y0:y1, x0:x1], a_[y0:y1, x0:x1]])
        Image.fromarray(np.round(np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA").save(rd / f"{key}.png", compress_level=3)
        pt = {"file": f"v2_{key}.png", "src": f"{key}.png", "x": x0 / k, "y": y0 / k, "w": (x1 - x0) / k, "h": (y1 - y0) / k}
        if extra:
            pt.update(extra)
        parts[key] = pt
        return pt

    save("body", col, al)
    ah = a * mh
    rows = np.arange(Hr)[:, None] / k
    save("head", rgb, ah * (rows < yf))
    bands = []
    ys_ = [yf + (yz - yf) * i / NB for i in range(NB + 1)]
    tm = math.radians(tilt_max(r, g))
    cols = np.arange(Wr)[None, :] / k
    for i in range(NB):
        # every band tucks under the one above by enough to cover the step between their turns at its widest point
        rr_ = (rows[:, 0] >= ys_[i]) & (rows[:, 0] < ys_[i + 1])
        span = ah[rr_] > .1
        rmax = float(np.abs(cols[0][span.any(0)] - nx).max()) if span.any() else 0.0
        dw = abs(weight(ys_[i] - .5 * (ys_[1] - ys_[0]), yf, yz) - weight((ys_[i] + ys_[i + 1]) / 2, yf, yz)) if i else 0.0
        dw = max(dw, abs(weight((ys_[i] + ys_[i + 1]) / 2, yf, yz) - weight((ys_[i - 1] + ys_[i]) / 2, yf, yz)) if i else 1 - weight((ys_[0] + ys_[1]) / 2, yf, yz))
        ov = min(14.0, max(OV, math.ceil(dw * tm * rmax) + 2))
        sel = (rows >= ys_[i] - ov) & (rows < ys_[i + 1])
        pt = save(f"band{i}", rgb, ah * sel, {"wt": round(weight((ys_[i] + ys_[i + 1]) / 2, yf, yz), 4), "i": i})
        if pt:
            bands.append(pt)
            del parts[f"band{i}"]
    parts["bands"] = bands
    parts["arms"] = {}
    for key, (P, up, fo, ar) in arms.items():
        pu = save(f"arm{key}_upper", rgb, a * up)
        pf_ = save(f"arm{key}_fore", rgb, a * fo)
        del parts[f"arm{key}_upper"], parts[f"arm{key}_fore"]
        parts["arms"][key] = {"upper": pu, "fore": pf_}
    (rd / "parts.json").write_text(json.dumps(parts))
    return parts


def ensure(names, root, kit, load, scale):
    """Make (or reuse) the v2 parts of these puppets. The art is baked at `scale` once per art.svg (raster/v2/src.png,
    one browser launch for every missing one); a changed rig2.json or VERSION only re-cuts."""
    import os
    import subprocess
    out = {}
    todo = []
    for n in sorted(set(names)):
        d = pathlib.Path(root) / n
        if load(n).get("static"):
            continue
        st = d / "raster/v2/stamp"
        if not (st.exists() and st.read_text() == stamp(d, scale)):
            todo.append(n)
    bake = []
    for n in todo:
        d = pathlib.Path(root) / n
        rd = d / "raster/v2"
        rd.mkdir(parents=True, exist_ok=True)
        sst = f"{scale}-" + hashlib.sha1((d / "art.svg").read_bytes()).hexdigest()[:16]
        if not ((rd / "src.png").exists() and (rd / "src.stamp").exists() and (rd / "src.stamp").read_text() == sst):
            r = load(n)
            W, H = r["size"]
            bake.append((n, sst, {"svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{r["_inner"]}</svg>',
                                  "out": str(rd / f"_src{os.getpid()}.png"), "w": W, "h": H, "scale": scale, "jpeg": False}))
    if bake:
        jf = pathlib.Path(root).parent / f".raster2_jobs{os.getpid()}.json"
        jf.write_text(json.dumps([b[2] for b in bake]))
        res = subprocess.run(["node", str(pathlib.Path(kit) / "bake.js"), str(jf)], capture_output=True, text=True, cwd=str(kit))
        jf.unlink(missing_ok=True)
        if res.returncode:
            raise SystemExit("rig2 raster failed: " + res.stderr[-400:])
        for n, sst, j in bake:
            rd = pathlib.Path(root) / n / "raster/v2"
            os.replace(j["out"], rd / "src.png")
            (rd / "src.stamp").write_text(sst)
    for n in todo:
        d = pathlib.Path(root) / n
        cut(n, d, load(n), d / "raster/v2/src.png", scale)
        (d / "raster/v2/stamp").write_text(stamp(d, scale))
    for n in sorted(set(names)):
        p = pathlib.Path(root) / n / "raster/v2/parts.json"
        if p.exists():
            out[n] = json.loads(p.read_text())
    return out
