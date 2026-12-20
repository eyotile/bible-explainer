"""x28 "The Look" (Luke 22:54-62), a wordless moment. Loaded automatically by explainer.register().

Scenes: courtyard_fire (the high priest's courtyard at night, a fire pit in the middle), gallery_night (a torch-lit
colonnade where Jesus is led past), fire_bokeh (soft firelight bokeh behind a close-up), gate_night (outside the gate,
cool moonlight with the warm gate behind), gate_night_card (the same, darker at the top for the verse card).
Props: girl_sil (the servant girl as a rim-lit silhouette, points with arm B), guard_sil (a guard silhouette with a
spear; rope=1 draws the binding rope toward x=-side), glow (a soft radial light, blend=screen for bloom), tear,
verse_card (the KJV card text). Moods: firelight, bluenight.
Palette: warm orange firelight against deep blue-violet night (complementary), never flat or crushed black.
"""
import math
import random

INK = "#1c1430"


def _sky(p, top, bot, mid=None):
    st = (f'<stop offset="0" stop-color="{top}"/>' + (f'<stop offset=".55" stop-color="{mid}"/>' if mid else "")
          + f'<stop offset="1" stop-color="{bot}"/>')
    return (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky)"/>')


def _stars(n, seed, y0=-400, y1=900):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.randint(-500, 1580), r.randint(y0, y1)
        rad = r.choice((1.5, 2, 2.5, 3, 3.5))
        out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#fff4dc" opacity="{r.choice((.35, .55, .8))}"/>')
    return "".join(out)


def _rad(p, gid, col, op=1.0, mid=.35):
    return (f'<radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="{mid}" stop-color="{col}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')


def _arch(x, y, w, h, fill, lit=None):
    """A stone arch opening (dark or lit inside)."""
    inner = lit or fill
    return (f'<path d="M{x - w / 2},{y} L{x - w / 2},{y - h + w / 2} A{w / 2},{w / 2} 0 0 1 {x + w / 2},{y - h + w / 2} L{x + w / 2},{y} Z" fill="{inner}"/>')


