"""x29 "Have Mercy Upon Me" (Psalm 51): King David alone on the palace roof in Jerusalem.

Scenes (all lit and painted, never flat):
  roof_night    - deep blue-violet night, stars, a haloed moon, Jerusalem's lit windows below the parapet,
                  a warm oil-lamp pool on the right; the harp lies on a rug on the left.
  roof_rain     - the same roof under cloud: rain-dark violet, the lamp's pool reflected in wet stones.
  roof_predawn  - rain easing, violet sky warming to rose at the horizon.
  roof_dawn     - sunrise: gold light from the left horizon, wet stones shining gold, the lamp out.
  roof_verse    - the dawn sky high above the roof (camera looks up) for the verse card, a soft veil for text.
  harp_cu       - object close-up: the untouched harp on the rug in lamp light.
  crown_cu      - object close-up: the crown laid on the wet stone ledge; add `fx: rain`.
  crown_cu_dawn - the same ledge and crown in gold dawn light.
Props: crown (small gold crown, base at y=0), ledge (a stone parapet section drawn in FRONT of a puppet,
listed after it in `chars`, so it hides the kneeling king below the chest).
Moods: violet_night, rain_night, predawn, royal_dawn (registered into palette.MOODS).
The moon, lamp and sun sit away from the frame centre (x 380-700) so close-up heads never sit in front of them.
"""
import math
import random

INK = "#2a1e3e"

MOODS = {
    "violet_night": dict(top="#1d1e56", bot="#4e3d8e", haze="#4b4588", rim="#ffc98a", tint="#2b2460", ink="#2a1e3e", grade="#5a4aa8", g=0.14),
    "rain_night": dict(top="#232a60", bot="#4c4690", haze="#4d4e8a", rim="#c4d8ff", tint="#262658", ink="#262040", grade="#4f5aa8", g=0.16),
    "predawn": dict(top="#3f3a8e", bot="#f0a0a2", haze="#b68cb0", rim="#ffc8b4", tint="#4a3274", ink="#3a2436", grade="#d890a8", g=0.10),
    "royal_dawn": dict(top="#7c9ff0", bot="#ffd08a", haze="#ffdcb4", rim="#fff2b8", tint="#7a4a6a", ink="#4a2a1e", grade="#ffc27a", g=0.12),
}

LIGHT = {
    #          sky top    sky bot    hills far  hills near city wall  window     parapet    floor      floor line
    "night":   ("#1d1e56", "#53408f", "#3a3577", "#2c2862", "#4a3f78", "#ffcf72", "#5c4f8a", "#4a3f72", "#3b3262"),
    "rain":    ("#232a60", "#4f4a92", "#3b3a76", "#2e2c64", "#463f76", "#f0b868", "#564c86", "#433a6c", "#352e5c"),
    "predawn": ("#3f3a8e", "#f2a4a0", "#7a5a96", "#5a4682", "#7a6090", "#ffd08a", "#8a6c98", "#6e5682", "#5c4672"),
    "dawn":    ("#7c9ff0", "#ffd690", "#c89aa0", "#a07a8a", "#d8a88a", "#fff0c0", "#d6a47e", "#c08a68", "#a8765a"),
}


def _defs(p):
    import scenes as S
    return (S._defs(p)
            + f'<defs><radialGradient id="{p}-lamp"><stop offset="0" stop-color="#ffe7a8" stop-opacity=".95"/>'
              f'<stop offset=".3" stop-color="#ffb85a" stop-opacity=".55"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient>'
              f'<radialGradient id="{p}-moon"><stop offset="0" stop-color="#f4f0ff" stop-opacity=".75"/><stop offset=".4" stop-color="#b8b0ff" stop-opacity=".25"/>'
              f'<stop offset="1" stop-color="#b8b0ff" stop-opacity="0"/></radialGradient>'
              f'<radialGradient id="{p}-dsun"><stop offset="0" stop-color="#fffbe8"/><stop offset=".18" stop-color="#ffe6a0" stop-opacity=".95"/>'
              f'<stop offset=".5" stop-color="#ffb870" stop-opacity=".45"/><stop offset="1" stop-color="#ff9a70" stop-opacity="0"/></radialGradient>'
              f'<linearGradient id="{p}-veil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1e4a" stop-opacity=".55"/>'
              f'<stop offset=".6" stop-color="#2a1e4a" stop-opacity=".25"/><stop offset="1" stop-color="#2a1e4a" stop-opacity="0"/></linearGradient></defs>')


