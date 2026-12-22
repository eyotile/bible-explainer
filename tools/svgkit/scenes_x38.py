"""x38 "I Will Not Let Thee Go" (Jacob at the Jabbok, Gen 32): the ford of the Jabbok at night, at first light and at
sunrise, plus a moonlit road for the opening "running" shot.
Night is deep blue-violet with a big moon and warm lamp-pools from Jacob's camp across the water (never grey-black);
first light adds a rose horizon; sunrise is visibly warmer and brighter (gold river, sun disc, blue-lilac zenith).
Layers: far (sky, moon/sun, far hills, camp), mid (river with reflections, far bank), near (near bank, reeds, pebbles).
Puppets stand on the near bank at y ~1600-1700. Props: jab_glow (soft bloom), jab_reeds (foreground reed clump),
jab_hip (the touch: a burst of warm light). Moods x38_night / x38_first / x38_dawn. Loads via explainer.register()."""
import math
import random


def _grad(p, gid, stops, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{p}-{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def _radial(p, gid, c, op=.8, c2=None):
    c2 = c2 or c
    return (f'<radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{c}" stop-opacity="{op}"/>'
            f'<stop offset=".4" stop-color="{c2}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient>')


def _stars(n, seed, y0=-700, y1=950, col="#fff6e4", big=False):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.randint(-600, 1680), r.randint(y0, y1)
        rad = r.choice((2, 3, 4, 5, 6) if big else (1.5, 2, 2.5, 3, 3.5))
        out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}" opacity="{r.choice((.45, .65, .9))}"/>')
        if big and rad >= 5:
            out.append(f'<path d="M{x - 16},{y} L{x + 16},{y} M{x},{y - 16} L{x},{y + 16}" stroke="{col}" stroke-width="2.5" opacity=".7"/>')
    return "".join(out)


def _hills(base, amp, col, seed, rim=None, rim_op=".55"):
    r = random.Random(seed)
    pts, x = [], -700
    while x < 1800:
        pts.append(f"{x},{base - r.randint(0, amp)}")
        x += r.randint(170, 300)
    d = "M-700,2600 L" + " L".join(pts) + " L1800,2600 Z"
    out = f'<path d="{d}" fill="{col}" stroke-linejoin="round"/>'
    if rim:
        out += f'<path d="M' + " L".join(pts) + f'" fill="none" stroke="{rim}" stroke-width="6" opacity="{rim_op}" stroke-linejoin="round"/>'
    return out


def _clouds(spots, col, op):
    return "".join(f'<g opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .3:.0f}" fill="{col}"/>'
                   f'<ellipse cx="{x - w * .35:.0f}" cy="{y - w * .16:.0f}" rx="{w * .45:.0f}" ry="{w * .32:.0f}" fill="{col}"/>'
                   f'<ellipse cx="{x + w * .3:.0f}" cy="{y - w * .22:.0f}" rx="{w * .5:.0f}" ry="{w * .38:.0f}" fill="{col}"/></g>'
                   for x, y, w in spots)


def _tent(x, y, w, h, cloth, stripe, ink, lamp=None):
    out = (f'<path d="M{x - w / 2},{y} L{x},{y - h} L{x + w / 2},{y} Z" fill="{cloth}" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>'
           f'<path d="M{x - w * .3},{y - h * .34} L{x + w * .3},{y - h * .34}" stroke="{stripe}" stroke-width="9"/>')
    if lamp:   # a warm doorway with a lamp inside
        out += (f'<path d="M{x - w * .15},{y} L{x},{y - h * .55} L{x + w * .15},{y} Z" fill="{lamp}"/>')
    return out


def _camp(night=True):
    """Jacob's household on the far bank: tents with lamp-lit doors, two small fires, all warm."""
    ink = "#2a2050" if night else "#6a3a3a"
    cl = ("#8a76b8", "#9a86c4", "#7a6aa8") if night else ("#f0d8b0", "#f4e0bc", "#e8cca4")
    st = "#ffb070" if night else "#c8553d"
    lamp = "#ffcf7a" if night else None
    out = (_tent(120, 1262, 130, 104, cl[0], st, ink, lamp) + _tent(250, 1256, 100, 84, cl[1], st, ink, lamp)
           + _tent(-40, 1266, 110, 90, cl[2], st, ink, lamp) + _tent(900, 1262, 120, 96, cl[0], st, ink, lamp)
           + _tent(1020, 1268, 96, 80, cl[2], st, ink, lamp))
    if night:
        for fx_, fy in ((185, 1268), (960, 1272)):
            out += (f'<circle cx="{fx_}" cy="{fy - 10}" r="60" fill="#ffb060" opacity=".28"/>'
                    f'<path d="M{fx_ - 12},{fy} q4,-24 12,-34 q8,10 12,34 Z" fill="#ffd27a" stroke="{ink}" stroke-width="3"/>')
    return out


def _river(p, night, first=False):
    """The Jabbok: a wide band across the frame (y ~1280-1450) with moon/sun glitter and soft ripple lines."""
    if night:
        top, bot, glit, line = "#4a5ab8", "#2f3f98", "#fff0c8", "#b8c8ff"
    else:
        top, bot, glit, line = "#ffc890", "#7aa8e8", "#fff8d8", "#fff0d0"
    if first:
        top, bot, glit, line = "#9a7ac0", "#3f4aa8", "#ffd8c0", "#d8c8ff"
    r = random.Random(32 if night else 33)
    defs = _grad(p, "riv", [(0, top), (1, bot)])
    band = (f'<defs>{defs}</defs><path d="M-700,1282 Q-100,1270 540,1286 Q1100,1300 1800,1280 L1800,1470 L-700,1470 Z" fill="url(#{p}-riv)"/>')
    gx = 700 if night else 380      # glitter column under the moon / the sun
    glitter = "".join(f'<rect x="{gx + r.gauss(0, 50 + (y - 1290) * .6):.0f}" y="{y}" width="{r.randint(30, 110)}" height="{r.choice((5, 6, 8))}" rx="3" fill="{glit}" opacity="{r.choice((.55, .75, .9))}"/>'
                      for y in range(1294, 1460, 11))
    lines = "".join(f'<path d="M{x},{y} q40,-8 80,0 q40,8 80,0" fill="none" stroke="{line}" stroke-width="4" stroke-linecap="round" opacity=".45"/>'
                    for x, y in [(r.randint(-600, 1600), r.randint(1300, 1455)) for _ in range(22)])
    bank = (f'<path d="M-700,1282 Q-100,1270 540,1286 Q1100,1300 1800,1280" fill="none" stroke="{line}" stroke-width="5" opacity=".5"/>')
    return band + glitter + lines + bank


def _reeds(x0, x1, y, col, tip, seed, n=14, h=160):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x = r.randint(x0, x1)
        hh = r.randint(int(h * .6), h)
        bend = r.randint(-30, 30)
        out.append(f'<path d="M{x},{y} q{bend * .4:.0f},{-hh * .5:.0f} {bend},{-hh}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
        if r.random() < .5:
            out.append(f'<ellipse cx="{x + bend}" cy="{y - hh + 10}" rx="7" ry="22" fill="{tip}" transform="rotate({bend * .4:.0f} {x + bend} {y - hh + 10})"/>')
    return "".join(out)


def _pebbles(seed, cols, y0=1560, y1=2300, n=30):
    r = random.Random(seed)
    return "".join(f'<ellipse cx="{r.randint(-500, 1580)}" cy="{r.randint(y0, y1)}" rx="{r.randint(10, 26)}" ry="{r.randint(6, 13)}" fill="{r.choice(cols)}" opacity=".85"/>'
                   for _ in range(n))


def _near(p, night, first=False):
    if night:
        top, bot, rim, glow, peb = "#7a6ab8", "#4a3f8a", "#ffc88a", "#ffb070", ("#9a8ad0", "#5a4f9a", "#b8a0d8")
    else:
        top, bot, rim, glow, peb = "#f0c890", "#c8906a", "#fff0c0", "#ffe0a0", ("#e8b88a", "#c89070", "#fff0d0")
    if first:
        top, bot, rim, glow, peb = "#a88ab8", "#5a4a90", "#ffd0b0", "#ffb8a0", ("#c0a0c8", "#7a6aa8", "#e0c0d0")
    defs = "<defs>" + _grad(p, "nb", [(0, top), (1, bot)]) + _radial(p, "pool", glow, .55) + "</defs>"
    ground = (f'<path d="M-700,1470 Q-100,1440 540,1468 Q1100,1494 1800,1450 L1800,2600 L-700,2600 Z" fill="url(#{p}-nb)"/>'
              f'<path d="M-700,1470 Q-100,1440 540,1468 Q1100,1494 1800,1450" fill="none" stroke="{rim}" stroke-width="7" opacity=".7"/>'
              f'<ellipse cx="540" cy="1660" rx="680" ry="190" fill="url(#{p}-pool)"/>')
    reed_col, reed_tip = (("#3a3f7a", "#8a6a5a") if night else ("#5a8a3a", "#a0703a"))
    return defs + ground + _pebbles(5, peb) + _reeds(-500, -120, 1500, reed_col, reed_tip, 6) + _reeds(1180, 1560, 1500, reed_col, reed_tip, 7)


def jabbok_night(p):
    """Night at the ford of the Jabbok: a 5-stop blue-violet sky lifting to a warm lilac-rose horizon glow, a big cream moon
    with bloom, stars, violet hills with a warm rim, the camp's lamp-lit tents across the silver river."""
    defs = ("<defs>" + _grad(p, "sky", [(0, "#1f2a7a"), (.3, "#33389e"), (.58, "#5a4ab8"), (.8, "#9a6ac0"), (1, "#e0a0b8")])
            + _radial(p, "moon", "#fff6dc", .85, "#c8b8ff") + _radial(p, "camp", "#ffb070", .5) + "</defs>")
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + _stars(120, 38) + _stars(14, 39, -700, 700, big=True)
           + f'<circle cx="700" cy="420" r="420" fill="url(#{p}-moon)"/><circle cx="700" cy="420" r="96" fill="#fff8e4"/>'
           + '<circle cx="676" cy="400" r="18" fill="#efe2c8" opacity=".6"/><circle cx="728" cy="446" r="12" fill="#efe2c8" opacity=".55"/>'
           + _clouds([(180, 640, 150), (980, 760, 120)], "#8a7ad0", ".6")
           + _hills(1150, 130, "#4a3a96", 1, "#e0a0c0") + _hills(1235, 70, "#5a48a8", 2, "#ffb890", ".5"))
    mid = (f'<ellipse cx="160" cy="1250" rx="320" ry="90" fill="url(#{p}-camp)"/><ellipse cx="960" cy="1255" rx="260" ry="80" fill="url(#{p}-camp)"/>'
           + _camp(True) + _river(p, True))
    near = _near(p, True)
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


def jabbok_first(p):
    """The same ford as the day breaks (Gen 32:26): violet zenith, rose and apricot band on the horizon, the moon pale
    and low, stars fading. Between night and sunrise."""
    defs = ("<defs>" + _grad(p, "sky", [(0, "#3a3a9e"), (.35, "#6a54b8"), (.62, "#b070b8"), (.82, "#ff9aa0"), (1, "#ffd09a")])
            + _radial(p, "moon", "#fff6e8", .6) + _radial(p, "rise", "#ffd8a0", .7, "#ff9a8a") + "</defs>")
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + _stars(50, 38, -700, 500, "#fffaf0")
           + f'<circle cx="860" cy="520" r="240" fill="url(#{p}-moon)"/><circle cx="860" cy="520" r="70" fill="#fff4ec" opacity=".85"/>'
           + f'<ellipse cx="380" cy="1150" rx="900" ry="300" fill="url(#{p}-rise)"/>'
           + _clouds([(200, 700, 150), (960, 820, 130)], "#ffb0b0", ".55")
           + _hills(1150, 130, "#6a4a9e", 1, "#ffc0a0") + _hills(1235, 70, "#7a58a8", 2, "#ffd0a0", ".55"))
    mid = _camp(True) + _river(p, True, first=True)
    near = _near(p, True, first=True)
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