def courtyard_fire(p, pit=540):
    """The high priest's courtyard by night: violet stone walls with arches and lit windows, stars, warm paving
    around a stone fire pit at (540, 1600). Put fire fx at x~510..575, y~1590."""
    defs = ('<defs>' + _rad(p, "warm", "#ff9a3c", .9) + _rad(p, "warm2", "#ffb85a", .55, .5) + _rad(p, "win", "#ffc46a", 1, .3)
            + f'<linearGradient id="{p}-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2660"/><stop offset="1" stop-color="#4a3672"/></linearGradient>'
            + f'<linearGradient id="{p}-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b3a6e"/><stop offset="1" stop-color="#2c2550"/></linearGradient>'
            + '</defs>')
    far = (defs + _sky(p, "#0f1440", "#33306e", "#1d2156") + _stars(70, 28, -500, 640)
           + '<circle cx="860" cy="250" r="160" fill="#cfd8ff" opacity=".07"/><circle cx="860" cy="250" r="54" fill="#eef0ff" opacity=".85"/>'
           # the far wall of the house, with a lit upper room (the trial) and windows
           + f'<path d="M-600,1450 L-600,760 L120,760 L120,690 L520,690 L520,760 L1700,760 L1700,1450 Z" fill="url(#{p}-wall)"/>'
           + "".join(_arch(x, 1180, 120, 300, "#1a1640", None) for x in (-200, 760, 960, 1160))
           + _arch(320, 1000, 150, 230, "#ffb25a")                                   # lit doorway of the hall above
           + f'<circle cx="320" cy="900" r="260" fill="url(#{p}-win)" opacity=".55"/>'
           + "".join(f'<rect x="{x}" y="860" width="46" height="70" rx="20" fill="#ffc46a" opacity=".9"/>' for x in (620, 1000))
           + "".join(f'<circle cx="{x + 23}" cy="895" r="90" fill="url(#{p}-win)" opacity=".4"/>' for x in (620, 1000))
           + '<path d="M120,1000 L520,1000 L520,1020 L120,1020 Z" fill="#231d4c"/>')
    mid = (  # nearer pillars of the colonnade, warm-lit on the fire side
        "".join(f'<g><rect x="{x - 34}" y="820" width="68" height="640" fill="#3a2e66"/><rect x="{x + (8 if x < 540 else -34)}" y="820" width="26" height="640" fill="#d9884a" opacity=".55"/>'
                f'<rect x="{x - 50}" y="800" width="100" height="34" fill="#2e2558"/></g>' for x in (-40, 1120))
        + '<path d="M-600,1430 L1700,1430 L1700,1470 L-600,1470 Z" fill="#2a2252"/>')
    near = (f'<path d="M-600,1450 L1700,1450 L1700,2600 L-600,2600 Z" fill="url(#{p}-floor)"/>'
            + "".join(f'<path d="M{-600 + k * 150 + (r % 2) * 75},{1450 + r * 90} l150,0" stroke="#22193f" stroke-width="5" opacity=".55"/>'
                      for r in range(1, 12) for k in range(16))
            + "".join(f'<path d="M{x},{1450 + r * 90} l0,90" stroke="#22193f" stroke-width="5" opacity=".45"/>'
                      for r in range(0, 11) for x in range(-560 + (r % 2) * 75, 1700, 150))
            + f'<ellipse cx="{pit}" cy="1610" rx="1000" ry="560" fill="url(#{p}-warm)" opacity=".75"/>'      # firelight pool
            + f'<ellipse cx="{pit}" cy="1420" rx="900" ry="700" fill="url(#{p}-warm2)" opacity=".55"/>'
            # the fire pit: ring of stones and glowing coals
            + f'<ellipse cx="{pit}" cy="1625" rx="190" ry="46" fill="#2a1424"/>'
            + f'<ellipse cx="{pit}" cy="1615" rx="150" ry="30" fill="#ff7a2f"/><ellipse cx="{pit}" cy="1612" rx="100" ry="18" fill="#ffd27a"/>'
            + "".join(f'<ellipse cx="{pit + 175 * math.cos(a)}" cy="{1625 + 42 * math.sin(a)}" rx="34" ry="20" fill="{"#6a4a6a" if math.sin(a) < 0 else "#a8664a"}" stroke="{INK}" stroke-width="4"/>'
                      for a in [k * math.pi / 6 for k in range(12)])
            + f'<path d="M{pit - 90},1620 L{pit + 80},1590 M{pit - 70},1595 L{pit + 90},1625" stroke="#3a2016" stroke-width="14" stroke-linecap="round"/>')
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def gallery_night(p):
    """A torch-lit colonnade across the courtyard at night: deep blue-violet, warm torches on the pillars,
    a walkway at y~1500 for the procession."""
    defs = ('<defs>' + _rad(p, "torch", "#ffae4a", 1, .25) + _rad(p, "cool", "#7f8fff", .5, .4)
            + f'<linearGradient id="{p}-stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3070"/><stop offset="1" stop-color="#55407e"/></linearGradient>'
            + '</defs>')
    far = (defs + _sky(p, "#0e1240", "#3a2f72", "#1c2058") + _stars(80, 61, -500, 760)
           + f'<ellipse cx="540" cy="760" rx="700" ry="380" fill="url(#{p}-cool)" opacity=".35"/>'
           + '<path d="M-600,1520 L-600,900 L1700,900 L1700,1520 Z" fill="#282258"/>'
           + "".join(_arch(x, 1480, 170, 520, "#17143c") for x in range(-300, 1500, 260)))
    pil = "".join(f'<g><rect x="{x - 42}" y="640" width="84" height="900" fill="url(#{p}-stone)"/>'
                  f'<rect x="{x - 60}" y="610" width="120" height="44" fill="#2c2560"/>'
                  f'<rect x="{x - 42}" y="640" width="20" height="900" fill="#e0904e" opacity=".35"/>'
                  f'<circle cx="{x}" cy="930" r="240" fill="url(#{p}-torch)" opacity=".8"/>'
                  f'<path d="M{x - 8},940 L{x + 8},940 L{x + 4},1010 L{x - 4},1010 Z" fill="#3a2016"/>'
                  f'<path d="M{x},940 C{x - 26},930 {x - 22},890 {x},860 C{x + 4},890 {x + 24},905 {x},940 Z" fill="#ffd27a"/></g>'
                  for x in (-160, 300, 780, 1240))
    mid = pil + '<path d="M-600,600 L1700,600 L1700,650 L-600,650 Z" fill="#231d50"/>'
    near = ('<path d="M-600,1500 L1700,1500 L1700,2600 L-600,2600 Z" fill="#3e3270"/>'
            '<path d="M-600,1500 L1700,1500 L1700,1530 L-600,1530 Z" fill="#6a4f86"/>'
            + "".join(f'<path d="M{x},1530 l-40,1070" stroke="#2c2458" stroke-width="5" opacity=".6"/>' for x in range(-560, 1700, 170))
            + f'<ellipse cx="540" cy="1480" rx="900" ry="260" fill="url(#{p}-torch)" opacity=".35"/>')
    return [("far", .35, far), ("mid", .7, mid), ("near", 1.0, near)]


