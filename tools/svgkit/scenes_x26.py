"""x26 "Wherefore hidest thou thy face" (Job): the ash heap at night (blue-violet sky, embers), the cosmos the whirlwind
lifts us into (nebula, stars, the glowing curve of the earth), and the ash heap at dawn (warm gold-rose).
Props: ash_mound (Job sits behind it), whirlwind (the LORD: light and wind, no face), shard (the potsherd, Job 2:8),
sun_disc. Moods ashnight / cosmos / jobdawn are added to palette.MOODS at load time. Loads via explainer.register()."""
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


def _stars(n, seed, y0=-600, y1=1100, big=False, col="#fff6e4"):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.randint(-600, 1680), r.randint(y0, y1)
        rad = r.choice((1.5, 2, 2.5, 3, 3.5) if not big else (2, 3, 4, 5, 6))
        out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}" opacity="{r.choice((.4, .6, .85))}"/>')
        if big and rad >= 5:
            out.append(f'<path d="M{x - 18},{y} L{x + 18},{y} M{x},{y - 18} L{x},{y + 18}" stroke="{col}" stroke-width="2.5" opacity=".75"/>')
    return "".join(out)


def _rays(p, op=".2", col="#fff1c8", step=18, w=6):
    return (f'<g id="{p}-rays" opacity="0">' + "".join(
        f'<path d="M0,0 L{1900 * math.cos(math.radians(a)):.0f},{1900 * math.sin(math.radians(a)):.0f} '
        f'L{1900 * math.cos(math.radians(a + w)):.0f},{1900 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(0, 360, step)) + '</g>')


def _hills(base, amp, col, seed, rim=None):
    r = random.Random(seed)
    pts, x = [], -700
    while x < 1800:
        pts.append(f"{x},{base - r.randint(0, amp)}")
        x += r.randint(160, 280)
    d = "M-700,2600 L" + " L".join(pts) + " L1800,2600 Z"
    out = f'<path d="{d}" fill="{col}" stroke-linejoin="round"/>'
    if rim:
        out += f'<path d="M' + " L".join(pts) + f'" fill="none" stroke="{rim}" stroke-width="6" opacity=".55" stroke-linejoin="round"/>'
    return out


def _tree(x, y, col, rim):
    """A dead, bare tree (Job's loss) with a thin rim of light."""
    br = [(0, 0, 0, -420, 34), (0, -260, -150, -420, 16), (0, -300, 130, -470, 14), (-150, -420, -230, -470, 8),
          (130, -470, 200, -560, 7), (0, -420, -40, -560, 10), (-40, -560, 10, -640, 6), (0, -180, 110, -260, 12)]
    out = "".join(f'<path d="M{x + a},{y + b} L{x + c},{y + d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for a, b, c, d, w in br)
    out += "".join(f'<path d="M{x + a + w * .3},{y + b} L{x + c + w * .3},{y + d}" stroke="{rim}" stroke-width="{max(2, w * .18):.0f}" stroke-linecap="round" opacity=".6"/>' for a, b, c, d, w in br)
    return out


def _embers(p, seed, n=26, y0=1480, y1=1900, col="#ffb05a"):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(-300, 1380)}" cy="{r.randint(y0, y1)}" r="{r.choice((3, 4, 5, 7))}" fill="{col}" opacity="{r.choice((.5, .7, .9))}"/>'
                   for _ in range(n))


def _ground(p, top, bot, glow, rim):
    return (_grad(p, "gr", [(0, top), (1, bot)])
            .join(["<defs>", "</defs>"])
            + f'<path d="M-700,1470 Q-100,1420 540,1460 Q1100,1500 1800,1440 L1800,2600 L-700,2600 Z" fill="url(#{p}-gr)"/>'
            + f'<path d="M-700,1470 Q-100,1420 540,1460 Q1100,1500 1800,1440" fill="none" stroke="{rim}" stroke-width="7" opacity=".6"/>'
            + f'<ellipse cx="540" cy="1560" rx="760" ry="160" fill="{glow}" opacity=".22"/>')


def ash_night(p):
    """Job on the ash heap at night: deep blue-violet sky with a bruised rose horizon, faint nebula, distant violet hills,
    a dead tree, a grey-mauve ash plain dotted with warm embers (warm/cool complementary)."""
    defs = ("<defs>" + _grad(p, "sky", [(0, "#141a4a"), (.35, "#2c2a6e"), (.62, "#5a3a86"), (.82, "#a2557e"), (1, "#e08a78")])
            + _radial(p, "neb", "#8a4fc0", .45, "#4a6ad0") + _radial(p, "neb2", "#d0608a", .3)
            + _radial(p, "ember", "#ff9a4a", .7, "#ff6a3a") + "</defs>")
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + f'<ellipse cx="760" cy="200" rx="820" ry="360" fill="url(#{p}-neb)" transform="rotate(-24 760 200)"/>'
           + f'<ellipse cx="160" cy="620" rx="620" ry="260" fill="url(#{p}-neb2)"/>'
           + _stars(110, 26, -900, 1050) + _stars(14, 27, -900, 800, big=True)
           + _hills(1240, 120, "#3d2f6a", 1, "#d88a9a"))
    mid = (_hills(1340, 90, "#4a3a6e", 2, "#e09a8a") + _tree(860, 1400, "#2a2140", "#ffb88a"))
    near = (_ground(p, "#7a6a86", "#463a58", "#ff8a4a", "#ffc08a")
            + f'<ellipse cx="540" cy="1640" rx="520" ry="150" fill="url(#{p}-ember)" opacity=".55"/>'
            + _embers(p, 7))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def job_cosmos(p):
    """Lifted by the whirlwind: a deep blue-violet sky full of stars, a magenta/teal nebula band, the glowing curve of the
    earth along the bottom with a thin gold dawn line, and a ray group for the whirlwind's light."""
    r = random.Random(38)
    band = "".join(f'<circle cx="{x}" cy="{int(1150 - x * .75 + r.gauss(0, 130))}" r="{r.choice((1.5, 2, 2.5, 3))}" fill="#fff2e4" opacity="{r.choice((.45, .65, .85))}"/>'
                   for x in [r.randint(-600, 1700) for _ in range(300)])
    defs = ("<defs>" + _grad(p, "sky", [(0, "#0e1240"), (.4, "#24206a"), (.75, "#3c2c80"), (1, "#5a3a8e")])
            + _radial(p, "n1", "#b04fc8", .5) + _radial(p, "n2", "#2fa0c8", .45) + _radial(p, "n3", "#ff7a9a", .35)
            + _radial(p, "core", "#fff4d4", .9, "#ffc070")
            + _grad(p, "earth", [(0, "#2a5aa8"), (.3, "#1c3a7a"), (1, "#101c48")])
            + _radial(p, "atm", "#7ac8ff", .55, "#4a8ae8") + "</defs>")
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + f'<ellipse cx="540" cy="760" rx="1200" ry="300" fill="url(#{p}-n1)" transform="rotate(-36 540 760)"/>'
           + f'<ellipse cx="640" cy="820" rx="950" ry="170" fill="url(#{p}-n2)" transform="rotate(-36 540 760)"/>'
           + f'<ellipse cx="200" cy="300" rx="520" ry="300" fill="url(#{p}-n3)"/>'
           + band + _stars(150, 39, big=False) + _stars(26, 40, big=True))
    near = (f'<g transform="translate(540,760)">{_rays(p, ".16", "#ffefc0", 15, 5)}</g>'
            + f'<circle cx="540" cy="760" r="560" fill="url(#{p}-core)" opacity=".55"/>'
            + f'<circle cx="540" cy="2780" r="1130" fill="url(#{p}-atm)"/>'
            + f'<circle cx="540" cy="2780" r="1000" fill="url(#{p}-earth)"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#3f8a6a" opacity=".55" transform="rotate({t} {x} {y})"/>'
                      for x, y, a, b, t in [(300, 1930, 190, 60, -12), (760, 1880, 150, 46, 8), (560, 2060, 230, 70, 4), (980, 2050, 120, 50, 20)])
            + "".join(f'<path d="M{x},{y} q60,-22 150,-8 q40,6 80,-4" fill="none" stroke="#f4f8ff" stroke-width="12" stroke-linecap="round" opacity=".55"/>'
                      for x, y in [(120, 1960), (480, 1840), (760, 1950), (300, 2120), (860, 2140)])
            + '<circle cx="540" cy="2780" r="1000" fill="none" stroke="#bfe6ff" stroke-width="14" opacity=".85"/>'
            + '<path d="M-380,2390 A1000,1000 0 0 1 1460,2390" fill="none" stroke="#ffd98a" stroke-width="10" opacity=".7"/>')
    return [("far", .3, far), ("near", 1.0, near)]


