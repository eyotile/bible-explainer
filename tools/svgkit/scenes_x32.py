"""x32 "Come Down" (Luke 19:1-10): Jericho in gold afternoon light with teal shadows.
Scenes: the Jericho street (sandstone houses, palms, green hills, a big sycamore at the right), a street close-up backdrop,
the view up into the sycamore canopy, and Zacchaeus' house courtyard at golden hour (the payoff: warmer and brighter).
Props: the sycamore (trunk + back canopy) and its front leaves (listed after a puppet, they hide him in the branches),
a crowd of silhouettes, the tax table, the dinner table, single coins (they slide) and coin piles.
Moods x32_gold, x32_warm, x32_tree. Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2414"
TEAL = "#2f8f9a"


def _grad(p, gid, stops, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{p}-{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def _radial(p, gid, c, op=.8, c2=None):
    c2 = c2 or c
    return (f'<radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{c}" stop-opacity="{op}"/>'
            f'<stop offset=".42" stop-color="{c2}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient>')


def _rays(p, op=".16", col="#fff1c8", step=16, w=6, gid="rays"):
    return (f'<g id="{p}-{gid}">' + "".join(
        f'<path d="M0,0 L{2000 * math.cos(math.radians(a)):.0f},{2000 * math.sin(math.radians(a)):.0f} '
        f'L{2000 * math.cos(math.radians(a + w)):.0f},{2000 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(0, 360, step)) + '</g>')


def _clouds(spec, col="#ffffff", op=.95):
    out = ""
    for x, y, k in spec:
        out += (f'<g opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{95 * k:.0f}" ry="{36 * k:.0f}" fill="{col}"/>'
                f'<ellipse cx="{x - 66 * k:.0f}" cy="{y + 9 * k:.0f}" rx="{62 * k:.0f}" ry="{27 * k:.0f}" fill="{col}"/>'
                f'<ellipse cx="{x + 70 * k:.0f}" cy="{y + 11 * k:.0f}" rx="{60 * k:.0f}" ry="{25 * k:.0f}" fill="{col}"/>'
                f'<ellipse cx="{x + 10 * k:.0f}" cy="{y + 20 * k:.0f}" rx="{120 * k:.0f}" ry="{16 * k:.0f}" fill="#ffe8c0" opacity=".55"/></g>')
    return out


def _hills(base, amp, col, seed, rim=None, x0=-800, x1=1900):
    r = random.Random(seed)
    pts, x = [], x0
    while x < x1:
        pts.append(f"{x},{base - r.randint(0, amp)}")
        x += r.randint(180, 300)
    d = f"M{x0},2800 L" + " Q".join(f"{a} {b}" for a, b in zip(pts[::2], pts[1::2])) + f" L{x1},2800 Z"
    out = f'<path d="{d}" fill="{col}"/>'
    if rim:
        out += f'<path d="M' + " Q".join(f"{a} {b}" for a, b in zip(pts[::2], pts[1::2])) + f'" fill="none" stroke="{rim}" stroke-width="7" opacity=".6"/>'
    return out


def _palm(x, y, s, trunk="#8a5a34", leaf="#3f9a52", leaf2="#2f7a46", rim="#ffd890"):
    """A date palm (Jericho, 'the city of palm trees'): a curved ringed trunk and a crown of fronds."""
    out = f'<g transform="translate({x},{y}) scale({s})">'
    out += f'<path d="M-14,0 Q-30,-260 18,-520 L40,-520 Q8,-260 14,0 Z" fill="{trunk}"/>'
    out += "".join(f'<path d="M{-18 + i * 1.5:.0f},{-40 - i * 48} q20,-8 38,0" stroke="#6a4024" stroke-width="5" fill="none" opacity=".6"/>' for i in range(10))
    out += f'<path d="M30,-520 Q20,-260 12,0" stroke="{rim}" stroke-width="5" fill="none" opacity=".55"/>'
    for a in (-170, -140, -110, -70, -40, -10, 20, 200):
        c = leaf if a % 20 else leaf2
        ex, ey = 240 * math.cos(math.radians(a)), 240 * math.sin(math.radians(a)) * .7
        out += (f'<path d="M30,-520 Q{30 + ex * .5:.0f},{-560 + ey * .5 - 60:.0f} {30 + ex:.0f},{-520 + ey + 40:.0f} '
                f'Q{30 + ex * .45:.0f},{-540 + ey * .45:.0f} 30,-500 Z" fill="{c}"/>')
    return out + "</g>"


def _house(x, y, w, h, lit, shade, rim, door=True, win=2, roof="#c4643a", seed=0):
    """A flat-roofed sandstone house: lit front, teal shadow side, a parapet, windows, a dark doorway."""
    r = random.Random(seed)
    side = w * .22
    out = (f'<path d="M{x + w},{y - h} L{x + w + side:.0f},{y - h + 40} L{x + w + side:.0f},{y} L{x + w},{y} Z" fill="{shade}"/>'
           f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{lit}"/>'
           f'<rect x="{x - 10}" y="{y - h - 26}" width="{w + 20}" height="30" fill="{roof}"/>'
           f'<path d="M{x},{y - h} L{x},{y}" stroke="{rim}" stroke-width="6" opacity=".7"/>')
    for i in range(win):
        wx = x + w * (i + 1) / (win + 1) - 26
        out += f'<rect x="{wx:.0f}" y="{y - h + 70 + r.randint(0, 30)}" width="52" height="64" rx="26" fill="#3a5a8a"/>'
    if door:
        dx = x + w * .5 - 50
        out += (f'<path d="M{dx:.0f},{y} L{dx:.0f},{y - 170} Q{dx + 50:.0f},{y - 230} {dx + 100:.0f},{y - 170} L{dx + 100:.0f},{y} Z" fill="#5a3424"/>'
                f'<path d="M{dx:.0f},{y} L{dx:.0f},{y - 170} Q{dx + 50:.0f},{y - 230} {dx + 100:.0f},{y - 170} L{dx + 100:.0f},{y}" fill="none" stroke="#8a5a3a" stroke-width="8"/>')
    return out


def _awning(x, y, w, cols, n=5):
    sw = w / n
    out = "".join(f'<path d="M{x + i * sw:.0f},{y} L{x + (i + 1) * sw:.0f},{y} L{x + (i + 1) * sw + 8:.0f},{y + 120} Q{x + (i + .5) * sw + 4:.0f},{y + 140} {x + i * sw + 8:.0f},{y + 120} Z" fill="{cols[i % len(cols)]}"/>'
                  for i in range(n))
    return out + f'<rect x="{x - 6}" y="{y - 12}" width="{w + 12}" height="16" fill="#6a3a22"/>'


def _leafclump(cx, cy, n, spread, seed, cols, rim=None, k=1.0):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        a = r.uniform(0, math.tau)
        d = spread * math.sqrt(r.random())
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * .62
        rx, ry = r.uniform(22, 38) * k, r.uniform(13, 20) * k
        rot = r.uniform(-70, 70)
        out.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})" fill="{r.choice(cols)}"/>')
        if rim and r.random() < .28:
            out.append(f'<ellipse cx="{x - rx * .3:.0f}" cy="{y - ry * .35:.0f}" rx="{rx * .55:.0f}" ry="{ry * .4:.0f}" transform="rotate({rot:.0f} {x:.0f} {y:.0f})" fill="{rim}" opacity=".55"/>')
    return "".join(out)


LEAF = ("#3f9a4a", "#5bb55a", "#2f7d3e", "#79c66a", "#4aa65a")
LEAF_SH = ("#2a6e56", "#2f7d62", "#24604e", "#357f6a")     # teal-shadowed leaves (the shadow side)
LEAF_RIM = "#ffe7a0"


def _sky_defs(p, warm=False):
    if warm:   # the payoff: gold-rose, brighter
        stops = [(0, "#4a9ef0"), (.35, "#9cc8f4"), (.62, "#ffd6b0"), (.82, "#ffc27a"), (1, "#fff0b8")]
    else:      # Jericho afternoon: deep blue to pale aqua to gold at the horizon
        stops = [(0, "#2f8ee8"), (.38, "#6fc0f0"), (.66, "#c8ecf0"), (.86, "#ffe6a8"), (1, "#ffd27a")]
    return _grad(p, "sky", stops) + _radial(p, "sun", "#fffbe6", .95, "#ffe08a") + _radial(p, "warm", "#ffd890", .55)


# ---------------------------------------------------------------- scenes
def street(p, warm=False):
    """The Jericho street: sky, sun low at the upper left, clouds, green hills and palms, sandstone houses with teal shadow
    sides and striped awnings, a packed-earth street. The sycamore is a prop (x32_tree) so puppets can sit in it."""
    defs = "<defs>" + _sky_defs(p, warm) + _grad(p, "road", [(0, "#f0c890"), (.5, "#e2ac74"), (1, "#c98a5e")]) + "</defs>"
    far = (defs + f'<rect x="-800" y="-900" width="2700" height="3700" fill="url(#{p}-sky)"/>'
           + f'<circle cx="120" cy="260" r="520" fill="url(#{p}-sun)"/>'
           + f'<g transform="translate(120,260)">{_rays(p, ".10", "#fff6d0", 14, 5)}</g>'
           + _clouds(((420, 210, 1.1), (900, 340, 1.4), (-160, 520, 1.0), (680, 620, .8)))
           + _hills(1180, 140, "#9ad48a", 11, "#fff0b0") + _hills(1250, 110, "#6fbf6a", 12, "#ffe8a0")
           + _palm(-120, 1300, .9) + _palm(70, 1320, .75) + _palm(1080, 1290, .85) + _palm(1230, 1320, 1.0))
    mid = (_house(-420, 1450, 380, 430, "#f6dcae", "#4f9ea8", "#ffe7b0", seed=1)
           + _house(60, 1450, 300, 360, "#f2cf98", "#3f8f9a", "#ffe0a0", win=1, seed=2)
           + _house(420, 1450, 340, 470, "#f7e2b8", "#4f9ea8", "#ffe7b0", seed=3)
           + _house(830, 1450, 360, 400, "#efc88e", "#3f8f9a", "#ffe0a0", seed=4)
           + _house(1260, 1450, 360, 440, "#f6dcae", "#4f9ea8", "#ffe7b0", seed=5)
           + _awning(80, 1180, 260, ["#e8574a", "#fff2d8"], 4) + _awning(860, 1150, 300, ["#2fa7a0", "#ffd35a"], 5)
           + _leafclump(380, 1060, 26, 90, 21, ("#e8478c", "#f06aa8", "#ffb02e", "#3f9a4a")))
    near = (f'<path d="M-800,1450 L1900,1450 L1900,2800 L-800,2800 Z" fill="url(#{p}-road)"/>'
            + f'<path d="M-800,1450 L1900,1450" stroke="#fff0c8" stroke-width="6" opacity=".6"/>'
            # long teal shadows across the street from the left (afternoon), warm patches between
            + "".join(f'<path d="M{x},1460 L{x + 260},1460 L{x + 520},2800 L{x + 120},2800 Z" fill="{TEAL}" opacity=".16"/>' for x in (-500, 150, 820))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#b97a50" opacity=".35"/>' for x, y, a, b in ((200, 1600, 60, 10), (760, 1700, 80, 12), (420, 1900, 70, 11), (980, 2000, 90, 13)))
            + f'<ellipse cx="300" cy="1700" rx="760" ry="200" fill="url(#{p}-warm)"/>')
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


def street_cu(p, warm=False):
    """Close-up backdrop of the street: a big lit wall with a teal shadow edge, an awning and bougainvillea, sky above;
    colour fills world y 600-1700 so a close-up never shows an empty band."""
    defs = "<defs>" + _sky_defs(p, warm) + _grad(p, "wall", [(0, "#f8e2b4"), (1, "#efc890")]) + "</defs>"
    far = (defs + f'<rect x="-800" y="-900" width="2700" height="3700" fill="url(#{p}-sky)"/>'
           + f'<circle cx="160" cy="360" r="480" fill="url(#{p}-sun)"/>'
           + _clouds(((560, 300, 1.3), (-60, 560, 1.0)))
           + _hills(1150, 120, "#8fd08a", 31, "#fff0b0") + _palm(980, 1200, 1.1) + _palm(-80, 1240, .9))
    mid = (f'<rect x="-800" y="760" width="1180" height="1100" fill="url(#{p}-wall)"/>'
           + f'<rect x="380" y="800" width="70" height="1060" fill="#4f9ea8"/>'
           + f'<rect x="-800" y="730" width="1260" height="40" fill="#c4643a"/>'
           + f'<path d="M-200,1000 L-200,860 Q-120,800 -40,860 L-40,1000 Z" fill="#3a5a8a"/>'
           + _leafclump(300, 800, 60, 150, 33, LEAF + ("#e8478c", "#f06aa8", "#ff8fc0"), LEAF_RIM)
           + _awning(560, 980, 520, ["#2fa7a0", "#ffd35a"], 6)
           + f'<rect x="600" y="1100" width="480" height="760" fill="#f0d0a0"/><rect x="1080" y="1080" width="120" height="780" fill="#3f8f9a"/>')
    near = (f'<path d="M-800,1700 L1900,1700 L1900,2800 L-800,2800 Z" fill="#e2ac74"/>'
            + f'<rect x="-800" y="1690" width="2700" height="14" fill="#fff0c8" opacity=".5"/>')
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


def canopy(p):
    """Looking into the sycamore: bright sky through gaps, thick branches, leaf clumps all round, sun flecks.
    Put zacchaeus (or jesus seen from above) in front, and x32_leaves after him."""
    defs = "<defs>" + _sky_defs(p) + "</defs>"
    r = random.Random(41)
    far = (defs + f'<rect x="-800" y="-900" width="2700" height="3700" fill="url(#{p}-sky)"/>'
           + f'<circle cx="860" cy="420" r="560" fill="url(#{p}-sun)"/>'
           + _clouds(((300, 380, 1.2), (820, 760, 1.0)))
           + "".join(_leafclump(r.randint(-500, 1600), r.randint(-200, 1100), 40, 200, 100 + i, LEAF_SH, None) for i in range(6)))
    mid = ('<path d="M-300,2400 Q60,1500 200,900 Q260,600 160,200" stroke="#7a4e30" stroke-width="120" fill="none" stroke-linecap="round"/>'
           '<path d="M-300,2400 Q60,1500 200,900 Q260,600 160,200" stroke="#ffd890" stroke-width="16" fill="none" opacity=".45" transform="translate(-40,0)"/>'
           '<path d="M200,1300 Q600,1150 1500,1250" stroke="#7a4e30" stroke-width="90" fill="none" stroke-linecap="round"/>'
           '<path d="M200,1260 Q600,1110 1500,1210" stroke="#ffd890" stroke-width="12" fill="none" opacity=".5"/>'
           '<path d="M180,760 Q600,560 1400,420" stroke="#6a4228" stroke-width="56" fill="none" stroke-linecap="round"/>'
           + _leafclump(-60, 300, 110, 330, 51, LEAF, LEAF_RIM) + _leafclump(1180, 220, 110, 340, 52, LEAF, LEAF_RIM)
           + _leafclump(1250, 960, 90, 300, 53, LEAF, LEAF_RIM) + _leafclump(-120, 1050, 90, 300, 54, LEAF, LEAF_RIM))
    near = (_leafclump(-180, 1700, 130, 420, 61, LEAF + LEAF_SH, LEAF_RIM, 1.3) + _leafclump(1260, 1750, 130, 420, 62, LEAF + LEAF_SH, LEAF_RIM, 1.3)
            + "".join(f'<circle cx="{r.randint(-200, 1300)}" cy="{r.randint(100, 1800)}" r="{r.choice((6, 9, 12))}" fill="#fff6c8" opacity=".55"/>' for _ in range(26)))
    return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]


def house(p, cu=False):
    """Zacchaeus' courtyard at golden hour, the payoff: gold-rose sky, warm sandstone, teal and gold hangings, lit lamps,
    a palm and a fig tree, a patterned floor. Warmer and brighter than the street."""
    defs = ("<defs>" + _sky_defs(p, True) + _grad(p, "wall", [(0, "#ffe2b0"), (1, "#f7c88a")])
            + _grad(p, "floor", [(0, "#f2c08a"), (1, "#e0a06e")]) + _radial(p, "lamp", "#ffd36a", .85) + "</defs>")
    arches = (-200, 200, 600, 1000)
    far = (defs + f'<rect x="-800" y="-900" width="2700" height="3700" fill="url(#{p}-sky)"/>'
           + f'<circle cx="840" cy="980" r="620" fill="url(#{p}-sun)"/>'
           + f'<g transform="translate(840,980)">{_rays(p, ".12", "#fff4cf", 14, 5)}</g>'
           + _clouds(((260, 300, 1.2), (900, 420, 1.0)), "#fff4ea", .9)
           + _hills(1180, 110, "#a8d88a", 71, "#fff0b0") + _palm(330, 1300, .8) + _palm(1000, 1290, .9))
    wall = (f'<path d="M-800,330 L1900,330 L1900,1450 L-800,1450 Z ' + " ".join(f'M{x},1450 L{x},640 Q{x + 170},440 {x + 340},640 L{x + 340},1450 Z' for x in arches)
            + f'" fill="url(#{p}-wall)" fill-rule="evenodd"/>'
            + "".join(f'<path d="M{x},1450 L{x},640 Q{x + 170},440 {x + 340},640 L{x + 340},1450" fill="none" stroke="#c98a50" stroke-width="12"/>' for x in arches)
            + "".join(f'<path d="M{x + 340},1450 L{x + 340},640 Q{x + 300},560 {x + 250},520" fill="none" stroke="{TEAL}" stroke-width="22" opacity=".35"/>' for x in arches)
            + '<rect x="-800" y="300" width="2700" height="46" fill="#c4643a"/>'
            # teal and gold hangings between the arches
            + "".join(f'<path d="M{x - 40},346 L{x + 40},346 L{x + 40},600 L{x},640 L{x - 40},600 Z" fill="{c}"/>'
                      f'<path d="M{x - 40},380 L{x + 40},380" stroke="#ffd35a" stroke-width="8"/>' for x, c in ((180, "#2fa7a0"), (580, "#e8574a"), (980, "#2fa7a0")))
            # hanging lamps, lit
            + "".join(f'<path d="M{x},346 L{x},560" stroke="#5a3a2a" stroke-width="4"/><ellipse cx="{x}" cy="590" rx="150" ry="150" fill="url(#{p}-lamp)"/>'
                      f'<path d="M{x - 34},572 Q{x},602 {x + 34},572 Q{x + 22},556 {x},556 Q{x - 22},556 {x - 34},572 Z" fill="#a8602e"/>'
                      f'<path d="M{x + 26},566 Q{x + 36},540 {x + 30},528 Q{x + 22},544 {x + 20},566 Z" fill="#fff0a0"/>' for x in (380, 780))
            + _leafclump(-60, 520, 60, 170, 73, LEAF + ("#e8478c", "#ff8fc0", "#ffb02e"), LEAF_RIM)
            + _leafclump(1180, 540, 60, 170, 74, LEAF + ("#e8478c", "#ff8fc0", "#ffb02e"), LEAF_RIM))
    near = (f'<path d="M-800,1450 L1900,1450 L1900,2800 L-800,2800 Z" fill="url(#{p}-floor)"/>'
            + "".join(f'<path d="M-800,{y} L1900,{y}" stroke="#c48a5a" stroke-width="4" opacity=".4"/>' for y in (1520, 1620, 1760, 1960, 2220))
            + '<path d="M60,1560 L1020,1560 L1120,1900 L-40,1900 Z" fill="#2f8f9a"/>'
            + '<path d="M100,1590 L980,1590 L1070,1870 L10,1870 Z" fill="none" stroke="#ffd35a" stroke-width="10"/>'
            + f'<ellipse cx="560" cy="1700" rx="800" ry="260" fill="url(#{p}-warm)"/>')
    if cu:   # close-up: fill y 600-1700 with the warm wall and a lamp glow behind the head side
        mid = wall + f'<ellipse cx="820" cy="900" rx="420" ry="420" fill="url(#{p}-lamp)" opacity=".7"/>'
        return [("far", .3, far), ("mid", .62, mid), ("near", 1.0, near)]
    return [("far", .3, far), ("mid", .62, wall), ("near", 1.0, near)]


# ---------------------------------------------------------------- props (feet / base at y=0)
def tree(p, o):
    """The sycamore-fig: a thick, low-forking trunk with spreading arms and a broad back canopy (rim-lit on the sun side,
    teal in shade). The fork (where a man can stand) is at about (0, -760)."""
    trunk = ('<path d="M-120,0 Q-90,-300 -70,-640 Q-60,-760 -240,-980 L-180,-1010 Q-30,-820 0,-760 Q40,-830 230,-1040 L290,-1000 '
             'Q90,-780 80,-640 Q90,-300 130,0 Z" fill="#8a5a36" stroke="#4a2c18" stroke-width="8" stroke-linejoin="round"/>'
             '<path d="M-110,0 Q-80,-320 -62,-640" stroke="#ffd890" stroke-width="12" fill="none" opacity=".55"/>'
             '<path d="M70,-200 Q90,-420 72,-620" stroke="#2f6f6a" stroke-width="22" fill="none" opacity=".35"/>'
             '<path d="M-40,-300 q20,-30 6,-70 M30,-480 q-18,-30 -4,-60 M-30,-560 q16,-20 8,-50" stroke="#5a3a22" stroke-width="5" fill="none"/>'
             '<path d="M-180,0 Q-140,-40 -120,0 M130,0 Q170,-40 200,0" stroke="#6a4428" stroke-width="18" fill="none" stroke-linecap="round"/>'
             '<path d="M-200,-960 Q-420,-1060 -560,-1020 M220,-1020 Q440,-1120 600,-1060 M-60,-700 Q-300,-760 -460,-720" stroke="#7a4e30" stroke-width="30" fill="none" stroke-linecap="round"/>')
    back = (_leafclump(0, -1240, 260, 560, 81, LEAF_SH + LEAF, None, 1.5) + _leafclump(-420, -1080, 120, 300, 82, LEAF_SH, None, 1.4)
            + _leafclump(440, -1120, 120, 320, 83, LEAF_SH + LEAF, LEAF_RIM, 1.4) + _leafclump(-160, -1420, 110, 320, 84, LEAF, LEAF_RIM, 1.4))
    figs = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#c9a04a" stroke="#6a4a22" stroke-width="3"/>' for x, y in ((-300, -1010), (260, -1100), (-120, -1320), (380, -1000), (60, -1180)))
    return f'<g id="{p}"><g id="{p}-up">{back}{trunk}{figs}</g></g>'


def leaves(p, o):
    """The sycamore's front foliage around the fork (same anchor and scale as x32_tree): listed after a puppet standing at
    the fork, it hides his legs and frames him with leaves. A gap in the middle leaves his face and chest clear."""
    return (f'<g id="{p}"><g id="{p}-up">'
            + '<path d="M-300,-760 Q0,-830 300,-760" stroke="#7a4e30" stroke-width="44" fill="none" stroke-linecap="round"/>'
            + '<path d="M-300,-778 Q0,-848 300,-778" stroke="#ffd890" stroke-width="9" fill="none" opacity=".5"/>'
            + _leafclump(-300, -900, 120, 210, 91, LEAF + LEAF_SH, LEAF_RIM, 1.4) + _leafclump(300, -920, 120, 210, 92, LEAF + LEAF_SH, LEAF_RIM, 1.4)
            + _leafclump(0, -800, 150, 250, 93, LEAF + LEAF_SH, LEAF_RIM, 1.5) + _leafclump(-120, -930, 40, 110, 94, LEAF, LEAF_RIM, 1.3)
            + _leafclump(130, -940, 40, 110, 95, LEAF, LEAF_RIM, 1.3) + _leafclump(-430, -1120, 70, 170, 96, LEAF + LEAF_SH, LEAF_RIM, 1.4)
            + _leafclump(440, -1140, 70, 170, 97, LEAF + LEAF_SH, LEAF_RIM, 1.4)
            + '</g></g>')


def crowd(p, o):
    """A row of townspeople as soft painted silhouettes (backs and profiles), cool teal-violet bodies with a warm gold rim
    on the sun side, varied head cloths. o: n (people), seed, w (row width)."""
    n, seed, w = int(o.get("n", 6)), int(o.get("seed", 1)), float(o.get("w", 900))
    r = random.Random(seed)
    cols = ("#3f6f8a", "#4a5a8a", "#2f7a7a", "#5a4a86", "#3a6a7a", "#4f5f96")
    caps = ("#c46a4a", "#d8a040", "#7a4a8a", "#2fa7a0", "#e0d0b0", "#a8503a")
    out = ""
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n + r.uniform(-30, 30)
        h = r.uniform(560, 700)
        sw = r.uniform(96, 120)
        c = r.choice(cols)
        out += (f'<path d="M{x - sw:.0f},40 Q{x - sw - 14:.0f},{-h * .55:.0f} {x - sw * .45:.0f},{-h * .78:.0f} Q{x:.0f},{-h * .84:.0f} {x + sw * .45:.0f},{-h * .78:.0f} '
                f'Q{x + sw + 14:.0f},{-h * .55:.0f} {x + sw:.0f},40 Z" fill="{c}"/>'
                f'<ellipse cx="{x:.0f}" cy="{-h * .9:.0f}" rx="{sw * .52:.0f}" ry="{sw * .6:.0f}" fill="{c}"/>'
                f'<path d="M{x - sw * .6:.0f},{-h * .86:.0f} Q{x:.0f},{-h * 1.04:.0f} {x + sw * .6:.0f},{-h * .86:.0f} L{x + sw * .66:.0f},{-h * .74:.0f} Q{x:.0f},{-h * .8:.0f} {x - sw * .66:.0f},{-h * .74:.0f} Z" fill="{r.choice(caps)}"/>'
                f'<path d="M{x - sw * .5:.0f},{-h * .78:.0f} Q{x - sw - 12:.0f},{-h * .55:.0f} {x - sw:.0f},40" fill="none" stroke="#ffd27a" stroke-width="7" opacity=".75"/>'
                f'<path d="M{x - sw * .5:.0f},{-h * .95:.0f} Q{x - sw * .55:.0f},{-h * .88:.0f} {x - sw * .42:.0f},{-h * .82:.0f}" fill="none" stroke="#ffd27a" stroke-width="6" opacity=".8"/>')
    return f'<g id="{p}"><g id="{p}-up">{out}</g></g>'


def _coin(x, y, k=1.0):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{26 * k:.0f}" ry="{11 * k:.0f}" fill="#b8862a"/>'
            f'<ellipse cx="{x}" cy="{y - 5 * k:.0f}" rx="{26 * k:.0f}" ry="{11 * k:.0f}" fill="#ffd34a" stroke="#8a5a1a" stroke-width="{3 * k:.1f}"/>'
            f'<ellipse cx="{x - 7 * k:.0f}" cy="{y - 8 * k:.0f}" rx="{9 * k:.0f}" ry="{3.5 * k:.1f}" fill="#fff6c0" opacity=".85"/>')


def coin(p, o):
    """One gold coin lying flat (slides with `move`)."""
    return f'<g id="{p}"><g id="{p}-up">{_coin(0, 0)}</g></g>'


def coins(p, o):
    """A pile of gold and silver coins (o: n, seed)."""
    n, seed = int(o.get("n", 9)), int(o.get("seed", 3))
    r = random.Random(seed)
    out = ""
    for i in range(n):
        out += _coin(r.randint(-70, 70), -r.randint(0, 46) - (i // 4) * 8)
    return f'<g id="{p}"><g id="{p}-up">{out}</g></g>'


def taxtable(p, o):
    """The tax booth's table (front view): a striped cloth, a balance scale, stacked coins, an open ledger. Listed after
    the puppet it hides his legs."""
    stacks = "".join(_coin(x, -262 - j * 9, .9) for x in (-250, -190, 210, 260) for j in range(r_n(x)))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-380,-250 L380,-250 L400,-205 L-400,-205 Z" fill="#7a4428" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-400,-205 L400,-205 L390,10 L-390,10 Z" fill="#2f8f9a" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<rect x="{x}" y="-205" width="40" height="215" fill="#ffd35a" opacity=".85"/>' for x in (-300, -140, 20, 180, 320))
            + f'<path d="M-400,-205 L400,-205 L396,-170 L-396,-170 Z" fill="#c4643a"/>'
            # ledger
            f'<path d="M-90,-262 L0,-250 L90,-262 L90,-300 L0,-288 L-90,-300 Z" fill="#fff4dc" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-70,-286 L-14,-278 M-70,-276 L-14,-268 M14,-278 L70,-286 M14,-268 L70,-276" stroke="#8a6a4a" stroke-width="3"/>'
            # scale
            f'<path d="M140,-252 L140,-400 M70,-400 L210,-400" stroke="#8a5a1a" stroke-width="7"/>'
            f'<path d="M70,-400 L50,-330 L90,-330 Z M210,-400 L190,-330 L230,-330 Z" fill="none" stroke="#8a5a1a" stroke-width="4"/>'
            f'<path d="M40,-330 Q70,-310 100,-330 Z M180,-330 Q210,-310 240,-330 Z" fill="#d8a040" stroke="#8a5a1a" stroke-width="4"/>'
            + stacks + '</g></g>')


def r_n(x):
    return {-250: 5, -190: 3, 210: 2, 260: 4}.get(x, 3)


def table(p, o):
    """The dinner table at Zacchaeus' house (front view): a rich cloth, bread, grapes, a jug and cups, a lamp. Listed after
    seated puppets it hides their legs. Coins are separate props on top so they can slide."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-470,-250 L470,-250 L490,-200 L-490,-200 Z" fill="#7a4428" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-490,-200 L490,-200 L480,10 L-480,10 Z" fill="#fff0d0" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-490,-200 L490,-200 L484,-140 L-484,-140 Z" fill="#2f8f9a"/>'
            f'<path d="M-484,-150 L484,-150" stroke="#ffd35a" stroke-width="9"/>'
            + "".join(f'<path d="M{x},-140 L{x + 30},10 L{x - 30},10 Z" fill="#e8574a" opacity=".55"/>' for x in (-380, -190, 0, 190, 380))
            + f'<path d="M-480,-40 Q0,-10 480,-40 L480,10 L-480,10 Z" fill="#c48a5a" opacity=".3"/>'
            f'<ellipse cx="-330" cy="-262" rx="74" ry="26" fill="#e0b070" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-380,-272 q50,-30 100,0" stroke="#b07a3a" stroke-width="5" fill="none"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#7a3a8a" stroke="{INK}" stroke-width="3.5"/>' for x, y in ((-180, -268), (-150, -272), (-120, -268), (-165, -290), (-135, -290), (-150, -310)))
            + f'<path d="M300,-250 L290,-330 Q300,-370 330,-380 Q360,-370 370,-330 L360,-250 Z" fill="#c4643a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M370,-330 Q400,-320 392,-290 Q386,-270 362,-272" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M200,-252 L210,-300 L250,-300 L258,-252 Z" fill="#d8a040" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-252" rx="480" ry="30" fill="#ffd890" opacity=".25"/></g></g>')


