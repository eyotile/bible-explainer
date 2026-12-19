"""Scenes and props for x25 "Doest Thou Well To Be Angry" (Jonah 3-4). Loaded automatically by explainer.register().

Palette (v2, bright): clear saturated blue sky, teal Tigris, green palms and fields, golden-sand hill, a colourful
Nineveh (terracotta, cream, sand, Assyrian blue glazed brick). Night is a light, saturated blue-teal with a big moon
and warm windows, never navy. The payoff dusk is vivid pink, coral and gold under a blue-violet top.
"""
import math


def _grad(p, key, stops):
    """A vertical sky gradient with any number of stops (3+), drawn full-frame. Ignores the shot mood."""
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<defs><linearGradient id="{p}-{key}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-{key})"/>')


def _glow(p, key, color, op=.9):
    return (f'<defs><radialGradient id="{p}-{key}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset=".45" stop-color="{color}" stop-opacity="{op * .35:.2f}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')


def _sun(p, x, y, r=110, hot=False):
    """A bloomed white-hot sun: wide soft halo, inner glow, bright disc."""
    return (_glow(p, "sunh", "#fff3b0", .9 if hot else .75)
            + f'<circle cx="{x}" cy="{y}" r="{r * (6.5 if hot else 5)}" fill="url(#{p}-sunh)"/>'
            + f'<circle cx="{x}" cy="{y}" r="{r * 1.6:.0f}" fill="#fff6c0" opacity=".6"/>'
            + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf0"/>')


def _moon(p, x, y, r=120):
    return (_glow(p, "moonh", "#eafcff", .8) + f'<circle cx="{x}" cy="{y}" r="{r * 4}" fill="url(#{p}-moonh)"/>'
            + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffbe6"/>'
            + f'<circle cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" r="{r * .18:.0f}" fill="#efe6c4"/>'
            + f'<circle cx="{x + r * .35:.0f}" cy="{y + r * .25:.0f}" r="{r * .12:.0f}" fill="#efe6c4"/>')


def _stars(pts, color="#ffffff"):
    return "".join(f'<path d="M{x},{y - r * 2} L{x + r * .5},{y - r * .5} L{x + r * 2},{y} L{x + r * .5},{y + r * .5} L{x},{y + r * 2} '
                   f'L{x - r * .5},{y + r * .5} L{x - r * 2},{y} L{x - r * .5},{y - r * .5} Z" fill="{color}" opacity="{o}"/>' for x, y, r, o in pts)


def _clouds(spec, color="#ffffff", op=.9):
    out = ""
    for x, y, s in spec:
        out += (f'<g transform="translate({x},{y}) scale({s})" fill="{color}" opacity="{op}">'
                '<ellipse cx="0" cy="0" rx="130" ry="46"/><circle cx="-60" cy="-22" r="52"/><circle cx="20" cy="-46" r="66"/>'
                '<circle cx="85" cy="-14" r="44"/></g>')
    return out


DAY = [(0, "#1f8fe8"), (.35, "#5cc0f5"), (.68, "#aee6f8"), (.86, "#e4f7f0"), (1, "#fff1c2")]
HOT = [(0, "#2a95e6"), (.3, "#78cdf2"), (.6, "#ffe48a"), (.82, "#ffc04a"), (1, "#ff9e3a")]
NIGHT = [(0, "#1a4fa6"), (.4, "#2479c0"), (.72, "#2fa6c6"), (.9, "#5cc8c4"), (1, "#9ce0c8")]
DAWN = [(0, "#3f86e0"), (.35, "#9a8ee6"), (.58, "#ff94b8"), (.78, "#ffb87a"), (1, "#ffe39a")]
DUSK = [(0, "#2c5ec2"), (.26, "#7a5cd6"), (.46, "#e264b0"), (.64, "#ff8a6a"), (.8, "#ffbe5c"), (1, "#ffe7a0")]


def _city(x0, y0, s=1.0, lit=1.0, far=False, seed=1, night=False):
    """Nineveh, ancient and colourful: a crenellated wall with blue glazed-brick bands, flat-roofed houses in
    terracotta, cream and sand with arched windows, a stepped ziggurat with a blue shrine, gate towers, palms.
    lit = share of windows glowing (0..1)."""
    import random
    r = random.Random(seed)
    sw = 3 if far else 5
    ink = "#3a2416"
    win = "#ffd25a" if lit > 0 else "#7a4a32"
    shade = (lambda c: c) if not night else (lambda c: "#%02x%02x%02x" % tuple(round(int(c[i:i + 2], 16) * .62 + v) for i, v in ((1, 10), (3, 36), (5, 70))))
    out = [f'<g transform="translate({x0},{y0}) scale({s})">']
    for k, (w, h) in enumerate(((420, 70), (330, 70), (240, 70), (150, 60))):
        y = -60 - 70 * k - 140
        out.append(f'<rect x="{560 - w / 2:.0f}" y="{y - h}" width="{w}" height="{h}" fill="{shade(["#e09a5a", "#f0b878", "#f6cf98", "#fbe2b6"][k])}" stroke="{ink}" stroke-width="{sw}"/>'
                   f'<rect x="{560 - w / 2:.0f}" y="{y - 16}" width="{w}" height="10" fill="{shade("#2f7fd8")}"/>')
    out.append(f'<rect x="530" y="-470" width="60" height="44" fill="{shade("#3a8ee6")}" stroke="{ink}" stroke-width="{sw}"/>')
    if lit > 0:
        out.append('<rect x="550" y="-458" width="20" height="26" rx="10" fill="#ffe08a"/>')
    cols = ("#f2d29a", "#e9a06a", "#f8e6be", "#e08a5a", "#f0c070", "#fbeed0")
    for row, (base, hmin, hmax) in enumerate(((-60, 70, 140), (-30, 50, 100))):
        x = -20 + row * 40
        while x < 1160:
            w = r.choice((90, 110, 130, 160)); h = r.randint(hmin, hmax)
            c = shade(r.choice(cols))
            y = base - h
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{ink}" stroke-width="{sw}"/>'
                       f'<rect x="{x - 6}" y="{y - 12}" width="{w + 12}" height="14" fill="{shade("#c8764a")}" stroke="{ink}" stroke-width="{sw}"/>')
            if r.random() < .3 and not far:   # a bright awning
                aw = r.choice(("#e8453c", "#2f9ad8", "#f2b632", "#3fae6a"))
                out.append(f'<path d="M{x + 10},{y + 60} l{w - 20},0 l-10,22 l-{w - 40},0 z" fill="{shade(aw)}" stroke="{ink}" stroke-width="3"/>')
            for i in range(max(1, w // 70)):
                if r.random() < .85:
                    on = r.random() < lit
                    out.append(f'<rect x="{x + 18 + i * 60}" y="{y + 22}" width="22" height="30" rx="11" fill="{win if on else shade("#6a3e2a")}"/>')
            x += w + r.choice((4, 10, 18))
    wall = shade("#eec488")
    out.append(f'<rect x="-40" y="-40" width="1240" height="70" fill="{wall}" stroke="{ink}" stroke-width="{sw + 1}"/>'
               f'<rect x="-40" y="-14" width="1240" height="14" fill="{shade("#2f7fd8")}"/>')
    for i in range(-30, 1200, 56):
        out.append(f'<rect x="{i}" y="-62" width="30" height="24" fill="{wall}" stroke="{ink}" stroke-width="{sw}"/>')
    for tx in (480, 640):
        out.append(f'<rect x="{tx - 50}" y="-170" width="100" height="200" fill="{shade("#f0b878")}" stroke="{ink}" stroke-width="{sw + 1}"/>'
                   f'<rect x="{tx - 50}" y="-130" width="100" height="22" fill="{shade("#2f7fd8")}"/>'
                   + "".join(f'<rect x="{tx - 50 + j * 36}" y="-192" width="26" height="24" fill="{shade("#f0b878")}" stroke="{ink}" stroke-width="{sw}"/>' for j in range(3)))
    out.append(f'<path d="M520,30 L520,-60 Q560,-110 600,-60 L600,30 Z" fill="{"#ffc24a" if lit > 0 else shade("#2a5fa8")}" stroke="{ink}" stroke-width="{sw}"/>')
    for px in (60, 330, 860, 1100):
        out.append(f'<g transform="translate({px},-20)"><path d="M-6,0 Q-14,-90 0,-170 L10,-170 Q-2,-90 8,0 Z" fill="{shade("#9a6a3a")}" stroke="{ink}" stroke-width="{sw}"/>'
                   + "".join(f'<path d="M4,-170 Q{dx * .5:.0f},{-200 + dy * .3:.0f} {dx},{-170 + dy}" fill="none" stroke="{shade("#3fae4a")}" stroke-width="16" stroke-linecap="round"/>'
                             for dx, dy in ((-90, 30), (-70, 60), (90, 30), (70, 60), (-30, -30), (40, -24))) + '</g>')
    out.append('</g>')
    return "".join(out)


def _gourd_vine(x, y, s=1.0, wither=0.0, night=False):
    """Jonah's booth: two posts and a cross-beam with a gourd vine spread over it. wither 0 = green, 1 = brown and drooping."""
    lerp = lambda a, b: "#%02x%02x%02x" % tuple(round(int(a[i:i + 2], 16) * (1 - wither) + int(b[i:i + 2], 16) * wither) for i in (1, 3, 5))
    leaf, leaf2, vein = lerp("#6ccf4a", "#b88a3a"), lerp("#3fae3a", "#8a6228"), lerp("#2a7a2a", "#5a3a1a")
    if night:
        leaf, leaf2 = "#4aa890", "#2f8a7a"
    droop = wither * 40
    out = [f'<g transform="translate({x},{y}) scale({s})">']
    out.append('<rect x="-250" y="-420" width="26" height="420" fill="#a8743e" stroke="#3a2416" stroke-width="6"/>'
               '<rect x="230" y="-420" width="26" height="420" fill="#a8743e" stroke="#3a2416" stroke-width="6"/>'
               '<rect x="-290" y="-440" width="590" height="26" rx="8" fill="#c08850" stroke="#3a2416" stroke-width="6"/>')
    out.append(f'<path d="M-237,0 Q-270,-200 -237,-420 Q-100,-470 40,-430 Q180,-470 243,-420" fill="none" stroke="{vein}" stroke-width="9" stroke-linecap="round"/>')
    for i, (lx, ly, a) in enumerate([(-260, -440, -30), (-190, -470, -10), (-110, -480, 10), (-30, -470, -20), (50, -485, 15),
                                     (130, -470, -15), (210, -460, 20), (270, -430, 35), (-240, -330, -60), (-250, -200, -70),
                                     (-150, -430, 40), (100, -440, -40), (0, -440, 0), (180, -420, 50)]):
        aa = a + (60 if i % 2 else -60) * wither
        sc = 1 - .25 * wither
        out.append(f'<g transform="translate({lx},{ly + droop * (1 if ly < -400 else .4):.0f}) rotate({aa:.0f}) scale({sc:.2f})">'
                   f'<path d="M0,0 C-50,-20 -60,-80 0,-110 C60,-80 50,-20 0,0 Z" fill="{leaf if i % 3 else leaf2}" stroke="#3a2416" stroke-width="5"/>'
                   f'<path d="M0,-5 L0,-95" stroke="{vein}" stroke-width="4"/></g>')
    if wither < .5:
        for gx in (-60, 150):
            out.append(f'<ellipse cx="{gx}" cy="-360" rx="34" ry="46" fill="{"#d8ec6a" if not night else "#9ad0a0"}" stroke="#3a2416" stroke-width="5"/>'
                       f'<path d="M{gx},-406 l0,-24" stroke="#3a2416" stroke-width="5"/>')
    out.append('</g>')
    return "".join(out)


def _tufts(pts, color="#5cbf3a"):
    return "".join(f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,0 Q-26,-40 -12,-58 Q-10,-24 0,0 Q4,-50 14,-70 Q16,-30 22,0 Q30,-36 44,-48 Q36,-20 36,0 Z" '
                   f'fill="{color}" stroke="#2a5a22" stroke-width="4"/></g>' for x, y, s in pts)


def _hill(p, wither=0.0, hot=False, night=False, dawn=False):
    """Jonah's hill east of Nineveh: the colourful city and the teal Tigris below, golden sand hill, the booth."""
    sky = NIGHT if night else DAWN if dawn else HOT if hot else DAY
    far = _grad(p, "sky", sky)
    if night:
        far += _moon(p, 820, 360, 110) + _stars(((90, 140, 6, .9), (300, 260, 4, .8), (460, 110, 5, 1), (640, 220, 4, .8), (980, 120, 5, .9),
                                                  (180, 460, 3, .7), (560, 420, 3, .6), (1010, 560, 3, .6), (720, 620, 3, .5)))
    elif dawn:
        far += _sun(p, 240, 1150, 120) + _clouds(((760, 380, 1.0), (180, 560, .8)), "#ffd8e8", .8)
    else:
        far += _sun(p, 820, 330, 100 if not hot else 135, hot) + ("" if hot else _clouds(((200, 260, 1.0), (980, 560, .8), (520, 700, .6))))
    far += f'<path d="M-600,1180 Q-200,1130 200,1170 Q600,1140 1000,1180 Q1300,1150 1700,1170 L1700,1500 L-600,1500 Z" fill="{"#3f7fb0" if night else "#8ccfa8"}"/>'
    river = "#3fd0d8" if not night else "#5fc8e0"
    mid = (_city(30, 1290, .42, lit=1 if night else 0, far=True, seed=4, night=night)
           + f'<path d="M-600,1300 Q0,1270 500,1300 Q900,1330 1700,1290 L1700,1600 L-600,1600 Z" fill="{"#2f8a8a" if night else "#7acb5a"}"/>'
           + f'<path d="M-600,1340 Q200,1310 700,1350 Q1100,1380 1700,1330 L1700,1400 Q1100,1440 700,1410 Q200,1370 -600,1400 Z" fill="{river}"/>'
           + f'<path d="M-600,1350 Q200,1320 700,1360" fill="none" stroke="#ffffff" stroke-width="5" opacity=".6"/>')
    g1, g2, hl = (("#3f8aa8", "#2f6f96", "#bfeaff") if night else ("#ffd27a", "#f2b052", "#fff4c8") if not hot else ("#ffc860", "#f0a040", "#fff0b0"))
    near = (f'<path d="M-600,1520 Q100,1380 640,1430 Q1100,1470 1700,1560 L1700,2600 L-600,2600 Z" fill="{g1}"/>'
            f'<path d="M-600,1700 Q300,1620 900,1700 Q1300,1760 1700,1720 L1700,2600 L-600,2600 Z" fill="{g2}"/>'
            f'<path d="M-600,1520 Q100,1380 640,1430 Q1100,1470 1700,1560" fill="none" stroke="{hl}" stroke-width="12" opacity=".8"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="{"#5a7aa0" if night else "#d0905a"}" stroke="#3a2416" stroke-width="5"/>'
                      f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .15:.0f}" rx="{r * .45:.0f}" ry="{r * .18:.0f}" fill="{hl}" opacity=".7"/>'
                      for x, y, r in ((90, 1980, 44), (980, 1900, 36), (760, 2160, 30)))
            + ("" if (hot or wither > .5) else _tufts(((200, 1560, 1.0), (930, 1600, .9), (40, 1760, 1.2), (1040, 1800, 1.1)), "#4aa8a0" if night else "#5cbf3a"))
            + _gourd_vine(560, 1890, 1.3, wither, night)
            + ('<rect x="-600" y="-600" width="2280" height="3120" fill="#ffb040" opacity=".08"/>' if hot else ""))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def gourd_close(p, wither=0.0, dawn=False):
    """Close-up of the gourd vine against the sky (for the worm and the withering)."""
    far = _grad(p, "sky", DAWN if dawn else HOT if wither > .5 else DAY)
    far += (_sun(p, 240, 1250, 130) + _clouds(((760, 420, 1.0),), "#ffd8e8", .8)) if dawn else _sun(p, 860, 300, 120, wither > .5)
    lerp = lambda a, b: "#%02x%02x%02x" % tuple(round(int(a[i:i + 2], 16) * (1 - wither) + int(b[i:i + 2], 16) * wither) for i in (1, 3, 5))
    leaf, leaf2, vein = lerp("#6ccf4a", "#b88a3a"), lerp("#3fae3a", "#8a6228"), lerp("#2a7a2a", "#5a3a1a")
    path = "M-200,1300 C100,1200 300,1050 540,1000 C780,950 980,1000 1300,900"
    stem = (f'<path d="{path}" fill="none" stroke="#3a2416" stroke-width="46" stroke-linecap="round"/>'
            f'<path d="{path}" fill="none" stroke="{vein}" stroke-width="34" stroke-linecap="round"/>')
    leaves = ""
    for i, (lx, ly, a, s) in enumerate([(120, 1180, -40, 2.2), (330, 1060, 20, 2.6), (760, 960, -25, 2.4), (980, 980, 30, 2.1), (40, 1280, 60, 1.8)]):
        aa = a + (70 if i % 2 else -70) * wither
        ss = s * (1 - .3 * wither)
        leaves += (f'<g transform="translate({lx},{ly + 60 * wither:.0f}) rotate({aa:.0f}) scale({ss:.2f})">'
                   f'<path d="M0,0 C-55,-20 -66,-88 0,-120 C66,-88 55,-20 0,0 Z" fill="{leaf if i % 2 else leaf2}" stroke="#3a2416" stroke-width="4"/>'
                   f'<path d="M0,-6 L0,-104 M0,-40 L-24,-62 M0,-40 L24,-62 M0,-70 L-18,-88 M0,-70 L18,-88" stroke="{vein}" stroke-width="3" fill="none"/></g>')
    if wither < .5:
        leaves += '<ellipse cx="560" cy="1110" rx="70" ry="92" fill="#d8ec6a" stroke="#3a2416" stroke-width="6"/><path d="M560,1018 l0,-20" stroke="#3a2416" stroke-width="6"/>'
    if wither > .5:
        leaves += "".join(f'<path d="M{x},{y} q14,-20 30,-4 q-10,18 -30,4 z" fill="#a07030" stroke="#3a2416" stroke-width="3"/>' for x, y in ((300, 1500), (620, 1640), (880, 1460)))
    near = '<g transform="translate(0,250)">' + stem + leaves + '</g>'
    return [("far", .4, far), ("near", 1.0, near)]


