"""Scenes and props for x22 "Lord, Dost Thou Not Care" (Luke 10:38-42). Loaded automatically by explainer.register().

Martha's kitchen in Bethany at dusk: amber lamplight inside, blue-violet dusk in the window (warm/cool complement).
`kitchen` is the opening light; `kitchen_warm` is the payoff light (brighter, warmer, the cool spill gone).
Props: pot, dishes (the pile = the metaphor), table (a low front table to hide legs when someone sits),
glow (Jesus's warm-white glow layer: put it in `chars` before jesus), hand_martha / hand_jesus (insert close-up).
"""

INK = "#4a2a1c"


def _g(p, gid, stops, x2="0", y2="1"):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{a}{chr(34)}" if a is not None else ""}/>' for o, c, a in stops)
    return f'<linearGradient id="{p}-{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def _r(p, gid, stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<radialGradient id="{p}-{gid}">{s}</radialGradient>'


def _jar(x, y, w, h, c):
    return (f'<path d="M{x - w / 2},{y} Q{x - w * .62},{y - h * .55} {x - w * .3},{y - h * .9} L{x - w * .22},{y - h} L{x + w * .22},{y - h} '
            f'L{x + w * .3},{y - h * .9} Q{x + w * .62},{y - h * .55} {x + w / 2},{y} Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - w * .3},{y - h * .7} Q{x - w * .36},{y - h * .4} {x - w * .26},{y - h * .15}" stroke="#fff2d0" stroke-width="6" fill="none" opacity=".45" stroke-linecap="round"/>')


def _bowl(x, y, w, c):
    return (f'<path d="M{x - w / 2},{y - w * .18} Q{x},{y + w * .22} {x + w / 2},{y - w * .18} Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y - w * .18}" rx="{w / 2}" ry="{w * .07}" fill="#f3dcb0" stroke="{INK}" stroke-width="4"/>')


def _pile(cx, base, s=1.0):
    """The pile of dishes and pots (the metaphor): stacked bowls, plates, jugs and a pot, leaning."""
    out = []
    for i, (dx, w, c) in enumerate([(-90, 170, "#c8744a"), (60, 190, "#b8653e"), (-20, 150, "#d88a56"), (110, 120, "#c27848"), (-120, 110, "#a85a36")]):
        out.append(_bowl(cx + dx * s, base - i * 46 * s, w * s, c))
    out += [_jar(cx - 210 * s, base + 10, 90 * s, 170 * s, "#b4643e"), _jar(cx + 220 * s, base + 10, 80 * s, 140 * s, "#8a6a8e")]
    for k in range(5):   # leaning plate stack
        out.append(f'<ellipse cx="{cx + 40 * s + k * 6}" cy="{base - 215 * s - k * 16 * s}" rx="{110 * s}" ry="{22 * s}" fill="#e8c890" stroke="{INK}" stroke-width="5"/>')
    out.append(f'<path d="M{cx - 60 * s},{base - 330 * s} q-30,-60 10,-110" stroke="#fff" stroke-width="10" fill="none" opacity=".25" stroke-linecap="round"/>')
    return "".join(out)