def _cloudbank(y, col, seed, n=9, op=.9):
    r = random.Random(seed)
    return "".join(f'<ellipse cx="{r.randint(-500, 1600)}" cy="{y + r.randint(-120, 120)}" rx="{r.randint(220, 420)}" ry="{r.randint(60, 120)}" '
                   f'fill="{col}" opacity="{op * r.choice((.6, .8, 1)):.2f}"/>' for _ in range(n))


def _city(base, wall, win, lit, seed=7, ink=INK):
    """A row of Jerusalem flat-roofed houses below the palace, some windows lit."""
    r = random.Random(seed)
    out, x = [], -560
    while x < 1680:
        w, h = r.randint(90, 180), r.randint(80, 200)
        out.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h + 400}" fill="{wall}" stroke="{ink}" stroke-width="4" opacity=".96"/>')
        for k in range(r.randint(1, 3)):
            if r.random() < lit:
                wx, wy = x + 14 + k * (w // 3), base - h + 26 + r.randint(0, 40)
                out.append(f'<rect x="{wx}" y="{wy}" width="22" height="26" rx="6" fill="{win}"/>'
                           f'<circle cx="{wx + 11}" cy="{wy + 13}" r="34" fill="{win}" opacity=".18"/>')
        x += w + r.randint(-10, 16)
    return "".join(out)


def crown_svg(x, y, s=1.0, wet=False, ink=INK):
    """A gold crown, base centre at (x, y), about 300*s wide."""
    pts = [(-150, 0), (-150, -70), (-120, -150), (-75, -80), (0, -170), (75, -80), (120, -150), (150, -70), (150, 0)]
    d = "M" + " L".join(f"{a},{b}" for a, b in pts) + " Z"
    balls = "".join(f'<circle cx="{a}" cy="{b - 14}" r="16" fill="#ffd86a" stroke="{ink}" stroke-width="5"/>'
                    for a, b in ((-120, -150), (0, -170), (120, -150)))
    gems = "".join(f'<path d="M{a},-48 l14,-20 l14,20 l-14,20 Z" fill="{c}" stroke="{ink}" stroke-width="4"/>'
                   for a, c in ((-98, "#c0304a"), (-14, "#2f7ad0"), (70, "#c0304a")))
    shine = ('<path d="M-130,-60 L-110,-128" stroke="#fff6c8" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
             '<path d="M-20,-60 L-6,-140" stroke="#fff6c8" stroke-width="7" stroke-linecap="round" opacity=".6"/>')
    drops = ("".join(f'<ellipse cx="{a}" cy="{b}" rx="6" ry="9" fill="#e8f2ff" opacity=".85"/>'
                     for a, b in ((-60, -30), (40, -96), (110, -40), (-128, -100), (20, -20))) if wet else "")
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="6" rx="170" ry="22" fill="#1a1236" opacity=".35"/>'
            f'<path d="{d}" fill="#f2b632" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="-150" y="-40" width="300" height="40" fill="#d89a22" stroke="{ink}" stroke-width="7"/>'
            f'{balls}{gems}{shine}{drops}</g>')


def harp_svg(x, y, s=1.0, rot=-18, ink=INK, light="#ffcf72"):
    """David's kinnor (lyre), lying on its side. (x, y) = centre."""
    strings = "".join(f'<path d="M{a},-150 L{a * .8:.0f},150" stroke="#f6ead0" stroke-width="4" opacity=".9"/>' for a in range(-80, 90, 32))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<ellipse cx="0" cy="30" rx="200" ry="40" fill="#1a1236" opacity=".35"/>'
            f'<path d="M-120,190 C-190,80 -170,-90 -150,-170 C-140,-210 -96,-214 -100,-176 M120,190 C190,80 170,-90 150,-170 C140,-210 96,-214 100,-176" '
            f'fill="none" stroke="{ink}" stroke-width="44" stroke-linecap="round"/>'
            f'<path d="M-120,190 C-190,80 -170,-90 -150,-170 C-140,-210 -96,-214 -100,-176 M120,190 C190,80 170,-90 150,-170 C140,-210 96,-214 100,-176" '
            f'fill="none" stroke="#a8622e" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-150,-150 L150,-150" stroke="{ink}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-150,-150 L150,-150" stroke="#8a4e22" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-130,150 Q0,230 130,150 L130,200 Q0,260 -130,200 Z" fill="#8a4e22" stroke="{ink}" stroke-width="7"/>'
            f'{strings}'
            f'<path d="M-160,-60 C-170,0 -160,80 -130,150" fill="none" stroke="{light}" stroke-width="7" opacity=".7" stroke-linecap="round"/>'
            '</g>')


