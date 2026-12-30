"""x42 "Neither Do I" (John 8:2-11): the temple court on a bright morning, code-drawn (no paid art).

House style: 3-stop blue sky with clouds, green hills and Jerusalem rooftops past a cream colonnade with gold capitals,
warm sandstone flagstones; the later beats get a warmer, glowing variant. Layers: far .3, mid .65, near 1.0.
Scenes:
  x42_court        the open court: colonnades left and right, the gate porch far back, flagstones, light pools
  x42_court_warm   the same court in warmer, brighter light (the court empties; payoff)
  x42_court_cu     close-up backdrop: soft sky, hills and out-of-focus column shapes only at the edges (nothing behind heads)
  x42_court_cu_warm
  x42_gate         a sunlit gate arch on the right (she walks out through it), warm light spilling in
  x42_card         bright sky for the verse card (white text reads)
Props (feet/centre at y=0, wrapped <g id=p><g id=p-up>):
  x42_stone   one rough stone (o.r radius); a stone in a fist or on the floor
  x42_dust    a patch of pale dust on the flagstones with abstract finger strokes (never letters) and a few pebbles
  x42_ghost   a dashed, empty outline of a man (the one they did not bring)
  x42_step    a low stone step/bench (list it AFTER a puppet to hide the legs)
Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2416"

PAL = {
    "day": dict(sky=("#2f8fe6", "#7cc4f2", "#d8f0fa", "#fff0c8"), sun=(820, 260), hill=("#7cc46a", "#5aa85a"), roof="#f2dcb0",
                roof2="#e2c08e", col="#fff4dc", col2="#eedcb8", cap="#f2c040", wall="#f6e2bc", floor="#f2d6a2", floor2="#e8c48a",
                joint="#d2a870", pool="#fff6d8", pool_a=.35),
    "warm": dict(sky=("#3f9ae8", "#9ad2f2", "#ffe6c8", "#ffd090"), sun=(760, 520), hill=("#8ccc6a", "#6ab45a"), roof="#f8dcb0",
                 roof2="#eac28e", col="#fff6e2", col2="#f2d8b0", cap="#ffc84a", wall="#fae0b8", floor="#f8d8a0", floor2="#efc488",
                 joint="#d8a46a", pool="#fff0c0", pool_a=.5),
}


def _sky(p, P):
    a, b, c, d = P["sky"]
    sx, sy = P["sun"]
    return (f'<defs><linearGradient id="{p}-gsky" gradientUnits="userSpaceOnUse" x1="0" y1="-600" x2="0" y2="1300">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".4" stop-color="{b}"/><stop offset=".78" stop-color="{c}"/>'
            f'<stop offset="1" stop-color="{d}"/></linearGradient>'
            f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffdf0" stop-opacity="1"/>'
            f'<stop offset=".35" stop-color="#fff2c0" stop-opacity=".55"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-gsky)"/>'
            f'<circle cx="{sx}" cy="{sy}" r="520" fill="url(#{p}-gsun)"/><circle cx="{sx}" cy="{sy}" r="70" fill="#fffef4"/>')


def _clouds(spec, c="#ffffff"):
    out = ""
    for x, y, r in spec:
        out += (f'<g opacity=".92"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .34:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x - r * .35:.0f}" cy="{y - r * .16:.0f}" rx="{r * .45:.0f}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x + r * .25:.0f}" cy="{y - r * .24:.0f}" rx="{r * .4:.0f}" ry="{r * .32:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x}" cy="{y + r * .14:.0f}" rx="{r * .9:.0f}" ry="{r * .12:.0f}" fill="#cfe2f6" opacity=".5"/></g>')
    return out


def _hills(P, y0=1000):
    h1, h2 = P["hill"]
    return (f'<path d="M-600,{y0 + 40} Q-200,{y0 - 120} 200,{y0 - 30} Q560,{y0 - 160} 900,{y0 - 50} Q1300,{y0 - 140} 1700,{y0 - 20} L1700,1500 L-600,1500 Z" fill="{h2}" opacity=".75"/>'
            f'<path d="M-600,{y0 + 90} Q-100,{y0 - 30} 300,{y0 + 40} Q700,{y0 - 60} 1100,{y0 + 30} Q1400,{y0 - 20} 1700,{y0 + 50} L1700,1500 L-600,1500 Z" fill="{h1}"/>')


def _roofs(P, y0=1080, seed=3):
    r = random.Random(seed)
    out = ""
    x = -560
    while x < 1680:
        w, h = r.randint(90, 170), r.randint(60, 150)
        c = P["roof"] if r.random() < .55 else P["roof2"]
        out += (f'<rect x="{x}" y="{y0 - h}" width="{w}" height="{h + 200}" fill="{c}" stroke="{INK}" stroke-width="4" opacity=".95"/>'
                f'<rect x="{x + w * .3:.0f}" y="{y0 - h + 22}" width="{w * .18:.0f}" height="{w * .2:.0f}" rx="5" fill="#8a6a5a" opacity=".55"/>')
        x += w + r.randint(-10, 16)
    return out


def _column(x, y0, y1, P, w=110):
    return (f'<rect x="{x - w / 2:.0f}" y="{y0}" width="{w}" height="{y1 - y0}" fill="{P["col"]}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - w / 2 + w * .62:.0f}" y="{y0}" width="{w * .3:.0f}" height="{y1 - y0}" fill="{P["col2"]}"/>'
            + "".join(f'<path d="M{x - w / 2 + w * k:.0f},{y0 + 20} L{x - w / 2 + w * k:.0f},{y1 - 20}" stroke="{P["col2"]}" stroke-width="5"/>' for k in (.25, .45))
            + f'<rect x="{x - w / 2 - 18:.0f}" y="{y0 - 40}" width="{w + 36}" height="46" rx="6" fill="{P["cap"]}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x - w / 2 - 14:.0f}" y="{y1 - 10}" width="{w + 28}" height="30" rx="4" fill="{P["col2"]}" stroke="{INK}" stroke-width="5"/>')


def _portico(x0, x1, P, cols, y0=560, y1=1470):
    """A colonnade with a roof beam from x0 to x1."""
    beam = (f'<rect x="{x0}" y="{y0 - 120}" width="{x1 - x0}" height="86" fill="{P["wall"]}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x0}" y="{y0 - 50}" width="{x1 - x0}" height="16" fill="{P["cap"]}" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<rect x="{xx}" y="{y0 - 104}" width="34" height="20" rx="4" fill="{P["cap"]}" opacity=".85"/>' for xx in range(int(x0) + 20, int(x1) - 30, 70)))
    shade = f'<rect x="{x0}" y="{y0 - 34}" width="{x1 - x0}" height="{y1 - y0 + 34}" fill="#c89a6a" opacity=".28"/>'
    return shade + beam + "".join(_column(c, y0, y1, P) for c in cols)


def _gateporch(P, x=540, y=1450, s=1.0, bright=False):
    """The far gate porch (Nicanor-like) in the middle distance: steps, an arch, a lit opening."""
    S = lambda v: v * s
    glow = '#fff8de' if bright else '#ffeec0'
    return (f'<rect x="{x - S(300):.0f}" y="{y - S(520):.0f}" width="{S(600):.0f}" height="{S(520):.0f}" fill="{P["wall"]}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - S(330):.0f}" y="{y - S(560):.0f}" width="{S(660):.0f}" height="{S(50):.0f}" fill="{P["cap"]}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x - S(120):.0f},{y:.0f} L{x - S(120):.0f},{y - S(280):.0f} Q{x:.0f},{y - S(400):.0f} {x + S(120):.0f},{y - S(280):.0f} L{x + S(120):.0f},{y:.0f} Z" fill="{glow}" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<rect x="{x - S(330) - k * 26:.0f}" y="{y - 4 + k * 18:.0f}" width="{S(660) + k * 52:.0f}" height="20" fill="{P["col2"]}" stroke="{INK}" stroke-width="3"/>' for k in range(3)))


def _floor(p, P, y0=1440, pools=((540, 1640, 640, 150),)):
    out = (f'<defs><linearGradient id="{p}-gfl" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="2400">'
           f'<stop offset="0" stop-color="{P["floor2"]}"/><stop offset=".35" stop-color="{P["floor"]}"/><stop offset="1" stop-color="{P["floor2"]}"/></linearGradient>'
           f'<radialGradient id="{p}-gpool"><stop offset="0" stop-color="{P["pool"]}" stop-opacity="{P["pool_a"]}"/>'
           f'<stop offset="1" stop-color="{P["pool"]}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect x="-600" y="{y0}" width="2280" height="1300" fill="url(#{p}-gfl)"/>')
    # flagstone rows in perspective: rows get taller towards the camera
    y, h, k = y0, 40, 0
    while y < 2500:
        out += f'<path d="M-600,{y:.0f} L1700,{y:.0f}" stroke="{P["joint"]}" stroke-width="{3 + h / 40:.1f}" opacity=".6"/>'
        off = (k % 2) * .5
        n = 9
        for i in range(-2, n + 3):
            xa = 540 + (i + off - n / 2) * (150 + (y - y0) * .55)
            out += f'<path d="M{xa:.0f},{y:.0f} L{xa:.0f},{y + h:.0f}" stroke="{P["joint"]}" stroke-width="{2.5 + h / 50:.1f}" opacity=".5"/>'
        y += h
        h *= 1.32
        k += 1
    for x, yy, rx, ry in pools:
        out += f'<ellipse cx="{x}" cy="{yy}" rx="{rx}" ry="{ry}" fill="url(#{p}-gpool)"/>'
    return out


def court(p, phase="day", cu=False):
    P = PAL[phase]
    far = _sky(p, P) + _clouds([(120, 240, 230), (760, 150, 250), (420, 470, 160), (1040, 420, 180)]) + _hills(P)
    far += _roofs(P, 1110)
    if cu:   # close-up: only soft, blurred columns at the very edges, nothing behind heads
        mid = (f'<defs><filter id="{p}-fb" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur stdDeviation="14"/></filter></defs>'
               f'<g filter="url(#{p}-fb)" opacity=".85">{_column(-120, 420, 1500, P, 160)}{_column(1200, 420, 1500, P, 160)}</g>')
        near = _floor(p, P, 1460, pools=((540, 1600, 700, 180),))
        return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]
    mid = (_gateporch(P, 540, 1440, .78, phase == "warm")
           + _portico(-620, 250, P, (-500, -270, -40, 190))
           + _portico(830, 1700, P, (890, 1120, 1350, 1580)))
    near = _floor(p, P, 1450)
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def gate(p):
    P = PAL["warm"]
    far = _sky(p, P) + _clouds([(160, 260, 220), (700, 180, 240), (1060, 470, 170)]) + _hills(P) + _roofs(P, 1110, 7)
    mid = (_portico(-620, 320, P, (-500, -270, -40, 200))
           # the great gate on the right: a tall arch full of morning light and the green world outside
           + f'<rect x="620" y="560" width="760" height="910" fill="{P["wall"]}" stroke="{INK}" stroke-width="7"/>'
           + f'<rect x="590" y="520" width="820" height="56" fill="{P["cap"]}" stroke="{INK}" stroke-width="6"/>'
           + f'<path d="M760,1470 L760,900 Q930,700 1100,900 L1100,1470 Z" fill="#fff6dc" stroke="{INK}" stroke-width="7"/>'
           + f'<path d="M780,1470 L780,1210 Q930,1150 1080,1210 L1080,1470 Z" fill="#9ad47a"/>'
           + f'<path d="M780,1300 Q930,1250 1080,1300" fill="none" stroke="#6ab45a" stroke-width="10"/>'
           + scenes_light(930, 1000, 260, "#fff4c8"))
    near = _floor(p, P, 1450, pools=((900, 1600, 520, 160), (400, 1700, 500, 140)))
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def scenes_light(*a, **k):
    import scenes
    return scenes.light(*a, **k)


def card(p):
    P = dict(PAL["warm"], sky=("#1e7ee8", "#5ab4f2", "#ffe0b0", "#ffc070"), sun=(540, 1180))
    far = _sky(p, P) + _clouds([(140, 300, 200), (900, 420, 220)]) + _hills(P, 1500)
    return [("far", .3, far)]


# ------------------------------------------------------------------ props
def stone(p, o):
    r = float(o.get("r", 22))
    rnd = random.Random(int(o.get("seed", 1)))
    pts = []
    for i in range(9):
        a = i / 9 * math.tau
        rr = r * rnd.uniform(.82, 1.12)
        pts.append(f"{math.cos(a) * rr * 1.15:.1f},{math.sin(a) * rr * .85 - r * .8:.1f}")
    return (f'<g id="{p}"><g id="{p}-up"><ellipse cx="0" cy="{-r * .05:.1f}" rx="{r * 1.1:.1f}" ry="{r * .25:.1f}" fill="#7a5a3a" opacity=".25"/>'
            f'<polygon points="{" ".join(pts)}" fill="#b8b0a4" stroke="{INK}" stroke-width="{max(2.5, r * .16):.1f}" stroke-linejoin="round"/>'
            f'<ellipse cx="{-r * .35:.1f}" cy="{-r * 1.15:.1f}" rx="{r * .4:.1f}" ry="{r * .2:.1f}" fill="#ecE6dc" opacity=".8"/></g></g>')


def dust(p, o):
    """Pale dust on the stones with abstract finger strokes (loops and waves, never letters)."""
    w = float(o.get("w", 260))
    strokes = ("M-80,-6 q20,-18 40,0 t40,0 t40,0", "M-60,14 c10,-20 40,-20 46,0 s30,16 50,-6", "M-20,-24 q30,-10 60,6",
               "M30,22 q24,-14 52,0")
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="0" rx="{w / 2:.0f}" ry="{w * .2:.0f}" fill="#fff0cc" opacity=".75"/>'
            f'<ellipse cx="10" cy="4" rx="{w * .36:.0f}" ry="{w * .13:.0f}" fill="#fff8e2" opacity=".8"/>'
            + "".join(f'<path d="{d}" fill="none" stroke="#b88a56" stroke-width="6" stroke-linecap="round" opacity=".75"/>' for d in strokes)
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c9a77a" stroke="{INK}" stroke-width="2"/>' for x, y, r in ((-110, 10, 6), (96, -12, 5), (120, 18, 7)))
            + '</g></g>')


def ghost(p, o):
    """A dashed outline of a man who is not there (Leviticus 20:10 names both)."""
    s = float(o.get("s", 1.0))
    d = (f"M{-70 * s:.0f},0 L{-90 * s:.0f},{-330 * s:.0f} Q{-100 * s:.0f},{-430 * s:.0f} {-40 * s:.0f},{-450 * s:.0f} "
         f"L{40 * s:.0f},{-450 * s:.0f} Q{100 * s:.0f},{-430 * s:.0f} {90 * s:.0f},{-330 * s:.0f} L{70 * s:.0f},0 Z")
    return (f'<g id="{p}"><g id="{p}-up" opacity=".85">'
            f'<path d="{d}" fill="#ffffff" fill-opacity=".18" stroke="#ffffff" stroke-width="{7 * s:.1f}" stroke-dasharray="{22 * s:.0f} {16 * s:.0f}" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="{-520 * s:.0f}" r="{70 * s:.0f}" fill="#ffffff" fill-opacity=".18" stroke="#ffffff" stroke-width="{7 * s:.1f}" stroke-dasharray="{22 * s:.0f} {16 * s:.0f}"/>'
            f'<text x="0" y="{-500 * s:.0f}" font-family="Montserrat, Arial, sans-serif" font-weight="800" font-size="{90 * s:.0f}" fill="#ffffff" text-anchor="middle" opacity=".9">?</text>'
            '</g></g>')


def step(p, o):
    w = float(o.get("w", 300))
    return (f'<g id="{p}"><g id="{p}-up"><rect x="{-w / 2:.0f}" y="-120" width="{w:.0f}" height="124" rx="10" fill="#d8ccbc" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{-w / 2:.0f}" y="-120" width="{w:.0f}" height="26" rx="8" fill="#ece2d4" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{-w / 4:.0f},-94 L{-w / 4:.0f},0 M{w / 5:.0f},-94 L{w / 5:.0f},0" stroke="#b8aa98" stroke-width="5"/></g></g>')


def register():
    import palette
    import props
    import scenes
    scenes.SCENES.setdefault("x42_court", lambda p: court(p))
    scenes.SCENES.setdefault("x42_court_warm", lambda p: court(p, "warm"))
    scenes.SCENES.setdefault("x42_court_cu", lambda p: court(p, cu=True))
    scenes.SCENES.setdefault("x42_court_cu_warm", lambda p: court(p, "warm", cu=True))
    scenes.SCENES.setdefault("x42_gate", gate)
    scenes.SCENES.setdefault("x42_card", card)
    for k, f in (("x42_stone", stone), ("x42_dust", dust), ("x42_ghost", ghost), ("x42_step", step)):
        props.PROPS.setdefault(k, f)
    palette.MOODS.setdefault("x42_morning", dict(top="#2f8fe6", bot="#fff0c8", haze="#e2f2fa", rim="#fff2c8", tint="#4b4f8f",
                                                 ink="#3e2416", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x42_warm", dict(top="#3f9ae8", bot="#ffd090", haze="#ffeed0", rim="#fff0b8", tint="#7a5a8a",
                                              ink="#3e2416", grade="#fff4e0", g=0.03))
    palette.MOODS.setdefault("x42_glory", dict(top="#4aa0ea", bot="#ffe0a0", haze="#fff0d0", rim="#fff4c0", tint="#8a6a9a",
                                               ink="#3e2416", grade="#ffefd0", g=0.05))
