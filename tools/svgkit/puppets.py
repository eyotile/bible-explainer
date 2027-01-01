"""Cut-out puppets: a locked character drawn once as artwork (traced SVG), split into body, arms and head, and
animated by the same engine actions as the code-drawn characters (talk with lip sync, blink, look, lean, walk bob,
head tilt, arm gestures).

Each puppet lives in video-studio/brand/puppets/<name>/ with:
  art.svg   traced artwork (vtracer), transparent background
  art.png   the same artwork as a cut-out PNG (used to sample skin/beard colours)
  rig.json  landmarks in art pixels: head ellipse + neck pivot, eyes, mouth, optional arm polygons + shoulder pivots

Use in a story:  cast: {jesus: {puppet: jesus}}
"""
import json, pathlib, re, shutil, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2] / "video-studio/brand/puppets"
KIT = pathlib.Path(__file__).resolve().parent
INK = "#3a1e10"
_cache = {}
# Raster mode (default): each puppet is drawn from pre-cut PNG parts (body with holes, head, arms) made once from
# art.svg at 2x and cached in <puppet>/raster/. The vector mode redrew the whole traced artwork 3-4 times per frame
# through masks and clip-paths, which was most of the render time. Set `puppet_raster: false` in a story for vector.
RASTER = True
RASTER_SCALE = 3
RASTER_VERSION = "r2"
_parts = {}
# motion_preset: cinematic (compile.py sets CINE): the body's lower half and a bearded head's chin are also cut into thin
# horizontal strips (strips.json beside parts.json), which engine.js skews one by one as a mesh warp so robe hems and
# beard tips sway and trail behind moves. Off by default: stories without the preset get exactly the old markup.
CINE = False
STRIP_VERSION = "s2"
_strips = {}
# rig v2 (compile.py sets RIG2 for `motion_preset: cinematic` unless the story says `rig2: false`): a head that bends into
# the shoulders with its hair, filled holes behind every cut, and jointed arms where rig2.json has them (tools/svgkit/rig2.py).
RIG2 = False
_parts2 = {}
# vector arms (cast `arms: vector`, tools/svgkit/arms3.py): compile.py lists the puppets that use them in ARMS3; their
# painted arms are erased from the rig v2 body (raster/v3/) and the engine draws code arms and hands instead.
ARMS3 = set()
_parts3 = {}


def _stamp(name):
    import hashlib
    d = ROOT / name
    return f'{RASTER_VERSION}-{RASTER_SCALE}-' + hashlib.sha1((d / "art.svg").read_bytes() + (d / "rig.json").read_bytes()).hexdigest()[:16]


def ensure_rasters(names):
    """Make (or reuse) the PNG parts for these puppets. One browser launch rasterises every missing artwork."""
    names = sorted(set(names))
    todo = [n for n in names if not ((ROOT / n / "raster/stamp").exists() and (ROOT / n / "raster/stamp").read_text() == _stamp(n))]
    if todo:
        jobs = []
        for n in todo:
            r = load(n)
            rd = ROOT / n / "raster"
            if rd.exists():
                shutil.rmtree(rd)
            rd.mkdir()
            W, H = r["size"]
            jobs.append({"svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{r["_inner"]}</svg>',
                         "out": str(rd / "_src.png"), "w": W, "h": H, "scale": RASTER_SCALE, "jpeg": False})
        jf = ROOT.parent / ".raster_jobs.json"
        jf.write_text(json.dumps(jobs))
        res = subprocess.run(["node", str(KIT / "bake.js"), str(jf)], capture_output=True, text=True, cwd=str(KIT))
        jf.unlink(missing_ok=True)
        if res.returncode:
            raise SystemExit("puppet raster failed: " + res.stderr[-400:])
        for n in todo:
            _cut(n)
    for n in names:
        _parts[n] = json.load(open(ROOT / n / "raster/parts.json"))
    if RIG2:
        import rig2
        _parts2.update(rig2.ensure(names, ROOT, KIT, load, RASTER_SCALE))
        if ARMS3 & set(names):
            import arms3
            _parts3.update(arms3.ensure(ARMS3 & set(names), ROOT, RASTER_SCALE, _parts2))
    return {n: _parts[n] for n in names}


