"""x30 "She Loved Much" (Luke 7:36-50): the Pharisee's feast at night under oil lamps (amber light against blue-violet
shadows), a warmer and brighter payoff version, two painted close-up inserts (hands and flask; hair, feet and the glowing
perfume), and props: the low feast table, a Pharisee silhouette, guest silhouettes and a warm-white glow for Jesus.
Loads automatically via explainer.register()."""
import base64
import math
import pathlib

_INS = pathlib.Path(__file__).resolve().parents[2] / "video-studio/projects/x30-alabaster/assets/inserts"
_CACHE = {}
INK = "#3e2012"


def _uri(name):
    if name not in _CACHE:
        _CACHE[name] = "data:image/jpeg;base64," + base64.b64encode((_INS / f"{name}.jpg").read_bytes()).decode()
    return _CACHE[name]


def _rays(p, op=".22", col="#fff3cf", step=20, w=8):
    return (f'<g id="{p}-rays" opacity="0">' + "".join(
        f'<path d="M0,0 L{1800 * math.cos(math.radians(a)):.0f},{1800 * math.sin(math.radians(a)):.0f} '
        f'L{1800 * math.cos(math.radians(a + w)):.0f},{1800 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(0, 360, step)) + '</g>')


def _glowdef(p, k, col, op=1.0):
    return (f'<radialGradient id="{p}-{k}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset=".45" stop-color="{col}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')


def _lamp(x, y, s=1.0):
    """A hanging clay oil lamp on a chain, flame lit."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-420 L0,-40" stroke="#2a1d3a" stroke-width="5"/>'
            f'<path d="M-60,-10 Q0,40 60,-10 Q40,-40 0,-40 Q-40,-40 -60,-10 Z" fill="#a8602e" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M50,-22 Q70,-60 60,-80 Q48,-56 44,-24 Z" fill="#ffd36a"/><path d="M52,-26 Q60,-48 56,-58 Q50,-44 48,-28 Z" fill="#fff6d0"/></g>')


def _hall(p, warm=False):
    """Back wall, arched night doorway, niches and lamps. warm=True: the payoff, everything warmer and brighter."""
    import scenes as S
    wall_top, wall_bot = ("#e3a25e", "#f6cf8a") if warm else ("#b8693c", "#d98a4e")
    shade = "#4a3a86" if not warm else "#8a5a8a"
    defs = (S._defs(p) + _glowdef(p, "lampg", "#ffc76a") + _glowdef(p, "warm", "#fff1c8")
            + f'<linearGradient id="{p}-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall_top}"/><stop offset="1" stop-color="{wall_bot}"/></linearGradient>'
            + f'<linearGradient id="{p}-edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{shade}" stop-opacity="{.5 if not warm else .22}"/>'
              f'<stop offset=".3" stop-color="{shade}" stop-opacity="0"/><stop offset=".7" stop-color="{shade}" stop-opacity="0"/>'
              f'<stop offset="1" stop-color="{shade}" stop-opacity="{.55 if not warm else .25}"/></linearGradient>'
            + f'<linearGradient id="{p}-night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a6e"/><stop offset="1" stop-color="#6a4f9a"/></linearGradient>')
    far = (defs + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-wall)"/>'
           # plaster courses and two warm pillars
           + "".join(f'<path d="M-600,{y} Q540,{y - 14} 1700,{y}" fill="none" stroke="#a45a34" stroke-width="7" opacity=".35"/>' for y in range(160, 1400, 170))
           # arched doorway to the night (left): blue-violet sky, stars
           + f'<clipPath id="{p}-door"><rect x="40" y="560" width="300" height="860" rx="150"/></clipPath>'
           + f'<g clip-path="url(#{p}-door)"><rect x="40" y="560" width="300" height="860" fill="url(#{p}-night)"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6d8" opacity=".85"/>' for x, y, r in ((110, 660, 3), (230, 620, 4), (300, 720, 2.5), (170, 790, 2), (260, 860, 3)))
           + '<path d="M40,1180 Q150,1140 240,1170 Q300,1150 340,1170 L340,1420 L40,1420 Z" fill="#3a3270"/></g>'
           + f'<rect x="40" y="560" width="300" height="860" rx="150" fill="none" stroke="#6e3a22" stroke-width="22"/>'
           # niches with small lamps
           + "".join(f'<rect x="{x - 55}" y="640" width="110" height="170" rx="55" fill="#7a3f2a"/><ellipse cx="{x}" cy="740" rx="140" ry="140" fill="url(#{p}-lampg)" opacity=".8"/>'
                     f'<path d="M{x - 30},790 Q{x},808 {x + 30},790 Z" fill="#a8602e"/><path d="M{x + 20},786 Q{x + 30},760 {x + 24},748 Q{x + 16},766 {x + 14},786 Z" fill="#ffd36a"/>'
                     for x in (560, 900))
           + "".join(f'<rect x="{x}" y="200" width="60" height="1250" fill="#c47a44" opacity=".55"/><rect x="{x + 40}" y="200" width="20" height="1250" fill="{shade}" opacity=".25"/>' for x in (420, 1010))
           + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-edge)"/>')
    mid = (  # hanging lamps and their light pools
        "".join(f'<ellipse cx="{x + 60 * s:.0f}" cy="{y - 60 * s:.0f}" rx="{300 * s:.0f}" ry="{300 * s:.0f}" fill="url(#{p}-lampg)" opacity="{.95 if warm else .85}"/>' + _lamp(x, y, s)
                for x, y, s in ((250, 420, 1.0), (760, 360, 1.15)))
        + (f'<ellipse cx="640" cy="900" rx="700" ry="620" fill="url(#{p}-warm)" opacity=".55"/>' if warm else ""))
    near = (  # tiled floor: warm in the lamp pool, violet at the edges
        f'<linearGradient id="{p}-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#c98a5a" if warm else "#9a5a44"}"/>'
        f'<stop offset="1" stop-color="{"#9a6a6a" if warm else "#4f3a6e"}"/></linearGradient>'
        f'<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-floor)"/>'
        + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="#3a2a4a" stroke-width="4" opacity=".25"/>' for y in (1520, 1640, 1800, 2000, 2250))
        + f'<ellipse cx="600" cy="1600" rx="620" ry="140" fill="#ffc76a" opacity="{.28 if warm else .18}"/>'
        + _rays(p, ".16" if not warm else ".24"))
    return [("far", .45, far), ("mid", .7, mid), ("near", 1.0, near)]


def _insert(p, name):
    """A full-frame painted close-up (GPT Image 2 art, approved and paid in x30)."""
    import scenes as S
    img = f'<image href="{_uri(name)}" x="-60" y="-107" width="1200" height="2133" preserveAspectRatio="xMidYMid slice"/>'
    return [("near", 1.0, S._defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#1e1838"/>' + img + _rays(p, ".14", "#ffe7a8"))]


def close_glow(p):
    """Behind a close-up of Jesus: lamp-lit wall softened, a big warm-white glow around where his head sits."""
    import scenes as S
    defs = S._defs(p) + _glowdef(p, "halo", "#fff4d6") + _glowdef(p, "lampg", "#ffc76a")
    far = (defs + '<linearGradient id="%s-cw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a3a86"/><stop offset=".55" stop-color="#b8693c"/>'
           '<stop offset="1" stop-color="#e3a25e"/></linearGradient><rect x="-600" y="-600" width="2280" height="3120" fill="url(#%s-cw)"/>' % (p, p)
           + f'<ellipse cx="900" cy="520" rx="380" ry="380" fill="url(#{p}-lampg)" opacity=".9"/>'
           + f'<ellipse cx="160" cy="1500" rx="300" ry="300" fill="url(#{p}-lampg)" opacity=".45"/>')
    near = f'<ellipse cx="540" cy="1050" rx="560" ry="600" fill="url(#{p}-halo)" opacity=".95"/>' + _rays(p, ".2", "#fff3cf")
    return [("far", .5, far), ("near", 1.0, near)]


def close_payoff(p):
    """Behind her face at the payoff: warm gold light from above-right, the room glowing."""
    import scenes as S
    defs = S._defs(p) + _glowdef(p, "halo", "#fff1c0") + _glowdef(p, "lampg", "#ffd27a")
    far = (defs + '<linearGradient id="%s-pw" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0c4"/><stop offset=".45" stop-color="#f2b46a"/>'
           '<stop offset="1" stop-color="#9a5a7a"/></linearGradient><rect x="-600" y="-600" width="2280" height="3120" fill="url(#%s-pw)"/>' % (p, p)
           + f'<ellipse cx="820" cy="300" rx="700" ry="700" fill="url(#{p}-halo)"/><ellipse cx="200" cy="900" rx="260" ry="260" fill="url(#{p}-lampg)" opacity=".6"/>')
    near = _rays(p, ".26", "#fff6d8")
    return [("far", .5, far), ("near", 1.0, near)]


# ---- props (feet / base at y=0) ----
def table(p, o):
    """The low feast table seen from the front: cloth, bread, cups, a bowl of figs; listed after a puppet it hides the legs."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-430,-250 L430,-250 L450,-200 L-450,-200 Z" fill="#7a4428" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-450,-200 L450,-200 L440,10 L-440,10 Z" fill="#c9a06a" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-450,-200 L450,-200 L440,-150 L-440,-150 Z" fill="#8a3a3a" opacity=".85"/>'
            f'<path d="M-440,-60 Q0,-30 440,-60 L440,10 L-440,10 Z" fill="#4f3a6e" opacity=".35"/>'
            f'<ellipse cx="-260" cy="-262" rx="70" ry="26" fill="#e0b070" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="-180" cy="-270" rx="46" ry="22" fill="#d49a58" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M180,-300 L200,-250 L240,-250 L260,-300 Z" fill="#a8602e" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="60" cy="-262" rx="90" ry="26" fill="#9a5a2a" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<circle cx="{x}" cy="-276" r="16" fill="#6a3a6a" stroke="{INK}" stroke-width="4"/>' for x in (30, 62, 94, 46, 78))
            + f'<ellipse cx="0" cy="-252" rx="460" ry="30" fill="#ffcf7a" opacity=".22"/></g></g>')