def jabbok_dawn(p):
    """Sunrise over the Jabbok (Gen 32:31, "the sun rose upon him"): a bright blue-lilac sky warming to coral, apricot and
    gold, the sun on the horizon with bloom and a ray group, pink clouds, gold-rimmed hills, the camp in daylight, a gold
    river, a warm sandy near bank. Visibly the warmest, brightest scene of the video."""
    defs = ("<defs>" + _grad(p, "sky", [(0, "#5f9ef0"), (.3, "#a8a8f0"), (.55, "#ffa8b0"), (.78, "#ffc888"), (1, "#fff2c0")])
            + _radial(p, "sun", "#fffbe0", .95, "#ffc870") + "</defs>")
    rays = (f'<g id="{p}-rays" opacity="0">' + "".join(
        f'<path d="M0,0 L{1900 * math.cos(math.radians(a)):.0f},{1900 * math.sin(math.radians(a)):.0f} '
        f'L{1900 * math.cos(math.radians(a + 5)):.0f},{1900 * math.sin(math.radians(a + 5)):.0f} Z" fill="#fff1c8" opacity=".16"/>'
        for a in range(0, 360, 16)) + '</g>')
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + _clouds([(160, 520, 150), (820, 400, 180), (520, 760, 110)], "#ffd8d0", ".8")
           + f'<circle cx="380" cy="1060" r="640" fill="url(#{p}-sun)"/><circle cx="380" cy="1070" r="104" fill="#fff6d0"/>'
           + f'<g transform="translate(380,1060)">{rays}</g>'
           + _hills(1150, 130, "#c87a9a", 1, "#ffe0a0", ".7") + _hills(1235, 70, "#d8907a", 2, "#fff0b0", ".7"))
    mid = _camp(False) + _river(p, False)
    near = _near(p, False)
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


