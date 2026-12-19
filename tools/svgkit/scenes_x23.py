"""Scenes and props for x23 "Where Be All His Miracles" (Judges 6:11-24). Loaded automatically by explainer.register().

v2 palette: the bright house style of the kids' scenes (scenes.valley / meadow): clear blue sky, white clouds,
green hills, golden wheat, warm sandstone. Use `mood: midday` (or golden for the ending) so the characters
are lit to match. Inside the winepress the walls are warm sandstone with a blue-sky opening, never navy.
"""
import scenes as _sc

INK = "#4a2c1a"


def _grad(p, name, stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{p}-{name}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def _glow(p, name, color, op=.9):
    return (f'<defs><radialGradient id="{p}-{name}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset=".45" stop-color="{color}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')


def _oak(x, y, s):
    """A broad old oak with a wide green crown (the angel sits under it)."""
    lobes = ((-260, -520, 200), (-60, -600, 230), (180, -540, 210), (330, -430, 160), (-380, -400, 150),
             (-170, -390, 190), (80, -400, 200), (260, -330, 150))
    crown = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4fa83c" stroke="{INK}" stroke-width="6"/>' for cx, cy, r in lobes)
    hi = "".join(f'<circle cx="{cx - r * .25:.0f}" cy="{cy - r * .28:.0f}" r="{r * .58:.0f}" fill="#6cc152"/>' for cx, cy, r in lobes)
    dots = "".join(f'<circle cx="{cx - r * .45:.0f}" cy="{cy - r * .45:.0f}" r="{r * .16:.0f}" fill="#9ee07a"/>' for cx, cy, r in lobes)
    trunk = "M-70,0 Q-60,-160 -40,-300 Q-120,-380 -200,-400 L-180,-420 Q-90,-400 -20,-340 Q0,-420 -30,-480 L0,-490 Q30,-420 20,-330 Q100,-400 190,-420 L200,-400 Q110,-370 50,-300 Q70,-160 80,0 Z"
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="{trunk}" fill="#8a5a2b" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-46,-20 Q-40,-150 -26,-290" fill="none" stroke="#b07a44" stroke-width="10" stroke-linecap="round"/>'
            f'{crown}{hi}{dots}</g>')


def _wheatfield(y, x0=-600, x1=1700, step=34, h=40, c="#f2c14e", c2="#e0a63a"):
    return "".join(f'<path d="M{x},{y + (x % 3) * 6} q-4,-{h * .6:.0f} {(x % 5) - 2},-{h + (x % 4) * 6}" fill="none" stroke="{c if (x // step) % 2 else c2}" '
                   f'stroke-width="7" stroke-linecap="round"/>' for x in range(x0, x1, step))


def _flowers(spots):
    return "".join(f'<g><path d="M{x},{y} q-6,-26 -16,-34 M{x},{y} q0,-30 2,-42 M{x},{y} q8,-24 18,-30" fill="none" stroke="#4f9d3a" stroke-width="6" stroke-linecap="round"/>'
                   f'<circle cx="{x + 18}" cy="{y - 32}" r="8" fill="{c}"/></g>' for x, y, c in spots)