def kitchen(p, warm=False):
    """Martha's kitchen in Bethany, dusk. warm=True: the payoff light (lamp bloom up, wall brighter, cool spill gone)."""
    import scenes as S
    wall = ([(0, "#e9a866", None), (.5, "#c98a72", None), (1, "#7e6a9a", None)] if not warm
            else [(0, "#ffd08a", None), (.5, "#f2ae6c", None), (1, "#d88a58", None)])
    sky = [(0, "#1f2058", None), (.35, "#3c3a86", None), (.7, "#8a5fa8", None), (.9, "#e08aa0", None), (1, "#ffb87a", None)]
    defs = (S._defs(p) + "<defs>" + _g(p, "wall", wall, x2="1", y2="0") + _g(p, "win", sky)
            + _r(p, "lamp", [(0, "#fff6d8", .95), (.25, "#ffd98a", .6 if not warm else .8), (1, "#ffb060", 0)])
            + _r(p, "cool", [(0, "#7f8fe0", .35), (1, "#7f8fe0", 0)])
            + _g(p, "floor", [(0, "#b8764a", None), (.6, "#9a5e3e", None), (1, "#7a4a34", None)] if not warm
                 else [(0, "#e0a06a", None), (.6, "#c8864e", None), (1, "#a8683e", None)]) + "</defs>")
    far = (defs + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-wall)"/>'
           + "".join(f'<path d="M-600,{y} Q540,{y - 14} 1700,{y}" fill="none" stroke="#a85a3a" stroke-width="8" opacity=".18"/>' for y in range(160, 1300, 170))
           # beams
           + "".join(f'<rect x="-600" y="{y}" width="2280" height="46" fill="#6e4228" stroke="{INK}" stroke-width="6"/>' for y in (40,))
           # window: dusk sky, far hills, first star, frame
           + f'<rect x="620" y="300" width="340" height="500" rx="170" fill="url(#{p}-win)"/>'
           + '<path d="M620,700 Q700,650 790,680 Q880,640 960,690 L960,800 L620,800 Z" fill="#2c4a6e"/>'
           + '<path d="M620,745 Q760,715 960,750 L960,800 L620,800 Z" fill="#1f3550"/>'
           + '<circle cx="860" cy="420" r="7" fill="#fff6d0"/><circle cx="720" cy="470" r="4" fill="#fff6d0" opacity=".8"/>'
           + f'<rect x="620" y="300" width="340" height="500" rx="170" fill="none" stroke="#5a3420" stroke-width="16"/>'
           + '<path d="M790,300 L790,800 M620,560 L960,560" stroke="#5a3420" stroke-width="10"/>'
           + f'<rect x="596" y="796" width="388" height="34" rx="8" fill="#8a5434" stroke="{INK}" stroke-width="6"/>'
           + ('' if warm else f'<ellipse cx="760" cy="1050" rx="420" ry="380" fill="url(#{p}-cool)"/>')
           # lamp niche with oil lamp and bloom
           + f'<path d="M110,760 L110,600 Q200,500 290,600 L290,760 Z" fill="#7a4428" stroke="{INK}" stroke-width="6"/>'
           + f'<path d="M150,740 Q200,700 250,740 Q240,760 200,762 Q160,760 150,740 Z" fill="#c8844a" stroke="{INK}" stroke-width="5"/>'
           + '<path d="M245,736 q22,-6 30,-20" stroke="#c8844a" stroke-width="10" fill="none" stroke-linecap="round"/>'
           + '<path d="M276,716 q-10,-26 4,-52 q14,26 -4,52 Z" fill="#ffd25a"/><path d="M277,712 q-5,-14 2,-28 q7,14 -2,28 Z" fill="#fff8d8"/>'
           + f'<circle cx="278" cy="690" r="{230 if not warm else 360}" fill="url(#{p}-lamp)"/>'
           # shelf with jars
           + f'<rect x="-40" y="420" width="420" height="26" fill="#7a4a2c" stroke="{INK}" stroke-width="6"/>'
           + _jar(40, 420, 70, 110, "#b8683e") + _jar(140, 420, 56, 80, "#8a6a8e") + _jar(240, 420, 80, 130, "#c88850")
           # hanging herbs
           + "".join(f'<path d="M{x},86 L{x},{150 + (x % 3) * 20}" stroke="#5a3a22" stroke-width="4"/><ellipse cx="{x}" cy="{170 + (x % 3) * 20}" rx="16" ry="34" fill="#6f8a4a" stroke="{INK}" stroke-width="4"/>'
                     for x in (420, 470, 520, 1010, 1060)))
    mid = (f'<rect x="560" y="1180" width="700" height="60" fill="#8a5434" stroke="{INK}" stroke-width="7"/>'
           f'<rect x="580" y="1240" width="660" height="260" fill="#a86a44" stroke="{INK}" stroke-width="7"/>'
           + "".join(f'<path d="M{x},1260 L{x},1480" stroke="#8a5434" stroke-width="5"/>' for x in range(640, 1240, 90))
           + _pile(780, 1180, 0.95)
           + f'<circle cx="780" cy="1000" r="260" fill="url(#{p}-lamp)" opacity="{.25 if not warm else .5}"/>')
    near = (f'<path d="M-600,1460 L1700,1460 L1700,2600 L-600,2600 Z" fill="url(#{p}-floor)"/>'
            + "".join(f'<path d="M-600,{y} Q540,{y + 10} 1700,{y}" stroke="#6e3e28" stroke-width="5" fill="none" opacity=".35"/>' for y in (1560, 1700, 1880, 2100))
            + '<ellipse cx="380" cy="1900" rx="330" ry="70" fill="#8a3a3a" stroke="#4a2a1c" stroke-width="6" opacity=".9"/>'
            '<ellipse cx="380" cy="1900" rx="270" ry="50" fill="none" stroke="#e0b04a" stroke-width="7" opacity=".7"/>'
            + (f'<rect x="-600" y="-600" width="2280" height="3120" fill="#ffcf8a" opacity=".10" style="mix-blend-mode:screen"/>' if warm else ''))
    return [("far", .4, far), ("mid", .7, mid), ("near", 1.0, near)]


