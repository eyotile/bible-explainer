"""Scenes and props for x25 "Doest Thou Well To Be Angry" (Jonah 4). Loaded automatically by explainer.register().

Palette: warm/cool complement. Noon = pale gold sky over hazy teal, ochre hill with teal shadows.
Dusk payoff = rose, violet and deep teal sky with stars, Nineveh's amber windows with soft bloom.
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
    return (_glow(p, "sunh", "#fff3c4", .85 if hot else .7)
            + f'<circle cx="{x}" cy="{y}" r="{r * (6.5 if hot else 5)}" fill="url(#{p}-sunh)"/>'
            + f'<circle cx="{x}" cy="{y}" r="{r * 1.6:.0f}" fill="#fff8dc" opacity=".55"/>'
            + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf2"/>')


def _city(x0, y0, s=1.0, lit=1.0, wall="#c9a27a", far=False, seed=1):
    """Nineveh, ancient: a long crenellated city wall, low flat-roofed mud-brick houses with small arched lit
    windows, a stepped ziggurat and gate towers, a few palms. lit = share of windows glowing (0..1)."""
    import random
    r = random.Random(seed)
    sw = 3 if far else 5
    win = "#ffcf6a" if lit > 0 else "#7a5a4a"
    out = [f'<g transform="translate({x0},{y0}) scale({s})">']
    # ziggurat behind the houses
    for k, (w, h) in enumerate(((420, 70), (330, 70), (240, 70), (150, 60))):
        y = -60 - 70 * k - 140
        out.append(f'<rect x="{560 - w / 2:.0f}" y="{y - h}" width="{w}" height="{h}" fill="{["#c89870", "#d4a47a", "#dcb088", "#e4bc94"][k]}" stroke="#4a2c1a" stroke-width="{sw}"/>')
    out.append(f'<rect x="530" y="-470" width="60" height="44" fill="#e8c49c" stroke="#4a2c1a" stroke-width="{sw}"/>')
    if lit > 0:
        out.append('<rect x="550" y="-458" width="20" height="26" rx="10" fill="#ffd77a"/>')
    # houses (two rows)
    for row, (base, hmin, hmax) in enumerate(((-60, 70, 140), (-30, 50, 100))):
        x = -20 + row * 40
        while x < 1160:
            w = r.choice((90, 110, 130, 160)); h = r.randint(hmin, hmax)
            c = r.choice((wall, "#d8b48a", "#c09070", "#e2c49a"))
            y = base - h
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#4a2c1a" stroke-width="{sw}"/>'
                       f'<rect x="{x - 6}" y="{y - 12}" width="{w + 12}" height="14" fill="#a87a58" stroke="#4a2c1a" stroke-width="{sw}"/>')
            for i in range(max(1, w // 70)):
                if r.random() < .85:
                    on = r.random() < lit
                    out.append(f'<rect x="{x + 18 + i * 60}" y="{y + 22}" width="22" height="30" rx="11" fill="{win if on else "#6a4a3a"}"/>')
            x += w + r.choice((4, 10, 18))
    # city wall with crenellations and a gate between two towers
    out.append(f'<rect x="-40" y="-40" width="1240" height="70" fill="{wall}" stroke="#4a2c1a" stroke-width="{sw + 1}"/>')
    for i in range(-30, 1200, 56):
        out.append(f'<rect x="{i}" y="-62" width="30" height="24" fill="{wall}" stroke="#4a2c1a" stroke-width="{sw}"/>')
    for tx in (480, 640):
        out.append(f'<rect x="{tx - 50}" y="-170" width="100" height="200" fill="#d4a47a" stroke="#4a2c1a" stroke-width="{sw + 1}"/>'
                   + "".join(f'<rect x="{tx - 50 + j * 36}" y="-192" width="26" height="24" fill="#d4a47a" stroke="#4a2c1a" stroke-width="{sw}"/>' for j in range(3)))
    out.append(f'<path d="M520,30 L520,-60 Q560,-110 600,-60 L600,30 Z" fill="{"#ffb84a" if lit > 0 else "#5a3a2a"}" stroke="#4a2c1a" stroke-width="{sw}"/>')
    for px in (60, 330, 860, 1100):   # palms
        out.append(f'<g transform="translate({px},-20)"><path d="M-6,0 Q-14,-90 0,-170 L10,-170 Q-2,-90 8,0 Z" fill="#7a5a3a" stroke="#4a2c1a" stroke-width="{sw}"/>'
                   + "".join(f'<path d="M4,-170 Q{dx * .5:.0f},{-200 + dy * .3:.0f} {dx},{-170 + dy}" fill="none" stroke="#3f6a3a" stroke-width="16" stroke-linecap="round"/>'
                             for dx, dy in ((-90, 30), (-70, 60), (90, 30), (70, 60), (-30, -30), (40, -24))) + '</g>')
    out.append('</g>')
    return "".join(out)


def _gourd_vine(x, y, s=1.0, wither=0.0):
    """Jonah's booth: two posts and a cross-beam with a gourd vine spread over it. wither 0 = green, 1 = brown and drooping."""
    lerp = lambda a, b: "#%02x%02x%02x" % tuple(round(int(a[i:i + 2], 16) * (1 - wither) + int(b[i:i + 2], 16) * wither) for i in (1, 3, 5))
    leaf, leaf2, vein = lerp("#5fa84a", "#9a7a3a"), lerp("#3f8a3a", "#7a5a2a"), lerp("#2f6a2a", "#5a3a1a")
    droop = wither * 40
    out = [f'<g transform="translate({x},{y}) scale({s})">']
    out.append('<rect x="-250" y="-420" width="26" height="420" fill="#8a6a44" stroke="#4a2c1a" stroke-width="6"/>'
               '<rect x="230" y="-420" width="26" height="420" fill="#8a6a44" stroke="#4a2c1a" stroke-width="6"/>'
               '<rect x="-290" y="-440" width="590" height="26" rx="8" fill="#9a7a50" stroke="#4a2c1a" stroke-width="6"/>')
    out.append(f'<path d="M-237,0 Q-270,-200 -237,-420 Q-100,-470 40,-430 Q180,-470 243,-420" fill="none" stroke="{vein}" stroke-width="9" stroke-linecap="round"/>')
    for i, (lx, ly, a) in enumerate([(-260, -440, -30), (-190, -470, -10), (-110, -480, 10), (-30, -470, -20), (50, -485, 15),
                                     (130, -470, -15), (210, -460, 20), (270, -430, 35), (-240, -330, -60), (-250, -200, -70),
                                     (-150, -430, 40), (100, -440, -40), (0, -440, 0), (180, -420, 50)]):
        aa = a + (60 if i % 2 else -60) * wither
        sc = 1 - .25 * wither
        out.append(f'<g transform="translate({lx},{ly + droop * (1 if ly < -400 else .4):.0f}) rotate({aa:.0f}) scale({sc:.2f})">'
                   f'<path d="M0,0 C-50,-20 -60,-80 0,-110 C60,-80 50,-20 0,0 Z" fill="{leaf if i % 3 else leaf2}" stroke="#4a2c1a" stroke-width="5"/>'
                   f'<path d="M0,-5 L0,-95" stroke="{vein}" stroke-width="4"/></g>')
    if wither < .5:   # two gourds hanging
        for gx in (-60, 150):
            out.append(f'<ellipse cx="{gx}" cy="-360" rx="34" ry="46" fill="#c8d870" stroke="#4a2c1a" stroke-width="5"/>'
                       f'<path d="M{gx},-406 l0,-24" stroke="#4a2c1a" stroke-width="5"/>')
    out.append('</g>')
    return "".join(out)