def pharisee(p, o):
    """The host (Simon the Pharisee): a seated silhouette in deep blue-violet with an amber rim, turban and tassel."""
    rim = "#ffb45a"
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-170,0 Q-190,-260 -110,-330 Q-60,-360 0,-362 Q60,-360 110,-330 Q190,-260 170,0 Z" fill="#2c2552"/>'
            f'<path d="M110,-330 Q190,-260 170,0" fill="none" stroke="{rim}" stroke-width="7" opacity=".8"/>'
            f'<ellipse cx="0" cy="-440" rx="74" ry="86" fill="#2c2552"/>'
            f'<path d="M-90,-470 Q-80,-560 0,-566 Q86,-562 92,-472 Q60,-500 0,-500 Q-60,-500 -90,-470 Z" fill="#3a3270"/>'
            f'<path d="M66,-500 Q92,-470 74,-410" fill="none" stroke="{rim}" stroke-width="6" opacity=".85"/>'
            f'<path d="M-40,-380 Q0,-330 40,-380 L30,-300 L-30,-300 Z" fill="#241e44"/>'
            f'<path d="M-140,-120 L-150,-20 M-120,-120 L-128,-20" stroke="#5a4a9a" stroke-width="6"/></g></g>')


def guests(p, o):
    """Two or three guests seated at the back table, soft violet silhouettes."""
    out = ""
    for x, h in ((-220, 300), (0, 330), (230, 290)):
        out += (f'<path d="M{x - 90},0 Q{x - 100},{-h * .7:.0f} {x},{-h * .8:.0f} Q{x + 100},{-h * .7:.0f} {x + 90},0 Z" fill="#4a3a7a" opacity=".85"/>'
                f'<ellipse cx="{x}" cy="{-h:.0f}" rx="48" ry="56" fill="#4a3a7a" opacity=".85"/>'
                f'<path d="M{x + 40},{-h - 30:.0f} Q{x + 54},{-h:.0f} {x + 44},{-h + 30:.0f}" fill="none" stroke="#ffb45a" stroke-width="5" opacity=".7"/>')
    return f'<g id="{p}"><g id="{p}-up">{out}</g></g>'