def _lamp(x, y, on=True, ink=INK, p=""):
    stand = (f'<rect x="{x - 10}" y="{y}" width="20" height="230" fill="#5a3a24" stroke="{ink}" stroke-width="5"/>'
             f'<ellipse cx="{x}" cy="{y + 230}" rx="56" ry="16" fill="#5a3a24" stroke="{ink}" stroke-width="5"/>'
             f'<path d="M{x - 52},{y} Q{x},{y + 40} {x + 52},{y} Q{x + 20},{y - 12} {x - 52},{y} Z" fill="#c0703a" stroke="{ink}" stroke-width="5"/>')
    if on:
        return (f'<circle cx="{x + 34}" cy="{y - 40}" r="420" fill="url(#{p}-lamp)" opacity=".85"/>' + stand
                + f'<path d="M{x + 40},{y - 6} Q{x + 50},{y - 48} {x + 34},{y - 64} Q{x + 22},{y - 34} {x + 30},{y - 8} Z" fill="#ffd45a"/>'
                + f'<path d="M{x + 38},{y - 12} Q{x + 42},{y - 34} {x + 34},{y - 44} Q{x + 30},{y - 28} {x + 33},{y - 12} Z" fill="#fff6d0"/>')
    smoke = f'<path d="M{x + 34},{y - 10} q-20,-40 6,-80 q22,-36 -4,-90" fill="none" stroke="#f4e8f0" stroke-width="6" opacity=".45" stroke-linecap="round"/>'
    return stand + smoke


