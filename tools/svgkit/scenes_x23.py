"""Scenes and props for x23 "Where Be All His Miracles" (Judges 6:11-14). Loaded automatically by explainer.register().

Palette: warm amber key light against teal / blue-violet shadow. Skies are 4-stop gradients that ignore the shot mood,
so `mood:` only sets the light on the characters. The `_gold` variants are warmer and brighter (the payoff).
"""

INK = "#3a2a3e"


def _grad(p, name, stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{p}-{name}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def _sky(p, stops):
    return f'<defs>{_grad(p, "sky4", stops)}</defs><rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky4)"/>'


def _glow(p, name, color, op=.9):
    return (f'<defs><radialGradient id="{p}-{name}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset=".45" stop-color="{color}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')


def _oak(x, y, s, leaf, leaf2, trunk, rim):
    """A broad old oak: thick trunk, wide crown of overlapping lobes, a warm rim on the sun side (left)."""
    lobes = ((-260, -520, 200), (-60, -600, 230), (180, -540, 210), (330, -430, 160), (-380, -400, 150),
             (-170, -390, 190), (80, -400, 200), (260, -330, 150))
    crown = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{leaf}" stroke="{INK}" stroke-width="6"/>' for cx, cy, r in lobes)
    hi = "".join(f'<circle cx="{cx - r * .25:.0f}" cy="{cy - r * .25:.0f}" r="{r * .6:.0f}" fill="{leaf2}" opacity=".75"/>' for cx, cy, r in lobes)
    rimc = "".join(f'<path d="M{cx - r * .95:.0f},{cy + r * .1:.0f} A{r},{r} 0 0 1 {cx - r * .1:.0f},{cy - r * .97:.0f}" fill="none" stroke="{rim}" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
                   for cx, cy, r in lobes[:5])
    trunk_d = "M-70,0 Q-60,-160 -40,-300 Q-120,-380 -200,-400 L-180,-420 Q-90,-400 -20,-340 Q0,-420 -30,-480 L0,-490 Q30,-420 20,-330 Q100,-400 190,-420 L200,-400 Q110,-370 50,-300 Q70,-160 80,0 Z"
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="{trunk_d}" fill="{trunk}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-50,-20 Q-44,-150 -28,-290" fill="none" stroke="{rim}" stroke-width="8" opacity=".7"/>'
            f'{crown}{hi}{rimc}</g>')