def glow(p, o):
    """Jesus's warm-white glow layer: list it BEFORE jesus in `chars` so it sits behind him."""
    r = float(o.get("r", 420))
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fffaf0" stop-opacity=".95"/>'
            f'<stop offset=".4" stop-color="#fff0c8" stop-opacity=".5"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-420" rx="{r:.0f}" ry="{r * 1.15:.0f}" fill="url(#{p}-g)"/></g></g>')


# ---- v2 (user feedback): bright, colourful daytime courtyard ----
def _flowers(cx, cy, n, spread, seed, cols=("#e8478c", "#f06aa8", "#c93a7a", "#ff8fc0")):
    import random
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = cx + r.uniform(-spread, spread), cy + r.uniform(-spread * .6, spread * .6)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(9, 17):.0f}" fill="{r.choice(cols)}"/>')
    return "".join(out)


def _leaves(cx, cy, n, spread, seed, cols=("#3f9a4a", "#5bb55a", "#2f7d3e", "#79c66a")):
    import random
    r = random.Random(seed)
    return "".join(f'<ellipse cx="{cx + r.uniform(-spread, spread):.0f}" cy="{cy + r.uniform(-spread * .6, spread * .6):.0f}" rx="{r.uniform(14, 26):.0f}" ry="{r.uniform(8, 13):.0f}" '
                   f'transform="rotate({r.uniform(-60, 60):.0f} {cx:.0f} {cy:.0f})" fill="{r.choice(cols)}"/>' for _ in range(n))


