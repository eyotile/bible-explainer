"""x41 "I Am Joseph" (Genesis 42-45, 50): Joseph's palace hall in Egypt (gold and lapis, a bright sky through the
colonnade), a warmer payoff version, a soft close-up backdrop, the memory beats (green Canaan hills, the empty pit,
the Nile), and a sunrise verse-card backdrop. Props: the coat of many colours (whole and torn), twenty silver coins,
grain sacks. Loads automatically via explainer.register()."""
import math
import random

INK = "#3a2414"
GOLD, GOLD2, LAPIS, LAPIS2 = "#f2c14a", "#ffe28a", "#1f4fb0", "#3f7ae0"


def _grad(p, k, stops, x2=0, y2=1):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{p}-{k}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'


def _glow(p, k, col, op=1.0):
    return (f'<radialGradient id="{p}-{k}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset=".45" stop-color="{col}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')


def _rays(p, x, y, col, op=".18", a0=200, a1=340, step=14, w=5):
    return (f'<g id="{p}-rays" opacity="0" transform="translate({x},{y})">' + "".join(
        f'<path d="M0,0 L{2200 * math.cos(math.radians(a)):.0f},{2200 * math.sin(math.radians(a)):.0f} '
        f'L{2200 * math.cos(math.radians(a + w)):.0f},{2200 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(a0, a1, step)) + '</g>')


def _sky(p, stops, sun=None):
    s = _grad(p, "sky", stops) + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky)"/>'
    if sun:
        x, y, r = sun
        s += (_glow(p, "sunp", "#fff6c8") + f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-sunp)"/>'
              f'<circle cx="{x}" cy="{y}" r="70" fill="#fffbe8"/>')
    return s


def _clouds(seed, y0, y1, n=6, col="#ffffff", op=.92):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y, s = r.randint(-400, 1500), r.randint(y0, y1), r.uniform(.7, 1.3)
        out += (f'<g transform="translate({x},{y}) scale({s:.2f})" opacity="{op}">'
                f'<ellipse cx="0" cy="0" rx="150" ry="52" fill="{col}"/><ellipse cx="-70" cy="-30" rx="70" ry="54" fill="{col}"/>'
                f'<ellipse cx="40" cy="-46" rx="90" ry="70" fill="{col}"/><ellipse cx="0" cy="18" rx="160" ry="30" fill="#d8ecff" opacity=".6"/></g>')
    return out


def _palm(x, y, s=1.0, leaf="#2fae55", leaf2="#6fd36a"):
    k = s
    trunk = (f'<path d="M{x - 14 * k},{y} Q{x - 4 * k},{y - 220 * k} {x + 26 * k},{y - 420 * k} L{x + 44 * k},{y - 416 * k} '
             f'Q{x + 18 * k},{y - 220 * k} {x + 14 * k},{y} Z" fill="#a86a3a" stroke="{INK}" stroke-width="4"/>')
    tx, ty = x + 34 * k, y - 420 * k
    fr = "".join(f'<path d="M{tx:.0f},{ty:.0f} q{math.cos(math.radians(a)) * 110 * k:.0f},{math.sin(math.radians(a)) * 110 * k - 40 * k:.0f} '
                 f'{math.cos(math.radians(a)) * 220 * k:.0f},{math.sin(math.radians(a)) * 220 * k + 30 * k:.0f}" fill="none" stroke="{c}" stroke-width="{26 * k:.0f}" stroke-linecap="round"/>'
                 for a, c in zip((200, 240, 290, 330, 0, 160), (leaf, leaf2, leaf, leaf2, leaf, leaf2)))
    return trunk + fr


def _hills(c, base, amp, seed=0):
    pts = " ".join(f"Q{x + 160},{base - amp * (1 + ((x // 320 + seed) % 3)) * .5:.0f} {x + 320},{base}" for x in range(-600, 1700, 320))
    return f'<path d="M-600,{base} {pts} L1700,2600 L-600,2600 Z" fill="{c}"/>'