def poor(p, o):
    """A poor man's two hands holding up an empty wooden bowl, sleeves rising from below the frame (the coins slide into it).
    Base (y=0) is the bowl's rim line; the sleeves run 520 px below it, out of frame."""
    skin, sl, sl2 = "#c08a5e", "#8f7f6c", "#6f6050"
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-430,520 Q-300,260 -150,70 Q-120,40 -90,60 Q-80,90 -100,120 Q-210,300 -250,520 Z" fill="{sl}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M430,520 Q300,260 150,70 Q120,40 90,60 Q80,90 100,120 Q210,300 250,520 Z" fill="{sl2}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-330,420 Q-260,330 -200,300 M330,420 Q260,330 200,300" stroke="{INK}" stroke-width="5" fill="none" opacity=".5"/>'
            f'<path d="M-150,-6 Q0,-30 150,-6 Q140,90 0,100 Q-140,90 -150,-6 Z" fill="#9a6a3e" stroke="{INK}" stroke-width="7"/>'
            f'<ellipse cx="0" cy="-8" rx="150" ry="30" fill="#4e3020" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-130,30 Q0,48 130,30" fill="none" stroke="#c89060" stroke-width="6" opacity=".7"/>'
            f'<path d="M-118,30 Q-150,40 -150,70 Q-140,96 -100,90 L-60,60 Q-80,40 -118,30 Z" fill="{skin}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M118,30 Q150,40 150,70 Q140,96 100,90 L60,60 Q80,40 118,30 Z" fill="{skin}" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<path d="M{x},{y} q{d * 14},-10 {d * 26},-4" stroke="{INK}" stroke-width="5" fill="none"/>'
                      for x, y, d in ((-146, 44, 1), (-150, 60, 1), (146, 44, -1), (150, 60, -1)))
            + '</g></g>')