def _ophrah(p, mode="day", pit=True):
    """Ophrah, Gideon's farm: blue sky, clouds, green hills with golden wheat, the great oak at the left,
    the winepress pit (sandstone) in the right foreground. mode: day | raid (Midianite tents and dust on the hills) | gold."""
    top, bot = {"day": ("#5fb8f0", "#e8f6ff"), "raid": ("#6ab0e0", "#ffe0b0"), "gold": ("#f6b26b", "#ffe7b0")}[mode]
    far = (_sc._defs(p) + _sc._sky(p, top, bot)
           + f'<circle cx="840" cy="430" r="240" fill="url(#{p}-sun)"/><circle cx="840" cy="430" r="64" fill="#fffbe6"/>'
           + _sc._clouds(p, [(180, 320, 130), (620, 230, 100), (1000, 360, 110)])
           + _sc._hills("#9fd08a", 1180, 120))
    mid = (_sc._hills("#7cc35e", 1350, 50, 2)
           + '<path d="M300,1290 Q700,1240 1700,1300 L1700,1420 L300,1420 Z" fill="#f2cf6a"/>' + _wheatfield(1330, 320, 1700, 30, 34))
    if mode == "raid":     # the enemy: striped Midianite tents, camels' dust, trampled wheat
        mid += "".join(f'<ellipse cx="{x}" cy="1250" rx="{r}" ry="{r * .4:.0f}" fill="#f0d8a8" opacity=".85"/>' for x, r in ((520, 170), (860, 200), (1180, 150)))
        mid += "".join(f'<g transform="translate({x},1330) scale({k})"><path d="M-80,0 L0,-120 L80,0 Z" fill="{c}" stroke="{INK}" stroke-width="6"/>'
                       f'<path d="M-40,0 L0,-120 L40,0" fill="none" stroke="#fff3d8" stroke-width="10"/><path d="M0,-120 l0,-30 l26,10 l-26,10" fill="#ffd34d" stroke="{INK}" stroke-width="4"/></g>'
                       for x, c, k in ((470, "#d0504a", 1.0), (640, "#e8a040", .85), (820, "#8a5ab0", 1.1), (1000, "#d0504a", .9), (1160, "#e8a040", 1.0)))
    near = ('<path d="M-600,1450 Q-100,1410 400,1450 Q800,1480 1700,1440 L1700,2600 L-600,2600 Z" fill="#8fd16a"/>'
            '<path d="M-600,1620 Q200,1580 700,1630 Q1100,1660 1700,1610 L1700,2600 L-600,2600 Z" fill="#7cc35e" opacity=".7"/>'
            + _oak(200, 1470, 1.0)
            + ("" if pit else _wheatfield(1500, 420, 1700, 40, 46))
            # the winepress pit: a sandstone basin in the right foreground (back rim; the front wall is the prop press_wall)
            + ('<ellipse cx="720" cy="1720" rx="430" ry="120" fill="#c98a52" stroke="#4a2c1a" stroke-width="7"/>'
               '<ellipse cx="720" cy="1712" rx="396" ry="96" fill="#9a6238"/>'
               '<path d="M300,1700 Q720,1570 1140,1700" fill="none" stroke="#e8b878" stroke-width="40" stroke-linecap="round"/>'
               '<path d="M330,1690 Q720,1586 1110,1690" fill="none" stroke="#ffe0a8" stroke-width="8" stroke-linecap="round"/>' if pit else "")
            + _flowers([(40, 1600, "#ff7aa2"), (430, 1880, "#ffd34d"), (960, 1960, "#b48cff"), (120, 1980, "#ff9f4a")]))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def _press_inside(p, lit=False):
    """Inside the rock-cut winepress: warm sandstone walls, a big opening to a blue sky with a cloud at upper left,
    a hidden heap of wheat on the floor. lit=True: a bright sunbeam pours down through the opening."""
    wall, wall2, joint = "#e0a868", "#f0c488", "#b87a44"
    op = "M-200,-300 L760,-300 Q720,300 520,640 Q300,900 -200,860 Z"
    far = (_sc._defs(p) + _sc._sky(p, "#5fb8f0", "#bfe6ff")
           + _sc._clouds(p, [(120, 260, 120), (480, 120, 90)])
           + f'<path d="M760,-300 Q720,300 520,640 Q300,900 -200,860 L-200,2600 L1700,2600 L1700,-300 Z" fill="{wall}" stroke="{INK}" stroke-width="8"/>'
           + "".join(f'<path d="M{-200 + (r % 2) * 90 + k * 260},{980 + r * 170} q110,-18 220,0" fill="none" stroke="{joint}" stroke-width="7" stroke-linecap="round"/>'
                     for r in range(4) for k in range(6))
           + "".join(f'<path d="M{760 + (r % 2) * 90 + k * 200},{120 + r * 170} q80,-14 160,0" fill="none" stroke="{joint}" stroke-width="7" stroke-linecap="round"/>'
                     for r in range(5) for k in range(2))
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .55:.0f}" fill="{wall2}"/>' for x, y, w in ((900, 520, 160), (1000, 900, 120), (120, 1150, 140), (840, 1300, 110)))
           + '<path d="M760,-300 Q720,300 520,640 Q300,900 -200,860" fill="none" stroke="#fff0c8" stroke-width="16" stroke-linecap="round"/>'
           + '<path d="M640,40 l40,-60 M700,80 l50,-40 M1000,260 q60,40 30,110" fill="none" stroke="#4fa83c" stroke-width="10" stroke-linecap="round"/>')
    if lit:
        far += (f'<defs>{_grad(p, "beam", [(0, "#fffbe0"), (1, "#ffe7a0")], 1, 1)}</defs>'
                f'<path d="M80,150 L520,60 L1300,1900 L300,2100 Z" fill="url(#{p}-beam)" opacity=".5"/>'
                f'<path d="M200,140 L420,100 L1000,1800 L640,1880 Z" fill="#fffdf0" opacity=".45"/>')
    near = ('<path d="M-600,1500 Q540,1440 1700,1500 L1700,2600 L-600,2600 Z" fill="#d49a5c" stroke="#4a2c1a" stroke-width="7"/>'
            + "".join(f'<path d="M{x},{1540 + (i % 3) * 120} l120,0" stroke="{joint}" stroke-width="6" stroke-linecap="round"/>' for i, x in enumerate(range(-160, 1200, 170)))
            + ('<path d="M260,1470 L880,1490 L1200,2400 L-40,2400 Z" fill="#fff4c8" opacity=".35"/>' if lit else ""))
    return [("far", .55, far), ("near", 1.0, near)]