def ash_dawn(p):
    """The same ash heap as the morning breaks: blue-lilac zenith, rose, apricot and gold at the horizon, a rising sun with
    bloom, gold rim on the hills and the tree, the ash glowing warm. Brighter and warmer than ash_night."""
    defs = ("<defs>" + _grad(p, "sky", [(0, "#5f6fc8"), (.3, "#a07ac0"), (.55, "#f08a96"), (.78, "#ffb87a"), (1, "#fff0b8")])
            + _radial(p, "sun", "#fffbe0", .95, "#ffc870") + _radial(p, "warm", "#ffcf8a", .6) + "</defs>")
    far = (defs + f'<rect x="-700" y="-900" width="2500" height="3500" fill="url(#{p}-sky)"/>'
           + _stars(25, 26, -900, 300, col="#fffaf0")
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#ffd6c0" opacity=".55"/>' for x, y, w, h in [(140, 620, 260, 40), (820, 480, 320, 46), (480, 820, 220, 30)])
           + f'<circle cx="300" cy="1200" r="620" fill="url(#{p}-sun)"/>'
           + f'<g transform="translate(300,1200)">{_rays(p, ".16", "#fff1c8", 16, 5)}</g>'
           + _hills(1240, 120, "#8a5a8a", 1, "#ffd08a"))
    mid = (_hills(1340, 90, "#9a6a7e", 2, "#ffe0a0") + _tree(860, 1400, "#5a3a4a", "#ffd890"))
    near = (_ground(p, "#c8a08a", "#8a6a6e", "#ffd08a", "#fff0c0")
            + f'<ellipse cx="540" cy="1620" rx="700" ry="200" fill="url(#{p}-warm)"/>'
            + _embers(p, 7, 14, col="#fff0c0"))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ---------------- props