def roof(p, light="night"):
    import scenes as S
    sky_t, sky_b, hill_f, hill_n, cwall, win, par, floor, fline = LIGHT[light]
    ink = INK
    far = _defs(p) + S._sky(p, sky_t, sky_b)
    if light == "night":
        far += (S._stars(70, -500, 1000, 29) + f'<circle cx="860" cy="330" r="300" fill="url(#{p}-moon)"/>'
                + f'<circle cx="860" cy="330" r="64" fill="#f6f2ff"/><circle cx="884" cy="314" r="58" fill="{sky_t}" opacity=".9"/>'
                + _cloudbank(520, "#6a5aa8", 3, 6, .35))
    elif light == "rain":
        far += _cloudbank(80, "#3a3a74", 5, 12, .9) + _cloudbank(420, "#5a5296", 8, 10, .6)
    elif light == "predawn":
        far += (S._stars(18, -500, 300, 11) + _cloudbank(300, "#7a64a8", 9, 8, .55) + _cloudbank(820, "#ffb8a8", 4, 6, .45)
                + f'<circle cx="230" cy="1120" r="520" fill="url(#{p}-dsun)" opacity=".45"/>')
    else:   # dawn: the sun just over the hills, left
        far += (_cloudbank(420, "#ffd8c0", 6, 7, .55) + _cloudbank(760, "#ffe6b0", 12, 6, .5)
                + f'<circle cx="230" cy="1090" r="760" fill="url(#{p}-dsun)"/>'
                + "".join(f'<path d="M230,1090 L{230 + 1800 * math.cos(a):.0f},{1090 + 1800 * math.sin(a):.0f} '
                          f'L{230 + 1800 * math.cos(a + .05):.0f},{1090 + 1800 * math.sin(a + .05):.0f} Z" fill="#fff4cc" opacity=".13"/>'
                          for a in (-2.6, -2.25, -1.95, -1.6, -1.25, -.9, -.55, -.25)))
    far += (f'<path d="M-600,1130 Q-300,1020 0,1090 Q300,1010 600,1080 Q900,1000 1200,1070 Q1450,1030 1700,1080 L1700,2600 L-600,2600 Z" fill="{hill_f}"/>'
            + f'<path d="M-600,1190 Q-250,1120 100,1170 Q450,1100 800,1160 Q1150,1110 1700,1170 L1700,2600 L-600,2600 Z" fill="{hill_n}"/>')
    mid = _city(1300, cwall, win, {"night": .55, "rain": .45, "predawn": .3, "dawn": 0}[light], ink=ink)
    if light == "dawn":
        mid += '<rect x="-600" y="1060" width="2280" height="300" fill="#ffd8a0" opacity=".18"/>'
    # parapet along the roof edge, crenellated, lit by the lamp on the right
    blocks = "".join(f'<rect x="{x}" y="1300" width="160" height="160" fill="{par}" stroke="{ink}" stroke-width="6"/>' for x in range(-600, 1700, 160))
    teeth = "".join(f'<rect x="{x}" y="1246" width="90" height="60" fill="{par}" stroke="{ink}" stroke-width="6"/>' for x in range(-560, 1700, 160))
    mid += teeth + blocks
    if light in ("night", "rain", "predawn"):
        mid += f'<circle cx="930" cy="1300" r="380" fill="url(#{p}-lamp)" opacity="{.55 if light != "predawn" else .3}"/>'
    else:
        mid += '<rect x="-600" y="1240" width="2280" height="16" fill="#fff0c4" opacity=".55"/>'   # rim of gold along the wall top
    # floor: stone slabs in perspective
    near = f'<path d="M-600,1460 L1700,1460 L1700,2600 L-600,2600 Z" fill="{floor}"/>'
    near += "".join(f'<path d="M-600,{y} L1700,{y}" stroke="{fline}" stroke-width="5" opacity=".7"/>' for y in (1530, 1640, 1790, 1990, 2250))
    near += "".join(f'<path d="M{540 + (x - 540) * .55:.0f},1460 L{x},2600" stroke="{fline}" stroke-width="5" opacity=".55"/>' for x in range(-1300, 2400, 300))
    if light in ("rain", "predawn", "dawn"):   # wet stones: puddles that catch the light
        pc = {"rain": "#ffcf8a", "predawn": "#ffb8b0", "dawn": "#fff0b8"}[light]
        near += "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * .16:.0f}" fill="{pc}" opacity="{op}"/>'
                        for cx, cy, rx, op in ((260, 1580, 170, .35), (820, 1700, 220, .4), (430, 1900, 260, .3), (980, 1560, 120, .45), (-40, 1760, 200, .3)))
        near += "".join(f'<path d="M{cx - rx},{cy} L{cx + rx},{cy}" stroke="#ffffff" stroke-width="3" opacity=".35"/>'
                        for cx, cy, rx in ((820, 1690, 140), (430, 1890, 160), (260, 1574, 90)))
    if light in ("night", "rain"):
        near += f'<ellipse cx="900" cy="1620" rx="440" ry="120" fill="#ffb85a" opacity="{.28 if light == "night" else .2}"/>'
    # rug with the untouched harp (left), the lamp (right)
    near += (f'<path d="M-120,1600 L430,1580 L520,1760 L-160,1790 Z" fill="#7a2a4a" stroke="{ink}" stroke-width="6"/>'
             f'<path d="M-80,1614 L410,1596 L486,1746 L-120,1772 Z" fill="none" stroke="#e8b84a" stroke-width="6" opacity=".7"/>'
             + harp_svg(190, 1660, .55, -78, ink, "#ffcf72" if light != "dawn" else "#fff0c0"))
    near += _lamp(910, 1330, light in ("night", "rain", "predawn"), ink, p)
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def roof_verse(p):
    """Looking up into the dawn sky above the roof: warm, bright, with a soft veil at the top for verse text."""
    import scenes as S
    far = (_defs(p) + S._sky(p, "#7c9ff0", "#ffd690") + _cloudbank(300, "#ffe0c8", 21, 9, .6) + _cloudbank(820, "#fff0c8", 22, 7, .55)
           + f'<circle cx="250" cy="1180" r="820" fill="url(#{p}-dsun)"/>'
           + "".join(f'<path d="M250,1180 L{250 + 1900 * math.cos(a):.0f},{1180 + 1900 * math.sin(a):.0f} '
                     f'L{250 + 1900 * math.cos(a + .05):.0f},{1180 + 1900 * math.sin(a + .05):.0f} Z" fill="#fff4cc" opacity=".14"/>'
                     for a in (-2.4, -2.0, -1.65, -1.3, -.95, -.6, -.3))
           + '<rect x="-600" y="-600" width="2280" height="1700" fill="url(#' + p + '-veil)"/>')
    near = (f'<path d="M-600,1520 Q-300,1440 0,1500 Q300,1430 600,1490 Q900,1420 1200,1480 Q1450,1450 1700,1490 L1700,2600 L-600,2600 Z" fill="#c89aa0"/>'
            + _city(1640, "#d8a88a", "#fff0c0", 0, 13)
            + "".join(f'<rect x="{x}" y="1700" width="160" height="200" fill="#d6a47e" stroke="{INK}" stroke-width="6"/>' for x in range(-600, 1700, 160))
            + '<rect x="-600" y="1694" width="2280" height="14" fill="#fff0c4" opacity=".6"/>')
    return [("far", .3, far), ("near", 1.0, near)]