def oak_close(p):
    """Behind the angel's close-up: green oak leaves against a bright blue sky, sun-dapple, nothing hard behind the head."""
    far = (_sc._defs(p) + _sc._sky(p, "#5fb8f0", "#e8f6ff")
           + _sc._clouds(p, [(820, 520, 120)])
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="6"/>'
                     for x, y, r, c in ((-80, 140, 300, "#4fa83c"), (300, -60, 280, "#62b54a"), (760, -80, 300, "#4fa83c"), (1150, 160, 300, "#62b54a"),
                                        (-160, 600, 220, "#62b54a"), (1240, 640, 220, "#4fa83c")))
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9ee07a"/>' for x, y, r in ((-20, 60, 60), (360, -120, 50), (700, -150, 60), (1100, 80, 56), (-120, 520, 40), (1200, 560, 44)))
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-bok)"/>' for x, y, r in ((160, 420, 60), (900, 330, 70), (1000, 820, 50), (80, 900, 46))))
    near = ('<path d="M-600,1500 Q540,1460 1700,1500 L1700,2600 L-600,2600 Z" fill="#8fd16a"/>'
            + _flowers([(120, 1640, "#ff7aa2"), (900, 1600, "#ffd34d")]))
    return [("far", .5, far), ("near", 1.0, near)]


def verse_bg(p):
    """Bright sunrise over the hills behind the verse card (deep blue top so white text reads)."""
    far = (_sc._defs(p) + f'<defs>{_grad(p, "vsky", [(0, "#2a6fc0"), (.45, "#5fb8f0"), (.75, "#ffd9a0"), (1, "#ffb870")])}</defs>'
           + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-vsky)"/>'
           + _glow(p, "vs", "#fff1a8", .95) + f'<circle cx="540" cy="1420" r="560" fill="url(#{p}-vs)"/>'
           + '<circle cx="540" cy="1420" r="110" fill="#fffbe6"/>'
           + _sc._hills("#7cc35e", 1460, 70, 1)
           + '<path d="M-600,1560 Q0,1520 540,1560 Q1100,1600 1700,1550 L1700,2600 L-600,2600 Z" fill="#4fa83c"/>')
    return [("far", .4, far)]