def ash_mound(p, o=None):
    """A heap of grey ash and broken pots (base at y=0, ~1200 x 420). Listed after Job in `chars` to draw in front of him."""
    o = o or {}
    dawn = o.get("dawn", False)
    top, bot, rim = (("#c9ada0", "#8f7682", "#fff0c0") if dawn else ("#8a7c96", "#544864", "#ffb07a"))
    r = random.Random(5)
    lumps = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .45:.0f}" fill="{top}" opacity=".35"/>'
                    for x, y, w in [(r.randint(-520, 520), r.randint(-170, -40), r.randint(40, 80)) for _ in range(12)])
    shards = "".join(f'<path d="M{x},{y} l34,-14 l18,26 l-40,12 Z" fill="#b0623a" stroke="#3e2430" stroke-width="5"/>' for x, y in [(-360, -90), (300, -70), (-80, -30), (420, -110)])
    embers = "".join(f'<circle cx="{r.randint(-480, 480)}" cy="{r.randint(-150, -10)}" r="{r.choice((4, 5, 7))}" fill="{"#fff0c0" if dawn else "#ffa04a"}" opacity=".85"/>' for _ in range(14))
    return (f'<g id="{p}"><g id="{p}-up"><defs><linearGradient id="{p}-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
            f'<path d="M-660,40 Q-580,-120 -320,-180 Q-80,-220 120,-205 Q420,-185 570,-115 Q670,-50 670,40 Z" fill="url(#{p}-g)" stroke="#3e2f48" stroke-width="8"/>'
            f'<path d="M-580,-120 Q-320,-180 120,-205 Q420,-185 570,-115" fill="none" stroke="{rim}" stroke-width="7" opacity=".55"/>'
            f'{lumps}{shards}{embers}</g></g>')