def counter(p, warm=False):
    """Close detail of the worktop: flour, a lamp glow, the window light; for pot, dishes and hand inserts."""
    import scenes as S
    top = [(0, "#d08a54", None), (1, "#a8643e", None)] if not warm else [(0, "#f6c07a", None), (1, "#d89458", None)]
    far = (S._defs(p) + "<defs>" + _g(p, "bg", [(0, "#3c3a86", None), (.45, "#a86a7a", None), (1, "#e0965a", None)] if not warm
                                      else [(0, "#d88a5a", None), (.5, "#f6b46e", None), (1, "#ffd896", None)])
           + _g(p, "top", top) + _r(p, "lamp", [(0, "#fff4d0", .9), (.3, "#ffd27a", .5), (1, "#ffb060", 0)]) + "</defs>"
           + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bg)"/>'
           + f'<circle cx="{200 if not warm else 540}" cy="700" r="{420 if not warm else 700}" fill="url(#{p}-lamp)"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe2a8" opacity=".25"/>' for x, y, r in ((160, 520, 60), (880, 380, 40), (700, 620, 30))))
    near = (f'<path d="M-600,1080 L1700,1080 L1700,2600 L-600,2600 Z" fill="url(#{p}-top)"/>'
            f'<path d="M-600,1080 L1700,1080" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<path d="M-600,{y} Q540,{y + 8} 1700,{y}" stroke="#8a4e30" stroke-width="5" fill="none" opacity=".4"/>' for y in (1260, 1500, 1800, 2150))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .4:.0f}" fill="#fff6e6" opacity=".55"/>' for x, y, r in ((260, 1420, 90), (420, 1520, 50), (780, 1460, 70), (640, 1600, 40))))
    return [("far", .4, far), ("near", 1.0, near)]


def pot(p, o=None):
    """A clay cooking pot with two handles and a lid line, base at y=0, about 420 wide."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="0" rx="190" ry="34" fill="#000" opacity=".18"/>'
            f'<path d="M-200,-250 Q-230,-90 -150,-14 Q0,20 150,-14 Q230,-90 200,-250 Z" fill="#b8643a" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-160,-200 Q-180,-110 -120,-50" stroke="#e8a070" stroke-width="16" fill="none" opacity=".55" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-250" rx="205" ry="44" fill="#8a4426" stroke="{INK}" stroke-width="9"/>'
            f'<ellipse cx="0" cy="-246" rx="170" ry="30" fill="#5a2a18"/>'
            f'<path d="M-200,-200 q-70,-10 -64,40 q8,30 50,22" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M-200,-200 q-70,-10 -64,40 q8,30 50,22" fill="none" stroke="#b8643a" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M200,-200 q70,-10 64,40 q-8,30 -50,22" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M200,-200 q70,-10 64,40 q-8,30 -50,22" fill="none" stroke="#b8643a" stroke-width="12" stroke-linecap="round"/>'
            '<path d="M-120,-150 Q0,-130 120,-150" stroke="#8a4426" stroke-width="6" fill="none"/>'
            '<path d="M-60,-120 l4,8 M30,-100 l-5,7 M90,-140 l3,7" stroke="#fff" stroke-width="6" opacity=".6" stroke-linecap="round"/>'
            '</g></g>')


def dishes(p, o=None):
    """The pile of dishes and pots on its own (the metaphor), base at y=0."""
    return f'<g id="{p}"><g id="{p}-up">{_pile(0, 0, 1.6)}</g></g>'


def table(p, o=None):
    """A low wooden table seen from the front (draw it after a puppet to hide the legs: sitting behind it). Top at y=-260."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="-330" y="-290" width="660" height="50" rx="10" fill="#8a5434" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-300" y="-240" width="600" height="240" fill="#a86a44" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<path d="M{x},-230 L{x},-10" stroke="#8a5434" stroke-width="5"/>' for x in range(-240, 300, 80))
            + _bowl(-180, -290, 120, "#c8744a") + _bowl(170, -290, 100, "#d88a56")
            + '</g></g>')