def fire_bokeh(p):
    """Behind a close-up: night out of focus. Warm fire bokeh low left, cool violet dark top right."""
    r = random.Random(9)
    defs = ('<defs>' + _rad(p, "bw", "#ffb45a", 1, .55) + _rad(p, "bc", "#8a8cff", .8, .55) + _rad(p, "glow", "#ff8a3a", .9, .3) + '</defs>')
    bok = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="url(#{p}-{"bw" if w else "bc"})" opacity="{op}"/>'
                  for x, y, rr, w, op in [(r.randint(-300, 600), r.randint(900, 2300), r.randint(50, 130), True, r.choice((.35, .5, .7))) for _ in range(16)]
                  + [(r.randint(500, 1500), r.randint(-200, 1100), r.randint(40, 110), False, r.choice((.25, .4))) for _ in range(12)])
    far = (defs + _sky(p, "#141446", "#5a2a4a", "#2a1f5a")
           + f'<ellipse cx="120" cy="1900" rx="1100" ry="1000" fill="url(#{p}-glow)" opacity=".85"/>' + bok)
    return [("far", .3, far), ("near", 1.0, "")]     # an empty full-depth stage layer: the close-up zooms the puppet fully


def _gate_night(p, card=False):
    """Outside the gate: a cool moonlit lane (teal-blue and violet, never murky), the courtyard gate behind with
    warm light spilling out, steps and a low wall."""
    defs = ('<defs>' + _rad(p, "moon", "#dfe6ff", .9, .25) + _rad(p, "spill", "#ffab55", 1, .35) + _rad(p, "sky2", "#6f7fe0", .7, .4)
            + f'<linearGradient id="{p}-lane" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5c9e"/><stop offset="1" stop-color="#26306a"/></linearGradient>'
            + f'<linearGradient id="{p}-wallg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2f3a7a"/><stop offset="1" stop-color="#46509a"/></linearGradient>'
            + f'<linearGradient id="{p}-veil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1238" stop-opacity=".82"/><stop offset=".5" stop-color="#0d1238" stop-opacity=".55"/><stop offset=".8" stop-color="#0d1238" stop-opacity="0"/></linearGradient>'
            + '</defs>')
    far = (defs + _sky(p, "#16205a", "#5a6ab8", "#2c3a86") + _stars(110, 77, -500, 900)
           + f'<ellipse cx="760" cy="520" rx="600" ry="420" fill="url(#{p}-sky2)" opacity=".5"/>'
           + f'<circle cx="790" cy="430" r="300" fill="url(#{p}-moon)" opacity=".6"/>'
           + '<circle cx="790" cy="430" r="92" fill="#f4f3ff"/><circle cx="764" cy="410" r="15" fill="#dcdcf2"/><circle cx="814" cy="458" r="10" fill="#dcdcf2"/>'
           # distant city roofs
           + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1450 - y}" fill="#2a326e"/>' for x, y, w in
                     ((-500, 1180, 260), (-240, 1240, 200), (560, 1210, 180), (740, 1160, 240), (980, 1230, 220), (1200, 1190, 300)))
           + "".join(f'<rect x="{x}" y="{y}" width="22" height="30" rx="8" fill="#ffc46a" opacity=".8"/>' for x, y in ((-160, 1290), (820, 1240), (1060, 1300))))
    # the gate: a big wall with an arched door, warm light pouring out onto the lane
    mid = (f'<path d="M-600,1520 L-600,860 L520,860 L520,1520 Z" fill="url(#{p}-wallg)"/>'
           + '<path d="M-600,840 L540,840 L540,880 L-600,880 Z" fill="#232c66"/>'
           + _arch(250, 1520, 260, 520, "#ffb25a")
           + f'<circle cx="250" cy="1300" r="420" fill="url(#{p}-spill)" opacity=".7"/>'
           + '<path d="M120,1520 L120,1130 A130,130 0 0 1 380,1130 L380,1520" fill="none" stroke="#1e2660" stroke-width="22"/>'
           + '<path d="M400,1520 L400,1080 L470,1050 L470,1520 Z" fill="#3a2a2a"/>')            # the open door leaf
    near = (f'<path d="M-600,1500 L1700,1500 L1700,2600 L-600,2600 Z" fill="url(#{p}-lane)"/>'
            + f'<path d="M140,1500 L360,1500 L760,2600 L-300,2600 Z" fill="#ffa64e" opacity=".22"/>'        # spill of light on the stones
            + "".join(f'<path d="M-600,{1500 + k * k * 9 + 40 * k} L1700,{1500 + k * k * 9 + 40 * k}" stroke="#1f285e" stroke-width="5" opacity=".5"/>' for k in range(1, 14))
            + '<path d="M560,1500 L1700,1500 L1700,1560 L560,1560 Z" fill="#33407e" opacity=".8"/>')
    if card:
        near += '<rect x="-600" y="-600" width="2280" height="3120" fill="url(#' + p + '-veil)"/>'
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