def _ophrah(p, gold=False):
    """Ophrah, Gideon's farm: rolling hills, a great oak on a rise at the left (the angel sits under it), the winepress
    pit in the right foreground (its front wall is the prop `press_wall`, so it draws in front of Gideon)."""
    if gold:
        sky = [(0, "#5aa0d8"), (.4, "#9cc6e8"), (.72, "#ffd9a0"), (1, "#ffb870")]
        hill_far, hill_mid, ground, ground2 = "#8fa6c8", "#c7a870", "#e8c27a", "#d8a860"
        leaf, leaf2, trunk, rim = "#5f8a4a", "#8fb860", "#7a5634", "#ffe39a"
        sun = ("#fff4c8", 1.0)
    else:
        sky = [(0, "#2f5a8e"), (.38, "#5a82b8"), (.7, "#b89ccc"), (1, "#ffb88a")]
        hill_far, hill_mid, ground, ground2 = "#5e70a2", "#7a7ca8", "#9a8aa6", "#86789a"
        leaf, leaf2, trunk, rim = "#3f6e70", "#5f8e7a", "#5a4048", "#ffc27a"
        sun = ("#ffcf8a", .8)
    far = (_sky(p, sky) + _glow(p, "sun", sun[0], sun[1])
           + f'<circle cx="170" cy="1060" r="520" fill="url(#{p}-sun)"/>'
           + f'<path d="M-600,1160 Q-200,1040 200,1110 Q560,1170 900,1060 Q1200,980 1700,1100 L1700,2600 L-600,2600 Z" fill="{hill_far}"/>')
    mid = (f'<path d="M-600,1300 Q-100,1170 330,1230 Q700,1290 1000,1250 Q1300,1220 1700,1290 L1700,2600 L-600,2600 Z" fill="{hill_mid}"/>'
           + "".join(f'<path d="M{x},1262 l0,-26 M{x + 14},1262 l0,-20 M{x - 12},1262 l0,-18" stroke="{"#e8c870" if gold else "#9a8a6a"}" stroke-width="5" stroke-linecap="round"/>'
                     for x in range(560, 1080, 46)))
    near = (f'<path d="M-600,1520 Q-100,1330 380,1400 Q760,1460 1100,1470 L1700,1480 L1700,2600 L-600,2600 Z" fill="{ground}"/>'
            + f'<path d="M-600,1520 Q-100,1330 380,1400" fill="none" stroke="{rim}" stroke-width="10" opacity=".55"/>'
            + _glow(p, "pool", "#ffcf7a", .85 if gold else .7)
            + f'<ellipse cx="250" cy="1400" rx="420" ry="200" fill="url(#{p}-pool)"/>'
            + _oak(230, 1420, 1.0, leaf, leaf2, trunk, rim)
            # the winepress pit: a dark rock-cut basin in the right foreground (back rim visible)
            + f'<ellipse cx="720" cy="1720" rx="430" ry="120" fill="{"#6a5a6e" if gold else "#2c2e52"}" stroke="{INK}" stroke-width="7"/>'
            + f'<ellipse cx="720" cy="1700" rx="400" ry="96" fill="{"#8a7484" if gold else "#3c3e66"}"/>'
            + f'<path d="M300,1700 Q720,1560 1140,1700" fill="none" stroke="{"#c8b8b0" if gold else "#7a7aa8"}" stroke-width="40" stroke-linecap="round"/>'
            + f'<path d="M300,1700 Q720,1560 1140,1700" fill="none" stroke="{rim}" stroke-width="8" opacity=".6"/>'
            + "".join(f'<path d="M{x},{y} q26,-14 52,0" fill="none" stroke="{ground2}" stroke-width="6" stroke-linecap="round"/>' for x, y in ((60, 1640), (260, 1820), (80, 2000))))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def _press_inside(p, lit=False, gold=False):
    """Inside the rock-cut winepress: curved stone walls in teal/violet shadow, the bright opening above-left
    (amber sky), a stone treading floor, sheaves of hidden wheat. lit=True: a wide warm shaft of light falls
    from the opening across the middle of the frame (where Gideon's face is in a close-up)."""
    wall, wall2, joint = ("#4d7894", "#6b96ac", "#355a74") if not gold else ("#b0887a", "#c8a492", "#8a6658")
    floor = "#6a7096" if not gold else "#c8a07e"
    op = "M-200,-300 L760,-300 Q720,300 520,640 Q300,900 -200,860 Z"
    far = (_sky(p, [(0, "#2a3456"), (.5, "#34426a"), (1, "#40507a")])
           + f'<defs>{_grad(p, "open", [(0, "#ffe4b0"), (.55, "#ffc080"), (1, "#f8a070")] if (lit or gold) else [(0, "#f2c49c"), (.55, "#d8987e"), (1, "#a87a8e")])}</defs>'
           + f'<path d="{op}" fill="url(#{p}-open)"/>'
           + _glow(p, "ob", "#fff4cc", .95)
           + f'<circle cx="260" cy="300" r="{620 if lit else 240}" fill="url(#{p}-ob)"/>'
           + f'<path d="M760,-300 Q720,300 520,640 Q300,900 -200,860 L-200,2600 L1700,2600 L1700,-300 Z" fill="{wall}" stroke="{INK}" stroke-width="8"/>'
           + "".join(f'<path d="M{-200 + (r % 2) * 90 + k * 260},{980 + r * 170} q110,-18 220,0" fill="none" stroke="{joint}" stroke-width="7" stroke-linecap="round"/>'
                     for r in range(4) for k in range(6))
           + "".join(f'<path d="M{760 + (r % 2) * 90 + k * 200},{120 + r * 170} q80,-14 160,0" fill="none" stroke="{joint}" stroke-width="7" stroke-linecap="round"/>'
                     for r in range(5) for k in range(2))
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .55:.0f}" fill="{wall2}" opacity=".7"/>' for x, y, w in ((900, 520, 160), (1000, 900, 120), (120, 1150, 140), (820, 1300, 110)))
           + f'<defs>{_grad(p, "wash", [(0, "#ffb070"), (.5, "#ffb070"), (1, "#5a4aa0")], 1, 0)}</defs>'
           + f'<rect x="-200" y="-300" width="1500" height="2900" fill="url(#{p}-wash)" opacity=".22"/>'
           + _glow(p, "bounce", "#ffc890", .6 if (lit or gold) else .3) + f'<circle cx="320" cy="900" r="520" fill="url(#{p}-bounce)"/>'
           + f'<path d="M760,-300 Q720,300 520,640 Q300,900 -200,860" fill="none" stroke="#ffd08a" stroke-width="16" stroke-linecap="round" opacity=".9"/>')
    if lit:
        far += (f'<defs>{_grad(p, "beam", [(0, "#fff2c8"), (1, "#ffd9a0")], 1, 1)}</defs>'
                f'<path d="M80,150 L520,60 L1300,1900 L300,2100 Z" fill="url(#{p}-beam)" opacity=".42"/>'
                f'<path d="M200,140 L420,100 L1000,1800 L640,1880 Z" fill="#fff8de" opacity=".35"/>')
    near = (f'<path d="M-600,1500 Q540,1440 1700,1500 L1700,2600 L-600,2600 Z" fill="{floor}" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M{x},{1520 + (i % 3) * 120} l120,0" stroke="{joint}" stroke-width="6" stroke-linecap="round"/>' for i, x in enumerate(range(-160, 1200, 170)))
            + (f'<path d="M260,1470 L880,1490 L1200,2400 L-40,2400 Z" fill="#ffe8b0" opacity=".28"/>' if lit else ""))
    return [("far", .55, far), ("near", 1.0, near)]