def glow(p, o=None):
    """Jesus's warm-white glow layer: a soft radial light centred on his head (base at feet, y=0; head about -440)."""
    o = o or {}
    r = float(o.get("r", 400))
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-gl"><stop offset="0" stop-color="#fffaf0" stop-opacity=".95"/>'
            f'<stop offset=".4" stop-color="#fff0c8" stop-opacity=".55"/><stop offset="1" stop-color="#ffe0a0" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-400" rx="{r}" ry="{r * 1.35:.0f}" fill="url(#{p}-gl)"/></g></g>')


def _sleeve(c):
    return c


def hand_martha(p, o=None):
    """Martha's hand resting palm-down, dusted with flour, saffron sleeve from the left; wrist at x=-300, fingers to the right. Base y=0."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-700,-150 L-260,-140 Q-230,-70 -260,0 L-700,10 Z" fill="#e4a83a" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M-300,-150 L-250,-150 Q-220,-70 -250,4 L-300,4 Z" fill="#c88a28" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-250,-120 Q-100,-150 60,-120 Q180,-110 220,-80 Q240,-60 210,-48 Q120,-52 60,-50 Q150,-36 180,-16 Q190,4 160,8 Q60,0 -20,-6 Q-140,4 -250,-10 Z" '
            f'fill="#e8b48a" stroke="{INK}" stroke-width="8"/>'
            '<path d="M60,-90 Q120,-96 180,-80 M40,-70 Q100,-70 150,-56" stroke="#c8865e" stroke-width="5" fill="none"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffaf0" opacity=".8"/>' for x, y, r in
                      ((-180, -90, 7), (-120, -60, 5), (-60, -100, 6), (0, -80, 4), (90, -70, 6), (140, -40, 4), (-200, -40, 5), (-30, -40, 7)))
            + '</g></g>')


def hand_jesus(p, o=None):
    """Jesus's hand from the right, palm-down, cream sleeve with a terracotta edge, to lay over Martha's. Base y=0."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="-40" cy="-130" rx="300" ry="160" fill="#fff4d8" opacity=".35"/>'
            f'<path d="M700,-260 L250,-230 Q220,-150 250,-70 L700,-60 Z" fill="#f4ead6" stroke="{INK}" stroke-width="9"/>'
            f'<path d="M290,-236 L250,-232 Q222,-150 250,-72 L290,-72" fill="none" stroke="#b8543a" stroke-width="12"/>'
            f'<path d="M250,-210 Q100,-240 -60,-200 Q-180,-180 -230,-140 Q-250,-118 -220,-108 Q-120,-120 -60,-118 Q-160,-96 -190,-70 Q-196,-50 -168,-46 Q-60,-62 20,-70 Q140,-60 250,-80 Z" '
            f'fill="#dfb08a" stroke="{INK}" stroke-width="8"/>'
            '<path d="M-60,-176 Q-130,-170 -190,-140 M-40,-150 Q-100,-140 -150,-118" stroke="#b8865e" stroke-width="5" fill="none"/>'
            '</g></g>')