# ---------------------------------------------------------------- props (drawn in character units, feet at y=0)

def girl_sil(p, o):
    """The servant girl as a silhouette: headscarf, long dress, rim-lit on the fire side (rim=right|left).
    Arm B (group -shB, shoulder at (0,-400)) swings out to point with the `point` act."""
    body, rim = o.get("color", "#1a1232"), o.get("rimc", "#ff9a48")
    sx = 1 if o.get("rim", "right") == "right" else -1
    fig = ('<path d="M-70,0 C-80,-120 -76,-260 -58,-360 C-50,-400 -40,-420 -36,-430 L36,-430 C44,-410 54,-390 60,-350 '
           'C76,-250 82,-120 74,0 Z" fill="{b}"/>'
           '<path d="M-46,-430 C-60,-470 -50,-540 0,-548 C50,-540 62,-480 46,-428 C30,-410 -30,-410 -46,-430 Z" fill="{b}"/>'   # head + scarf
           '<path d="M-52,-470 C-80,-420 -84,-360 -70,-300 L-50,-360 Z" fill="{b}"/>').format(b=body)
    rimp = (f'<path d="M{58 * sx},-350 C{76 * sx},-250 {82 * sx},-120 {74 * sx},0" fill="none" stroke="{rim}" stroke-width="7" stroke-linecap="round" opacity=".9"/>'
            f'<path d="M{46 * sx},-430 C{62 * sx},-480 {50 * sx},-540 {4 * sx},-548" fill="none" stroke="{rim}" stroke-width="6" stroke-linecap="round" opacity=".85"/>')
    arm = (f'<g transform="translate(26,-400)"><g id="{p}-shB"><path d="M-14,0 C-18,60 -16,130 -10,190 L10,190 C14,130 16,60 14,0 Z" fill="{body}"/>'
           f'<ellipse cx="0" cy="198" rx="13" ry="16" fill="{body}"/><path d="M0,200 L-2,236" stroke="{body}" stroke-width="9" stroke-linecap="round"/>'
           f'<path d="M-10,10 C-14,70 -12,130 -8,190" fill="none" stroke="{rim}" stroke-width="5" opacity=".8"/></g></g>')
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="80" ry="14" fill="#000" opacity=".25"/>'
            f'<g id="{p}-up"><g id="{p}-head">{""}</g>{fig}{arm}{rimp}</g></g>')


