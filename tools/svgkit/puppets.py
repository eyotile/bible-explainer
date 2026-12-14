"""Cut-out puppets: a locked character drawn once as artwork (traced SVG), split into body, arms and head, and
animated by the same engine actions as the code-drawn characters (talk with lip sync, blink, look, lean, walk bob,
head tilt, arm gestures).

Each puppet lives in video-studio/brand/puppets/<name>/ with:
  art.svg   traced artwork (vtracer), transparent background
  art.png   the same artwork as a cut-out PNG (used to sample skin/beard colours)
  rig.json  landmarks in art pixels: head ellipse + neck pivot, eyes, mouth, optional arm polygons + shoulder pivots

Use in a story:  cast: {jesus: {puppet: jesus}}
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2] / "video-studio/brand/puppets"
INK = "#3a1e10"
_cache = {}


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
    if r.get("static"):     # a prop drawn as artwork (manger, donkey): breathes and bobs, no face
        W = (r["size"][0] * .3) * k
        return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="{W:.0f}" ry="14" fill="#000" opacity=".16"/>'
                f'<g id="{p}-up"><g transform="{art}">{use}</g></g></g>')
    parts = [f'<g transform="{art}"><g mask="url(#ppm-{name}-body)">{use}</g></g>']
    for key, a in r.get("arms", {}).items():
        px, py = to(*a["pivot"])
        parts.append(f'<g transform="translate({px:.1f},{py:.1f})"><g id="{p}-pa{key}"><g transform="translate({-px:.1f},{-py:.1f})">'
                     f'<g transform="{art}"><g clip-path="url(#ppc-{name}-{key})">{use}</g></g></g></g></g>')
    nx, ny = to(*r["head"]["neck"])
    parts.append(f'<g transform="translate({nx:.1f},{ny:.1f})"><g id="{p}-head"><g transform="translate({-nx:.1f},{-ny:.1f})">'
                 f'<g transform="{art}"><g clip-path="url(#ppc-{name}-head)">{use}</g>{_lids(p, r)}{_mouths(p, r)}</g></g></g></g>')
    W = (r["size"][0] * .28) * k
    shadow = f'<ellipse cx="0" cy="4" rx="{W:.0f}" ry="16" fill="#000" opacity=".16"/>'
    return f'<g id="{p}">{shadow}<g id="{p}-up">{"".join(parts)}</g></g>'


def js(o):
    r = load(o["puppet"])
    return {"ak": r.get("arm_k", .35), "am": r.get("arm_max", 28), "arms": sorted(r.get("arms", {}))}