# ---------------------------------------------------------------- the palace hall
def _pillar(x, top, bot, w=120, warm=False):
    """A lapis-blue column with gold bands and a gold lotus capital; rim light on the sun side."""
    cap = (f'<path d="M{x - w * .9},{top} Q{x - w * .7},{top + 90} {x - w / 2},{top + 120} L{x + w / 2},{top + 120} '
           f'Q{x + w * .7},{top + 90} {x + w * .9},{top} Z" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>'
           + "".join(f'<path d="M{x + d},{top + 6} Q{x + d * .7},{top + 70} {x + d * .5},{top + 116}" fill="none" stroke="#c48a22" stroke-width="5"/>'
                     for d in (-w * .6, -w * .25, w * .25, w * .6)))
    shaft = (f'<rect x="{x - w / 2}" y="{top + 120}" width="{w}" height="{bot - top - 120}" fill="{LAPIS}" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="{x - w / 2 + 12}" y="{top + 120}" width="{w * .22}" height="{bot - top - 120}" fill="{LAPIS2}" opacity=".75"/>'
             f'<rect x="{x + w / 2 - 22}" y="{top + 120}" width="16" height="{bot - top - 120}" fill="{GOLD2}" opacity="{.55 if warm else .4}"/>'
             + "".join(f'<rect x="{x - w / 2}" y="{yy}" width="{w}" height="26" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>'
                       for yy in (top + 160, top + 420, bot - 120)))
    base = f'<rect x="{x - w * .7}" y="{bot - 40}" width="{w * 1.4}" height="50" rx="8" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>'
    return shaft + cap + base


def _hall(p, warm=False):
    """Bright palace hall: open colonnade to a blue sky and the green Nile, gold and lapis everywhere, warm light pools."""
    sky = (("#2a8cff", "#5cc0ff", "#bfeaff", "#fff0b0") if not warm else ("#3a9cff", "#7fd0ff", "#ffe9b8", "#ffd27a"))
    far = (_sky(p, list(zip((0, .4, .75, 1), sky)), (880, 520, 520 if warm else 380))
           + _clouds(4, 120, 560, 6)
           # distant Nile land: pyramids far off, palms, the river
           + '<path d="M-600,1000 L1700,1000 L1700,1140 L-600,1140 Z" fill="#9ad86a"/>'
           + "".join(f'<path d="M{x - 90},1004 L{x},{1004 - 110} L{x + 90},1004 Z" fill="#f2d08a" stroke="#c99a50" stroke-width="4"/>' for x in (250, 400))
           + '<path d="M-600,1060 Q540,1030 1700,1070 L1700,1110 Q540,1080 -600,1110 Z" fill="#3fb8e8"/>'
           + "".join(_palm(x, 1060, .45) for x in (-60, 120, 720, 980, 1180)))
    wall = (_grad(p, "wall", ((0, "#f6d79a" if warm else "#efc98a"), (1, "#e8b46a" if warm else "#d99a58")))
            # back wall with a wide opening (the colonnade); painted bands of lapis and gold
            + f'<path d="M-600,-600 L1700,-600 L1700,1460 L-600,1460 Z M60,300 L1020,300 L1020,1180 L60,1180 Z" fill="url(#{p}-wall)" fill-rule="evenodd"/>'
            + f'<rect x="-600" y="210" width="2280" height="60" fill="{LAPIS}"/><rect x="-600" y="200" width="2280" height="14" fill="{GOLD}"/>'
            + f'<rect x="-600" y="268" width="2280" height="12" fill="{GOLD}"/>'
            + "".join(f'<path d="M{x},230 l20,20 l-20,20 l-20,-20 Z" fill="{GOLD2}"/>' for x in range(-560, 1700, 80))
            # lintel and the frieze of lotus
            + f'<rect x="40" y="280" width="1000" height="40" fill="{GOLD}" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M{x},1180 Q{x + 30},1130 {x + 60},1180 Z" fill="{LAPIS2}"/>' for x in range(60, 1020, 60))
            + f'<rect x="40" y="1180" width="1000" height="34" fill="{GOLD}" stroke="{INK}" stroke-width="5"/>')
    far2 = wall + "".join(_pillar(x, 300, 1200, 100, warm) for x in (300, 780))
    mid = (_glow(p, "lamp", "#ffd27a") + _glow(p, "warm", "#fff1c8")
           + "".join(_pillar(x, 160, 1470, 150, warm) for x in (-40, 1120))
           # hanging lapis-and-gold banners between the big pillars
           + "".join(f'<path d="M{x - 60},330 L{x + 60},330 L{x + 60},760 L{x},820 L{x - 60},760 Z" fill="{LAPIS}" stroke="{INK}" stroke-width="5"/>'
                     f'<path d="M{x - 40},380 L{x + 40},380 L{x + 40},700 L{x},740 L{x - 40},700 Z" fill="none" stroke="{GOLD}" stroke-width="7"/>'
                     f'<circle cx="{x}" cy="540" r="34" fill="{GOLD}"/>' for x in (130, 950))
           # warm light pools from the high windows
           + f'<ellipse cx="540" cy="760" rx="{760 if warm else 600}" ry="{700 if warm else 540}" fill="url(#{p}-warm)" opacity="{.6 if warm else .38}"/>')
    near = (_grad(p, "floor", ((0, "#f6dca0" if warm else "#eac98a"), (.5, "#d8a868" if warm else "#c99258"), (1, "#8a6aa8" if not warm else "#b07a8a")))
            + f'<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-floor)"/>'
            # lapis inlay lines and a gold runner leading to the dais
            + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="{LAPIS}" stroke-width="5" opacity=".35"/>' for y in (1500, 1600, 1740, 1930, 2180))
            + f'<path d="M340,1440 L740,1440 L900,2600 L180,2600 Z" fill="{LAPIS}" opacity=".55"/>'
            + f'<path d="M370,1440 L710,1440 L860,2600 L220,2600 Z" fill="none" stroke="{GOLD}" stroke-width="10" opacity=".8"/>'
            + f'<ellipse cx="540" cy="1620" rx="720" ry="170" fill="#fff1b0" opacity="{.3 if warm else .2}"/>'
            + _rays(p, 880, 520, "#fff6d0", ".22" if warm else ".15"))
    return [("far", .35, far), ("far2", .55, far2), ("mid", .75, mid), ("near", 1.0, near)]