def _hill_noon(p, wither=0.0, hot=False):
    far = (_grad(p, "sky", [(0, "#8fc4d8"), (.35, "#bfe0d6"), (.62, "#ffe6b0"), (.82, "#ffcf8a"), (1, "#f7b878")])
           + _sun(p, 820, 330, 100 if not hot else 130, hot)
           + '<path d="M-600,1180 Q-200,1130 200,1170 Q600,1140 1000,1180 Q1300,1150 1700,1170 L1700,1500 L-600,1500 Z" fill="#9fc0b8" opacity=".9"/>'
           )
    mid = (_city(30, 1290, .42, lit=0, wall="#c9b49c", far=True, seed=4)
           + '<rect x="0" y="1060" width="560" height="240" fill="#cfe6de" opacity=".22"/>' +
           '<path d="M-600,1300 Q0,1250 500,1300 Q900,1340 1700,1290 L1700,1600 L-600,1600 Z" fill="#d9a86a"/>'
           '<path d="M-600,1330 Q300,1300 800,1340 L1700,1320 L1700,1600 L-600,1600 Z" fill="#7aa8a0" opacity=".35"/>')
    near = ('<path d="M-600,1520 Q100,1380 640,1430 Q1100,1470 1700,1560 L1700,2600 L-600,2600 Z" fill="#e8b878"/>'
            '<path d="M-600,1700 Q300,1620 900,1700 Q1300,1760 1700,1720 L1700,2600 L-600,2600 Z" fill="#d49a5e"/>'
            '<path d="M-600,1600 Q200,1560 700,1620" fill="none" stroke="#fff0c8" stroke-width="10" opacity=".5"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#b8865a" stroke="#4a2c1a" stroke-width="5"/>'
                      f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .15:.0f}" rx="{r * .45:.0f}" ry="{r * .18:.0f}" fill="#f6d8a0" opacity=".7"/>'
                      for x, y, r in ((90, 1980, 44), (980, 1900, 36), (760, 2160, 30)))
            + _gourd_vine(560, 1890, 1.3, wither)
            + ('<rect x="-600" y="-600" width="2280" height="3120" fill="#ffb060" opacity=".10"/>' if hot else ""))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def gourd_close(p, wither=0.0):
    """Close-up of the gourd vine against the hot sky (for the worm and the withering)."""
    far = (_grad(p, "sky", [(0, "#9ccbd6"), (.45, "#ffeac0"), (.8, "#ffd08a"), (1, "#f4b070")]) + _sun(p, 860, 300, 120, wither > .5))
    lerp = lambda a, b: "#%02x%02x%02x" % tuple(round(int(a[i:i + 2], 16) * (1 - wither) + int(b[i:i + 2], 16) * wither) for i in (1, 3, 5))
    leaf, leaf2, vein = lerp("#62ae4c", "#a07c3c"), lerp("#3f8a3a", "#7a5a2a"), lerp("#2f6a2a", "#5a3a1a")
    stem = f'<path d="M-200,1300 C100,1200 300,1050 540,1000 C780,950 980,1000 1300,900" fill="none" stroke="{vein}" stroke-width="34" stroke-linecap="round"/>'
    stem += f'<path d="M-200,1300 C100,1200 300,1050 540,1000 C780,950 980,1000 1300,900" fill="none" stroke="#4a2c1a" stroke-width="44" stroke-linecap="round" opacity=".25"/>'
    leaves = ""
    for i, (lx, ly, a, s) in enumerate([(120, 1180, -40, 2.2), (330, 1060, 20, 2.6), (760, 960, -25, 2.4), (980, 980, 30, 2.1), (40, 1280, 60, 1.8)]):
        aa = a + (70 if i % 2 else -70) * wither
        ss = s * (1 - .3 * wither)
        leaves += (f'<g transform="translate({lx},{ly + 60 * wither:.0f}) rotate({aa:.0f}) scale({ss:.2f})">'
                   f'<path d="M0,0 C-55,-20 -66,-88 0,-120 C66,-88 55,-20 0,0 Z" fill="{leaf if i % 2 else leaf2}" stroke="#4a2c1a" stroke-width="4"/>'
                   f'<path d="M0,-6 L0,-104 M0,-40 L-24,-62 M0,-40 L24,-62 M0,-70 L-18,-88 M0,-70 L18,-88" stroke="{vein}" stroke-width="3" fill="none"/></g>')
    if wither > .5:
        leaves += "".join(f'<path d="M{x},{y} q14,-20 30,-4 q-10,18 -30,4 z" fill="#8a6430" stroke="#4a2c1a" stroke-width="3"/>' for x, y in ((300, 1500), (620, 1640), (880, 1460)))
    near = '<g transform="translate(0,250)">' + stem + leaves + '</g>' + ('<rect x="-600" y="-600" width="2280" height="3120" fill="#ffa040" opacity=".12"/>' if wither > .5 else "")
    return [("far", .4, far), ("near", 1.0, near)]