def harp_cu(p):
    """Object close-up: the harp lying on the rug, lamp light from the right, soft bokeh behind."""
    import scenes as S
    r = random.Random(41)
    far = (_defs(p) + S._sky(p, "#1d1e56", "#4e3d8e")
           + "".join(f'<circle cx="{r.randint(-300, 1400)}" cy="{r.randint(100, 1100)}" r="{r.randint(30, 90)}" fill="{r.choice(("#ffcf72", "#ffb85a", "#b8a8ff"))}" '
                     f'opacity="{r.choice((.12, .18, .25))}"/>' for _ in range(16))
           + f'<circle cx="980" cy="900" r="700" fill="url(#{p}-lamp)" opacity=".6"/>')
    near = (f'<path d="M-600,1000 L1700,980 L1700,2600 L-600,2600 Z" fill="#4a3f72"/>'
            f'<path d="M-200,1120 L1240,1060 L1480,1900 L-380,1980 Z" fill="#7a2a4a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-120,1150 L1180,1096 L1400,1840 L-300,1910 Z" fill="none" stroke="#e8b84a" stroke-width="10" opacity=".75"/>'
            + "".join(f'<path d="M{-100 + k * 110},1160 l60,700" stroke="#9a3a5a" stroke-width="6" opacity=".5"/>' for k in range(13))
            + harp_svg(560, 1480, 1.45, -64)
            + f'<ellipse cx="900" cy="1300" rx="520" ry="300" fill="#ffb85a" opacity=".16"/>')
    return [("far", .3, far), ("near", 1.0, near)]


def crown_cu(p, dawn=False):
    """Object close-up: the crown laid on the wet stone ledge (night rain, or gold at dawn)."""
    import scenes as S
    top, bot = ("#232a60", "#4f4a92") if not dawn else ("#9ab0f0", "#ffd690")
    far = _defs(p) + S._sky(p, top, bot)
    if dawn:
        far += f'<circle cx="160" cy="900" r="900" fill="url(#{p}-dsun)"/>' + _city(1180, "#d8a88a", "#fff0c0", 0, 5)
    else:
        far += (_cloudbank(300, "#3a3a74", 15, 10, .8) + _city(1180, "#463f76", "#f0b868", .5, 5)
                + f'<circle cx="960" cy="1100" r="600" fill="url(#{p}-lamp)" opacity=".55"/>')
    stone, top_c, line = ("#564c86", "#6a5e9a", "#3a3264") if not dawn else ("#d6a47e", "#ecc29a", "#a8765a")
    near = (f'<rect x="-600" y="1320" width="2280" height="1400" fill="{stone}"/>'
            f'<path d="M-600,1320 L1700,1320 L1700,1460 L-600,1460 Z" fill="{top_c}" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M{x},1460 l0,900" stroke="{line}" stroke-width="7"/>' for x in range(-500, 1700, 360))
            + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="{line}" stroke-width="7"/>' for y in (1760, 2060))
            + f'<path d="M-600,1326 L1700,1326" stroke="{"#ffcf8a" if not dawn else "#fff0c0"}" stroke-width="6" opacity=".6"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .18:.0f}" fill="{"#ffcf8a" if not dawn else "#fff4c8"}" opacity=".35"/>'
                      for x, y, rx in ((180, 1400, 120), (900, 1410, 150), (560, 1440, 260)))
            + crown_svg(540, 1400, 1.5, wet=True))
    return [("far", .3, far), ("near", 1.0, near)]


# --------------------------------------------------------------------------- props (root g id=p, inner p-up)
def crown(p, o=None):
    return f'<g id="{p}"><g id="{p}-up">{crown_svg(0, 0, float((o or {}).get("k", 1.0)), bool((o or {}).get("wet")))}</g></g>'