def press_wall(p, o=None):
    """The front wall of the winepress (rounded sandstone blocks), keel at y=0, ~1040 wide, 330 tall.
    List it AFTER gideon in `chars` so he is hidden behind it from the chest down."""
    st, st2, rim = "#d69a5a", "#e8b878", "#fff0c8"
    stones = ""
    for r, (y, n, h) in enumerate(((-330, 6, 120), (-215, 7, 115), (-105, 6, 110))):
        w = 1040 / n
        for k in range(n):
            x = -520 + k * w + (r % 2) * w * .3
            stones += (f'<rect x="{x:.0f}" y="{y}" width="{w - 10:.0f}" height="{h}" rx="34" fill="{st if (k + r) % 2 else st2}" stroke="{INK}" stroke-width="7"/>'
                       f'<path d="M{x + 18:.0f},{y + 22} q{(w - 46) / 2:.0f},-10 {w - 46:.0f},0" fill="none" stroke="#ffe0a8" stroke-width="6" stroke-linecap="round"/>')
    body = (f'<clipPath id="{p}-wc"><path d="M-520,0 L-520,-300 Q0,-350 520,-300 L520,0 Z"/></clipPath>'
            f'<g clip-path="url(#{p}-wc)">{stones}</g>'
            f'<path d="M-520,-300 Q0,-350 520,-300" fill="none" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-510,-300 Q-200,-338 120,-330" fill="none" stroke="{rim}" stroke-width="10" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x},-340 q-8,-50 6,-96 M{x + 20},-338 q10,-44 -2,-84" stroke="#4f9d3a" stroke-width="6" fill="none" stroke-linecap="round"/>'
                      f'<circle cx="{x + 4}" cy="-440" r="9" fill="{c}"/>' for x, c in ((-380, "#ff7aa2"), (300, "#ffd34d"), (420, "#b48cff"))))
    return f'<g id="{p}"><g id="{p}-up">{body}</g></g>'


def wheat(p, o=None):
    """Hidden wheat: two bound golden sheaves on a heap of threshed grain, a wooden threshing rod, keel y=0."""
    def sheaf(x, rot):
        st = ""
        for d in (-64, -48, -32, -16, 0, 16, 32, 48, 64):
            ex, ey = d, -300 - abs(d) * .3
            st += f'<path d="M0,0 Q{d * .4:.0f},-160 {ex:.0f},{ey:.0f}" fill="none" stroke="#d8a838" stroke-width="5" stroke-linecap="round"/>'
            st += (f'<g transform="translate({ex:.0f},{ey:.0f}) rotate({d * .35:.0f})">'
                   + "".join(f'<ellipse cx="{sx}" cy="{-8 - k * 11}" rx="6" ry="9" fill="#ffd04a" stroke="#b07a20" stroke-width="2"/>' for k in range(4) for sx in (-5, 5))
                   + '<path d="M-6,-44 l-6,-26 M0,-50 l0,-30 M6,-44 l6,-26" stroke="#f0c050" stroke-width="2.5" stroke-linecap="round"/></g>')
        return (f'<g transform="translate({x},0) rotate({rot})">{st}'
                f'<rect x="-40" y="-150" width="80" height="24" rx="10" fill="#b0743c" stroke="{INK}" stroke-width="5"/></g>')
    heap = ('<path d="M-280,0 Q-200,-70 -40,-92 Q120,-100 230,-56 Q290,-24 290,0 Z" fill="#f2b840" stroke="#4a2c1a" stroke-width="6"/>'
            '<path d="M-200,-50 Q-60,-88 120,-80" fill="none" stroke="#fff0a0" stroke-width="10" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x},{y} l8,-3" stroke="#c08a28" stroke-width="3" stroke-linecap="round"/>' for x, y in ((-180 + (i * 53) % 420, -12 - (i * 29) % 60) for i in range(26))))
    body = (heap + sheaf(-110, -14) + sheaf(110, 16)
            + f'<path d="M-330,-20 L250,-150" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M-330,-20 L250,-150" stroke="#c0844a" stroke-width="12" stroke-linecap="round"/>')
    return f'<g id="{p}"><g id="{p}-up">{body}</g></g>'


