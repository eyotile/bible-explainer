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


def copy_rasters(out):
    """Put the parts used by this story into <build>/assets/pp/ (paths the page loads)."""
    dst = pathlib.Path(out) / "assets/pp"
    dst.mkdir(parents=True, exist_ok=True)
    for n, parts in _parts.items():
        for key, pt in parts.items():
            src, tgt = ROOT / n / "raster" / pt["file"], dst / f'{n}-{pt["file"]}'
            if not tgt.exists() or tgt.stat().st_mtime < src.stat().st_mtime:
                shutil.copy2(src, tgt)


def _img(name, key):
    pt = _parts[name][key]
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
    if RASTER:
        ensure_rasters([name])
        body, head = _img(name, "full" if r.get("static") else "body"), (_img(name, "head") if not r.get("static") else "")
        arm = lambda key: _img(name, f"arm_{key}")
    else:
        body = f'<g mask="url(#ppm-{name}-body)">{use}</g>'
        head = f'<g clip-path="url(#ppc-{name}-head)">{use}</g>'
        arm = lambda key: f'<g clip-path="url(#ppc-{name}-{key})">{use}</g>'
    if r.get("static"):     # a prop drawn as artwork (manger, donkey): breathes and bobs, no face
        W = (r["size"][0] * .3) * k
        return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="{W:.0f}" ry="14" fill="#000" opacity=".16"/>'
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
    return f'<g id="{p}">{shadow}<g id="{p}-up">{"".join(parts)}</g></g>'


def js(o):
    r = load(o["puppet"])
    return {"ak": r.get("arm_k", .35), "am": r.get("arm_max", 28), "arms": sorted(r.get("arms", {}))}