def _court(p):
    """Simon's courtyard at midday: blue sky, sandstone arches, bougainvillea, a striped awning, an olive tree, a blue rug."""
    import scenes as S
    defs = (S._defs(p) + _glowdef(p, "sunp", "#fff6c8")
            + f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f9fe8"/><stop offset="1" stop-color="#bfe6ff"/></linearGradient>'
            + f'<linearGradient id="{p}-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7dfb0"/><stop offset="1" stop-color="#edc98e"/></linearGradient>'
            + f'<linearGradient id="{p}-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9b98a"/><stop offset="1" stop-color="#d79a6c"/></linearGradient>')
    clouds = "".join(f'<g opacity=".95"><ellipse cx="{x}" cy="{y}" rx="{90 * k:.0f}" ry="{34 * k:.0f}" fill="#fff"/><ellipse cx="{x - 60 * k:.0f}" cy="{y + 8}" rx="{60 * k:.0f}" ry="{26 * k:.0f}" fill="#fff"/>'
                     f'<ellipse cx="{x + 64 * k:.0f}" cy="{y + 10}" rx="{58 * k:.0f}" ry="{24 * k:.0f}" fill="#fff"/></g>' for x, y, k in ((220, 150, 1.0), (820, 240, 1.25), (560, 90, .7)))
    arches = ""
    for x in (-160, 220, 600, 980):
        arches += (f'<path d="M{x},1440 L{x},560 Q{x + 170},360 {x + 340},560 L{x + 340},1440 Z" fill="url(#{p}-sky)"/>'
                   f'<path d="M{x},1440 L{x},560 Q{x + 170},360 {x + 340},560 L{x + 340},1440" fill="none" stroke="#c98a50" stroke-width="10"/>')
    far = (defs + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky)"/>'
           + f'<ellipse cx="900" cy="120" rx="320" ry="320" fill="url(#{p}-sunp)"/>' + clouds
           # distant green hills and town through the arches
           + '<path d="M-600,1100 Q-100,960 400,1060 Q800,980 1700,1080 L1700,1440 L-600,1440 Z" fill="#8fcf7a"/>'
           + '<path d="M-600,1180 Q200,1100 900,1180 Q1300,1130 1700,1170 L1700,1440 L-600,1440 Z" fill="#6bb862"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1440 - y}" fill="{c}"/>' for x, y, w, c in ((60, 1120, 120, "#f3e2c2"), (230, 1150, 90, "#e9cfa6"), (700, 1130, 140, "#f6e6c8"), (900, 1160, 100, "#ecd3ab")))
           # the wall with arched openings (wall drawn as a mask-free frame: full wall then sky arches on top)
           + f'<rect x="-600" y="380" width="2280" height="1060" fill="url(#{p}-wall)" opacity="0"/>')
    wall = (f'<path d="M-600,300 L1700,300 L1700,1440 L-600,1440 Z ' + " ".join(f'M{x},1440 L{x},560 Q{x + 170},360 {x + 340},560 L{x + 340},1440 Z' for x in (-160, 220, 600, 980))
            + f'" fill="url(#{p}-wall)" fill-rule="evenodd"/>'
            + " ".join(f'<path d="M{x},1440 L{x},560 Q{x + 170},360 {x + 340},560 L{x + 340},1440" fill="none" stroke="#c98a50" stroke-width="10"/>' for x in (-160, 220, 600, 980))
            + '<rect x="-600" y="270" width="2280" height="44" fill="#c4643a"/><rect x="-600" y="314" width="2280" height="12" fill="#8f4428" opacity=".5"/>'
            # bougainvillea over the arches
            + _leaves(200, 420, 60, 150, 1) + _flowers(200, 420, 55, 150, 2)
            + _leaves(960, 440, 60, 160, 3) + _flowers(960, 440, 60, 160, 4)
            + _leaves(590, 380, 40, 120, 5) + _flowers(590, 380, 35, 120, 6, ("#ffb02e", "#ff8a3d", "#ffd35a")))
    awning = ("".join(f'<path d="M{x},230 L{x + 90},230 L{x + 100},420 Q{x + 45},450 {x - 10},420 Z" fill="{c}"/>'
                      for x, c in zip(range(-200, 1400, 90), ["#e8574a", "#ffd35a", "#2fa7a0", "#fff2d8"] * 5))
              + '<rect x="-600" y="214" width="2280" height="22" fill="#7a4a2a"/>')
    mid = wall + awning
    rug = ('<path d="M120,1560 L960,1560 L1060,1880 L20,1880 Z" fill="#2f6fb8"/>'
           '<path d="M160,1590 L920,1590 L1006,1850 L74,1850 Z" fill="none" stroke="#ffd35a" stroke-width="10"/>'
           + "".join(f'<path d="M{x},1620 l30,60 l-30,60 l-30,-60 Z" fill="#e8574a"/>' for x in (300, 540, 780)))
    pot = lambda x, s: (f'<g transform="translate({x},1640) scale({s})"><path d="M-70,0 L70,0 L52,150 L-52,150 Z" fill="#d0683a"/><rect x="-80" y="-16" width="160" height="22" rx="8" fill="#b9552c"/>'
                        f'<path d="M0,0 L-6,-210" stroke="#7a5a3a" stroke-width="14"/>' + _leaves(0, -300, 70, 130, int(x)) + '</g>')
    near = (f'<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-floor)"/>'
            + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="#b7784e" stroke-width="4" opacity=".45"/>' for y in (1500, 1590, 1720, 1900, 2150))
            + rug + pot(-20, 1.0) + pot(1110, 1.1) + _rays(p, ".10", "#fffbe0"))
    return [("far", .45, far), ("mid", .7, mid), ("near", 1.0, near)]