def _hall_cu(p, warm=False):
    """Soft out-of-focus hall behind close-ups: lapis pillars, gold bands, warm bokeh; colour across y 600-1700."""
    r = random.Random(11 + warm)
    soft = f'<filter id="{p}-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>'
    bg = _grad(p, "bg", ((0, "#2f8cf0"), (.3, "#7cc4ff"), (.55, "#f6cf86" if not warm else "#ffdf98"), (.8, "#e8a050" if not warm else "#ffb860"), (1, "#7a5ab0" if not warm else "#c87a8a")))
    bok = "".join(f'<circle cx="{r.uniform(-200, 1280):.0f}" cy="{r.uniform(520, 1650):.0f}" r="{r.uniform(26, 70):.0f}" '
                  f'fill="{r.choice(["#ffd36a", "#fff0b0", "#ffb84a", "#7fb8ff"])}" opacity="{r.uniform(.5, .85):.2f}"/>' for _ in range(24))
    far = (soft + bg + _glow(p, "halo", "#fff4d0") + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bg)"/>'
           + f'<g filter="url(#{p}-soft)"><rect x="-140" y="100" width="200" height="1800" fill="{LAPIS}"/><rect x="980" y="100" width="220" height="1800" fill="{LAPIS}"/>'
           + f'<rect x="-140" y="520" width="200" height="40" fill="{GOLD}"/><rect x="980" y="520" width="220" height="40" fill="{GOLD}"/>'
           + f'<rect x="-600" y="200" width="2280" height="70" fill="{LAPIS}"/>{bok}</g>'
           + f'<ellipse cx="560" cy="980" rx="560" ry="620" fill="url(#{p}-halo)" opacity="{.55 if warm else .3}"/>')
    return [("far", .5, far), ("near", 1.0, _rays(p, 900, 300, "#fff6d0", ".2" if warm else ".12", 150, 260))]


