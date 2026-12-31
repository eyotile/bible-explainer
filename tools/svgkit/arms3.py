"""Vector arms for painted puppets (cast `arms: vector`, needs rig v2 and <puppet>/rig3.json).

A painted puppet is ONE flat picture: its arms can only be cut out and rotated, and a cut-out arm tears at the shoulder
and stretches once it moves more than ~35 degrees from the painted pose (research/hands_fix_plan.md). Here the painted
arms are erased from the body once and the engine draws the arms as code every frame (tools/svgkit/arms3.js): a sleeve
tube that bends smoothly at the elbow (or a robe's bell sleeve that hangs with gravity), a cuff, and a hand from a small
library of hand drawings (rest, open, palm up, point, fist, grip, flat, pray, lay), colours sampled from the painting
(skin from the face) and the art's own outline width. Rig v2's bones, angles and IK are reused, so `point`, `wave`, `raise`, `welcome`, `reach`,
`hold`, `hand_chest`, `pray`, walks... work at any angle.

Arm removal (once per puppet, cached in <puppet>/raster/v3/ next to rig v2's parts):
  * the arm polygon (rig2.json `poly`) is cut out of rig v2's filled body;
  * the part of it on the torso side of the arm's `edge` polyline (rig3.json) is inpainted (OpenCV Telea from the
    surrounding cloth, dark outline pixels excluded as sources; push-pull colour fill if OpenCV is missing), the rest is
    made transparent;
  * the body's dark outline is redrawn along `edge` with the art's ink colour and line width.

rig3.json (art pixels), per arm A (screen-left in the art) / B:
  {"ink_w": 3.6, "sample": {"ink": [x0,y0,x1,y1]},
   "arms": {"A": {"style": "fitted" | "bell",
                  "r": [r_shoulder, r_elbow, r_wrist],   # sleeve half-widths (bell: the top side of the arm)
                  "end": [x, y],                         # sleeve end (cuff end / middle of the opening) on the painted arm
                  "cuff": [length, half_width],          # fitted only
                  "hand": [length, width],
                  "edge": [[x, y], ...],                 # new torso outline under the arm, top (shoulder) to bottom;
                                                         # bell: from the armpit UP to the shoulder (the drape joins it)
                  "stroke": 4,                           # optional: outline only the first n edge points (a robe's
                                                         # shoulder has no line where the sleeve joins it)
                  "pin": 20,                             # shoulder cap outline: degrees past the top toward the neck
                  "rest_hand": "palm",                   # hand drawing at rest (default "rest": relaxed, hanging)
                  "hang": 158, "flare": .18, "sag": .6, "lip": 1.3,   # bell only: hem drop, hem slant, drape sag, opening bulge
                  "sleeve_at": [x0,y0,x1,y1], "skin_at": [...], "lining_at": [...]}}}   # colour sample boxes
"""
import hashlib
import json
import math
import pathlib

VERSION = "a3c"


def load3(d):
    p = pathlib.Path(d) / "rig3.json"
    return json.loads(p.read_text()) if p.exists() else {}


def has(d):
    return (pathlib.Path(d) / "rig3.json").exists() and bool(load3(d).get("arms"))


def stamp(d, v2stamp):
    h = hashlib.sha1((pathlib.Path(d) / "rig3.json").read_bytes() + v2stamp.encode()).hexdigest()[:16]
    return f"{VERSION}-{h}"


def _hex(c):
    return "#%02x%02x%02x" % tuple(int(round(max(0, min(255, v)))) for v in c)