def heaven_light(p):
    """God speaks: no figure, only golden light pouring down through a parted blue sky over the hill."""
    rays = ''.join(f'<path d="M0,0 L{1900 * math.cos(math.radians(a)):.0f},{1900 * math.sin(math.radians(a)):.0f} '
                   f'L{1900 * math.cos(math.radians(a + 6)):.0f},{1900 * math.sin(math.radians(a + 6)):.0f} Z" fill="#fff4b8" opacity=".45"/>'
                   for a in range(30, 160, 14))
    far = (_grad(p, "sky", [(0, "#1f7fe0"), (.25, "#58b8f2"), (.5, "#ffd86a"), (.7, "#fff0b8"), (1, "#ffd890")])
           + _glow(p, "hg", "#fffbe0", 1) + '<circle cx="540" cy="160" r="900" fill="url(#' + p + '-hg)"/>'
           + f'<g id="{p}-rays" opacity="0" transform="translate(540,120)">{rays}</g>'
           + '<path d="M440,-200 L640,-200 L900,1700 L180,1700 Z" fill="#fffbe0" opacity=".35"/>'
           + _clouds(((60, 470, 1.4), (1020, 430, 1.3)), "#ffffff", .9))
    near = ('<path d="M-600,1600 Q200,1500 640,1560 Q1100,1620 1700,1580 L1700,2600 L-600,2600 Z" fill="#ffcf72"/>'
            '<path d="M-600,1600 Q200,1500 640,1560" fill="none" stroke="#fff6cc" stroke-width="14" opacity=".8"/>'
            + _gourd_vine(540, 1880, .75, 0.0))
    return [("far", .3, far), ("near", 1.0, near)]