def guard_sil(p, o):
    """A temple guard as a dark silhouette: helmet, cloak, spear; rim light in torch orange.
    rope=1: a rope from his hand toward the bound prisoner (x = o['rope_to'] relative)."""
    b, rim = o.get("color", "#120e28"), o.get("rimc", "#ff9f4a")
    sx = -1 if o.get("side", "left") == "left" else 1   # rim on the side facing the prisoner
    fig = (f'<path d="M-90,0 C-100,-140 -96,-280 -80,-380 C-70,-430 -40,-450 0,-452 C40,-450 70,-430 80,-380 C96,-280 100,-140 90,0 Z" fill="{b}"/>'
           f'<path d="M-50,-450 C-60,-520 -40,-580 0,-586 C40,-580 60,-520 50,-450 Z" fill="{b}"/>'
           f'<path d="M-62,-520 L62,-520 L54,-500 L-54,-500 Z" fill="{b}"/><path d="M-6,-586 L0,-620 L6,-586 Z" fill="{b}"/>'
           f'<path d="M{110 * sx},-760 L{110 * sx},10" stroke="{b}" stroke-width="12"/><path d="M{110 * sx - 12},-760 L{110 * sx},-800 L{110 * sx + 12},-760 Z" fill="#c9a26a"/>')   # spear on the outer side
    rimp = (f'<path d="M{-80 * sx},-380 C{-96 * sx},-280 {-100 * sx},-140 {-90 * sx},0" fill="none" stroke="{rim}" stroke-width="7" opacity=".85" stroke-linecap="round"/>'
            f'<path d="M{-50 * sx},-450 C{-60 * sx},-520 {-40 * sx},-580 0,-586" fill="none" stroke="{rim}" stroke-width="6" opacity=".8" stroke-linecap="round"/>')
    rope = ""
    if o.get("rope"):
        tx = float(o.get("rope_to", 150))
        rope = (f'<path d="M{20 * -sx},-300 Q{tx / 2},-250 {tx},-290" fill="none" stroke="#c9a06a" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M{20 * -sx},-300 Q{tx / 2},-250 {tx},-290" fill="none" stroke="#7a5a3a" stroke-width="3" stroke-dasharray="6 8"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="96" ry="14" fill="#000" opacity=".25"/><g id="{p}-up">{fig}{rimp}{rope}</g></g>'


def rope_bind(p, o):
    """The binding: a rope wound twice around the prisoner's wrists/waist, trailing to both sides."""
    w = float(o.get("w", 170))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M{-w},6 Q{-w / 2},30 0,8 Q{w / 2},30 {w},6" fill="none" stroke="#c9a06a" stroke-width="10" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="36" ry="13" fill="none" stroke="#c9a06a" stroke-width="10"/>'
            f'<ellipse cx="0" cy="14" rx="34" ry="12" fill="none" stroke="#b08850" stroke-width="9"/>'
            f'<path d="M-40,2 L40,2 M-38,16 L38,16" stroke="#6a4a2a" stroke-width="2.5" stroke-dasharray="5 7"/></g></g>')


def glow(p, o):
    """A soft radial light at (0,0): color, rx, ry, op; blend=screen for bloom/rim, multiply for shade."""
    col, rx, ry, op = o.get("color", "#ffb060"), o.get("rx", 300), o.get("ry", o.get("rx", 300)), o.get("op", .6)
    blend = o.get("blend")
    mid = o.get("mid", .35)
    st = f' style="mix-blend-mode:{blend}"' if blend else ""
    return (f'<g id="{p}"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="{col}" stop-opacity="1"/>'
            f'<stop offset="{mid}" stop-color="{col}" stop-opacity=".5"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<g id="{p}-up"><ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="url(#{p}-g)" opacity="{op}"{st}/></g></g>')