def _cut(name):
    """Cut full.png into body (head and arm holes), head (ellipse) and arms (polygons), each cropped to its pixels."""
    from PIL import Image, ImageChops, ImageDraw
    r = load(name)
    rd = ROOT / name / "raster"
    full = Image.open(rd / "_src.png").convert("RGBA")
    k = RASTER_SCALE
    SS = 4                                                    # supersample masks so cut edges stay smooth

    def mask(draw_fn):
        m = Image.new("L", (full.width * SS // 2, full.height * SS // 2), 0)   # half-res x SS keeps memory small
        f = SS * k / 2
        draw_fn(ImageDraw.Draw(m), f)
        return m.resize(full.size, Image.LANCZOS)

    def ell(dr, f, h, g=1.0):
        dr.ellipse([(h["cx"] - h["rx"] * g) * f, (h["cy"] - h["ry"] * g) * f, (h["cx"] + h["rx"] * g) * f, (h["cy"] + h["ry"] * g) * f], fill=255)

    def poly(dr, f, pts):
        dr.polygon([(x * f, y * f) for x, y in pts], fill=255)

    alpha = full.getchannel("A")
    parts = {}

    def save(key, m):
        im = full.copy()
        im.putalpha(ImageChops.multiply(alpha, m))
        bb = im.getchannel("A").getbbox()
        if not bb:
            return
        im = im.crop(bb)
        fn = f"{key}.png"
        im.save(rd / fn, optimize=False, compress_level=3)
        parts[key] = {"file": fn, "x": bb[0] / k, "y": bb[1] / k, "w": im.width / k, "h": im.height / k}

    if r.get("static"):
        save("full", Image.new("L", full.size, 255))
    else:
        h, arms = r["head"], r.get("arms", {})
        holes = mask(lambda dr, f: (ell(dr, f, h, .96), [poly(dr, f, a["poly"]) for a in arms.values()]))
        save("body", ImageChops.invert(holes))
        save("head", mask(lambda dr, f: ell(dr, f, h)))
        for key, a in arms.items():
            save(f"arm_{key}", mask(lambda dr, f, a=a: poly(dr, f, a["poly"])))
    (rd / "_src.png").unlink()
    (rd / "parts.json").write_text(json.dumps(parts))
    (rd / "stamp").write_text(_stamp(name))


def ensure_strips(name, v2=False, v3=False):
    """Cut (or reuse) the sway strips of one puppet: N bands from the waist to the feet of body.png, and (bearded rigs
    only) 3 bands from under the mouth to the chin of head.png. Detects the robe hem from the row widths of the cut-out.
    v2: the same body strips cut from rig v2's filled body (raster/v2/), no head strips (the beard bends with the bands).
    v3: the same from the arm-less body of vector arms (raster/v3/)."""
    if v3:
        v2 = "v3"
    if (name, v2) in _strips if v2 else name in _strips:
        return _strips[(name, v2) if v2 else name]
    import numpy as np
    from PIL import Image
    rd = ROOT / name / ("raster/v3" if v2 == "v3" else "raster/v2" if v2 else "raster")
    f = rd / "strips.json"
    if v2:
        stamp = (rd / "stamp").read_text() + "-" + STRIP_VERSION
    else:
        stamp = _stamp(name) + "-" + STRIP_VERSION
    if f.exists():
        j = json.loads(f.read_text())
        if j.get("stamp") == stamp:
            _strips[(name, v2) if v2 else name] = j
            return j
    r, parts, k = load(name), (_parts3 if v2 == "v3" else _parts2 if v2 else _parts)[name], RASTER_SCALE
    j = {"stamp": stamp}
    pre = "v3_" if v2 == "v3" else "v2_" if v2 else ""
    if not r.get("static") and "body" in parts:
        b = parts["body"]
        im = Image.open(rd / b.get("src", b["file"]))
        a = np.asarray(im.getchannel("A")) > 40
        row = a.sum(1)                                            # opaque width per raster row
        to_art = lambda rr: b["y"] + rr / k
        to_row = lambda y: int(round((y - b["y"]) * k))
        neck, feet = r["head"]["neck"][1], r["feet"]
        wy = neck + .40 * (feet - neck)                           # waist: below the sash on these figures
        # hem: going down from the waist the robe keeps widening; where the width falls under half its widest, the legs start
        hem, runmax, lo = None, 0, to_row(wy + .30 * (feet - wy))
        for rr in range(max(0, to_row(wy)), len(row)):
            runmax = max(runmax, row[rr])
            if rr >= lo and runmax > 0 and row[rr] < .5 * runmax:
                hem = to_art(rr - 1)
                break
        if not hem or hem > feet - 8:
            hem = wy + .80 * (feet - wy)
        n = 8
        ys = [wy + (feet + 6 - wy) * i / n for i in range(n + 1)]
        keys = []
        top = im.crop((0, 0, im.width, max(1, to_row(ys[0]) + 1)))
        top.save(rd / f"{pre}body_top.png", compress_level=3)
        keys.append({"file": f"{pre}body_top.png", "x": b["x"], "y": b["y"], "w": im.width / k, "h": top.height / k})
        for i in range(n):
            ra, rb = max(0, to_row(ys[i]) - 1), min(im.height, to_row(ys[i + 1]) + 1)
            if rb <= ra:
                continue
            fn = f"{pre}body_s{i}.png"
            im.crop((0, ra, im.width, rb)).save(rd / fn, compress_level=3)
            keys.append({"file": fn, "x": b["x"], "y": to_art(ra), "w": im.width / k, "h": (rb - ra) / k, "band": i})
        j["body"] = {"parts": keys, "ys": [round(y, 2) for y in ys], "wy": round(wy, 2), "hem": round(hem, 2), "feet": feet}
        h, m = r["head"], r.get("mouth", {})
        if "head" in parts and m.get("beard") is True and not v2:
            hp = parts["head"]
            hi = Image.open(rd / hp["file"])
            y0 = m["cy"] + max(m["ry"] * 1.9, 14) + 3
            y1 = min(h["cy"] + h["ry"], hp["y"] + hi.height / k)
            if y1 - y0 >= 12:
                hb = [y0 + (y1 + 4 - y0) * i / 3 for i in range(4)]
                hr = lambda y: int(round((y - hp["y"]) * k))
                hk = []
                t_ = hi.crop((0, 0, hi.width, max(1, hr(hb[0]) + 1)))
                t_.save(rd / "head_top.png", compress_level=3)
                hk.append({"file": "head_top.png", "x": hp["x"], "y": hp["y"], "w": hi.width / k, "h": t_.height / k})
                for i in range(3):
                    ra, rb = max(0, hr(hb[i]) - 1), min(hi.height, hr(hb[i + 1]) + 1)
                    if rb <= ra:
                        continue
                    fn = f"head_s{i}.png"
                    hi.crop((0, ra, hi.width, rb)).save(rd / fn, compress_level=3)
                    hk.append({"file": fn, "x": hp["x"], "y": hp["y"] + ra / k, "w": hi.width / k, "h": (rb - ra) / k, "band": i})
                j["head"] = {"parts": hk, "ys": [round(y, 2) for y in hb]}
    f.write_text(json.dumps(j))
    _strips[(name, v2) if v2 else name] = j
    return j


def copy_rasters(out):
    """Put the parts used by this story into <build>/assets/pp/ (paths the page loads)."""
    dst = pathlib.Path(out) / "assets/pp"
    dst.mkdir(parents=True, exist_ok=True)
    for n, parts in _parts.items():
        for key, pt in parts.items():
            src, tgt = ROOT / n / "raster" / pt["file"], dst / f'{n}-{pt["file"]}'
            if not tgt.exists() or tgt.stat().st_mtime < src.stat().st_mtime:
                shutil.copy2(src, tgt)
    for n, parts in _parts2.items():
        for pt in [parts["body"], parts["head"], *parts["bands"], *[x for ap in parts.get("arms", {}).values() for x in ap.values()]]:
            src, tgt = ROOT / n / "raster/v2" / pt["src"], dst / f'{n}-{pt["file"]}'
            if not tgt.exists() or tgt.stat().st_mtime < src.stat().st_mtime:
                shutil.copy2(src, tgt)
    for n, parts in _parts3.items():
        for pt in [parts["body"], *parts.get("socket", {}).values()]:
            src, tgt = ROOT / n / "raster/v3" / pt["src"], dst / f'{n}-{pt["file"]}'
            if not tgt.exists() or tgt.stat().st_mtime < src.stat().st_mtime:
                shutil.copy2(src, tgt)
    for n, st in _strips.items():
        n, sub = (n[0], "raster/v3" if n[1] == "v3" else "raster/v2") if isinstance(n, tuple) else (n, "raster")
        for grp in ("body", "head"):
            for pt in (st.get(grp) or {}).get("parts", []):
                src, tgt = ROOT / n / sub / pt["file"], dst / f'{n}-{pt["file"]}'
                if not tgt.exists() or tgt.stat().st_mtime < src.stat().st_mtime:
                    shutil.copy2(src, tgt)


def _img(name, key, pt=None):
    pt = pt or _parts[name][key]
    return f'<image href="assets/pp/{name}-{pt["file"]}" x="{pt["x"]:.1f}" y="{pt["y"]:.1f}" width="{pt["w"]:.1f}" height="{pt["h"]:.1f}" preserveAspectRatio="none"/>'


def load(name):
    if name in _cache:
        return _cache[name]
    d = ROOT / name
    rig = json.load(open(d / "rig.json"))
    svg = (d / "art.svg").read_text()
    inner = svg[svg.index(">", svg.index("<svg")) + 1: svg.rindex("</svg>")]
    from PIL import Image
    im = Image.open(d / "art.png").convert("RGB")
    hexc = lambda p: "#%02x%02x%02x" % im.getpixel(tuple(int(v) for v in p))
    rig["_skin"] = rig.get("skin") or hexc(rig["skin_at"])
    rig["_cover"] = rig.get("cover") or (hexc(rig.get("cover_at", rig["skin_at"])) if rig.get("mouth", {}).get("beard", True) else rig["_skin"])
    rig["_inner"] = inner
    _cache[name] = rig
    return rig


def defs(name):
    """The artwork once, plus the masks and clips that cut it into parts (shared by every instance)."""
    r = load(name)
    if RASTER:
        return ""
    if r.get("static"):
        return f'<g id="pps-{name}">{r["_inner"]}</g>'
    W, H = r["size"]
    h = r["head"]
    arms = r.get("arms", {})
    pts = lambda poly: " ".join(f"{x},{y}" for x, y in poly)
    body_holes = (f'<ellipse cx="{h["cx"]}" cy="{h["cy"]}" rx="{h["rx"] * .96:.1f}" ry="{h["ry"] * .96:.1f}" fill="#000"/>'
                  + "".join(f'<polygon points="{pts(a["poly"])}" fill="#000"/>' for a in arms.values()))
    out = [f'<g id="pps-{name}">{r["_inner"]}</g>',
           f'<mask id="ppm-{name}-body" maskUnits="userSpaceOnUse" x="-50" y="-50" width="{W + 100}" height="{H + 100}">'
           f'<rect x="-50" y="-50" width="{W + 100}" height="{H + 100}" fill="#fff"/>{body_holes}</mask>',
           f'<clipPath id="ppc-{name}-head"><ellipse cx="{h["cx"]}" cy="{h["cy"]}" rx="{h["rx"]}" ry="{h["ry"]}"/></clipPath>']
    for k, a in arms.items():
        out.append(f'<clipPath id="ppc-{name}-{k}"><polygon points="{pts(a["poly"])}"/></clipPath>')
    return "".join(out)


def _mouths(p, r):
    m = r["mouth"]
    cx, cy, rx, ry = m["cx"], m["cy"], m["rx"], m["ry"]
    cover = (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 1.18:.1f}" ry="{max(ry * 1.9, 14):.1f}" fill="{r["_cover"]}"/>')
    dark, teeth, tongue = "#5a1f18", "#fffaf2", "#d9706a"
    ln = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'

    def hole(ax, ay, tooth=True, tng=True):
        return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * ax:.1f}" ry="{max(ry, 8) * ay:.1f}" fill="{dark}" {ln}/>'
                + (f'<path d="M{cx - rx * ax * .8:.1f},{cy - max(ry, 8) * ay * .55:.1f} Q{cx},{cy - max(ry, 8) * ay * .95:.1f} {cx + rx * ax * .8:.1f},{cy - max(ry, 8) * ay * .55:.1f} '
                   f'L{cx + rx * ax * .7:.1f},{cy - max(ry, 8) * ay * .2:.1f} Q{cx},{cy - max(ry, 8) * ay * .4:.1f} {cx - rx * ax * .7:.1f},{cy - max(ry, 8) * ay * .2:.1f} Z" fill="{teeth}"/>' if tooth else "")
                + (f'<ellipse cx="{cx}" cy="{cy + max(ry, 8) * ay * .5:.1f}" rx="{rx * ax * .5:.1f}" ry="{max(ry, 8) * ay * .35:.1f}" fill="{tongue}"/>' if tng else ""))
    shapes = {
        1: hole(.62, .55, True, False),                                                   # B: slightly open, teeth
        2: hole(.72, .85),                                                                # C / H: open
        3: hole(.82, 1.25),                                                               # D: wide open
        4: f'<path d="M{cx - rx * .6:.1f},{cy + 4:.1f} Q{cx},{cy - 6:.1f} {cx + rx * .6:.1f},{cy + 4:.1f}" fill="none" {ln}/>',   # sad
        5: hole(.46, .95, False),                                                         # E: round
        6: f'<path d="M{cx - rx * .7:.1f},{cy:.1f} Q{cx},{cy + 4:.1f} {cx + rx * .7:.1f},{cy:.1f}" fill="none" {ln} stroke-linecap="round"/>',  # A: closed
        7: hole(.3, .6, False, False),                                                    # F: pucker
        8: hole(.6, .45, True, False),                                                    # G: f/v
    }
    return "".join(f'<g id="{p}-m{i}" display="none">{cover}{s}</g>' for i, s in shapes.items())