def colours(d, g):
    """Colours sampled from the painting: ink (darkest outline pixels), per arm sleeve base / shadow / fold, lining,
    skin / skin line."""
    import numpy as np
    from PIL import Image
    im = np.asarray(Image.open(pathlib.Path(d) / "art.png").convert("RGBA")).astype(float)

    def px(box):
        x0, y0, x1, y1 = [int(v) for v in box]
        c = im[y0:y1, x0:x1]
        c = c[c[..., 3] > 250][:, :3]
        return c, c @ np.array([.299, .587, .114])

    def mode(c, l, lo, hi):           # mean colour of the pixels between two luminance percentiles
        a, b = np.percentile(l, lo), np.percentile(l, hi)
        s = c[(l >= a) & (l <= b)]
        return s.mean(0) if len(s) else c.mean(0)
    out = {"arms": {}}
    inks = []
    import puppets
    h = puppets.load(pathlib.Path(d).name)["head"]
    face = g.get("face_at") or [h["cx"] - .5 * h["rx"], h["cy"] - .1 * h["ry"], h["cx"] + .5 * h["rx"], h["cy"] + .55 * h["ry"]]
    for K, a in g["arms"].items():
        c, l = px(a["sleeve_at"])
        base = mode(c, l, 45, 90)
        inks.append(c[l <= np.percentile(l, 1.0)].mean(0))
        # shadow: the cloth's own darker tone (folds/shade), not the outline
        cloth = l > np.percentile(l, 4)
        sh = mode(c[cloth], l[cloth], 3, 14)
        sh = base + (sh - base) * 1.15 if np.abs(sh - base).sum() > 18 else base * np.array([.9, .86, .8])
        fold = base + (sh - base) * 1.6
        # skin: the painted FACE's tones (light and its cel shadow), so hands match the face, not a small hand crop
        fc, fl = px(face)
        sk = (fc[:, 0] > 170) & (fc[:, 0] > fc[:, 1] + 25) & (fc[:, 1] > fc[:, 2] + 15)
        if sk.sum() > 200:
            fc, fl = fc[sk], fl[sk]
        else:
            fc, fl = px(a["skin_at"])
        skin = mode(fc, fl, 40, 85)
        dark = mode(fc, fl, 4, 12)
        o = {"base": _hex(base), "shade": _hex(sh), "fold": _hex(fold), "skin": _hex(skin),
             "skin_shade": _hex(skin + (dark - skin) * .85), "skin_line": _hex(skin * np.array([.72, .58, .5]))}
        if a.get("lining_at"):
            lc, ll = px(a["lining_at"])
            o["lining"] = _hex(mode(lc, ll, 20, 60))
        out["arms"][K] = o
    if g.get("sample", {}).get("ink"):
        c, l = px(g["sample"]["ink"])
        out["ink"] = _hex(c[l <= np.percentile(l, 2)].mean(0))
    else:
        out["ink"] = _hex(np.mean(inks, 0))
    return out