def register():
    import palette, props, scenes
    M = palette.MOODS
    M.setdefault("x32_gold", dict(top="#2f8ee8", bot="#ffd27a", haze="#fff0d0", rim="#ffe6a0", tint="#2f6f8a", ink="#4a2c1a", grade="#ffffff", g=0.0))
    M.setdefault("x32_tree", dict(top="#3f9ef0", bot="#e8f6d0", haze="#e8f8e0", rim="#fff0b0", tint="#2f6f6a", ink="#3a2a1a", grade="#ffffff", g=0.0))
    M.setdefault("x32_warm", dict(top="#4a9ef0", bot="#ffd890", haze="#ffe8c8", rim="#ffd890", tint="#8a4a6a", ink="#4e2816", grade="#ffe6c0", g=0.03))
    scenes.SCENES.setdefault("x32_street", street)
    scenes.SCENES.setdefault("x32_street_cu", street_cu)
    scenes.SCENES.setdefault("x32_canopy", canopy)
    scenes.SCENES.setdefault("x32_house", house)
    scenes.SCENES.setdefault("x32_house_cu", lambda p: house(p, cu=True))
    for k, f in (("x32_tree", tree), ("x32_leaves", leaves), ("x32_crowd", crowd), ("x32_coin", coin), ("x32_coins", coins),
                 ("x32_taxtable", taxtable), ("x32_table", table), ("x32_poor", poor)):
        props.PROPS.setdefault(k, f)