def oak_glow(p):
    """Behind the angel's close-up: the oak's canopy lit from behind, soft warm bokeh, nothing hard behind the head."""
    far = (_sky(p, [(0, "#3d6a8e"), (.35, "#7a9ab8"), (.7, "#ffd0a0"), (1, "#ffe6b8")])
           + _glow(p, "halo", "#fff2c8", 1.0) + f'<circle cx="540" cy="760" r="620" fill="url(#{p}-halo)"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="6"/>'
                     for x, y, r, c in ((-80, 140, 300, "#3f6a5c"), (300, -60, 280, "#4c7a62"), (760, -80, 300, "#3f6a5c"), (1150, 160, 300, "#4c7a62"),
                                        (-160, 560, 220, "#4c7a62"), (1220, 600, 240, "#3f6a5c")))
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe7a8" opacity=".45"/>' for x, y, r in ((140, 380, 30), (860, 330, 40), (980, 520, 24), (90, 760, 22), (720, 180, 26), (380, 240, 18)))
           + _oak(-40, 2300, 1.0, "#4c7a62", "#79a070", "#6a4a3a", "#ffe39a"))
    near = '<path d="M-600,1500 Q540,1460 1700,1500 L1700,2600 L-600,2600 Z" fill="#c8a070"/>'
    return [("far", .5, far), ("near", 1.0, near)]


def verse_bg(p):
    """A rich dusk behind the verse card (blue-violet above for white text, warm amber horizon below)."""
    far = (_sky(p, [(0, "#24386e"), (.35, "#4c4a8e"), (.62, "#a86a9a"), (.82, "#f29a72"), (1, "#ffc887")])
           + _glow(p, "vs", "#ffe0a0", .8) + f'<circle cx="540" cy="1480" r="620" fill="url(#{p}-vs)"/>'
           + '<path d="M-600,1520 Q-100,1420 380,1470 Q760,1520 1700,1470 L1700,2600 L-600,2600 Z" fill="#4a3a70"/>'
           + '<path d="M-600,1520 Q-100,1420 380,1470 Q760,1520 1700,1470" fill="none" stroke="#ffc887" stroke-width="8" opacity=".7"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6d8" opacity=".7"/>' for x, y, r in ((120, 160, 3), (300, 90, 2), (860, 140, 3), (980, 300, 2), (640, 60, 2), (200, 420, 2))))
    return [("far", .4, far)]