def heaven_light(p):
    """God speaks: no figure, only warm light pouring down through a parted sky over the hill."""
    rays = ''.join(f'<path d="M0,0 L{1900 * math.cos(math.radians(a)):.0f},{1900 * math.sin(math.radians(a)):.0f} '
                   f'L{1900 * math.cos(math.radians(a + 6)):.0f},{1900 * math.sin(math.radians(a + 6)):.0f} Z" fill="#fff6d8" opacity=".42"/>'
                   for a in range(30, 160, 14))
    far = (_grad(p, "sky", [(0, "#4f8fb8"), (.22, "#8fc0cf"), (.45, "#f8c37a"), (.68, "#ffe9b8"), (1, "#f2c48a")])
           + _glow(p, "hg", "#fffbe8", 1) + '<circle cx="540" cy="160" r="900" fill="url(#' + p + '-hg)"/>'
           + f'<g id="{p}-rays" opacity="0" transform="translate(540,120)">{rays}</g>'
           + '<path d="M440,-200 L640,-200 L900,1700 L180,1700 Z" fill="#fffbe8" opacity=".35"/>'
           + '<path d="M-600,420 Q-200,340 200,420 Q400,460 300,520 Q-100,560 -600,520 Z" fill="#fff" opacity=".55"/>'
           + '<path d="M1700,380 Q1300,300 900,380 Q700,430 820,490 Q1200,540 1700,480 Z" fill="#fff" opacity=".55"/>')
    near = ('<path d="M-600,1600 Q200,1500 640,1560 Q1100,1620 1700,1580 L1700,2600 L-600,2600 Z" fill="#e0a86a"/>'
            '<path d="M-600,1600 Q200,1500 640,1560" fill="none" stroke="#fff2c8" stroke-width="14" opacity=".6"/>'
            + _gourd_vine(540, 1880, .75, 0.0))
    return [("far", .3, far), ("near", 1.0, near)]