def ledge(p, o=None):
    """A stone parapet section 1600 wide, 400 tall, base at y=0; colours follow `light` (night/rain/predawn/dawn)."""
    light = (o or {}).get("light", "night")
    par = LIGHT[light][6]
    hi = {"night": "#ffcf8a", "rain": "#ffcf8a", "predawn": "#ffc8b4", "dawn": "#fff0c0"}[light]
    blocks = "".join(f'<rect x="{x}" y="{y}" width="200" height="130" fill="{par}" stroke="{INK}" stroke-width="7"/>'
                     for y in (-400, -270, -140) for x in range(-800 + (100 if y == -270 else 0), 800, 200))
    return (f'<g id="{p}"><g id="{p}-up"><rect x="-800" y="-420" width="1600" height="440" fill="{par}"/>{blocks}'
            f'<rect x="-820" y="-430" width="1640" height="40" fill="{par}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-820,-428 L820,-428" stroke="{hi}" stroke-width="7" opacity=".7"/></g></g>')



# explainer icons for the v2 remake (registered, not edited into explainer.py)
_INK = "#1a1020"
X29_ICONS = {
    "crown": f'<svg viewBox="-100 -100 200 200"><path d="M-74,40 L-82,-46 L-40,-6 L0,-66 L40,-6 L82,-46 L74,40 Z" fill="#ffcf3a" stroke="{_INK}" stroke-width="9" stroke-linejoin="round"/>'
             f'<rect x="-76" y="38" width="152" height="30" rx="6" fill="#e8a820" stroke="{_INK}" stroke-width="9"/>'
             f'<circle cx="0" cy="53" r="9" fill="#d8403a" stroke="{_INK}" stroke-width="5"/><circle cx="-44" cy="53" r="7" fill="#3a8fd8" stroke="{_INK}" stroke-width="4"/>'
             f'<circle cx="44" cy="53" r="7" fill="#3a8fd8" stroke="{_INK}" stroke-width="4"/><circle cx="0" cy="-66" r="10" fill="#fff4dc" stroke="{_INK}" stroke-width="5"/></svg>',
    "sword": f'<svg viewBox="-100 -100 200 200"><g transform="rotate(-35)"><path d="M-12,-92 L12,-92 L12,30 L0,46 L-12,30 Z" fill="#e6e8ee" stroke="{_INK}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M0,-86 L0,30" stroke="#a6aab4" stroke-width="5"/><rect x="-46" y="30" width="92" height="18" rx="6" fill="#e8b830" stroke="{_INK}" stroke-width="8"/>'
             f'<rect x="-10" y="48" width="20" height="40" rx="5" fill="#8a5a2b" stroke="{_INK}" stroke-width="8"/><circle cx="0" cy="94" r="12" fill="#e8b830" stroke="{_INK}" stroke-width="7"/></g></svg>',
    "heart": f'<svg viewBox="-100 -100 200 200"><path d="M0,76 C-90,10 -88,-62 -40,-66 C-16,-68 -4,-50 0,-38 C4,-50 16,-68 40,-66 C88,-62 90,10 0,76 Z" fill="#ff5a6e" stroke="{_INK}" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M-44,-40 C-60,-30 -62,-6 -50,10" fill="none" stroke="#ffd0d6" stroke-width="10" stroke-linecap="round"/></svg>',
    "sheep": f'<svg viewBox="-100 -100 200 200">' + "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="#fffaf0" stroke="{_INK}" stroke-width="8"/>' for x, y in ((-40, -10), (-6, -30), (30, -14), (-20, 22), (22, 22)))
             + f'<ellipse cx="58" cy="-2" rx="24" ry="30" fill="#4a3a34" stroke="{_INK}" stroke-width="8"/><circle cx="64" cy="-8" r="5" fill="#fff"/>'
             f'<path d="M-30,46 L-30,74 M10,46 L10,74" stroke="{_INK}" stroke-width="10" stroke-linecap="round"/></svg>',
}


def register():
    import palette, scenes, props
    for k, v in MOODS.items():
        palette.MOODS.setdefault(k, v)
    for k in ("night", "rain", "predawn", "dawn"):
        scenes.SCENES.setdefault(f"roof_{k}", (lambda kk: (lambda p: roof(p, kk)))(k))
    scenes.SCENES.setdefault("roof_verse", roof_verse)
    scenes.SCENES.setdefault("harp_cu", harp_cu)
    scenes.SCENES.setdefault("crown_cu", crown_cu)
    scenes.SCENES.setdefault("crown_cu_dawn", lambda p: crown_cu(p, True))
    props.PROPS.setdefault("crown", crown)
    props.PROPS.setdefault("ledge", ledge)
    import explainer
    for k, v in X29_ICONS.items():
        explainer.ICONS.setdefault(k, v)