# ---------------------------------------------------------------- the memory beats
def _canaan(p):
    """Green hills of Canaan, a golden afternoon: the coat-of-many-colours beat."""
    far = (_sky(p, [(0, "#2a8cff"), (.45, "#7fd0ff"), (.8, "#ffe6a8"), (1, "#ffc070")], (820, 760, 460))
           + _clouds(7, 100, 600, 7)
           + _hills("#7fc8b8", 1080, 160, 1) + _hills("#5fbf6a", 1220, 120, 2))
    mid = (_hills("#4cb050", 1380, 90, 0)
           + "".join(f'<g transform="translate({x},{y}) scale(.5)"><ellipse cx="0" cy="0" rx="70" ry="44" fill="#fffaf0" stroke="{INK}" stroke-width="5"/>'
                     f'<circle cx="62" cy="-14" r="24" fill="#4a3a2a"/></g>' for x, y in ((180, 1320), (300, 1350), (860, 1330))))
    near = (f'<path d="M-600,1440 Q540,1400 1700,1450 L1700,2600 L-600,2600 Z" fill="#3fae4a"/>'
            + "".join(f'<path d="M{x},1500 q8,-40 16,0" fill="none" stroke="#2a8a3a" stroke-width="5"/>' for x in range(-200, 1300, 70))
            + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in ((120, 1560, "#ffd23f"), (420, 1620, "#ff6fa8"), (760, 1580, "#ffffff"), (980, 1650, "#ffd23f")))
            + _rays(p, 820, 760, "#fff3c0", ".18"))
    return [("far", .4, far), ("mid", .7, mid), ("near", 1.0, near)]


def _pit(p):
    """An empty stone cistern in the hills, seen from just above its rim; the camera pushes into the dark."""
    far = (_sky(p, [(0, "#2f7ff0"), (.5, "#8fd4ff"), (.85, "#ffe0a0"), (1, "#ffb870")])
           + _clouds(9, 80, 420, 5) + _hills("#7fc8b8", 900, 140, 0) + _hills("#56b85e", 1000, 100, 2))
    near = (f'<path d="M-600,1040 Q540,1000 1700,1050 L1700,2600 L-600,2600 Z" fill="#62b24e"/>'
            + f'<path d="M-600,1300 Q540,1260 1700,1310 L1700,2600 L-600,2600 Z" fill="#c9a46a"/>'
            # the pit: a ring of rough stones round a deep blue-violet hole (dry: no water)
            + _grad(p, "hole", ((0, "#2a2466"), (1, "#5a3a7a")))
            + f'<ellipse cx="540" cy="1640" rx="380" ry="200" fill="url(#{p}-hole)"/>'
            + f'<ellipse cx="540" cy="1700" rx="300" ry="120" fill="#1e1a4a" opacity=".7"/>'
            + "".join(f'<ellipse cx="{540 + 400 * math.cos(math.radians(a)):.0f}" cy="{1640 + 215 * math.sin(math.radians(a)):.0f}" rx="74" ry="44" '
                      f'fill="{("#d8b884", "#c4a070", "#e6c894")[i % 3]}" stroke="{INK}" stroke-width="5"/>' for i, a in enumerate(range(0, 360, 24)))
            + _rays(p, 540, 300, "#fff6d0", ".14", 30, 150))
    return [("far", .45, far), ("near", 1.0, near)]


