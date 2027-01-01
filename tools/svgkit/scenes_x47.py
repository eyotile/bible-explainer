"""x47 "What It Cost" (wordless, Isaiah 53:5): a bright green hill country under a big blue sky. Code-drawn (no paid art).

House style (same family as x42/x43): 4-stop blue sky with soft white clouds and a warm sun, rolling green hills with a
pale path, one plain wooden cross on a low summit with a white linen cloth over the crossbeam (empty, tasteful, no body).
Scenes:
  x47_sky     the wide hold: a low grassy ridge in the foreground, far hills low on the horizon, a huge bright sky
              (sun glare ahead of him, where the summit is hidden in the light)
  x47_cross   the over-the-shoulder reveal: a green hill with a winding path up to one empty cross in warm light
  x47_cu      close-up backdrop: soft sky, out-of-focus clouds and a warm glow behind the head (nothing sharp)
  x47_card    bright sky and low hills with a small glowing cross far below the verse text
Layers: far .3, mid .65, near 1.0. Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2416"
SKY = ("#2a86e2", "#72bef2", "#d6eefa", "#fff0c8")
WOOD, WOOD2, WOOD3 = "#9a6438", "#7c4a28", "#b87e4c"
LINEN, LINEN2 = "#fffaf0", "#e6dccb"


def _sky(p, sky=SKY, sun=(540, 1180), sun_r=620, core=90):
    a, b, c, d = sky
    sx, sy = sun
    return (f'<defs><linearGradient id="{p}-gsky" gradientUnits="userSpaceOnUse" x1="0" y1="-600" x2="0" y2="1500">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".42" stop-color="{b}"/><stop offset=".8" stop-color="{c}"/>'
            f'<stop offset="1" stop-color="{d}"/></linearGradient>'
            f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffdf0" stop-opacity="1"/>'
            f'<stop offset=".3" stop-color="#fff2c0" stop-opacity=".6"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="-700" y="-700" width="2480" height="3400" fill="url(#{p}-gsky)"/>'
            f'<circle cx="{sx}" cy="{sy}" r="{sun_r}" fill="url(#{p}-gsun)"/>'
            + (f'<circle cx="{sx}" cy="{sy}" r="{core}" fill="#fffef4"/>' if core else ""))


def _clouds(spec, c="#ffffff", op=.92):
    out = ""
    for x, y, r in spec:
        out += (f'<g opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .34:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x - r * .35:.0f}" cy="{y - r * .16:.0f}" rx="{r * .45:.0f}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x + r * .25:.0f}" cy="{y - r * .24:.0f}" rx="{r * .4:.0f}" ry="{r * .32:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x}" cy="{y + r * .14:.0f}" rx="{r * .9:.0f}" ry="{r * .12:.0f}" fill="#cfe2f6" opacity=".5"/></g>')
    return out


def _far_hills(y0, c1="#8fcf7a", c2="#a9d9a0"):
    return (f'<path d="M-700,{y0 + 30} Q-300,{y0 - 110} 100,{y0 - 20} Q480,{y0 - 150} 860,{y0 - 40} Q1250,{y0 - 130} 1780,{y0 - 10} L1780,{y0 + 900} L-700,{y0 + 900} Z" fill="{c2}" opacity=".85"/>'
            f'<path d="M-700,{y0 + 90} Q-160,{y0 - 20} 320,{y0 + 50} Q760,{y0 - 50} 1160,{y0 + 40} Q1460,{y0} 1780,{y0 + 60} L1780,{y0 + 900} L-700,{y0 + 900} Z" fill="{c1}"/>')


def _grass_tufts(seed, n, band, x=(-600, 1680), col="#4f9c48", size=(10, 26)):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        gx, gy = r.uniform(*x), r.uniform(*band)
        k = size[0] + (size[1] - size[0]) * (gy - band[0]) / max(1, band[1] - band[0])
        out += (f'<path d="M{gx - k:.0f},{gy:.0f} Q{gx - k * .6:.0f},{gy - k * 1.6:.0f} {gx - k * .2:.0f},{gy - k * 2.2:.0f} '
                f'Q{gx:.0f},{gy - k:.0f} {gx + k * .3:.0f},{gy - k * 2.4:.0f} Q{gx + k * .5:.0f},{gy - k:.0f} {gx + k:.0f},{gy:.0f} Z" fill="{col}" opacity=".85"/>')
    return out


def cross(x, y, s=1.0, cloth=True):
    """One plain wooden cross standing on the ground at (x, y) (the foot), height ~560*s, linen draped over the beam."""
    S = lambda v: v * s
    post = (f'<rect x="{x - S(22):.1f}" y="{y - S(560):.1f}" width="{S(44):.1f}" height="{S(570):.1f}" rx="{S(4):.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="{max(3, S(7)):.1f}"/>'
            f'<rect x="{x + S(6):.1f}" y="{y - S(556):.1f}" width="{S(12):.1f}" height="{S(562):.1f}" fill="{WOOD2}" opacity=".55"/>'
            f'<path d="M{x - S(10):.1f},{y - S(500):.1f} L{x - S(8):.1f},{y - S(360):.1f} M{x - S(4):.1f},{y - S(250):.1f} L{x - S(6):.1f},{y - S(90):.1f}" stroke="{WOOD3}" stroke-width="{max(1.5, S(4)):.1f}" opacity=".8"/>')
    by = y - S(430)
    beam = (f'<rect x="{x - S(190):.1f}" y="{by - S(22):.1f}" width="{S(380):.1f}" height="{S(44):.1f}" rx="{S(4):.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="{max(3, S(7)):.1f}"/>'
            f'<rect x="{x - S(186):.1f}" y="{by + S(6):.1f}" width="{S(372):.1f}" height="{S(12):.1f}" fill="{WOOD2}" opacity=".5"/>'
            f'<path d="M{x - S(160):.1f},{by - S(6):.1f} L{x - S(60):.1f},{by - S(8):.1f} M{x + S(50):.1f},{by - S(4):.1f} L{x + S(150):.1f},{by - S(6):.1f}" stroke="{WOOD3}" stroke-width="{max(1.5, S(4)):.1f}" opacity=".8"/>')
    linen = ""
    if cloth:   # a long white cloth over the beam on the right of the post, hanging down in soft folds
        x0, x1 = x + S(30), x + S(150)
        top = by - S(26)
        linen = (f'<path d="M{x0:.1f},{top:.1f} Q{(x0 + x1) / 2:.1f},{top - S(14):.1f} {x1:.1f},{top:.1f} '
                 f'L{x1 + S(14):.1f},{by + S(150):.1f} Q{x1 - S(10):.1f},{by + S(176):.1f} {x1 - S(36):.1f},{by + S(160):.1f} '
                 f'Q{x1 - S(62):.1f},{by + S(196):.1f} {x0 + S(34):.1f},{by + S(120):.1f} Q{x0 + S(10):.1f},{by + S(70):.1f} {x0 - S(6):.1f},{by + S(40):.1f} Z" '
                 f'fill="{LINEN}" stroke="{INK}" stroke-width="{max(2.5, S(6)):.1f}" stroke-linejoin="round"/>'
                 f'<path d="M{x0 + S(40):.1f},{by + S(30):.1f} Q{x0 + S(52):.1f},{by + S(90):.1f} {x0 + S(62):.1f},{by + S(140):.1f} '
                 f'M{x1 - S(24):.1f},{by + S(34):.1f} Q{x1 - S(20):.1f},{by + S(100):.1f} {x1 - S(30):.1f},{by + S(150):.1f}" fill="none" stroke="{LINEN2}" stroke-width="{max(2, S(6)):.1f}" stroke-linecap="round"/>'
                 f'<path d="M{x0 - S(2):.1f},{by + S(22):.1f} L{x1 + S(6):.1f},{by + S(22):.1f}" stroke="{LINEN2}" stroke-width="{max(2, S(5)):.1f}" opacity=".7"/>')
    base = (f'<ellipse cx="{x:.1f}" cy="{y + S(6):.1f}" rx="{S(120):.1f}" ry="{S(22):.1f}" fill="#6a8a4a" opacity=".55"/>'
            + "".join(f'<ellipse cx="{x + S(dx):.1f}" cy="{y + S(dy):.1f}" rx="{S(rx):.1f}" ry="{S(rx * .55):.1f}" fill="#b8ae9c" stroke="{INK}" stroke-width="{max(2, S(4)):.1f}"/>'
                      for dx, dy, rx in ((-64, 0, 22), (52, 4, 18), (-20, 10, 14))))
    return post + beam + linen + base


def sky_wide(p):
    """The wide hold: big sky; far hills low; the foreground ridge he stands on (feet ~y 1720)."""
    far = (_sky(p, sun=(560, 1240), sun_r=700, core=110)
           + _clouds([(140, 260, 240), (820, 170, 260), (430, 560, 170), (1060, 520, 200), (-80, 780, 170), (760, 860, 150)])
           + _far_hills(1340))
    mid = (f'<path d="M-700,1500 Q-200,1400 300,1470 Q700,1390 1100,1460 Q1450,1410 1780,1480 L1780,2600 L-700,2600 Z" fill="#74c062"/>'
           + _grass_tufts(5, 60, (1470, 1600), col="#5aa852", size=(6, 12)))
    near = (f'<defs><linearGradient id="{p}-gnr" gradientUnits="userSpaceOnUse" x1="0" y1="1600" x2="0" y2="2500">'
            f'<stop offset="0" stop-color="#66b456"/><stop offset="1" stop-color="#4f9c48"/></linearGradient></defs>'
            f'<path d="M-700,1700 Q-100,1610 540,1650 Q1150,1610 1780,1700 L1780,2700 L-700,2700 Z" fill="url(#{p}-gnr)"/>'
            f'<path d="M-700,1700 Q-100,1610 540,1650 Q1150,1610 1780,1700" fill="none" stroke="#8ed47a" stroke-width="10" opacity=".8"/>'
            + _grass_tufts(9, 110, (1660, 2300), size=(12, 34)))
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def cross_hill(p):
    """The reveal: a green hill with a pale path winding up to one empty cross (foot ~ (700, 1300)), sun behind it."""
    far = (_sky(p, sun=(700, 820), sun_r=640, core=0)
           + _clouds([(120, 280, 230), (980, 240, 240), (360, 620, 150), (1160, 700, 170)])
           + _far_hills(1380, "#9ad686", "#b8e0aa"))
    hill = (f'<path d="M-700,1700 Q-100,1620 260,1480 Q520,1320 700,1300 Q900,1310 1120,1430 Q1400,1560 1780,1640 L1780,2700 L-700,2700 Z" fill="#7cc66a"/>'
            f'<path d="M-700,1700 Q-100,1620 260,1480 Q520,1320 700,1300 Q900,1310 1120,1430 Q1400,1560 1780,1640" fill="none" stroke="#a6e08e" stroke-width="12" opacity=".8"/>'
            # the path: wide at the bottom, thin at the summit
            f'<path d="M300,2700 Q420,2100 640,1800 Q820,1560 620,1440 Q600,1380 690,1312 L712,1312 Q660,1390 680,1440 Q900,1580 720,1820 Q560,2100 620,2700 Z" fill="#f2e2b8" opacity=".92"/>'
            + _grass_tufts(13, 70, (1420, 1900), x=(-600, 1680), col="#5aa852", size=(8, 18)))
    mid = hill + cross(700, 1310, .78) + '<g>' + _light(700, 940, 240, "#fff4c8") + '</g>'
    near = _grass_tufts(21, 40, (2150, 2600), size=(26, 40))
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def cu(p):
    """Close-up backdrop: soft sky, blurred clouds, a warm glow behind the head. Nothing sharp."""
    far = (_sky(p, sky=("#3a92e6", "#8ccaf2", "#e6f4fa", "#fff0c8"), sun=(700, 900), sun_r=760, core=0)
           + f'<defs><filter id="{p}-fb" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter></defs>'
           + f'<g filter="url(#{p}-fb)">{_clouds([(100, 420, 260), (980, 360, 240), (240, 1280, 200), (1000, 1380, 220)], op=.8)}'
           + f'{_far_hills(1760, "#8fcf7a", "#a9d9a0")}</g>')
    return [("far", .3, far), ("near", 1.0, '<rect x="0" y="0" width="1" height="1" fill="none"/>')]   # a depth-1 layer so the close-up zooms


def card(p):
    far = (_sky(p, sky=("#1e7ee8", "#5ab4f2", "#ffe6bc", "#ffd08a"), sun=(540, 1450), sun_r=700, core=0)
           + _clouds([(140, 300, 200), (920, 430, 220)]))
    mid = _far_hills(1580, "#86c870", "#a8d898") + cross(540, 1560, .34, cloth=True)   # mid depth, so the camera push reads
    near = _grass_tufts(31, 30, (1800, 2300), size=(14, 30))
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def cloud(p, o):
    """A drifting cloud (move it slowly with `move ... x=`); o.r radius, o.op opacity. Origin at its centre."""
    r, op = float(o.get("r", 180)), float(o.get("op", .9))
    return f'<g id="{p}"><g id="{p}-up">{_clouds([(0, 0, r)], op=op)}</g></g>'


def _light(*a, **k):
    import scenes
    return scenes.light(*a, **k)


def register():
    import scenes
    scenes.SCENES.setdefault("x47_sky", sky_wide)
    scenes.SCENES.setdefault("x47_cross", cross_hill)
    scenes.SCENES.setdefault("x47_cu", cu)
    scenes.SCENES.setdefault("x47_card", card)
    import props
    props.PROPS.setdefault("x47_cloud", cloud)