def _lids(p, r):
    (ax, ay), (bx, by) = r["eyes"]
    erx, ery = r.get("eye_r", [11, 10])
    lid = lambda x, y: (f'<ellipse cx="{x}" cy="{y}" rx="{erx * 1.55:.1f}" ry="{ery * 1.6:.1f}" fill="{r["_skin"]}"/>'
                        f'<path d="M{x - erx * 1.25:.1f},{y + 1:.1f} Q{x},{y + ery * .9:.1f} {x + erx * 1.25:.1f},{y + 1:.1f}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    return f'<g id="{p}-eyesC" display="none">{lid(ax, ay)}{lid(bx, by)}</g>'


def instance(p, o):
    """One puppet in a shot. Feet at (0,0), about rig height units tall; ids match the code-drawn rig."""
    name = o["puppet"]
    r = load(name)
    k = r.get("height", 560) / (r["feet"] - r["top"])
    cx, fy = r["cx"], r["feet"]
    to = lambda x, y: ((x - cx) * k, (y - fy) * k)                # art pixels -> character units
    art = f'translate({-cx * k:.2f},{-fy * k:.2f}) scale({k:.4f})'
    use = f'<use href="#pps-{name}"/>'
    if RASTER and RIG2 and not r.get("static"):
        ensure_rasters([name])
        if name in _parts2:
            return _instance2(p, name, r, k, to, art, v3=o.get("arms") == "vector" and name in _parts3)
    if RASTER:
        ensure_rasters([name])
        body, head = _img(name, "full" if r.get("static") else "body"), (_img(name, "head") if not r.get("static") else "")
        arm = lambda key: _img(name, f"arm_{key}")
    else:
        body = f'<g mask="url(#ppm-{name}-body)">{use}</g>'
        head = f'<g clip-path="url(#ppc-{name}-head)">{use}</g>'
        arm = lambda key: f'<g clip-path="url(#ppc-{name}-{key})">{use}</g>'
    st = ensure_strips(name) if (RASTER and CINE and not r.get("static")) else {}
    if st.get("body"):      # sway strips: a rigid top plus skewable bands (ids <p>-st<i>)
        body = "".join(_img(name, None, pt) if "band" not in pt else f'<g id="{p}-st{pt["band"]}">{_img(name, None, pt)}</g>'
                       for pt in st["body"]["parts"])
    if st.get("head"):
        head = "".join(_img(name, None, pt) if "band" not in pt else f'<g id="{p}-hs{pt["band"]}">{_img(name, None, pt)}</g>'
                       for pt in st["head"]["parts"])
    if r.get("static"):     # a prop drawn as artwork (manger, donkey): breathes and bobs, no face
        W = (r["size"][0] * .3) * k
        sh = f'<ellipse cx="0" cy="4" rx="{W:.0f}" ry="14" fill="#000" opacity=".16"/>'
        if isinstance(r.get("shadow"), list):    # rig "shadow": [cx, cy, rx, ry, opacity] in art px (e.g. under a bed in perspective)
            scx, scy = to(*r["shadow"][:2])
            sh = f'<ellipse cx="{scx:.0f}" cy="{scy:.0f}" rx="{r["shadow"][2] * k:.0f}" ry="{r["shadow"][3] * k:.0f}" fill="#000" opacity="{r["shadow"][4]}"/>'
        return (f'<g id="{p}">{sh}'
                f'<g id="{p}-up"><g transform="{art}">{body if RASTER else use}</g></g></g>')
    parts = [f'<g transform="{art}">{body}</g>']
    for key, a in r.get("arms", {}).items():
        px, py = to(*a["pivot"])
        parts.append(f'<g transform="translate({px:.1f},{py:.1f})"><g id="{p}-pa{key}"><g transform="translate({-px:.1f},{-py:.1f})">'
                     f'<g transform="{art}">{arm(key)}</g></g></g></g>')
    nx, ny = to(*r["head"]["neck"])
    parts.append(f'<g transform="translate({nx:.1f},{ny:.1f})"><g id="{p}-head"><g transform="translate({-nx:.1f},{-ny:.1f})">'
                 f'<g transform="{art}">{head}{_lids(p, r)}{_mouths(p, r)}</g></g></g></g>')
    W = (r["size"][0] * .28) * k
    shadow = f'<ellipse cx="0" cy="4" rx="{W:.0f}" ry="16" fill="#000" opacity=".16"/>'
    if isinstance(r.get("shadow"), list):    # rig "shadow": [cx, cy, rx, ry, opacity] in art px
        scx, scy = to(*r["shadow"][:2])
        shadow = f'<ellipse cx="{scx:.0f}" cy="{scy:.0f}" rx="{r["shadow"][2] * k:.0f}" ry="{r["shadow"][3] * k:.0f}" fill="#000" opacity="{r["shadow"][4]}"/>'
    return f'<g id="{p}">{shadow}<g id="{p}-up">{"".join(parts)}</g></g>'


def _instance2(p, name, r, k, to, art, v3=False):
    """Rig v2 markup: filled body (or its sway strips), jointed arms (<p>-pa<K> at the shoulder, <p>-pf<K> at the elbow),
    the bend bands (<p>-hb<i>, bottom first) and the rigid head on top, all turning about the neck pivot.
    v3 (vector arms): the arm-less body and the code-drawn arm elements (arms3.markup) instead of the cut-out arms."""
    import rig2
    P2, g = _parts2[name], rig2.load2(ROOT / name)
    st = ensure_strips(name, v2=True, v3=v3) if CINE else {}
    if st.get("body"):
        body = "".join(_img(name, None, pt) if "band" not in pt else f'<g id="{p}-st{pt["band"]}">{_img(name, None, pt)}</g>'
                       for pt in st["body"]["parts"])
    else:
        body = _img(name, None, (_parts3[name] if v3 else P2)["body"])
    out = [f'<g transform="{art}">{body}</g>']
    if v3:
        import arms3
        out.append(arms3.markup(p, name, r, ROOT / name, _parts3[name]["col"], _parts3[name].get("socket"), art))
    for K, ap in ([] if v3 else sorted(P2.get("arms", {}).items())):
        a = g["arms"][K]
        sx, sy = to(*a["shoulder"])
        ex, ey = to(*a["elbow"])
        out.append(f'<g transform="translate({sx:.1f},{sy:.1f})"><g id="{p}-pa{K}"><g transform="translate({-sx:.1f},{-sy:.1f})">'
                   f'<g transform="{art}">{_img(name, None, ap["upper"])}</g>'
                   f'<g transform="translate({ex:.1f},{ey:.1f})"><g id="{p}-pf{K}"><g transform="translate({-ex:.1f},{-ey:.1f})">'
                   f'<g transform="{art}">{_img(name, None, ap["fore"])}</g></g></g></g></g></g></g>')
    nx, ny = to(*r["head"]["neck"])
    piv = lambda gid, inner: (f'<g transform="translate({nx:.1f},{ny:.1f})"><g id="{gid}"><g transform="translate({-nx:.1f},{-ny:.1f})">'
                              f'<g transform="{art}">{inner}</g></g></g></g>')
    for b in sorted(P2["bands"], key=lambda b: -b["i"]):
        out.append(piv(f'{p}-hb{b["i"]}', _img(name, None, b)))
    out.append(piv(f'{p}-head', _img(name, None, P2["head"]) + _lids(p, r) + _mouths(p, r)))
    W = (r["size"][0] * .28) * k
    shadow = f'<ellipse cx="0" cy="4" rx="{W:.0f}" ry="16" fill="#000" opacity=".16"/>'
    return f'<g id="{p}">{shadow}<g id="{p}-up">{"".join(out)}</g></g>'


def _js2(r, name):
    import rig2
    g, P2 = rig2.load2(ROOT / name), _parts2[name]
    k = r.get("height", 560) / (r["feet"] - r["top"])
    to = lambda x, y: [round((x - r["cx"]) * k, 2), round((y - r["feet"]) * k, 2)]
    h = r["head"]
    o = {"n": to(*h["neck"]), "hc": to(h["cx"], h["cy"]), "tilt": rig2.tilt_max(r, g),
         "bands": [[b["i"], b["wt"]] for b in sorted(P2["bands"], key=lambda b: b["i"])], "arms": {}}
    for K in sorted(P2.get("arms", {})):
        S, E, Hd, u0, f0, L1, L2 = rig2.arm_geom(g["arms"][K])
        o["arms"][K] = {"s": to(*S), "e": to(*E), "h": to(*Hd), "u0": round(u0, 2), "f0": round(f0, 2),
                        "L1": round(L1 * k, 2), "L2": round(L2 * k, 2), "side": g["arms"][K].get("elbow_side", "down"),
                        "emax": g["arms"][K].get("emax", 150)}
    return o


def js(o):
    r = load(o["puppet"])
    if RIG2 and RASTER and not r.get("static") and o["puppet"] in _parts2:
        out = {"ak": r.get("arm_k", .35), "am": r.get("arm_max", 28), "arms": [], "r2": _js2(r, o["puppet"])}
        v3 = o.get("arms") == "vector" and o["puppet"] in _parts3
        if v3:
            import arms3
            out["r3"] = arms3.js3(r, o["puppet"], ROOT / o["puppet"])
        if CINE:
            st = ensure_strips(o["puppet"], v2=True, v3=v3)
            (ay_, by_), ery = [e[1] for e in r["eyes"]], r.get("eye_r", [11, 10])[1]
            out["st"] = {"lid": round(min(ay_, by_) - ery * 1.6, 1)}
            if st.get("body"):
                out["st"].update({k: st["body"][k] for k in ("ys", "wy", "hem", "feet")})
        return out
    out = {"ak": r.get("arm_k", .35), "am": r.get("arm_max", 28), "arms": sorted(r.get("arms", {}))}
    if CINE and RASTER and not r.get("static"):
        st = ensure_strips(o["puppet"])
        (ay_, by_), ery = [e[1] for e in r["eyes"]], r.get("eye_r", [11, 10])[1]
        out["st"] = {"lid": round(min(ay_, by_) - ery * 1.6, 1)}
        if st.get("body"):
            out["st"].update({k: st["body"][k] for k in ("ys", "wy", "hem", "feet")})
        if st.get("head"):
            out["st"]["hb"] = st["head"]["ys"]
    return out