def press_wall(p, o=None):
    """The front wall of the winepress (rock-cut, rounded stones), keel at y=0, ~1000 wide, 330 tall.
    List it AFTER gideon in `chars` so he is hidden behind it from the chest down."""
    import props as _pr
    gold = bool((o or {}).get("gold"))
    st, st2, rim = ("#5a5f8e", "#6e74a2", "#ffc27a") if not gold else ("#b49a90", "#c8b0a4", "#ffe39a")
    stones = ""
    for r, (y, n, h) in enumerate(((-330, 6, 120), (-215, 7, 115), (-105, 6, 110))):
        w = 1040 / n
        for k in range(n):
            x = -520 + k * w + (r % 2) * w * .3
            stones += (f'<rect x="{x:.0f}" y="{y}" width="{w - 10:.0f}" height="{h}" rx="34" fill="{st if (k + r) % 2 else st2}" stroke="{INK}" stroke-width="7"/>')
    body = (f'<clipPath id="{p}-wc"><path d="M-520,0 L-520,-300 Q0,-350 520,-300 L520,0 Z"/></clipPath>'
            f'<g clip-path="url(#{p}-wc)">{stones}</g>'
            f'<path d="M-520,-300 Q0,-350 520,-300" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-510,-300 Q-200,-338 120,-330" fill="none" stroke="{rim}" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
            + "".join(f'<path d="M{x},-340 q-8,-50 6,-96 M{x + 20},-338 q10,-44 -2,-84" stroke="#e8c870" stroke-width="5" fill="none" stroke-linecap="round"/>'
                      f'<ellipse cx="{x - 2}" cy="-436" rx="9" ry="22" fill="#f0c860" stroke="{INK}" stroke-width="3"/>' for x in (-380, 300, 420)))
    return f'<g id="{p}"><g id="{p}-up">{body}</g></g>'


def wheat(p, o=None):
    """Hidden wheat: two bound sheaves leaning together on a heap of threshed grain, a wooden threshing rod, keel y=0."""
    def sheaf(x, rot):
        st = ""
        for d in (-64, -48, -32, -16, 0, 16, 32, 48, 64):
            ex, ey = d, -300 - abs(d) * .3
            st += f'<path d="M0,0 Q{d * .4:.0f},-160 {ex:.0f},{ey:.0f}" fill="none" stroke="#caa048" stroke-width="5" stroke-linecap="round"/>'
            st += (f'<g transform="translate({ex:.0f},{ey:.0f}) rotate({d * .35:.0f})">'
                   + "".join(f'<ellipse cx="{sx}" cy="{-8 - k * 11}" rx="6" ry="9" fill="#f2c95c" stroke="#9a7030" stroke-width="2"/>' for k in range(4) for sx in (-5, 5))
                   + f'<path d="M-6,-44 l-6,-26 M0,-50 l0,-30 M6,-44 l6,-26" stroke="#e8c070" stroke-width="2.5" stroke-linecap="round"/></g>')
        return (f'<g transform="translate({x},0) rotate({rot})">{st}'
                f'<rect x="-40" y="-150" width="80" height="24" rx="10" fill="#9a6a3c" stroke="{INK}" stroke-width="5"/></g>')
    heap = (f'<path d="M-280,0 Q-200,-70 -40,-92 Q120,-100 230,-56 Q290,-24 290,0 Z" fill="#d8a640" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-200,-50 Q-60,-88 120,-80" fill="none" stroke="#ffe08a" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
            + "".join(f'<path d="M{x},{y} l8,-3" stroke="#a87a28" stroke-width="3" stroke-linecap="round"/>' for x, y in ((-180 + (i * 53) % 420, -12 - (i * 29) % 60) for i in range(26))))
    body = (heap + sheaf(-110, -14) + sheaf(110, 16)
            + f'<path d="M-330,-20 L250,-150" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M-330,-20 L250,-150" stroke="#a8743e" stroke-width="12" stroke-linecap="round"/>')
    return f'<g id="{p}"><g id="{p}-up">{body}</g></g>'


def register():
    import scenes, props
    scenes.SCENES.setdefault("ophrah_dim", lambda p: _ophrah(p, False))
    scenes.SCENES.setdefault("ophrah_gold", lambda p: _ophrah(p, True))
    scenes.SCENES.setdefault("press_inside", lambda p: _press_inside(p, False))
    scenes.SCENES.setdefault("press_lit", lambda p: _press_inside(p, True))
    scenes.SCENES.setdefault("press_gold", lambda p: _press_inside(p, True, True))
    scenes.SCENES.setdefault("oak_glow", oak_glow)
    scenes.SCENES.setdefault("verse_bg", verse_bg)
    props.PROPS.setdefault("press_wall", lambda p, o=None: press_wall(p, o))
    props.PROPS.setdefault("wheat", lambda p, o=None: wheat(p, o))