def _nile(p):
    """Egypt: a blue sky, the Nile, palms and far pyramids; Joseph's years as slave, prisoner, ruler."""
    far = (_sky(p, [(0, "#1e8cff"), (.4, "#5cc8ff"), (.78, "#fff0b8"), (1, "#ffc87a")], (300, 700, 420))
           + _clouds(3, 120, 520, 5)
           + "".join(f'<path d="M{x - s},1150 L{x},{1150 - s * 1.1:.0f} L{x + s},1150 Z" fill="#f6d08a" stroke="#c99a50" stroke-width="5"/>'
                     f'<path d="M{x},{1150 - s * 1.1:.0f} L{x + s},1150 L{x + s * .35:.0f},1150 Z" fill="#e0b46a"/>' for x, s in ((640, 240), (900, 170)))
           + '<path d="M-600,1150 L1700,1150 L1700,1300 L-600,1300 Z" fill="#e8c88a"/>')
    mid = ('<path d="M-600,1300 Q540,1270 1700,1310 L1700,1420 Q540,1390 -600,1420 Z" fill="#2fb0e8"/>'
           + "".join(f'<path d="M{x},{y} l120,0" stroke="#bff0ff" stroke-width="6" stroke-linecap="round" opacity=".8"/>' for x, y in ((100, 1340), (520, 1370), (880, 1350)))
           + "".join(_palm(x, 1330, .75) for x in (-80, 160, 1000, 1180)))
    near = (f'<path d="M-600,1420 L1700,1420 L1700,2600 L-600,2600 Z" fill="#7cc85a"/>'
            + "".join(f'<path d="M{x},1470 q10,-60 20,0 M{x + 10},1470 q14,-50 30,-10" fill="none" stroke="#3a9a4a" stroke-width="6"/>' for x in range(-200, 1300, 110))
            + _rays(p, 300, 700, "#fff3c0", ".16"))
    return [("far", .4, far), ("mid", .7, mid), ("near", 1.0, near)]


def _verse(p):
    """Verse card: a sunrise over the Nile, warm and bright, with room for text."""
    far = (_sky(p, [(0, "#2a6ff0"), (.35, "#ff8ab0"), (.65, "#ffb050"), (1, "#ffe48a")], (540, 1240, 700))
           + _clouds(21, 200, 700, 5, "#ffe0f0", .8)
           + "".join(_palm(x, 1500, .8, "#3a7a5a", "#5a9a6a") for x in (-40, 1120)))
    near = (f'<path d="M-600,1500 L1700,1500 L1700,2600 L-600,2600 Z" fill="#6a5aa8"/>'
            + '<path d="M-600,1500 Q540,1480 1700,1505 L1700,1560 Q540,1540 -600,1560 Z" fill="#ffb870" opacity=".8"/>'
            + _rays(p, 540, 1240, "#fff3d0", ".2", 190, 350))
    return [("far", .5, far), ("near", 1.0, near)]


# ---------------------------------------------------------------- props (base at y=0)
STRIPES = ("#c8463a", "#e89a2e", "#f2cc4a", "#5aa860", "#3a7ac8", "#7a5ab8", "#d86a8a")