def kitchen_day(p):
    """v2: Martha's kitchen by day, bright and colourful: cream and teal walls, a blue-sky window on green hills, a striped rug."""
    import scenes as S
    defs = (S._defs(p) + "<defs>" + _g(p, "wall", [(0, "#fff1d6", None), (.6, "#ffe2b8", None), (1, "#f6cf9c", None)])
            + _g(p, "win", [(0, "#4aa8f0", None), (.6, "#8fd0ff", None), (1, "#d8f0ff", None)])
            + _r(p, "sun", [(0, "#fffbe0", .95), (.4, "#fff0a0", .5), (1, "#fff0a0", 0)])
            + _g(p, "floor", [(0, "#e8945a", None), (.6, "#d87e48", None), (1, "#c06a3c", None)]) + "</defs>")
    far = (defs + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-wall)"/>'
           + f'<rect x="-600" y="1000" width="2280" height="460" fill="#3fb0a8" stroke="{INK}" stroke-width="6"/>'
           + f'<rect x="-600" y="990" width="2280" height="22" fill="#f2c14e" stroke="{INK}" stroke-width="5"/>'
           + "".join(f'<path d="M{x},1040 l30,30 l-30,30 l-30,-30 Z" fill="#ffe08a" opacity=".55"/>' for x in range(-560, 1700, 140))
           + "".join(f'<rect x="-600" y="{y}" width="2280" height="46" fill="#a0643a" stroke="{INK}" stroke-width="6"/>' for y in (40,))
           + f'<rect x="620" y="300" width="340" height="500" rx="170" fill="url(#{p}-win)"/>'
           + f'<circle cx="880" cy="420" r="150" fill="url(#{p}-sun)"/><circle cx="880" cy="420" r="40" fill="#fff6b0"/>'
           + '<path d="M620,690 Q700,640 790,670 Q880,630 960,680 L960,800 L620,800 Z" fill="#7cc65a"/>'
           + '<path d="M620,740 Q760,710 960,745 L960,800 L620,800 Z" fill="#4fa64a"/>'
           + '<ellipse cx="700" cy="400" rx="44" ry="16" fill="#fff" opacity=".9"/><ellipse cx="730" cy="390" rx="30" ry="16" fill="#fff" opacity=".9"/>'
           + f'<rect x="620" y="300" width="340" height="500" rx="170" fill="none" stroke="#2f7f9a" stroke-width="16"/>'
           + '<path d="M790,300 L790,800 M620,560 L960,560" stroke="#2f7f9a" stroke-width="10"/>'
           + f'<rect x="596" y="796" width="388" height="34" rx="8" fill="#2f7f9a" stroke="{INK}" stroke-width="6"/>'
           + "".join(f'<circle cx="{x}" cy="770" r="{r}" fill="{c}" stroke="{INK}" stroke-width="4"/>' for x, r, c in ((660, 22, "#ff6f61"), (700, 18, "#ffd166"), (930, 20, "#ff8fb1")))
           + f'<path d="M640,796 q20,-60 40,0 M900,796 q20,-50 40,0" fill="#5fb85a" stroke="{INK}" stroke-width="4"/>'
           + f'<rect x="-40" y="420" width="420" height="26" fill="#a0643a" stroke="{INK}" stroke-width="6"/>'
           + _jar(40, 420, 70, 110, "#e0784a") + _jar(140, 420, 56, 80, "#5aa0d8") + _jar(240, 420, 80, 130, "#f2b84e")
           + "".join(f'<path d="M{x},86 L{x},{150 + (x % 3) * 20}" stroke="#5a3a22" stroke-width="4"/><ellipse cx="{x}" cy="{170 + (x % 3) * 20}" rx="16" ry="34" fill="#6fbf5a" stroke="{INK}" stroke-width="4"/>'
                     for x in (420, 470, 520, 1010, 1060)))
    mid = (f'<rect x="560" y="1180" width="700" height="60" fill="#b8784a" stroke="{INK}" stroke-width="7"/>'
           f'<rect x="580" y="1240" width="660" height="260" fill="#d0905a" stroke="{INK}" stroke-width="7"/>'
           + "".join(f'<path d="M{x},1260 L{x},1480" stroke="#b8784a" stroke-width="5"/>' for x in range(640, 1240, 90))
           + _pile(780, 1180, 0.95))
    near = (f'<path d="M-600,1460 L1700,1460 L1700,2600 L-600,2600 Z" fill="url(#{p}-floor)"/>'
            + "".join(f'<path d="M-600,{y} Q540,{y + 10} 1700,{y}" stroke="#a85a34" stroke-width="5" fill="none" opacity=".35"/>' for y in (1560, 1700, 1880, 2100))
            + '<ellipse cx="380" cy="1900" rx="330" ry="70" fill="#2f9fb0" stroke="#24506a" stroke-width="6"/>'
            '<ellipse cx="380" cy="1900" rx="270" ry="52" fill="none" stroke="#ffd166" stroke-width="9"/>'
            '<ellipse cx="380" cy="1900" rx="200" ry="36" fill="none" stroke="#ff6f61" stroke-width="8"/>')
    return [("far", .4, far), ("mid", .7, mid), ("near", 1.0, near)]