def nineveh_dusk(p, wide=True):
    """The payoff: Nineveh at dusk, a great city of warm lamp-lit windows, families on the flat roofs, stars coming out."""
    far = (_grad(p, "sky", [(0, "#24365e"), (.28, "#5a4a8a"), (.5, "#b86a8a"), (.68, "#f29a78"), (.82, "#ffc88a"), (1, "#ffe0a8")])
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff4d0" opacity="{o}"/>' for x, y, r, o in
                     ((80, 160, 4, .9), (260, 90, 3, .8), (420, 240, 5, 1), (640, 120, 3, .8), (820, 220, 4, .9), (990, 80, 3, .7),
                      (150, 380, 3, .6), (720, 340, 3, .6), (930, 400, 2, .5), (520, 60, 2, .7)))
           + _glow(p, "dk", "#ffd8a0", .8) + '<circle cx="540" cy="1150" r="900" fill="url(#' + p + '-dk)"/>'
           + '<path d="M-600,1080 Q0,1040 600,1070 Q1100,1050 1700,1080 L1700,1300 L-600,1300 Z" fill="#7a5a8a"/>')
    s = 1.0 if wide else 1.5
    city = _city(-120 if wide else -380, 1260, s, lit=.85, wall="#d0a07a", seed=7)
    bloom = _glow(p, "win", "#ffc860", .55) + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-win)"/>' for x, y, r in ((120, 1150, 260), (460, 1120, 300), (820, 1160, 280), (1060, 1130, 220)))
    fam = ""
    for x, y, kind in ((90, 1068, "fam"), (420, 1028, "fam"), (700, 1112, "pair"), (960, 1058, "fam")):
        fx = x if wide else x * 1.0
        if kind == "fam":
            fam += (f'<g transform="translate({fx},{y})" fill="#3a2440">'
                    '<circle cx="-30" cy="-70" r="12"/><path d="M-44,-58 L-16,-58 L-12,0 L-48,0 Z"/>'
                    '<circle cx="4" cy="-64" r="11"/><path d="M-8,-53 L16,-53 L20,0 L-12,0 Z"/>'
                    '<circle cx="30" cy="-36" r="8"/><path d="M22,-28 L38,-28 L40,0 L20,0 Z"/></g>')
        else:
            fam += (f'<g transform="translate({fx},{y})" fill="#3a2440"><circle cx="-14" cy="-66" r="11"/><path d="M-26,-55 L-2,-55 L2,0 L-30,0 Z"/>'
                    '<circle cx="18" cy="-40" r="8"/><path d="M10,-32 L26,-32 L28,0 L8,0 Z"/></g>')
    band = ("" if wide else f'<defs><linearGradient id="{p}-band" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e1636" stop-opacity="0"/>'
            f'<stop offset=".3" stop-color="#1e1636" stop-opacity=".68"/><stop offset=".75" stop-color="#1e1636" stop-opacity=".6"/><stop offset="1" stop-color="#1e1636" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="-600" y="150" width="2280" height="900" fill="url(#{p}-band)"/>')
    mid = city + bloom + (fam if wide else "") + band
    near = ('<path d="M-600,1520 Q100,1440 640,1480 Q1100,1520 1700,1470 L1700,2600 L-600,2600 Z" fill="#8a5a6a"/>'
            '<path d="M-600,1520 Q100,1440 640,1480 Q1100,1520 1700,1470" fill="none" stroke="#ffb88a" stroke-width="12" opacity=".7"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="#6a4258" stroke="#3a2030" stroke-width="5"/>'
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
    scenes.SCENES.setdefault("jonah_hill", lambda p: _hill_noon(p, 0.0))
    scenes.SCENES.setdefault("jonah_hill_bare", lambda p: _hill_noon(p, 1.0, True))
    scenes.SCENES.setdefault("gourd_green", lambda p: gourd_close(p, 0.0))
    scenes.SCENES.setdefault("gourd_dry", lambda p: gourd_close(p, 1.0))
    scenes.SCENES.setdefault("heaven_light", heaven_light)
    scenes.SCENES.setdefault("nineveh_dusk", nineveh_dusk)
    scenes.SCENES.setdefault("nineveh_close", lambda p: nineveh_dusk(p, False))
    props.PROPS.setdefault("worm", worm)
    props.PROPS.setdefault("withered_leaf", withered_leaf)