def tear(p, o):
    """One tear catching the firelight (a drop with a warm glint), tip up, about 14x22 units."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M0,-14 C6,-4 9,2 9,7 C9,13 5,16 0,16 C-5,16 -9,13 -9,7 C-9,2 -6,-4 0,-14 Z" fill="#dff1ff" fill-opacity=".55" stroke="#ffffff" stroke-opacity=".8" stroke-width="1.6"/>'
            f'<path d="M-3,4 C-4,8 -3,11 0,13" fill="none" stroke="#ffb35c" stroke-width="2.6" stroke-linecap="round"/>'
            f'<circle cx="3" cy="2" r="2.4" fill="#fff"/></g></g>')


def verse_card(p, o):
    """The verse card text, drawn in SVG serif so it stays fixed in a still frame. Centered on (0,0)."""
    gold, cream = "#ffd68a", "#fff6e6"
    ff = "'EB Garamond','Liberation Serif','DejaVu Serif',serif"
    sh = 'paint-order="stroke" stroke="#0d1238" stroke-width="10" stroke-linejoin="round"'

    def t(y, s, size, col, w=500):
        return (f'<text x="0" y="{y}" text-anchor="middle" font-family="{ff}" font-size="{size}" font-weight="{w}" '
                f'fill="{col}" {sh}>{s}</text>')
    lines = [t(-250, "“And the Lord turned,", 64, cream), t(-170, "and looked upon Peter…", 64, cream),
             t(-40, "And Peter went out,", 64, cream), t(40, "and wept bitterly.”", 64, cream),
             f'<path d="M-90,120 L90,120" stroke="{gold}" stroke-width="3" opacity=".8"/>',
             t(190, "LUKE 22:61–62 · KJV", 38, gold, w=700)]
    return f'<g id="{p}"><g id="{p}-up">{"".join(lines)}</g></g>'


def seashore(p):
    """Sea of Galilee at sunrise seen from the beach (John 21): calm_sea's sky and water, then a warm sand shore
    from y~1650 with a small fire of coals and fish at (545, 1905). Stand people with feet at y 1820..1900."""
    import scenes as _sc
    lay = _sc.calm_sea(p)
    far = lay[0][2]
    sea = _sc._sea(1480, "#5c9ccc", "#e8f6ff", amp=12)
    sand = (f'<defs><linearGradient id="{p}-sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3cf94"/>'
            f'<stop offset="1" stop-color="#e2a86a"/></linearGradient>' + _rad(p, "coal", "#ff8a3a", .9, .3) + '</defs>'
            f'<path d="M-700,1700 C-200,1640 300,1690 700,1660 C1100,1630 1500,1680 1900,1650 L1900,2600 L-700,2600 Z" fill="#d9a46e" opacity=".55"/>'
            f'<path d="M-700,1730 C-200,1670 300,1720 700,1690 C1100,1660 1500,1710 1900,1680 L1900,2600 L-700,2600 Z" fill="url(#{p}-sand)" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .55:.0f}" fill="#c7925e" stroke="{INK}" stroke-width="3"/>'
                      for x, y, r in [(-60, 1820, 16), (120, 2010, 12), (980, 1790, 14), (1130, 1960, 18), (260, 2200, 14), (860, 2150, 12)])
            + f'<ellipse cx="545" cy="1900" rx="260" ry="110" fill="url(#{p}-coal)" opacity=".6"/>'
            + '<ellipse cx="545" cy="1912" rx="92" ry="22" fill="#4a2a24" stroke="#2a1620" stroke-width="4"/>'
            + '<ellipse cx="545" cy="1904" rx="70" ry="14" fill="#ff7a2f"/><ellipse cx="545" cy="1902" rx="42" ry="8" fill="#ffd27a"/>'
            + "".join(f'<path d="M{x - 26},1886 Q{x},{1872} {x + 26},1886 L{x + 38},1876 L{x + 38},1896 L{x + 26},1886 Q{x},1900 {x - 26},1886 Z" '
                      f'fill="#b8c4cc" stroke="{INK}" stroke-width="3"/>' for x in (515, 575)))
    return [("far", .35, far), ("mid", .7, sea), ("near", 1.0, sand)]


MOODS = {
    #               sky top    sky bottom  haze       rim        shadow tint  ink        grade colour  grade opacity
    "firelight": dict(top="#0f1440", bot="#33306e", haze="#4a3a78", rim="#ffb15a", tint="#2a1a4a", ink="#2a1622", grade="#ff9a4a", g=0.10),
    "courtdusk": dict(top="#3a2c8e", bot="#c0568e", haze="#9a62a8", rim="#ffb860", tint="#3a2266", ink="#2a1634", grade="#ff9a62", g=0.07),
    "firstlight": dict(top="#5d62c4", bot="#ffa6a0", haze="#e8a8c0", rim="#ffd6a0", tint="#4a3080", ink="#33203a", grade="#ffab95", g=0.09),
    "bluenight": dict(top="#16205a", bot="#5a6ab8", haze="#4a5aa0", rim="#bcd6ff", tint="#1c2a5a", ink="#1e2240", grade="#7f9be0", g=0.10),
}


def register():
    import props, scenes, palette
    scenes.SCENES.setdefault("courtyard_fire", courtyard_fire)
    scenes.SCENES.setdefault("courtyard_cu", lambda p: courtyard_fire(p, pit=-260))
    scenes.SCENES.setdefault("seashore", seashore)
    scenes.SCENES.setdefault("gallery_night", gallery_night)
    scenes.SCENES.setdefault("fire_bokeh", fire_bokeh)
    scenes.SCENES.setdefault("gate_night", lambda p: _gate_night(p, False))
    scenes.SCENES.setdefault("gate_night_card", lambda p: _gate_night(p, True))
    for k, f in (("girl_sil", girl_sil), ("guard_sil", guard_sil), ("rope_bind", rope_bind), ("glow", glow), ("tear", tear), ("verse_card", verse_card)):
        props.PROPS.setdefault(k, f)
    for k, v in MOODS.items():
        palette.MOODS.setdefault(k, v)
