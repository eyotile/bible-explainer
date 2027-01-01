"""x53 "The One" (Luke 15): a modern night overlook for Kai, and the parable Jesus told: green hills with the flock and one lamb
far off, a golden hillside where Jesus tells the story, a thorny cliff path at dusk, the lamb caught in thorns at night, the
golden road home. Code-drawn (no paid art), same storybook family as x51/x52 (bright, warm ink, soft gradients).

Scenes (layers far=sky .15, back .3, mid .6, near 1.0; "far" must be the opaque bottom layer (baked as JPG); feet line about y 1700-1800):
  x53_night       night overlook: violet-blue sky, moon top-left, stars, drifting cloud bands (sky layer), a far city with lit
                  windows, a low stone ledge (top y 1549 = feet 1800 - 151*1.0... see LEDGE_Y), a lamp post far right
  x53_night_cu    close-up backdrop: the same night, soft city bokeh, the ledge low in frame (nothing sharp behind the head)
  x53_hills       bright day: blue sky, clouds on two depths, rolling green hills, a white flock (baked) on the mid hill,
                  a rocky ridge on the far right where the lost lamb stands
  x53_teach       golden afternoon hillside for Jesus: warm sky, sun on the LEFT (never behind a head), soft hills, flock dots,
                  an olive tree at the right edge
  x53_teach_cu    the same, close-up backdrop (soft)
  x53_thorns      dusk cliff path: deep violet-to-orange sky, moon, far mountains, rocky cliffs, thorn bushes along the path
  x53_thorn_cu    the lamb's thicket at night: moonlit rocks, a dark thorn bush behind, thorny stems in front (near)
  x53_home        golden road home: sunset sky, a village with lit windows on a far hill, the flock waiting, a path, flowers
Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2416"


def _grad(p, gid, stops, y0=-600, y1=1500):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<defs><linearGradient id="{p}-{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">{s}</linearGradient></defs>'
            f'<rect x="-900" y="-900" width="2880" height="3800" fill="url(#{p}-{gid})"/>')


def _radial(p, gid, color, op=1.0):
    return (f'<defs><radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset=".4" stop-color="{color}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')


def _stars(n, y0, y1, seed, op=.9):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(-700, 1800):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.choice((3, 4, 5, 6))}" fill="#fff8e0" opacity="{r.uniform(.45, op):.2f}"/>'
                   for _ in range(n))


def _clouds(spots, c="#ffffff", op=.92):
    return "".join(f'<g opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .3:.0f}" fill="{c}"/>'
                   f'<ellipse cx="{x - w * .34:.0f}" cy="{y - w * .16:.0f}" rx="{w * .44:.0f}" ry="{w * .32:.0f}" fill="{c}"/>'
                   f'<ellipse cx="{x + w * .28:.0f}" cy="{y - w * .22:.0f}" rx="{w * .5:.0f}" ry="{w * .38:.0f}" fill="{c}"/></g>'
                   for x, y, w in spots)


def _bands(spots, c, op=.5):
    """Long thin night cloud bands."""
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .09:.0f}" fill="{c}" opacity="{op}"/>'
                   f'<ellipse cx="{x + w * .3:.0f}" cy="{y - w * .06:.0f}" rx="{w * .5:.0f}" ry="{w * .08:.0f}" fill="{c}" opacity="{op * .8:.2f}"/>'
                   for x, y, w in spots)


def _city(y, seed=5, body="#3a3f7a", win="#ffd98a", p=None, lights=()):
    r = random.Random(seed)
    out, x = "", -800
    while x < 1880:
        w, h = r.randint(70, 150), r.randint(60, 260)
        out += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h + 60}" fill="{body}"/>'
        for wx in range(x + 12, x + w - 14, 24):
            for wy in range(y - h + 16, y - 10, 30):
                if r.random() < .45:
                    out += f'<rect x="{wx}" y="{wy}" width="9" height="13" fill="{win}" opacity=".9"/>'
        x += w + r.randint(0, 20)
    return out


def _tufts(spots, c="#5a8a4a", w=6):
    return "".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="{c}" '
                   f'stroke-width="{w}" stroke-linecap="round"/>' for x, y in spots)


def _sheep(x, y, s=1.0, flip=1, ink=INK, wool="#fffdf6", face="#f6e6d6"):
    """A small white storybook sheep (white face, like our lost_lamb), feet at (x, y)."""
    w = "".join(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{wool}" stroke="{ink}" stroke-width="5"/>'
                for cx, cy, rr in ((-34, -58, 24), (-8, -70, 26), (20, -66, 24), (38, -52, 20), (-22, -40, 22), (10, -40, 24)))
    legs = "".join(f'<rect x="{lx}" y="-30" width="9" height="30" rx="4" fill="#6a5448"/>' for lx in (-30, -12, 12, 28))
    head = (f'<ellipse cx="-52" cy="-64" rx="17" ry="20" fill="{face}" stroke="{ink}" stroke-width="5"/>'
            f'<ellipse cx="-66" cy="-74" rx="10" ry="5" fill="#f2b8b0" stroke="{ink}" stroke-width="4" transform="rotate(-25 -66 -74)"/>'
            f'<circle cx="-48" cy="-80" r="11" fill="{wool}" stroke="{ink}" stroke-width="4"/>'
            f'<circle cx="-57" cy="-64" r="3" fill="{ink}"/><circle cx="-46" cy="-64" r="3" fill="{ink}"/>')
    return (f'<g transform="translate({x},{y}) scale({s * flip:.3f},{s:.3f})"><ellipse cx="0" cy="3" rx="46" ry="7" fill="#2a3a1a" opacity=".18"/>'
            f'{legs}{w}{head}</g>')


def _flock(spots, s=1.0, seed=3, ink=INK):
    r = random.Random(seed)
    return "".join(_sheep(x, y, s * r.uniform(.85, 1.1), r.choice((1, -1)), ink) for x, y in spots)


def _flock_band(n, x0, x1, y0, y1, s0, s1, seed, ink=INK):
    r = random.Random(seed)
    pts = sorted(((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)), key=lambda q: q[1])
    return "".join(_sheep(round(x), round(y), s0 + (s1 - s0) * (y - y0) / max(1, y1 - y0), r.choice((1, -1)), ink) for x, y in pts)


def _thorns(x, y, w, h, seed, c="#5a3a26", op=1.0, sw=7):
    """A tangle of thorny brambles: curved stems with small triangular thorns."""
    r = random.Random(seed)
    out = f'<g opacity="{op}">'
    for _ in range(9):
        x0 = x + r.uniform(-w / 2, w / 2)
        x1 = x0 + r.uniform(-w * .6, w * .6)
        yt = y - r.uniform(h * .4, h)
        cx = (x0 + x1) / 2 + r.uniform(-w * .3, w * .3)
        out += f'<path d="M{x0:.0f},{y} Q{cx:.0f},{yt - h * .4:.0f} {x1:.0f},{yt:.0f}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
        for k in range(5):
            t = (k + 1) / 6
            px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
            py = (1 - t) ** 2 * y + 2 * (1 - t) * t * (yt - h * .4) + t * t * yt
            a = r.uniform(0, math.tau)
            out += (f'<path d="M{px - 5 * math.cos(a + 1.6):.0f},{py - 5 * math.sin(a + 1.6):.0f} L{px + 16 * math.cos(a):.0f},{py + 16 * math.sin(a):.0f} '
                    f'L{px + 5 * math.cos(a + 1.6):.0f},{py + 5 * math.sin(a + 1.6):.0f} Z" fill="{c}"/>')
    return out + "</g>"


def _rock(x, y, w, h, c="#8a8aa0", ink=INK, sw=6):
    return (f'<path d="M{x - w / 2:.0f},{y} Q{x - w * .45:.0f},{y - h:.0f} {x:.0f},{y - h:.0f} Q{x + w * .5:.0f},{y - h * .9:.0f} {x + w / 2:.0f},{y} Z" '
            f'fill="{c}" stroke="{ink}" stroke-width="{sw}"/>'
            f'<path d="M{x - w * .2:.0f},{y - h * .7:.0f} Q{x:.0f},{y - h * .85:.0f} {x + w * .2:.0f},{y - h * .72:.0f}" fill="none" stroke="#ffffff" stroke-width="5" opacity=".35"/>')


# ------------------------------------------------------------------ Kai: night overlook with a stone ledge
LEDGE_Y = 1549          # ledge top; kai_sit at scale 1.0 has its feet at 1800 (seat 151 above the feet)
NIGHT_SKY = [(0, "#1c2458"), (.45, "#34408a"), (.8, "#5a62a8"), (1, "#8a86c0")]


def night(p, cu=False):
    import scenes
    sky = _grad(p, "sky", NIGHT_SKY, -700, 1450) + _stars(60, -600, 900, 21)
    sky += _radial(p, "moon", "#e8eeff")
    sky += (f'<circle cx="150" cy="300" r="260" fill="url(#{p}-moon)" opacity=".55"/>'
            f'<circle cx="150" cy="300" r="70" fill="#f4f2ff"/><circle cx="128" cy="286" r="14" fill="#dcdaf0"/><circle cx="170" cy="322" r="10" fill="#dcdaf0"/>')
    sky += _bands(((700, 200, 420), (-200, 520, 380), (1100, 640, 360), (420, 860, 300)), "#6a72b8", .55)
    if cu:
        far = _radial(p, "bk", "#ffe2a0")
        far += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>' for x, y, r, c, o in
                       ((80, 1180, 70, "#ffd98a", .35), (300, 1300, 46, "#ffe7b0", .3), (880, 1120, 90, "#ffd98a", .28),
                        (1020, 1340, 56, "#ffb8d0", .3), (620, 1260, 40, "#bfe0ff", .3), (-60, 1420, 90, "#ffd98a", .25),
                        (760, 1440, 60, "#ffe7b0", .25), (420, 1120, 30, "#ffd98a", .3)))
        near = (f'<rect x="-900" y="1820" width="2880" height="1200" fill="#4a4e7a"/>'
                + "".join(f'<rect x="{x}" y="1820" width="170" height="90" rx="14" fill="#9a9ab8" stroke="{INK}" stroke-width="6"/>' for x in range(-860, 1900, 172)))
        return [("far", .15, sky), ("back", .3, far), ("near", 1.0, near)]
    far = _city(1250, 9, "#2e3470", "#ffd98a")
    far += '<rect x="-900" y="1270" width="2880" height="700" fill="#2e3470"/>'
    mid = ('<path d="M-900,1400 Q-300,1340 300,1390 Q800,1430 1980,1370 L1980,2900 L-900,2900 Z" fill="#3e4580"/>'
           + "".join(f'<g><rect x="{x - 9}" y="{y}" width="18" height="{1420 - y}" fill="#262c5a"/>'
                     f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .9:.0f}" fill="#2e3a70"/><ellipse cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" rx="{r * .6:.0f}" ry="{r * .5:.0f}" fill="#38467e"/></g>'
                     for x, y, r in ((-260, 1160, 170), (1320, 1140, 190))))
    lamp = ('<g transform="translate(1010,1800)"><rect x="-12" y="-900" width="24" height="900" fill="#262a44" stroke="#1a1c2c" stroke-width="4"/>'
            '<path d="M-34,-900 L34,-900 L22,-980 L-22,-980 Z" fill="#262a44"/><rect x="-26" y="-966" width="52" height="60" rx="8" fill="#ffe7a8"/>'
            '<path d="M-40,-988 L40,-988 L0,-1020 Z" fill="#262a44"/></g>')
    light = scenes.light(1010, 867, 170, "#ffe2a0")
    near = ('<path d="M-900,1520 L1980,1520 L1980,2900 L-900,2900 Z" fill="#4e5888"/>'
            + "".join(f'<rect x="{x}" y="{LEDGE_Y}" width="170" height="84" rx="14" fill="#b8b8cc" stroke="{INK}" stroke-width="6"/>' for x in range(-860, 1900, 172))
            + "".join(f'<rect x="{x}" y="{LEDGE_Y + 82}" width="170" height="84" rx="14" fill="#a2a2ba" stroke="{INK}" stroke-width="6"/>' for x in range(-946, 1900, 172))
            + '<path d="M-900,1714 L1980,1714 L1980,2900 L-900,2900 Z" fill="#5e6894"/>'
            + f'<ellipse cx="1010" cy="1812" rx="170" ry="24" fill="#ffe7a8" opacity=".3"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="12" fill="#8a94c0" opacity=".5"/>' for x, y, rx in ((140, 1900, 150), (720, 1960, 120), (380, 2080, 160)))
            + lamp + light)
    return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ The parable: green hills, the flock, one far off
def hills(p):
    sky = _grad(p, "sky", [(0, "#2f8ae4"), (.5, "#6cb8f0"), (1, "#d8f0ff")], -700, 1300)
    sky += _clouds(((60, 260, 200), (760, 160, 240), (1240, 420, 170), (420, 520, 130)))
    far = _clouds(((-260, 700, 150), (560, 760, 120), (1180, 820, 140)), "#ffffff", .8)
    far += '<path d="M-900,1120 Q-300,980 250,1080 Q620,1140 980,1040 Q1400,950 1980,1090 L1980,2900 L-900,2900 Z" fill="#9ccf8a"/>'
    far += _flock_band(16, -150, 700, 1090, 1150, .28, .34, 5)
    mid = ('<path d="M-900,1280 Q-200,1160 360,1250 Q760,1310 1100,1220 Q1500,1150 1980,1270 L1980,2900 L-900,2900 Z" fill="#7cc46a"/>'
           # rocky ridge on the right: where the one strayed
           + _rock(1010, 1250, 260, 150, "#a8a4b0") + _rock(1160, 1260, 200, 120, "#9a96a4") + _rock(880, 1262, 140, 70, "#b4b0bc")
           + _thorns(1240, 1262, 220, 110, 4, "#6a4a30", .9, 6)
           + _sheep(1010, 1108, .7, -1))          # the one that wandered off, alone on the rocks
    mid += _flock_band(30, -250, 620, 1270, 1380, .42, .55, 8)
    near = ('<path d="M-900,1500 Q100,1430 640,1480 Q1200,1530 1980,1460 L1980,2900 L-900,2900 Z" fill="#86d070" stroke="#3e6a2e" stroke-width="6"/>'
            '<path d="M-900,1660 Q300,1600 820,1650 Q1300,1690 1980,1640 L1980,2900 L-900,2900 Z" fill="#74c05e" opacity=".75"/>'
            + _tufts([(60, 1560), (300, 1640), (880, 1580), (1020, 1720), (140, 1860), (960, 1920), (520, 2000)], "#4e8a3e")
            + _flock(((-40, 1700), (120, 1770), (250, 1690), (420, 1790), (40, 1880), (300, 1900)), 1.15, 12)
            + '<rect x="-900" y="-900" width="2880" height="3800" fill="#fff2c0" opacity=".05"/>')
    return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ Jesus tells the story: golden hillside
def teach(p, cu=False):
    sky = _grad(p, "sky", [(0, "#4a9ae8"), (.45, "#8cc6f0"), (.78, "#ffe0b0"), (1, "#ffcf8a")], -700, 1400)
    sky += _radial(p, "sun", "#fff4c8")
    sky += f'<circle cx="-40" cy="700" r="560" fill="url(#{p}-sun)"/><circle cx="-10" cy="720" r="110" fill="#fffbe8" opacity=".9"/>'
    sky += _clouds(((760, 240, 190), (280, 160, 150), (1200, 520, 160)), "#fff8ee", .9)
    if cu:
        far = ('<path d="M-900,1300 Q-200,1180 400,1270 Q900,1330 1980,1240 L1980,2900 L-900,2900 Z" fill="#a6d48e" opacity=".9"/>'
               + _flock_band(10, 650, 1500, 1260, 1320, .3, .36, 9))
        mid = ('<path d="M-900,1560 Q0,1470 600,1530 Q1200,1590 1980,1520 L1980,2900 L-900,2900 Z" fill="#86c870"/>'
               # olive tree at the right edge, well clear of the head
               + '<g transform="translate(1230,1560)"><path d="M-14,0 Q-30,-180 10,-320 Q30,-200 20,0 Z" fill="#7a5a3a" stroke="#3e2416" stroke-width="6"/>'
               + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="{c}"/>' for x, y, r, c in
                         ((-80, -360, 120, "#8aa86a"), (40, -420, 130, "#7a9a5e"), (-10, -300, 110, "#94b474"), (110, -320, 90, "#86a468")))
               + '</g>')
        near = ('<path d="M-900,2060 Q100,2020 640,2050 Q1200,2080 1980,2040 L1980,2900 L-900,2900 Z" fill="#92d47a" stroke="#4a7a36" stroke-width="6"/>'
                + '<rect x="-900" y="-900" width="2880" height="3800" fill="#ffd27a" opacity=".05"/>')
        # the characters sit in the LAST layer: a close-up scene still needs a depth-1.0 layer or they parallax and blur with "mid"
        return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]
    far = ('<path d="M-900,1180 Q-300,1060 300,1150 Q700,1210 1050,1120 Q1450,1040 1980,1160 L1980,2900 L-900,2900 Z" fill="#a6d48e"/>'
           + _flock_band(18, 500, 1500, 1140, 1210, .3, .36, 9))
    mid = ('<path d="M-900,1380 Q-100,1270 450,1350 Q900,1410 1980,1320 L1980,2900 L-900,2900 Z" fill="#8cca72"/>'
           + _flock_band(14, 650, 1500, 1350, 1440, .45, .55, 14)
           + '<g transform="translate(1200,1390)"><path d="M-16,0 Q-34,-200 12,-360 Q34,-220 22,0 Z" fill="#7a5a3a" stroke="#3e2416" stroke-width="6"/>'
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="{c}"/>' for x, y, r, c in
                     ((-90, -400, 130, "#8aa86a"), (40, -470, 140, "#7a9a5e"), (-10, -340, 120, "#94b474"), (120, -360, 96, "#86a468")))
           + '</g>')
    near = ('<path d="M-900,1620 Q100,1560 640,1600 Q1200,1650 1980,1580 L1980,2900 L-900,2900 Z" fill="#92d47a" stroke="#4a7a36" stroke-width="6"/>'
            + _tufts([(80, 1680), (300, 1760), (860, 1700), (1000, 1820), (160, 1960), (940, 2020)], "#5a9a46")
            + '<rect x="-900" y="-900" width="2880" height="3800" fill="#ffd27a" opacity=".07"/>')
    return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ the search: thorny cliff path at dusk
DUSK_SKY = [(0, "#2a2a6a"), (.4, "#5a3f8a"), (.72, "#c8608a"), (.9, "#f29a6a"), (1, "#ffc88a")]


def thorns(p):
    sky = _grad(p, "sky", DUSK_SKY, -700, 1350) + _stars(36, -600, 500, 31)
    sky += _radial(p, "moon", "#fff2dc")
    sky += f'<circle cx="880" cy="260" r="220" fill="url(#{p}-moon)" opacity=".5"/><circle cx="880" cy="260" r="58" fill="#fff6e6"/>'
    sky += _bands(((300, 380, 380), (1100, 520, 320), (-300, 640, 300)), "#8a5a9a", .6)
    far = ('<path d="M-900,1200 L-500,900 L-260,1060 L60,820 L380,1040 L640,880 L900,1060 L1200,860 L1500,1080 L1980,940 L1980,2900 L-900,2900 Z" fill="#6a4a86"/>'
           '<path d="M60,820 L0,880 L110,870 Z M640,880 L600,930 L690,920 Z M1200,860 L1150,910 L1250,905 Z" fill="#e8c8e0" opacity=".6"/>')
    mid = ('<path d="M-900,1330 Q-400,1250 0,1310 L200,1200 L420,1300 Q800,1260 1100,1330 L1300,1230 L1980,1320 L1980,2900 L-900,2900 Z" fill="#6a5a7a"/>'
           + _rock(200, 1330, 300, 170, "#7a6a8a") + _rock(1300, 1340, 340, 160, "#7a6a8a")
           + _thorns(-100, 1340, 300, 160, 7, "#3e2a2a", .9, 7) + _thorns(760, 1330, 260, 130, 9, "#3e2a2a", .85, 6))
    near = ('<path d="M-900,1560 Q200,1500 700,1540 Q1200,1580 1980,1530 L1980,2900 L-900,2900 Z" fill="#8a7a8a" stroke="' + INK + '" stroke-width="6"/>'
            # cliff edge drop on the right (dark gap) and the narrow path
            + '<path d="M-900,1640 Q300,1600 900,1650 Q1300,1680 1980,1640 L1980,2900 L-900,2900 Z" fill="#9a8a92"/>'
            + '<path d="M-900,1860 Q400,1820 1980,1880 L1980,2900 L-900,2900 Z" fill="#7a6a78"/>'
            + _rock(-40, 1700, 180, 120, "#a898a8") + _rock(1080, 1690, 220, 140, "#a898a8")
            + _thorns(160, 1720, 260, 190, 3, "#4a2e22", 1, 8) + _thorns(1240, 1730, 300, 220, 5, "#4a2e22", 1, 8)
            + _thorns(560, 2000, 360, 200, 6, "#3a2418", 1, 9))
    return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def thorn_cu(p):
    sky = _grad(p, "sky", [(0, "#1e2256"), (.55, "#3a3c80"), (1, "#6a5a9a")], -700, 1500) + _stars(44, -600, 1000, 41)
    sky += _radial(p, "moon", "#eef0ff")
    sky += f'<circle cx="170" cy="380" r="240" fill="url(#{p}-moon)" opacity=".5"/><circle cx="170" cy="380" r="62" fill="#f4f2ff"/>'
    sky += _bands(((800, 300, 360), (300, 700, 300)), "#5a5ea8", .55)
    far = (_rock(-100, 1500, 700, 520, "#4a4a72", "#231d3e") + _rock(1150, 1480, 760, 560, "#4a4a72", "#231d3e")
           + '<path d="M-900,1440 L1980,1440 L1980,2900 L-900,2900 Z" fill="#3e3e66"/>')
    mid = (_thorns(540, 1600, 900, 420, 12, "#2e2036", 1, 9) + _thorns(120, 1620, 400, 300, 13, "#2e2036", .9, 8)
           + _thorns(980, 1620, 420, 320, 14, "#2e2036", .9, 8)
           + '<path d="M-900,1580 Q200,1540 700,1570 Q1200,1600 1980,1560 L1980,2900 L-900,2900 Z" fill="#5a5878"/>')
    near = ('<path d="M-900,1760 Q300,1720 900,1760 Q1300,1790 1980,1750 L1980,2900 L-900,2900 Z" fill="#6a6888" stroke="#231d3e" stroke-width="6"/>'
            + _thorns(60, 2060, 300, 260, 21, "#3a2418", 1, 10) + _thorns(1040, 2080, 320, 280, 22, "#3a2418", 1, 10)
            + _rock(760, 1830, 180, 90, "#8a88a8", "#231d3e"))
    return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ the road home, golden
def home(p, card=False):
    import scenes
    sky = _grad(p, "sky", [(0, "#4a8ee0"), (.42, "#9cc4ec"), (.72, "#ffd8a8"), (1, "#ffb870")], -700, 1350)
    sky += _radial(p, "sun", "#fff4c8")
    sky += f'<circle cx="540" cy="1080" r="700" fill="url(#{p}-sun)"/><circle cx="540" cy="1100" r="120" fill="#fffbe8" opacity=".95"/>'
    sky += _clouds(((120, 300, 180), (880, 200, 210), (660, 560, 120), (-200, 600, 140)), "#fff6ea", .9)
    far = ('<path d="M-900,1160 Q-300,1040 250,1130 Q620,1190 980,1090 Q1400,1000 1980,1140 L1980,2900 L-900,2900 Z" fill="#b2d88e"/>')
    # a little village with lit windows on the far hill (right)
    vil = ""
    for k, (x, y, w, h) in enumerate(((860, 1110, 90, 70), (960, 1100, 80, 80), (1060, 1120, 100, 64), (780, 1124, 70, 56))):
        vil += (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#f2dcb4" stroke="{INK}" stroke-width="4"/>'
                f'<rect x="{x - 6}" y="{y - h - 14}" width="{w + 12}" height="16" fill="#d8b890" stroke="{INK}" stroke-width="4"/>'
                f'<rect x="{x + w * .4:.0f}" y="{y - h * .6:.0f}" width="14" height="18" fill="#ffcf6a"/>')
        vil += scenes.light(x + w * .4 + 7, y - h * .6 + 9, 30, "#ffd27a")
    far += vil
    mid = ('<path d="M-900,1330 Q-100,1220 450,1300 Q900,1360 1980,1280 L1980,2900 L-900,2900 Z" fill="#94cc76"/>'
           + _flock_band(26 if card else 20, 620, 1500, 1300, 1390, .4, .5, 17))
    near = ('<path d="M-900,1580 Q100,1520 640,1560 Q1200,1610 1980,1540 L1980,2900 L-900,2900 Z" fill="#8ed076" stroke="#4a7a36" stroke-width="6"/>'
            + '<path d="M-900,1700 Q300,1660 1980,1720 L1980,1800 Q300,1760 -900,1790 Z" fill="#f2e2bc" stroke="#c8b488" stroke-width="5"/>'
            + _tufts([(60, 1620), (300, 1650), (860, 1640), (1000, 1860), (160, 1920), (940, 1980)], "#5a9a46")
            + '<rect x="-900" y="-900" width="2880" height="3800" fill="#ffc870" opacity=".08"/>')
    return [("far", .15, sky), ("back", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def register():
    import palette
    import scenes
    scenes.SCENES.setdefault("x53_night", lambda p: night(p))
    scenes.SCENES.setdefault("x53_night_cu", lambda p: night(p, cu=True))
    scenes.SCENES.setdefault("x53_hills", hills)
    scenes.SCENES.setdefault("x53_teach", lambda p: teach(p))
    scenes.SCENES.setdefault("x53_teach_cu", lambda p: teach(p, cu=True))
    scenes.SCENES.setdefault("x53_thorns", thorns)
    scenes.SCENES.setdefault("x53_thorn_cu", thorn_cu)
    scenes.SCENES.setdefault("x53_home", lambda p: home(p))
    scenes.SCENES.setdefault("x53_home_card", lambda p: home(p, card=True))
    palette.MOODS.setdefault("x53_night", dict(top="#1c2458", bot="#8a86c0", haze="#5a62a8", rim="#c8d4ff", tint="#262a5a",
                                               ink="#231d3e", grade="#6a72c0", g=0.08))
    palette.MOODS.setdefault("x53_day", dict(top="#2f8ae4", bot="#d8f0ff", haze="#e2f2fa", rim="#fff2c8", tint="#4b4f8f",
                                             ink="#3e2416", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x53_gold", dict(top="#4a9ae8", bot="#ffcf8a", haze="#fff0d0", rim="#fff4c0", tint="#8a6a9a",
                                              ink="#3e2416", grade="#ffefd0", g=0.05))
    palette.MOODS.setdefault("x53_dusk", dict(top="#2a2a6a", bot="#ffc88a", haze="#a86a9a", rim="#ffc8a0", tint="#3a2a5a",
                                              ink="#2a1e2e", grade="#c87a9a", g=0.08))
    palette.MOODS.setdefault("x53_thornnight", dict(top="#1e2256", bot="#6a5a9a", haze="#4a4a80", rim="#d8dcff", tint="#22224a",
                                                    ink="#231d3e", grade="#5a62b0", g=0.1))