def nineveh_day(p):
    """Inside Nineveh's gate by day: the colourful city close, people bowed in sackcloth in front of it."""
    far = _grad(p, "sky", DAY) + _sun(p, 900, 260, 90) + _clouds(((160, 300, 1.0), (700, 520, .7)))
    mid = _city(-380, 1420, 1.5, lit=0, seed=7)
    folk = ""
    cl = ("#9a744a", "#8a663e", "#a8845a")   # sackcloth
    sk = ("#e0a476", "#c8865a", "#f0bc8c")
    for i, (x, y, s, f) in enumerate(((110, 1700, 1.25, 1), (330, 1650, 1.05, 1), (850, 1660, 1.1, -1), (1010, 1620, .95, -1),
                                      (230, 1830, 1.4, 1), (930, 1830, 1.4, -1))):
        c, k = cl[i % 3], sk[i % 3]
        folk += (f'<g transform="translate({x},{y}) scale({s * f},{s})">'
                 f'<path d="M-46,0 Q-54,-62 -18,-84 Q22,-94 42,-52 Q54,-22 52,0 Z" fill="{c}" stroke="#3a2416" stroke-width="5"/>'
                 f'<path d="M-30,-40 Q0,-30 36,-44" fill="none" stroke="#6a4a2a" stroke-width="5"/>'
                 f'<circle cx="12" cy="-100" r="25" fill="{k}" stroke="#3a2416" stroke-width="5"/>'
                 f'<path d="M-16,-104 Q12,-142 40,-104 L38,-92 Q12,-116 -14,-92 Z" fill="#b8b2a6" stroke="#3a2416" stroke-width="4"/>'
                 f'<circle cx="24" cy="-98" r="3.5" fill="#2a1a10"/><path d="M18,-84 q6,3 12,0" stroke="#2a1a10" stroke-width="3" fill="none"/>'
                 f'<ellipse cx="44" cy="-70" rx="12" ry="16" fill="{k}" stroke="#3a2416" stroke-width="4"/></g>')
    near = ('<path d="M-600,1560 L1700,1560 L1700,2600 L-600,2600 Z" fill="#f2c27a"/>'
            '<path d="M-600,1560 L1700,1560" stroke="#fff2c8" stroke-width="10"/>'
            + folk)
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def nineveh_dusk(p, wide=True):
    """The payoff: Nineveh at dusk under a vivid sky, warm windows, families on the flat roofs, first stars."""
    far = (_grad(p, "sky", DUSK)
           + _stars(((80, 160, 5, .9), (260, 90, 4, .8), (420, 240, 6, 1), (640, 120, 4, .8), (820, 220, 5, .9), (990, 80, 4, .7), (150, 380, 3, .6)))
           + _glow(p, "dk", "#fff0b0", .8) + '<circle cx="540" cy="1150" r="900" fill="url(#' + p + '-dk)"/>'
           + _clouds(((150, 640, 1.1), (900, 560, .9)), "#ffb0c8", .75)
           + '<path d="M-600,1080 Q0,1040 600,1070 Q1100,1050 1700,1080 L1700,1300 L-600,1300 Z" fill="#c070b0"/>')
    s = 1.0 if wide else 1.5
    city = _city(-120 if wide else -380, 1260, s, lit=.9, seed=7)
    bloom = _glow(p, "win", "#ffd060", .5) + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-win)"/>' for x, y, r in ((120, 1150, 260), (460, 1120, 300), (820, 1160, 280), (1060, 1130, 220)))
    fam = ""
    for x, y, kind in ((90, 1068, "fam"), (420, 1028, "fam"), (700, 1112, "pair"), (960, 1058, "fam")):
        if kind == "fam":
            fam += (f'<g transform="translate({x},{y})" fill="#5a2a6a">'
                    '<circle cx="-30" cy="-70" r="12"/><path d="M-44,-58 L-16,-58 L-12,0 L-48,0 Z"/>'
                    '<circle cx="4" cy="-64" r="11"/><path d="M-8,-53 L16,-53 L20,0 L-12,0 Z"/>'
                    '<circle cx="30" cy="-36" r="8"/><path d="M22,-28 L38,-28 L40,0 L20,0 Z"/></g>')
        else:
            fam += (f'<g transform="translate({x},{y})" fill="#5a2a6a"><circle cx="-14" cy="-66" r="11"/><path d="M-26,-55 L-2,-55 L2,0 L-30,0 Z"/>'
                    '<circle cx="18" cy="-40" r="8"/><path d="M10,-32 L26,-32 L28,0 L8,0 Z"/></g>')
    band = ("" if wide else f'<defs><linearGradient id="{p}-band" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a7a" stop-opacity="0"/>'
            f'<stop offset=".3" stop-color="#2a2a7a" stop-opacity=".84"/><stop offset=".8" stop-color="#2a2a7a" stop-opacity=".8"/><stop offset="1" stop-color="#2a2a7a" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="-600" y="80" width="2280" height="1200" fill="url(#{p}-band)"/>')
    mid = city + bloom + (fam if wide else "") + band
    near = ('<path d="M-600,1520 Q100,1440 640,1480 Q1100,1520 1700,1470 L1700,2600 L-600,2600 Z" fill="#e0906a"/>'
            '<path d="M-600,1520 Q100,1440 640,1480 Q1100,1520 1700,1470" fill="none" stroke="#ffd8a0" stroke-width="12" opacity=".9"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#b86a6a" stroke="#3a2416" stroke-width="5"/>'
                      for x, y, r in ((100, 1980, 40), (960, 1900, 34)))
            + _gourd_vine(820, 1880, 1.1, 1.0))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def worm(p, o):
    """A small pale worm with a dark head, for the gourd close-up. Feet at (0,0); move it along the stem."""
    body = "".join(f'<circle cx="{-i * 16}" cy="{-14 - 5 * math.sin(i * 1.3):.0f}" r="{15 - i * .6:.1f}" fill="#f2e0b0" stroke="#4a2c1a" stroke-width="4"/>' for i in range(7, -1, -1))
    head = '<circle cx="10" cy="-16" r="15" fill="#b86a3a" stroke="#4a2c1a" stroke-width="4"/><circle cx="16" cy="-20" r="3" fill="#1d120b"/>'
    return f'<g id="{p}"><g id="{p}-up">{body}{head}</g></g>'