def whirlwind(p, o=None):
    """The LORD answering out of the whirlwind (Job 38:1): a funnel of spiralling bands of warm light with a bright core
    and bloom. No face, no figure. Base (the narrow foot) at y=0, ~900 wide, ~1500 tall."""
    bands = []
    for i in range(11):
        y = -140 * i
        w = 70 + i * 40
        col = ("#fff3c8", "#ffd27a", "#9ad8ff", "#ffb8d0")[i % 4]
        bands.append(f'<path d="M{-w},{y} C{-w * .4},{y - 70} {w * .6},{y + 40} {w},{y - 40}" fill="none" stroke="{col}" stroke-width="{16 - i * .7:.1f}" stroke-linecap="round" opacity="{.85 - i * .03:.2f}"/>')
        bands.append(f'<path d="M{w * .9},{y - 70} C{w * .3},{y - 130} {-w * .5},{y - 20} {-w * .95},{y - 90}" fill="none" stroke="#fffaf0" stroke-width="6" stroke-linecap="round" opacity=".5"/>')
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-b"><stop offset="0" stop-color="#fff8e0" stop-opacity=".95"/>'
            f'<stop offset=".35" stop-color="#ffd08a" stop-opacity=".5"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{p}-f" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff6d8" stop-opacity=".85"/><stop offset="1" stop-color="#ffd8a8" stop-opacity=".15"/></linearGradient></defs>'
            f'<ellipse cx="0" cy="-700" rx="900" ry="1000" fill="url(#{p}-b)"/>'
            f'<path d="M-40,0 L40,0 L520,-1500 L-520,-1500 Z" fill="url(#{p}-f)" opacity=".55"/>'
            + "".join(bands) + '<ellipse cx="0" cy="-60" rx="90" ry="40" fill="#fffef4" opacity=".9"/></g></g>')


def shard(p, o=None):
    """The potsherd (Job 2:8): a curved broken piece of red-brown clay pot, ~140 x 90, centre at 0,0."""
    return (f'<g id="{p}"><g id="{p}-up"><path d="M-70,-10 Q-50,-48 10,-46 Q60,-40 72,-8 L50,6 L58,26 L18,40 L-6,28 L-30,44 L-62,22 Z" '
            f'fill="#b8683c" stroke="#3e2418" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-52,-14 Q-34,-38 10,-36 Q48,-32 60,-10" fill="none" stroke="#e8a070" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-40,8 Q0,0 40,10" fill="none" stroke="#7a3a22" stroke-width="5" opacity=".6"/></g></g>')


def dawn_glow(p, o=None):
    """A soft warm bloom (rim light for close-ups at dawn). Centre at 0,0, radius o['r'] (default 600)."""
    rr = (o or {}).get("r", 600)
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fff3d0" stop-opacity=".85"/>'
            f'<stop offset=".4" stop-color="#ffc890" stop-opacity=".4"/><stop offset="1" stop-color="#ff9a7a" stop-opacity="0"/></radialGradient></defs>'
            f'<circle r="{rr}" fill="url(#{p}-g)"/></g></g>')


def register():
    import scenes, props, palette
    for name, fn in [("ash_night", ash_night), ("job_cosmos", job_cosmos), ("ash_dawn", ash_dawn)]:
        scenes.SCENES.setdefault(name, fn)
    for name, fn in [("ash_mound", ash_mound), ("whirlwind", whirlwind), ("shard", shard), ("dawn_glow", dawn_glow)]:
        props.PROPS.setdefault(name, fn)
    palette.MOODS.setdefault("ashnight", dict(top="#2c2a6e", bot="#a2557e", haze="#6a4a8a", rim="#ffb88a", tint="#2a2050",
                                              ink="#2a1e3a", grade="#5a4aa0", g=0.14))
    palette.MOODS.setdefault("cosmos", dict(top="#0e1240", bot="#5a3a8e", haze="#4a3a8a", rim="#ffe0a0", tint="#2a2060",
                                            ink="#221a3e", grade="#6a4ab0", g=0.10))
    palette.MOODS.setdefault("jobdawn", dict(top="#a07ac0", bot="#fff0b8", haze="#ffd8b8", rim="#ffe0a0", tint="#7a4a6e",
                                             ink="#4e2a22", grade="#ffc080", g=0.16))