def _coat_shape(torn):
    """An ankle-length robe hung up: wide sleeves, stripes of many (warm, earthy) colours; torn: ragged hem, a rip, dark stains."""
    hem = ("L225,0 L-225,0" if not torn else
           "L225,-25 L170,0 L110,-50 L45,-5 L-20,-60 L-85,-10 L-150,-45 L-225,0")
    body = f"M-85,-720 L85,-720 L225,-668 Q300,-520 330,-345 L238,-318 Q200,-440 158,-548 {hem} L-158,-548 Q-200,-440 -238,-318 L-330,-345 Q-300,-520 -225,-668 Z"
    clip = f'<clipPath id="CLIP"><path d="{body}"/></clipPath>'
    stripes = "".join(f'<path d="M{-470 + i * 48},-760 l48,0 l14,780 l-48,0 Z" fill="{STRIPES[i % 7]}" stroke="#fff1d6" stroke-width="5" stroke-opacity=".7"/>' for i in range(20))
    s = (clip + f'<g clip-path="url(#CLIP)">{stripes}'
         + '<rect x="-340" y="-760" width="680" height="780" fill="#fff4dc" opacity=".14"/>'
         + '<path d="M-340,-372 L-238,-318 L-330,-345 Z" fill="#3a2414" opacity=".15"/><path d="M340,-372 L238,-318 L330,-345 Z" fill="#3a2414" opacity=".15"/></g>'
         + f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
         + f'<path d="M-40,-720 Q0,-670 40,-720" fill="none" stroke="{INK}" stroke-width="7"/>'
         + f'<path d="M-188,-372 Q0,-344 188,-372 L192,-332 Q0,-304 -192,-332 Z" fill="#8a5230" stroke="{INK}" stroke-width="6"/>')
    if torn:
        s += (f'<path d="M-30,-660 L10,-560 L-20,-470 L20,-360" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M-24,-650 L12,-560 L-14,-470 L22,-365" fill="none" stroke="#f6e8d0" stroke-width="4"/>'
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#7a1a2a" opacity=".6"/>' for x, y, rx, ry in ((70, -420, 44, 28), (-90, -250, 34, 22), (100, -130, 24, 16))))
    return s


def coat(p, o=None, torn=False):
    return f'<g id="{p}"><g id="{p}-up">' + _coat_shape(torn).replace("CLIP", f"{p}-cc") + '</g></g>'


def coins(p, o=None):
    """Twenty pieces of silver in a small heap, with a leather purse."""
    r = random.Random(20)
    pile = "".join(f'<ellipse cx="{r.randint(-130, 130)}" cy="{-10 - r.randint(0, 70) + abs(i - 10) * 3}" rx="30" ry="12" fill="#dfe6f0" stroke="#5a6a80" stroke-width="4"/>'
                   for i in range(20))
    return (f'<g id="{p}"><g id="{p}-up"><path d="M-220,0 Q-260,-120 -180,-170 L-120,-170 Q-60,-120 -100,0 Z" fill="#9a5a2a" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-180,-170 Q-150,-200 -120,-170" fill="none" stroke="{INK}" stroke-width="6"/>{pile}'
            '<ellipse cx="0" cy="-60" rx="160" ry="60" fill="#fffbe6" opacity=".18"/></g></g>')


def sacks(p, o=None):
    """Two grain sacks (the brothers came to buy corn)."""
    sack = lambda x, s: (f'<g transform="translate({x},0) scale({s})"><path d="M-80,0 Q-100,-140 -50,-200 L50,-200 Q100,-140 80,0 Z" fill="#d8b07a" stroke="{INK}" stroke-width="6"/>'
                         f'<path d="M-50,-200 Q0,-240 50,-200" fill="#c99a5a" stroke="{INK}" stroke-width="6"/><path d="M-40,-196 Q0,-180 40,-196" stroke="#8a5a2a" stroke-width="6" fill="none"/></g>')
    return f'<g id="{p}"><g id="{p}-up">{sack(-70, 1.0)}{sack(70, .85)}</g></g>'


def glow(p, o=None):
    """Soft warm-white glow, screen-blended over whoever is listed before it."""
    r = (o or {}).get("r", 420)
    return (f'<g id="{p}"><g id="{p}-up" style="mix-blend-mode:screen"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fff4d0" stop-opacity=".55"/>'
            f'<stop offset=".5" stop-color="#ffd890" stop-opacity=".22"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-520" rx="{r}" ry="{r * 1.4:.0f}" fill="url(#{p}-g)"/></g></g>')


def register():
    import props
    import scenes
    scenes.SCENES.setdefault("x41_hall", lambda p: _hall(p))
    scenes.SCENES.setdefault("x41_hall_warm", lambda p: _hall(p, True))
    scenes.SCENES.setdefault("x41_hall_cu", lambda p: _hall_cu(p))
    scenes.SCENES.setdefault("x41_hall_cu_warm", lambda p: _hall_cu(p, True))
    scenes.SCENES.setdefault("x41_canaan", _canaan)
    scenes.SCENES.setdefault("x41_pit", _pit)
    scenes.SCENES.setdefault("x41_nile", _nile)
    scenes.SCENES.setdefault("x41_verse", _verse)
    props.PROPS.setdefault("x41_coat", lambda p, o=None: coat(p, o))
    props.PROPS.setdefault("x41_coat_torn", lambda p, o=None: coat(p, o, True))
    props.PROPS.setdefault("x41_coins", coins)
    props.PROPS.setdefault("x41_sacks", sacks)
    props.PROPS.setdefault("x41_glow", glow)