def withered_leaf(p, o):
    """A dry brown gourd leaf for Jonah's hand in the last close-up."""
    return (f'<g id="{p}"><g id="{p}-up" transform="rotate(-20)"><path d="M0,0 C-50,-18 -60,-80 0,-110 C60,-80 50,-18 0,0 Z" fill="#a07c3c" stroke="#4a2c1a" stroke-width="5"/>'
            f'<path d="M0,-4 L0,-96 M0,-40 L-20,-58 M0,-40 L20,-58" stroke="#5a3a1a" stroke-width="4" fill="none"/></g></g>')


def register():
    import scenes, props
    scenes.SCENES.setdefault("jonah_hill", lambda p: _hill(p, 0.0))
    scenes.SCENES.setdefault("jonah_hill_bare", lambda p: _hill(p, 1.0, hot=True))
    scenes.SCENES.setdefault("jonah_hill_night", lambda p: _hill(p, 0.0, night=True))
    scenes.SCENES.setdefault("jonah_hill_dawn", lambda p: _hill(p, 0.0, dawn=True))
    scenes.SCENES.setdefault("gourd_green", lambda p: gourd_close(p, 0.0))
    scenes.SCENES.setdefault("gourd_dawn", lambda p: gourd_close(p, 0.0, dawn=True))
    scenes.SCENES.setdefault("gourd_dry", lambda p: gourd_close(p, 1.0))
    scenes.SCENES.setdefault("heaven_light", heaven_light)
    scenes.SCENES.setdefault("nineveh_day", nineveh_day)
    scenes.SCENES.setdefault("nineveh_dusk", nineveh_dusk)
    scenes.SCENES.setdefault("nineveh_close", lambda p: nineveh_dusk(p, False))
    props.PROPS.setdefault("worm", worm)
    props.PROPS.setdefault("withered_leaf", withered_leaf)
