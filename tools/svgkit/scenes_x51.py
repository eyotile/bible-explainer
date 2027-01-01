"""x51 "Afraid of the New Year": a dusk hilltop on New Year's Eve, three hard days of last year, a New Year sunrise.
Code-drawn (no paid art). Same storybook family as x43/x47 (bright, warm ink, soft gradients).

Scenes (layers far .3, mid .6, near 1.0; ground/feet line about y 1700):
  x51_eve       Dec 31 dusk hilltop: violet-to-orange sky, first stars, a far city with lit windows, fireworks far away
  x51_eve_cu    close-up backdrop: the same dusk sky with soft firework bokeh (nothing sharp behind heads)
  x51_eve_low   low angle on the hilltop: mostly sky, fireworks, a grassy crest low in frame
  x51_rain      "MARCH": a rainy night in a park, a street lamp (light + wet reflection), a low grey stone ledge to sit on
                (ledge top at y 1542 = feet 1700 - 158; jesus_sit's own painted stones match its colour)
  x51_room      "JULY": an emptied room, pale squares where frames hung, a bare window, a doorway on the left full
                of warm light, a taped cardboard box standing on the floor
  x51_storm     "OCTOBER": a stormy night road seen side-on, guard rail, far lamps, wet asphalt with a dashed line
  x51_sunrise   Jan 1: blue sky, a big sun rising between green hills, a pale path, flowers
Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2416"


def _grad(p, gid, stops, y0=-600, y1=1500):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<defs><linearGradient id="{p}-{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">{s}</linearGradient></defs>'
            f'<rect x="-700" y="-700" width="2480" height="3400" fill="url(#{p}-{gid})"/>')


def _radial(p, gid, color, op=1.0):
    return (f'<defs><radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset=".4" stop-color="{color}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')


def _stars(n, y0, y1, seed, op=.85):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(-500, 1600):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.choice((3, 4, 5, 6))}" fill="#fff8e0" opacity="{r.uniform(.5, op):.2f}"/>'
                   for _ in range(n))


def _burst(x, y, r, c, op=.85, n=14):
    """A static firework burst: rays with dots at the tips and a soft core."""
    out = f'<g opacity="{op}"><circle cx="{x}" cy="{y}" r="{r * .9:.0f}" fill="{c}" opacity=".12"/>'
    for k in range(n):
        a = math.tau * k / n
        x1, y1 = x + r * .25 * math.cos(a), y + r * .25 * math.sin(a)
        x2, y2 = x + r * math.cos(a), y + r * math.sin(a)
        out += (f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" stroke="{c}" stroke-width="{max(3, r / 22):.0f}" stroke-linecap="round"/>'
                f'<circle cx="{x2 + 6 * math.cos(a):.0f}" cy="{y2 + 6 * math.sin(a):.0f}" r="{max(4, r / 16):.0f}" fill="#fffbe8"/>')
    return out + "</g>"


def _tufts(spots, c="#5a8a4a", w=6):
    return "".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="{c}" '
                   f'stroke-width="{w}" stroke-linecap="round"/>' for x, y in spots)


def _city(y, seed=5, body="#5a3f7a", win="#ffd98a"):
    r = random.Random(seed)
    out, x = "", -700
    while x < 1780:
        w, h = r.randint(70, 150), r.randint(60, 230)
        out += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h + 40}" fill="{body}"/>'
        for wx in range(x + 12, x + w - 14, 24):
            for wy in range(y - h + 16, y - 10, 30):
                if r.random() < .45:
                    out += f'<rect x="{wx}" y="{wy}" width="9" height="13" fill="{win}" opacity=".9"/>'
        x += w + r.randint(0, 20)
    return out


# ------------------------------------------------------------------ Dec 31 dusk hilltop
EVE_SKY = [(0, "#3a2f7a"), (.38, "#7a4a9a"), (.66, "#e0709a"), (.86, "#ffae7a"), (1, "#ffd9a0")]
FIREWORKS = [(160, 380, 130, "#ffd84d"), (820, 260, 150, "#ff7aa2"), (560, 560, 90, "#7ad8ff"), (-120, 620, 100, "#9be87a"),
             (1120, 560, 110, "#ffb84d")]


def eve(p, cu=False, low=False):
    far = _grad(p, "sky", EVE_SKY, -600, 1350) + _stars(30, -500, 700, 11)
    far += "".join(_burst(x, y, r, c, .8) for x, y, r, c in FIREWORKS)
    if cu:   # soft bokeh only
        far += _radial(p, "bk", "#ffffff")
        far += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".28"/>' for x, y, r, c in
                       ((160, 620, 90, "#ffd84d"), (880, 520, 120, "#ff7aa2"), (620, 860, 70, "#7ad8ff"), (300, 1020, 60, "#ffb84d"),
                        (980, 980, 80, "#9be87a"), (40, 1240, 110, "#ff9ac0")))
        far += f'<circle cx="540" cy="1250" r="700" fill="url(#{p}-bk)" opacity=".25"/>'
        near = ('<path d="M-700,1660 Q200,1600 700,1650 Q1200,1700 1780,1640 L1780,2700 L-700,2700 Z" fill="#6a5a9a" opacity=".55"/>')
        return [("far", .3, far), ("near", 1.0, near)]
    horizon = 1160 if low else 1270
    far += _city(horizon + 20, 5, "#6a4a8a")
    far += f'<rect x="-700" y="{horizon + 20}" width="2480" height="600" fill="#6a4a8a"/>'
    mid = (f'<path d="M-700,{horizon + 90} Q-200,{horizon - 20} 300,{horizon + 70} Q700,{horizon - 10} 1100,{horizon + 60} '
           f'Q1400,{horizon + 10} 1780,{horizon + 80} L1780,2700 L-700,2700 Z" fill="#8a5a8a"/>')
    top = 1560 if low else 1600
    near = (f'<path d="M-700,{top + 20} Q-100,{top - 90} 540,{top - 70} Q1100,{top - 60} 1780,{top + 10} L1780,2700 L-700,2700 Z" fill="#7a9a5a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-700,{top + 120} Q300,{top + 40} 800,{top + 110} Q1300,{top + 150} 1780,{top + 90} L1780,2700 L-700,2700 Z" fill="#6a8a52" opacity=".7"/>'
            + _tufts([(40, top + 40), (240, top + 80), (760, top + 60), (980, top + 130), (430, top + 190), (640, top + 250)], "#4e7a44")
            + f'<rect x="-700" y="{top - 200}" width="2480" height="1400" fill="#ff9a6a" opacity=".08"/>')
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ MARCH: rainy night park
def rain(p):
    far = _grad(p, "sky", [(0, "#24305e"), (.6, "#3e4f86"), (1, "#6a7eae")], -600, 1400)
    far += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .32:.0f}" fill="#56669a" opacity=".6"/>' for x, y, rx in
                   ((100, 200, 260), (700, 120, 320), (1100, 340, 240), (380, 420, 200)))
    far += _city(1240, 9, "#34406e", "#ffd98a")
    far += '<rect x="-700" y="1260" width="2480" height="600" fill="#34406e"/>'
    trees = "".join(f'<g><rect x="{x - 10}" y="{y}" width="20" height="{1430 - y}" fill="#2a3358"/>'
                    f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .9:.0f}" fill="#34487a"/><ellipse cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" rx="{r * .6:.0f}" ry="{r * .5:.0f}" fill="#3e5486"/></g>'
                    for x, y, r in ((-160, 1020, 190), (220, 1080, 150), (1180, 1000, 200)))
    mid = trees + '<path d="M-700,1400 L1780,1400 L1780,2700 L-700,2700 Z" fill="#4a5a7a"/>'
    # lamp post (right of frame) with its light, wet path, the stone ledge
    lamp = ('<g transform="translate(900,1700)"><rect x="-12" y="-900" width="24" height="900" fill="#2a2e44" stroke="#1a1c2c" stroke-width="4"/>'
            '<path d="M-34,-900 L34,-900 L22,-980 L-22,-980 Z" fill="#2a2e44"/><rect x="-26" y="-966" width="52" height="60" rx="8" fill="#ffe7a8"/>'
            '<path d="M-40,-988 L40,-988 L0,-1020 Z" fill="#2a2e44"/></g>')
    import scenes
    light = scenes.light(900, 767, 180, "#ffe2a0", refl=1760)
    near = ('<path d="M-700,1480 L1780,1480 L1780,2700 L-700,2700 Z" fill="#56668a"/>'
            '<path d="M-700,1640 L1780,1640 L1780,2700 L-700,2700 Z" fill="#6a7a9a"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="14" fill="#a8b8d8" opacity=".55"/>' for x, y, rx in ((120, 1860, 140), (700, 1900, 110), (420, 2040, 170)))
            + f'<ellipse cx="900" cy="1800" rx="120" ry="20" fill="#ffe7a8" opacity=".35"/>'
            # low stone ledge: two rows of light-grey blocks, top at y 1542
            + "".join(f'<rect x="{x}" y="1542" width="170" height="80" rx="14" fill="#c8c6c0" stroke="{INK}" stroke-width="6"/>' for x in range(-600, 1700, 172))
            + "".join(f'<rect x="{x}" y="1620" width="170" height="80" rx="14" fill="#b4b2ac" stroke="{INK}" stroke-width="6"/>' for x in range(-686, 1700, 172))
            + lamp + light)
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ JULY: an emptied room
def room(p):
    wall, wall2 = "#b8c0d4", "#a8b0c6"
    far = f'<rect x="-700" y="-700" width="2480" height="3400" fill="{wall}"/>'
    far += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c8d0e2" stroke="#9aa2b8" stroke-width="3" opacity=".8"/>'
                   + f'<circle cx="{x + w / 2:.0f}" cy="{y - 18}" r="5" fill="#6a7088"/>'
                   for x, y, w, h in ((420, 560, 180, 230), (660, 620, 120, 150), (980, 520, 200, 260)))
    # bare window, overcast day
    far += ('<rect x="560" y="880" width="420" height="440" rx="8" fill="#dfe8f2" stroke="#4a4e66" stroke-width="12"/>'
            '<rect x="572" y="892" width="396" height="416" fill="#cfdcea"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .35:.0f}" fill="#eef3f8" opacity=".9"/>' for x, y, r in ((660, 980, 90), (860, 1060, 110), (720, 1180, 70)))
            + '<path d="M770,892 L770,1308 M572,1100 L968,1100" stroke="#4a4e66" stroke-width="10"/>'
            '<rect x="540" y="1316" width="460" height="22" fill="#9aa2b8" stroke="#4a4e66" stroke-width="5"/>')
    # doorway on the left, warm light inside
    import scenes
    far += _radial(p, "door", "#ffe0a0")
    far += (f'<rect x="60" y="760" width="300" height="700" fill="#ffefc8" stroke="#5a4a40" stroke-width="12"/>'
            f'<rect x="76" y="776" width="268" height="684" fill="#fff6dc"/>'
            f'<circle cx="210" cy="1120" r="460" fill="url(#{p}-door)" opacity=".75"/>'
            + scenes.light(210, 1110, 220, "#fff0c0"))
    far += f'<rect x="-700" y="1440" width="2480" height="30" fill="{wall2}"/>'
    near = ('<path d="M-700,1460 L1780,1460 L1780,2700 L-700,2700 Z" fill="#c8a880"/>'
            + "".join(f'<path d="M-700,{y} L1780,{y}" stroke="#b08e68" stroke-width="4" opacity=".7"/>' for y in (1540, 1660, 1820, 2020))
            # warm light spilling on the floor from the doorway
            + '<path d="M60,1460 L360,1460 L620,1900 L-120,1900 Z" fill="#ffe6b0" opacity=".45"/>'
            # cardboard box on the floor (base at y 1760)
            + f'<g transform="translate(860,1760)"><path d="M-130,0 L-130,-170 L130,-170 L130,0 Z" fill="#c8945a" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-130,-170 L-96,-214 L164,-214 L130,-170 Z" fill="#dca870" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M130,0 L164,-44 L164,-214 L130,-170 Z" fill="#a87a48" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-10,-170 L24,-214" stroke="#e8d8b0" stroke-width="22"/><rect x="-22" y="-170" width="24" height="60" fill="#e8d8b0"/>'
            f'<ellipse cx="10" cy="6" rx="170" ry="14" fill="#5a4030" opacity=".25"/></g>')
    return [("far", .35, far), ("near", 1.0, near)]


# ------------------------------------------------------------------ OCTOBER: stormy night road, side-on
def storm(p):
    far = _grad(p, "sky", [(0, "#1e2448"), (.55, "#3a3f6e"), (1, "#5a5f8a")], -600, 1400)
    far += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .36:.0f}" fill="{c}" opacity=".85"/>' for x, y, rx, c in
                   ((0, 260, 360, "#2e345e"), (620, 180, 420, "#343a66"), (1160, 320, 320, "#2e345e"), (320, 480, 300, "#3a4070"), (900, 560, 280, "#3a4070")))
    far += '<path d="M760,300 L700,520 L760,520 L690,760" fill="none" stroke="#e8f0ff" stroke-width="8" stroke-linejoin="round" opacity=".75"/>'
    far += ('<path d="M-700,1260 Q-200,1180 300,1240 Q800,1170 1780,1250 L1780,2700 L-700,2700 Z" fill="#2e3460"/>')
    import scenes
    mid = "".join(f'<g transform="translate({x},1420)"><rect x="-6" y="-360" width="12" height="360" fill="#1e2240"/>'
                  f'<rect x="-22" y="-372" width="44" height="16" rx="6" fill="#ffe0a0"/></g>' + scenes.light(x, 1054, 90, "#ffe0a0")
                  for x in (-200, 380, 960, 1540))
    mid += '<path d="M-700,1420 L1780,1420 L1780,2700 L-700,2700 Z" fill="#3e4470"/>'
    near = ('<path d="M-700,1520 L1780,1520 L1780,2700 L-700,2700 Z" fill="#4a5078"/>'
            # guard rail behind the walkers
            '<path d="M-700,1500 L1780,1500" stroke="#8a90b0" stroke-width="18"/>'
            + "".join(f'<rect x="{x}" y="1500" width="14" height="70" fill="#6a7090"/>' for x in range(-680, 1780, 180))
            # wet road below the feet line with a dashed centre line and lamp reflections
            + '<path d="M-700,1740 L1780,1740 L1780,2700 L-700,2700 Z" fill="#3a3f62"/>'
            + "".join(f'<rect x="{x}" y="1890" width="120" height="14" rx="6" fill="#e8e0b0" opacity=".8"/>' for x in range(-660, 1780, 240))
            + "".join(f'<rect x="{x - 14}" y="1760" width="28" height="200" rx="14" fill="#ffe0a0" opacity=".18"/>' for x in (-200, 380, 960, 1540)))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ Jan 1 sunrise
def sunrise(p):
    far = _grad(p, "sky", [(0, "#3a8ee6"), (.42, "#7cc0f2"), (.75, "#ffd8b0"), (1, "#ffc27a")], -600, 1300)
    far += _radial(p, "sun", "#fff6d0")
    far += (f'<circle cx="540" cy="1180" r="720" fill="url(#{p}-sun)"/><circle cx="540" cy="1190" r="130" fill="#fffbe8"/>'
            + "".join(f'<g opacity=".92"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .32:.0f}" fill="#ffffff"/>'
                      f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .16:.0f}" rx="{r * .45:.0f}" ry="{r * .3:.0f}" fill="#ffffff"/></g>'
                      for x, y, r in ((120, 320, 170), (900, 220, 200), (640, 520, 120))))
    far += ('<path d="M-700,1230 Q-200,1110 250,1200 Q540,1240 830,1190 Q1300,1110 1780,1220 L1780,2700 L-700,2700 Z" fill="#8cc47a" opacity=".9"/>')
    mid = ('<path d="M-700,1330 Q-100,1220 340,1310 Q700,1380 1100,1290 Q1400,1240 1780,1320 L1780,2700 L-700,2700 Z" fill="#6ab45a"/>'
           '')
    near = ('<path d="M-700,1470 Q200,1420 700,1460 Q1200,1500 1780,1450 L1780,2700 L-700,2700 Z" fill="#7cc866" stroke="#3e6a2e" stroke-width="6"/>'
            '<path d="M528,1452 Q380,1700 160,2700 L940,2700 Q700,1700 552,1452 Z" fill="#f4e6c0" stroke="#c8b488" stroke-width="5" stroke-linejoin="round"/>'
            + _tufts([(60, 1560), (260, 1640), (900, 1580), (1020, 1700), (140, 1860), (980, 1920)], "#4e8a3e")
            + '<rect x="-700" y="-700" width="2480" height="3400" fill="#ffd27a" opacity=".06"/>')
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def register():
    import palette
    import scenes
    scenes.SCENES.setdefault("x51_eve", eve)
    scenes.SCENES.setdefault("x51_eve_cu", lambda p: eve(p, cu=True))
    scenes.SCENES.setdefault("x51_eve_low", lambda p: eve(p, low=True))
    scenes.SCENES.setdefault("x51_rain", rain)
    scenes.SCENES.setdefault("x51_room", room)
    scenes.SCENES.setdefault("x51_storm", storm)
    scenes.SCENES.setdefault("x51_sunrise", sunrise)
    palette.MOODS.setdefault("x51_eve", dict(top="#3a2f7a", bot="#ffd9a0", haze="#c88aa8", rim="#ffb88a", tint="#5a3a7a",
                                             ink="#3e2416", grade="#f39a7a", g=0.08))
    palette.MOODS.setdefault("x51_night", dict(top="#24305e", bot="#6a7eae", haze="#5a6a9a", rim="#b8d0ff", tint="#2a2f5a",
                                               ink="#231d3e", grade="#5a6aaa", g=0.12))
    palette.MOODS.setdefault("x51_room", dict(top="#b8c0d4", bot="#c8a880", haze="#c8d0e2", rim="#ffe8c0", tint="#4b4f7f",
                                              ink="#3e2416", grade="#d8dcea", g=0.06))
    palette.MOODS.setdefault("x51_storm", dict(top="#1e2448", bot="#5a5f8a", haze="#4a5078", rim="#c0d4f4", tint="#1c2140",
                                               ink="#202238", grade="#3a4a8a", g=0.14))
    palette.MOODS.setdefault("x51_sun", dict(top="#3a8ee6", bot="#ffc27a", haze="#ffe6c0", rim="#fff0c0", tint="#7a4a6a",
                                             ink="#3e2416", grade="#ffe0a8", g=0.06))