def moon_road(p):
    """The opening: a moonlit hill road (Jacob running all his life). Same palette as jabbok_night, no river."""
    defs = ("<defs>" + _grad(p, "sky", [(0, "#1f2a7a"), (.3, "#33389e"), (.58, "#5a4ab8"), (.8, "#9a6ac0"), (1, "#e0a0b8")])
            + _radial(p, "moon", "#fff6dc", .85, "#c8b8ff") + _grad(p, "rd", [(0, "#8a76c0"), (1, "#5a4a9a")]) + "</defs>")
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + _stars(110, 41) + _stars(12, 42, -700, 700, big=True)
           + f'<circle cx="300" cy="460" r="400" fill="url(#{p}-moon)"/><circle cx="300" cy="460" r="90" fill="#fff8e4"/>'
           + _hills(1150, 150, "#4a3a96", 3, "#e0a0c0"))
    mid = _hills(1290, 90, "#5a48a8", 4, "#ffb890", ".55")
    near = (f'<path d="M-700,1440 Q-100,1410 540,1450 Q1100,1480 1800,1430 L1800,2600 L-700,2600 Z" fill="#6a5aaa"/>'
            f'<path d="M-700,1440 Q-100,1410 540,1450 Q1100,1480 1800,1430" fill="none" stroke="#ffc88a" stroke-width="7" opacity=".6"/>'
            f'<path d="M-700,1700 Q200,1600 700,1640 Q1200,1680 1800,1600 L1800,1780 Q1200,1820 700,1790 Q200,1760 -700,1860 Z" fill="url(#{p}-rd)" opacity=".8"/>'
            + _pebbles(9, ("#9a8ad0", "#5a4f9a", "#b8a0d8"), 1500, 2300, 26)
            + _reeds(-500, -100, 1470, "#3a3f7a", "#8a6a5a", 11, 10, 120) + _reeds(1150, 1560, 1470, "#3a3f7a", "#8a6a5a", 12, 10, 120))
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