def _court_close(p):
    """Soft, out-of-focus courtyard behind close-ups: sky, wall, pink and orange flower bokeh."""
    import scenes as S
    import random
    r = random.Random(7)
    defs = (S._defs(p) + _glowdef(p, "sunp", "#fff6c8")
            + f'<linearGradient id="{p}-bg" gradientUnits="userSpaceOnUse" x1="0" y1="550" x2="0" y2="1750"><stop offset="0" stop-color="#4fb0f2"/><stop offset=".42" stop-color="#bfe4ff"/><stop offset=".62" stop-color="#ffe0ae"/><stop offset="1" stop-color="#f2a46c"/></linearGradient>')
    bok = "".join(f'<circle cx="{r.uniform(-200, 1280):.0f}" cy="{r.uniform(560, 1500):.0f}" r="{r.uniform(30, 70):.0f}" fill="{r.choice(["#f06aa8", "#ff8fc0", "#ffb02e", "#ff8fc0", "#79c66a"])}" opacity="{r.uniform(.6, .9):.2f}"/>' for _ in range(22))
    soft = f'<filter id="{p}-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>'
    far = (defs + soft + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bg)"/><ellipse cx="860" cy="760" rx="420" ry="420" fill="url(#{p}-sunp)"/>'
           # soft out-of-focus arch and pillar shapes, then the flower bokeh
           + f'<g filter="url(#{p}-soft)" opacity=".85"><rect x="-120" y="200" width="150" height="1500" fill="#e6b980"/><rect x="980" y="200" width="160" height="1500" fill="#e6b980"/>'
           + f'<rect x="-600" y="540" width="2280" height="60" fill="#d0683a"/>{bok}</g>')
    return [("far", .5, far), ("near", 1.0, _rays(p, ".12", "#fffbe0"))]


def _insert_bright(p, name):
    import scenes as S
    img = f'<image href="{_uri(name)}" x="-60" y="-107" width="1200" height="2133" preserveAspectRatio="xMidYMid slice"/>'
    return [("near", 1.0, S._defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#2a6fb8"/>' + img + _rays(p, ".10", "#fffbe0"))]


def register():
    import props
    import scenes
    scenes.SCENES.setdefault("x30_hall", lambda p: _hall(p))
    scenes.SCENES.setdefault("x30_hall_warm", lambda p: _hall(p, True))
    scenes.SCENES.setdefault("x30_ins_hands", lambda p: _insert(p, "ins_hands"))
    scenes.SCENES.setdefault("x30_ins_hair", lambda p: _insert(p, "ins_hair"))
    scenes.SCENES.setdefault("x30_close_glow", close_glow)
    scenes.SCENES.setdefault("x30_close_payoff", close_payoff)
    scenes.SCENES.setdefault("x30_court", _court)
    scenes.SCENES.setdefault("x30_court_close", _court_close)
    scenes.SCENES.setdefault("x30_ins_hands_b", lambda p: _insert_bright(p, "ins_hands_b"))
    scenes.SCENES.setdefault("x30_ins_hair_b", lambda p: _insert_bright(p, "ins_hair_b"))
    props.PROPS.setdefault("x30_table", table)
    props.PROPS.setdefault("x30_pharisee", pharisee)
    props.PROPS.setdefault("x30_guests", guests)
    props.PROPS.setdefault("x30_glow", glow)