def _poly_mask(shape, pts, k, ss=4):
    import numpy as np
    from PIL import Image, ImageDraw
    H, W = shape
    m = Image.new("L", (W * ss // 2, H * ss // 2), 0)
    f = ss * k / 2
    ImageDraw.Draw(m).polygon([(x * f, y * f) for x, y in pts], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255


def _stroke(shape, pts, k, width, ss=4):
    """Antialiased round-capped polyline (art px, width in art px) as a 0..1 mask at raster scale."""
    import numpy as np
    from PIL import Image, ImageDraw
    H, W = shape
    m = Image.new("L", (W * ss // 2, H * ss // 2), 0)
    f = ss * k / 2
    dr = ImageDraw.Draw(m)
    P = [(x * f, y * f) for x, y in pts]
    w = max(1, int(round(width * f)))
    dr.line(P, fill=255, width=w, joint="curve")
    for x, y in (P[0], P[-1]):
        dr.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255


def remove(name, d, r, scale, parts2):
    """Erase the painted arms from rig v2's body (raster/v3/body.png): inpaint the torso behind them, redraw its outline."""
    import numpy as np
    from PIL import Image
    from scipy import ndimage as ndi
    import rig2
    d = pathlib.Path(d)
    g2, g3 = rig2.load2(d), load3(d)
    k = scale
    rd = d / "raster/v3"
    rd.mkdir(parents=True, exist_ok=True)
    src = np.asarray(Image.open(d / "raster/v2/src.png").convert("RGBA"), np.float32) / 255
    Hr, Wr = src.shape[:2]
    b = parts2["body"]
    bim = np.asarray(Image.open(d / "raster/v2" / b["src"]).convert("RGBA"), np.float32) / 255
    body = np.zeros_like(src)
    y0, x0 = int(round(b["y"] * k)), int(round(b["x"] * k))
    body[y0:y0 + bim.shape[0], x0:x0 + bim.shape[1]] = bim[:Hr - y0, :Wr - x0]
    col = colours(d, g3)
    ink = np.array([int(col["ink"][i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
    iw = float(g3.get("ink_w", 3.5))
    cut = np.zeros((Hr, Wr), np.float32)
    fill = np.zeros((Hr, Wr), np.float32)
    Fs = {}
    for K, a3 in sorted(g3["arms"].items()):
        a2 = g2["arms"][K]
        P = _poly_mask((Hr, Wr), a2["poly"], k)
        P = np.maximum(P, ndi.grey_dilation(P, size=int(2 * k) * 2 + 1))   # 2 art px more: no sleeve edge remnants
        e = a3["edge"]
        cx = r["cx"]
        F = _poly_mask((Hr, Wr), e + [[cx, e[-1][1]], [cx, e[0][1]]], k)
        cut = np.maximum(cut, P)
        fill = np.maximum(fill, P * F)
        Fs[K] = F
    # ---- inpaint the torso behind the arms from the body's own cloth (outline pixels are not sources)
    rgb = src[..., :3]
    lum = rgb @ np.array([.299, .587, .114], np.float32)
    known = (body[..., 3] > .95) & (cut < .01)
    dark = lum < .45
    near = ndi.distance_transform_edt(cut < .01) / k < 10        # within 10 art px of the hole
    known &= ~(dark & near)
    ys, xs = np.nonzero(fill > .01)
    pad = int(40 * k)
    ya, yb, xa, xb = max(0, ys.min() - pad), min(Hr, ys.max() + pad), max(0, xs.min() - pad), min(Wr, xs.max() + pad)
    patch = np.clip(rgb[ya:yb, xa:xb] * 255, 0, 255).astype(np.uint8)
    unk = (~known[ya:yb, xa:xb]).astype(np.uint8) * 255
    try:
        import cv2
        out = cv2.inpaint(np.ascontiguousarray(patch[..., ::-1]), unk, int(6 * k), cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32) / 255
    except ImportError:
        out = rig2._pushpull(rgb[ya:yb, xa:xb], known[ya:yb, xa:xb].astype(np.float32))
    inp = rgb.copy()
    inp[ya:yb, xa:xb] = out
    # soften the inpainted cloth a little (Telea leaves streaks along isophotes)
    sm = np.dstack([ndi.gaussian_filter(inp[..., i], 1.2 * k) for i in range(3)])
    inp = np.where((fill > .01)[..., None], sm, inp)
    # ---- composite: keep the body outside the arms, the inpainted torso inside the fill, nothing elsewhere
    al = body[..., 3] * (1 - cut) + fill
    c = (body[..., :3] * (body[..., 3] * (1 - cut))[..., None] + inp * fill[..., None]) / np.maximum(al, 1e-6)[..., None]
    # ---- redraw the torso's outline along each arm's edge
    for K, a3 in sorted(g3["arms"].items()):
        s = _stroke((Hr, Wr), a3["edge"][:a3.get("stroke", len(a3["edge"]))], k, iw)
        c = c * (1 - s[..., None]) * al[..., None] + ink * s[..., None]
        al = al * (1 - s) + s
        c = c / np.maximum(al, 1e-6)[..., None]
    out = np.dstack([np.clip(c, 0, 1), np.clip(al, 0, 1)])

    def save(key, img):
        yy, xx = np.nonzero(img[..., 3] > 1 / 255)
        Y0, Y1, X0, X1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1
        Image.fromarray(np.round(img[Y0:Y1, X0:X1] * 255).astype(np.uint8), "RGBA").save(rd / f"{key}.png", compress_level=3)
        return {"file": f"v3_{key}.png", "src": f"{key}.png", "x": X0 / k, "y": Y0 / k, "w": (X1 - X0) / k, "h": (Y1 - Y0) / k}
    parts = {"body": save("body", out), "col": col, "socket": {}}
    # shoulder sockets: the torso around each shoulder joint (with its redrawn outline), drawn again over the arm's root,
    # so a raised arm comes out from behind the torso's side instead of showing its round top over the chest
    Y, X = np.mgrid[0:Hr, 0:Wr].astype(np.float32) / k
    for K, a3 in sorted(g3["arms"].items()):
        S = g2["arms"][K]["shoulder"]
        R = 1.35 * max(a3["r"])
        disc = np.clip((R - np.hypot(X - S[0], Y - S[1])) / 6, 0, 1)
        F = np.clip(ndi.grey_dilation(Fs[K], size=int(iw * k) | 1), 0, 1)
        m = disc * F * (Y > S[1] - .2 * a3["r"][0])
        if m.max() > 0:
            parts["socket"][K] = save(f"socket{K}", np.dstack([out[..., :3], out[..., 3] * m]))
    (rd / "parts.json").write_text(json.dumps(parts))
    return parts


def ensure(names, root, scale, parts2):
    """Make (or reuse) the arm-less bodies of these puppets (rig v2 parts must exist)."""
    out = {}
    for n in sorted(set(names)):
        d = pathlib.Path(root) / n
        if not has(d) or n not in parts2:
            continue
        st = d / "raster/v3/stamp"
        s = stamp(d, (d / "raster/v2/stamp").read_text())
        if not (st.exists() and st.read_text() == s and (d / "raster/v3/parts.json").exists()):
            remove(n, d, __import__("puppets").load(n), scale, parts2[n])
            st.write_text(s)
        out[n] = json.loads((d / "raster/v3/parts.json").read_text())
    return out


def js3(r, name, d):
    """The arm spec for arms3.js, in the character's local units."""
    import rig2
    g2, g3 = rig2.load2(d), load3(d)
    k = r.get("height", 560) / (r["feet"] - r["top"])
    to = lambda x, y: [round((x - r["cx"]) * k, 2), round((y - r["feet"]) * k, 2)]
    o = {"iw": round(float(g3.get("ink_w", 3.5)) * k, 3), "arms": {}}
    for K, a3 in sorted(g3["arms"].items()):
        S, E, Hd, u0, f0, L1, L2 = rig2.arm_geom(g2["arms"][K])
        ex, ey = a3["end"]
        dx, dy = (Hd[0] - E[0]) / L2, (Hd[1] - E[1]) / L2
        v = {"style": a3.get("style", "fitted"), "r": [round(x * k, 2) for x in a3["r"]],
             "end": round(((ex - E[0]) * dx + (ey - E[1]) * dy) / L2, 4), "hand": [round(x * k, 2) for x in a3["hand"]]}
        if a3.get("rest_hand"):
            v["rest"] = a3["rest_hand"]
        if "pin" in a3:
            v["pin"] = a3["pin"]
        if v["style"] == "bell":
            v.update({"hang": round(a3.get("hang", 150) * k, 2), "flare": a3.get("flare", .18), "sag": a3.get("sag", .6),
                      "lip": a3.get("lip", 1.0), "edge": [to(*p) for p in a3["edge"]]})
        else:
            v["cuff"] = [round(x * k, 2) for x in a3.get("cuff", [24, a3["r"][2] * .8])]
        o["arms"][K] = v
    return o


def markup(p, name, r, d, col, sock=None, art=""):
    """The arm elements of one instance (arms3.js sets their path data every frame), in drawing order per arm."""
    g3 = load3(d)
    k = r.get("height", 560) / (r["feet"] - r["top"])
    iw = float(g3.get("ink_w", 3.5)) * k
    ink = col["ink"]
    out = []
    sock = sock or {}
    for K, a3 in sorted(g3["arms"].items()):
        c = col["arms"][K]
        q = f"{p}-v{K}"
        rr = sum(a3["r"]) / 3 * k
        lj = 'stroke-linejoin="round" stroke-linecap="round"'
        s = [f'<path id="{q}wi" fill="none" stroke="{ink}" {lj}/><path id="{q}w" fill="none" stroke="{c["skin"]}" {lj}/>',
             f'<path id="{q}i" fill="{ink}" stroke="{ink}" stroke-width="{2 * iw:.2f}" {lj}/>',
             f'<path id="{q}f" fill="{c["base"]}"/>']
        if a3.get("style") == "bell":
            s.append(f'<path id="{q}l" fill="{c.get("lining", c["shade"])}"/>')
            s.append(f'<path id="{q}s" fill="none" stroke="{c["shade"]}" stroke-width="{rr * .5:.2f}" stroke-linecap="round" opacity=".5"/>')
        else:
            s.append(f'<path id="{q}s" fill="none" stroke="{c["shade"]}" stroke-width="{rr * .55:.2f}" {lj} opacity=".75"/>')
        s.append(f'<path id="{q}d" fill="none" stroke="{c["fold"]}" stroke-width="{2.4 * k:.2f}" {lj} opacity=".85"/>')
        if sock.get(K):
            pt = sock[K]
            s.append(f'<g transform="{art}"><image href="assets/pp/{name}-{pt["file"]}" x="{pt["x"]:.1f}" y="{pt["y"]:.1f}" '
                     f'width="{pt["w"]:.1f}" height="{pt["h"]:.1f}" preserveAspectRatio="none"/></g>')
        s.append(f'<path id="{q}k" fill="{c["base"]}"/><path id="{q}K" fill="none" stroke="{ink}" stroke-width="{iw:.2f}" {lj}/>')
        # a digit = its thin outline (separates touching fingers), its skin, its cel shadow strip
        dig = (f'<path fill="{ink}" stroke="{ink}" stroke-width="{1.1 * iw:.2f}" {lj}/><path fill="{c["skin"]}"/>'
               f'<path fill="{c["skin_shade"]}"/>')
        s.append(f'<path id="{q}hx" fill="{ink}" stroke="{ink}" stroke-width="{2 * iw:.2f}" {lj}/>')
        s.append(f'<g id="{q}hb">{dig * 4}</g>')
        s.append(f'<path id="{q}hp" fill="{c["skin"]}"/><path id="{q}hs" fill="{c["skin_shade"]}"/>')
        s.append(f'<g id="{q}hF">{dig * 4}</g>')
        s.append(f'<g id="{q}ht">{dig}</g>')
        s.append(f'<path id="{q}hd" fill="none" stroke="{ink}" stroke-width="{.55 * iw:.2f}" {lj} opacity=".8"/>')
        if a3.get("style") == "bell":
            s.append(f'<path id="{q}r" fill="none" stroke="{ink}" stroke-width="{iw:.2f}" {lj}/>')
        else:
            s.append(f'<path id="{q}ci" fill="{ink}" stroke="{ink}" stroke-width="{2 * iw:.2f}" {lj}/>'
                     f'<path id="{q}cf" fill="{c["base"]}"/>'
                     f'<path id="{q}cd" fill="none" stroke="{c["fold"]}" stroke-width="{2.2 * k:.2f}" {lj}/>')
        out.append("".join(s))
    return "".join(out)