# ---------------- props
def jab_glow(p, o=None):
    """A soft warm bloom behind a face (rim light). Centre 0,0, radius o['r'] (default 560), colour o['c']."""
    o = o or {}
    rr, c = o.get("r", 560), o.get("c", "#ffd8a0")
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fff4d8" stop-opacity=".8"/>'
            f'<stop offset=".4" stop-color="{c}" stop-opacity=".38"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle r="{rr}" fill="url(#{p}-g)"/></g></g>')


def jab_reeds(p, o=None):
    """A foreground reed clump (base at y=0) to frame close-ups and give depth. o['dawn'] for daylight colours."""
    dawn = (o or {}).get("dawn", False)
    col, tip = (("#4a8a3a", "#a0703a") if dawn else ("#2e3270", "#7a5a6a"))
    return f'<g id="{p}"><g id="{p}-up">{_reeds(-160, 160, 0, col, tip, 21, 12, 320)}</g></g>'


def jab_hip(p, o=None):
    """The touch (Gen 32:25): a burst of warm-white light, centre 0,0 (~260 wide). Scale it in with a `move`/`fade`."""
    spikes = "".join(f'<path d="M0,0 L{140 * math.cos(math.radians(a)):.0f},{140 * math.sin(math.radians(a)):.0f}" stroke="#fff6d0" stroke-width="{6 if i % 2 else 10}" stroke-linecap="round" opacity=".85"/>'
                     for i, a in enumerate(range(0, 360, 30)))
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/>'
            f'<stop offset=".35" stop-color="#ffe6a0" stop-opacity=".6"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/></radialGradient></defs>'
            f'<circle r="200" fill="url(#{p}-g)"/>{spikes}<circle r="34" fill="#fffef4"/></g></g>')


def register():
    import scenes, props, palette
    for name, fn in [("jabbok_night", jabbok_night), ("jabbok_first", jabbok_first), ("jabbok_dawn", jabbok_dawn), ("moon_road", moon_road)]:
        scenes.SCENES.setdefault(name, fn)
    for name, fn in [("jab_glow", jab_glow), ("jab_reeds", jab_reeds), ("jab_hip", jab_hip)]:
        props.PROPS.setdefault(name, fn)
    # light grades only (user: bright, never muddy); the colour lives in the scene art
    palette.MOODS.setdefault("x38_night", dict(top="#33389e", bot="#9a6ac0", haze="#7a6ac8", rim="#ffc88a", tint="#3a3a9e",
                                               ink="#221a4e", grade="#8a8ae0", g=0.04))
    palette.MOODS.setdefault("x38_first", dict(top="#6a54b8", bot="#ffd09a", haze="#c890c0", rim="#ffd0b0", tint="#6a4a9e",
                                               ink="#2e2050", grade="#e0b0d0", g=0.03))
    palette.MOODS.setdefault("x38_dawn", dict(top="#5f9ef0", bot="#fff2c0", haze="#ffd8c0", rim="#ffe0a0", tint="#8a5a8a",
                                              ink="#4e2a22", grade="#ffd090", g=0.03))