def offering(p, o=None):
    """The rock with Gideon's offering (Judges 6:19-21): a big grey-blue boulder, meat on it, two round flat cakes,
    a pot of broth beside. o.burnt=1: only scorch marks remain (after the fire). keel y=0, ~520 wide."""
    burnt = bool((o or {}).get("burnt"))
    rock = ('<path d="M-260,0 Q-280,-150 -170,-230 Q-40,-290 120,-260 Q250,-220 270,-110 Q285,-40 260,0 Z" fill="#9aa8c0" stroke="#4a2c1a" stroke-width="8"/>'
            '<path d="M-200,-170 Q-80,-250 90,-236" fill="none" stroke="#d6e0f0" stroke-width="14" stroke-linecap="round"/>'
            '<path d="M-120,-60 q40,-20 90,0 M80,-120 q30,-10 60,8" fill="none" stroke="#6a7894" stroke-width="7" stroke-linecap="round"/>')
    if burnt:
        top = '<ellipse cx="0" cy="-262" rx="150" ry="26" fill="#3a3040" opacity=".7"/><ellipse cx="-20" cy="-266" rx="80" ry="14" fill="#1e1820" opacity=".6"/>'
    else:
        top = ('<path d="M-130,-262 Q-120,-320 -40,-318 Q30,-322 50,-270 Z" fill="#c8584a" stroke="#4a2c1a" stroke-width="6"/>'
               '<path d="M-110,-290 q40,-14 90,-4" fill="none" stroke="#f4b0a0" stroke-width="6" stroke-linecap="round"/>'
               '<ellipse cx="110" cy="-272" rx="62" ry="18" fill="#f2d49a" stroke="#4a2c1a" stroke-width="5"/>'
               '<ellipse cx="110" cy="-290" rx="58" ry="16" fill="#f8e0b0" stroke="#4a2c1a" stroke-width="5"/>')
    pot = ('<path d="M290,0 Q270,-70 300,-100 L380,-100 Q410,-70 390,0 Z" fill="#c8743c" stroke="#4a2c1a" stroke-width="6"/>'
           '<ellipse cx="340" cy="-100" rx="44" ry="12" fill="#8a4a24" stroke="#4a2c1a" stroke-width="5"/>')
    return f'<g id="{p}"><g id="{p}-up">{rock}{top}{pot}</g></g>'


def altar(p, o=None):
    """Jehovahshalom: a stacked-stone altar (Judges 6:24), keel y=0, ~420 wide, with a little flame on top."""
    st, n_ = "", 0
    for r, (y, n) in enumerate(((-90, 4), (-175, 3), (-255, 2))):
        w = 400 / (4 if r == 0 else 3.4 if r == 1 else 2.6)
        x0 = -w * n / 2
        for k in range(n):
            st += (f'<g id="{p}-pl{n_}"><rect x="{x0 + k * w:.0f}" y="{y}" width="{w - 8:.0f}" height="88" rx="28" fill="{"#c8ccd8" if (k + r) % 2 else "#aab4c8"}" stroke="{INK}" stroke-width="6"/>'
                   f'<path d="M{x0 + k * w + 16:.0f},{y + 20} q{(w - 40) / 2:.0f},-10 {w - 40:.0f},0" fill="none" stroke="#eef2fa" stroke-width="6" stroke-linecap="round"/></g>')
            n_ += 1
    flame = ('<path d="M-60,-260 Q-70,-330 -20,-380 Q-10,-330 10,-350 Q40,-400 30,-440 Q100,-370 70,-300 Q60,-270 60,-260 Z" fill="#ff8a2a" stroke="#4a2c1a" stroke-width="5"/>'
             '<path d="M-30,-262 Q-30,-310 0,-330 Q10,-300 30,-320 Q50,-290 36,-262 Z" fill="#ffd34d"/>')
    return f'<g id="{p}"><g id="{p}-up">{st}<g id="{p}-pl9">{flame}</g></g></g>'


def register():
    import scenes, props
    scenes.SCENES.setdefault("ophrah", lambda p: _ophrah(p, "day"))
    scenes.SCENES.setdefault("ophrah_raid", lambda p: _ophrah(p, "raid", False))
    scenes.SCENES.setdefault("ophrah_gold", lambda p: _ophrah(p, "gold"))
    scenes.SCENES.setdefault("field", lambda p: _ophrah(p, "day", False))
    scenes.SCENES.setdefault("field_gold", lambda p: _ophrah(p, "gold", False))
    scenes.SCENES.setdefault("press_inside", lambda p: _press_inside(p, False))
    scenes.SCENES.setdefault("press_lit", lambda p: _press_inside(p, True))
    scenes.SCENES.setdefault("oak_close", oak_close)
    scenes.SCENES.setdefault("verse_bg", verse_bg)
    props.PROPS.setdefault("press_wall", lambda p, o=None: press_wall(p, o))
    props.PROPS.setdefault("wheat", lambda p, o=None: wheat(p, o))
    props.PROPS.setdefault("offering", lambda p, o=None: offering(p, o))
    props.PROPS.setdefault("altar", lambda p, o=None: altar(p, o))