def counter_day(p):
    """v2: worktop close-up by day: a teal tiled wall, sunlight, the window's blue."""
    import scenes as S
    far = (S._defs(p) + "<defs>" + _g(p, "bg", [(0, "#8fd0ff", None), (.5, "#bfe6ff", None), (1, "#fff1d6", None)])
           + _g(p, "top", [(0, "#f0b070", None), (1, "#d8904e", None)]) + _r(p, "sun", [(0, "#fffbe0", .9), (.4, "#fff0a0", .4), (1, "#fff0a0", 0)]) + "</defs>"
           + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bg)"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="150" height="150" fill="{"#3fb0a8" if (x // 150 + y // 150) % 2 else "#5cc4b8"}" stroke="#2a7f7a" stroke-width="4"/>'
                     for x in range(-600, 1700, 150) for y in range(600, 1100, 150))
           + f'<circle cx="820" cy="300" r="520" fill="url(#{p}-sun)"/>')
    near = (f'<path d="M-600,1080 L1700,1080 L1700,2600 L-600,2600 Z" fill="url(#{p}-top)"/>'
            f'<path d="M-600,1080 L1700,1080" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<path d="M-600,{y} Q540,{y + 8} 1700,{y}" stroke="#b8703e" stroke-width="5" fill="none" opacity=".4"/>' for y in (1260, 1500, 1800, 2150))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .4:.0f}" fill="#fff6e6" opacity=".6"/>' for x, y, r in ((260, 1420, 90), (420, 1520, 50), (780, 1460, 70))))
    return [("far", .4, far), ("near", 1.0, near)]


_ICONS = {
    "bread": '<svg viewBox="-100 -100 200 200"><ellipse cx="0" cy="30" rx="86" ry="40" fill="#d8904e" stroke="#1a1020" stroke-width="9"/>'
             '<ellipse cx="0" cy="8" rx="70" ry="34" fill="#f0b46a" stroke="#1a1020" stroke-width="9"/>'
             '<path d="M-36,0 q10,-14 20,0 M-6,-4 q10,-14 20,0 M24,0 q10,-14 20,0" stroke="#a8602e" stroke-width="7" fill="none" stroke-linecap="round"/></svg>',
    "water": '<svg viewBox="-100 -100 200 200"><path d="M-50,80 Q-80,20 -46,-30 L-30,-60 L30,-60 L46,-30 Q80,20 50,80 Z" fill="#e0784a" stroke="#1a1020" stroke-width="9" stroke-linejoin="round"/>'
             '<rect x="-36" y="-74" width="72" height="18" rx="6" fill="#c8643a" stroke="#1a1020" stroke-width="7"/>'
             '<path d="M0,-96 q-16,22 0,30 q16,-8 0,-30 Z" fill="#5ab8ff" stroke="#1a1020" stroke-width="6"/>'
             '<path d="M-40,10 Q0,30 40,10" stroke="#5ab8ff" stroke-width="12" fill="none" stroke-linecap="round"/></svg>',
    "dishes": '<svg viewBox="-100 -100 200 200">' + "".join(
              f'<ellipse cx="{dx}" cy="{60 - i * 26}" rx="{78 - i * 6}" ry="18" fill="{c}" stroke="#1a1020" stroke-width="8"/>'
              for i, (dx, c) in enumerate(((0, "#f3dcb0"), (8, "#e8c890"), (-6, "#f3dcb0"), (10, "#e8c890"), (-4, "#f3dcb0"), (6, "#e8c890")))) + '</svg>',
    "heart": '<svg viewBox="-100 -100 200 200"><path d="M0,78 C-90,20 -96,-40 -54,-64 C-26,-80 -6,-60 0,-40 C6,-60 26,-80 54,-64 C96,-40 90,20 0,78 Z" '
             'fill="#ff5a6e" stroke="#1a1020" stroke-width="10" stroke-linejoin="round"/>'
             '<path d="M-52,-40 Q-60,-14 -40,8" stroke="#ffc0c8" stroke-width="12" fill="none" stroke-linecap="round"/></svg>',
}


def register():
    import props, scenes, explainer
    for k, v in _ICONS.items():
        explainer.ICONS.setdefault(k, v)
    scenes.SCENES.setdefault("kitchen", kitchen)
    scenes.SCENES.setdefault("kitchen_warm", lambda p: kitchen(p, True))
    scenes.SCENES.setdefault("counter", counter)
    scenes.SCENES.setdefault("counter_warm", lambda p: counter(p, True))
    scenes.SCENES.setdefault("kitchen_day", kitchen_day)
    scenes.SCENES.setdefault("counter_day", counter_day)
    for k, f in (("pot", pot), ("dishes", dishes), ("table", table), ("glow", glow), ("hand_martha", hand_martha), ("hand_jesus", hand_jesus)):
        props.PROPS.setdefault(k, f)
