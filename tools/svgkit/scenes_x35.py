"""x35 "Jesus Wept" (John 11): Bethany, the tomb sealed with a stone, the stone rolled away.

Colour arc (brief): cool grey-blue morning -> warm afternoon -> blazing gold. Every phase stays bright and painted
(4-stop skies, warm key against teal/blue-violet shadow, rim light), never muddy.
Scenes: x35_road_<ph> (Bethany on its hill, the path), x35_open_<ph> (clean close-up backdrop, colour in y 700-1650),
x35_tomb_<ph> (the cave in a rock face; the stone itself is the movable prop x35_stone), x35_door_<ph> (close on the
doorway), x35_card (deep-blue-to-gold sky for the verse card).
Props: x35_stone (round stone drawn about its centre, so `fall dir=1` rolls it), x35_mourners (veiled mourners),
x35_glow (warm bloom laid over Jesus). Loads automatically via explainer.register()."""
import random

import scenes_x31 as g31   # shared painted helpers (sky, hills, olive, cypress, mist, rays, lilies); not edited here

INK = "#2e2236"

PH = {
    # cool, overcast-bright: lavender-blue sky with a warm horizon so it never reads as grey-black
    "grey": dict(sky=("#5f7fd6", "#8fa8ec", "#bccbf2", "#f4dcc8"), sun=None, cloud="#eef2ff", cloud2="#c4cff0",
                 hill=("#7f8fd8", "#6a9ad0"), mist="#e4ecff", rock="#a8a6d8", rock2="#8584c4", rim="#ffe0c0",
                 grass="#5fb894", ground="#86a8d8", path="#e8d8f0", leaf="#3f9a8a", leaf2="#62c0a8", trunk="#6a4a7a",
                 house="#e8d8e8", house2="#c4b4d8", door="#3c3470"),
    # warm afternoon: teal shadow, peach light
    "warm": dict(sky=("#3f6ee0", "#6fa8f0", "#ffc8a0", "#ffe08a"), sun=(820, 1020, "#fffbe8", "#ffb468"), cloud="#fff4ec", cloud2="#ffd0b8",
                 hill=("#b07ac8", "#d890a8"), mist="#ffe0d0", rock="#e8b48a", rock2="#c88a78", rim="#ffe08a",
                 grass="#56c060", ground="#d8a07a", path="#ffe0b0", leaf="#2a9a5a", leaf2="#6ad070", trunk="#7a4a3a",
                 house="#ffe8cc", house2="#f0bc94", door="#5a3a5a"),
    # blazing gold payoff
    "gold": dict(sky=("#1e8cff", "#6cc8ff", "#ffe08a", "#ffb030"), sun=(640, 900, "#ffffff", "#ffd040"), cloud="#ffffff", cloud2="#fff0b0",
                 hill=("#ffb060", "#ffcf70"), mist="#fff6d0", rock="#ffd890", rock2="#f0a860", rim="#fffbd0",
                 grass="#4cd050", ground="#ffd078", path="#fff2c0", leaf="#22a848", leaf2="#8ae05a", trunk="#8a5a32",
                 house="#fff4dc", house2="#ffd8a0", door="#7a4a3a"),
}


def _clouds(p, c1, c2, seed, y0=260, n=6, op=.9):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, s = r.randint(-300, 1400), y0 + r.randint(-180, 220), r.uniform(.7, 1.3)
        out.append(f'<g opacity="{op}">'
                   f'<ellipse cx="{x}" cy="{y + 30 * s:.0f}" rx="{230 * s:.0f}" ry="{44 * s:.0f}" fill="{c2}"/>'
                   + "".join(f'<circle cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" r="{rr * s:.0f}" fill="{c1}"/>'
                             for dx, dy, rr in ((-120, 0, 70), (-40, -40, 96), (60, -24, 84), (140, 6, 60)))
                   + '</g>')
    return "".join(out)


def _village(P, x0=560, base=1180):
    """Bethany on the far hill: little flat-roofed houses, a few windows, warm in the light."""
    r = random.Random(35)
    out = []
    for i in range(9):
        w, h = r.randint(70, 120), r.randint(60, 110)
        x = x0 - 330 + i * 78 + r.randint(-10, 10)
        y = base - 40 - abs(i - 4) * 14 + r.randint(-6, 6)
        out.append(f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{P["house"]}" stroke="{INK}" stroke-width="4"/>'
                   f'<rect x="{x}" y="{y - h}" width="{w}" height="10" fill="{P["house2"]}"/>'
                   f'<rect x="{x + w * .4:.0f}" y="{y - h * .55:.0f}" width="{w * .2:.0f}" height="{h * .3:.0f}" fill="{P["door"]}"/>')
    return "".join(out)


def _base(p, P, village=True, trees=True):
    far = '<defs></defs>' + g31._sky(p, P["sky"], P["sun"])
    if P["sun"]:
        far += g31._rays(p, P["sun"][0], P["sun"][1], "#fff3d0", ".16")
    far += _clouds(p, P["cloud"], P["cloud2"], 3, 330, 6, .85)
    far += g31._hills(P["hill"][0], 1180, 130, 1)
    if village:
        far += _village(P)
    far += g31._mist(p, P["mist"], 1170, .5, 1)
    mid = g31._hills(P["hill"][1], 1290, 70, 2)
    if trees:
        mid += (g31._cypress(90, 1300, .95, P["leaf"], P["rim"]) + g31._olive(960, 1360, .9, P["leaf"], P["leaf2"], P["trunk"], P["rim"]))
    mid += g31._mist(p, P["mist"], 1310, .4, 2)
    return far, mid


def _ground(p, P, path=True):
    s = (f'<defs><linearGradient id="{p}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["mist"]}"/><stop offset=".12" stop-color="{P["grass"]}"/>'
         f'<stop offset=".6" stop-color="{P["ground"]}"/><stop offset="1" stop-color="{P["leaf"]}"/></linearGradient>'
         f'<linearGradient id="{p}-pa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["path"]}" stop-opacity="0"/><stop offset=".25" stop-color="{P["path"]}" stop-opacity=".6"/>'
         f'<stop offset="1" stop-color="{P["path"]}" stop-opacity=".4"/></linearGradient></defs>'
         f'<path d="M-600,1470 Q200,1430 700,1480 Q1100,1520 1700,1460 L1700,2600 L-600,2600 Z" fill="url(#{p}-gr)"/>')
    if path:
        s += f'<path d="M260,2600 Q420,1900 520,1480 L640,1480 Q760,1900 980,2600 Z" fill="url(#{p}-pa)"/>'
    s += "".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="{P["leaf"]}" stroke-width="6" stroke-linecap="round"/>'
                 for x, y in ((40, 1660), (230, 1740), (860, 1620), (1010, 1760), (150, 1930), (930, 1940)))
    return s


def road(p, ph="grey"):
    P = PH[ph]
    far, mid = _base(p, P)
    near = _ground(p, P) + g31._lilies([(90, 1700, .9), (980, 1720, .9), (60, 1880, .8), (1020, 1900, .85)], "multi", P["leaf"])
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def open_(p, ph="grey"):
    """Close-up backdrop: sky, clouds, soft hills, no village or tree trunks behind heads; colour through y 700-1650."""
    P = PH[ph]
    far, _ = _base(p, P, village=False, trees=False)
    mid = (g31._hills(P["hill"][1], 1300, 70, 2) + g31._cypress(-60, 1320, 1.1, P["leaf"], P["rim"]) + g31._cypress(1140, 1330, 1.1, P["leaf"], P["rim"])
           + g31._mist(p, P["mist"], 1320, .45, 2))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, _ground(p, P, path=False))]


def _cave(p, P, cx=560, lit=0.0):
    """Rock face with a dark cave mouth (deep blue-violet, never black); `lit` adds warm light pouring from inside."""
    d = "#2c2a5a" if lit == 0 else "#4a3460"
    g = (f'<radialGradient id="{p}-in" cx=".5" cy=".7" r=".7"><stop offset="0" stop-color="#ffe8a0" stop-opacity="{lit}"/>'
         f'<stop offset=".7" stop-color="#ffc060" stop-opacity="{lit * .6:.2f}"/><stop offset="1" stop-color="#ffc060" stop-opacity="0"/></radialGradient>')
    rock = (f'<path d="M{cx - 620},1500 C{cx - 640},1040 {cx - 380},700 {cx},680 C{cx + 380},690 {cx + 640},1000 {cx + 620},1500 Z" fill="{P["rock"]}" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M{cx - 520},1380 C{cx - 500},1080 {cx - 380},880 {cx - 220},800" fill="none" stroke="{P["rock2"]}" stroke-width="24" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M{cx + 520},1420 C{cx + 530},1150 {cx + 420},940 {cx + 260},840" fill="none" stroke="{P["rock2"]}" stroke-width="20" stroke-linecap="round" opacity=".6"/>'
            f'<path d="M{cx - 420},800 C{cx - 220},700 {cx + 220},690 {cx + 430},790" fill="none" stroke="{P["rim"]}" stroke-width="10" stroke-linecap="round" opacity=".75"/>'
            f'<path d="M{cx - 470},1200 q60,-40 120,-10 M{cx + 330},1120 q70,-30 130,10 M{cx - 300},960 q50,-20 90,0" fill="none" stroke="{P["rock2"]}" stroke-width="8" stroke-linecap="round"/>')
    door = (f'<path d="M{cx - 170},1480 L{cx - 170},1150 Q{cx},1010 {cx + 170},1150 L{cx + 170},1480 Z" fill="{d}" stroke="{INK}" stroke-width="9"/>'
            f'<ellipse cx="{cx}" cy="1360" rx="260" ry="320" fill="url(#{p}-in)"/>')
    return '<defs>' + g + '</defs>' + rock + door


def tomb(p, ph="grey", lit=None):
    P = PH[ph]
    lit = {"grey": 0.0, "warm": 0.0, "gold": .9}[ph] if lit is None else lit
    far, mid = _base(p, P, village=False)
    near = _ground(p, P, path=False) + _cave(p, P, 560, lit)
    near += g31._lilies([(60, 1720, .9), (1010, 1700, .9), (980, 1880, .8)], "multi", P["leaf"])
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def door(p, ph="grey", lit=None):
    """Close on the cave doorway (cam z ~1.6 on it): rock fills the frame around the opening."""
    P = PH[ph]
    lit = {"grey": 0.0, "warm": 0.0, "gold": .95}[ph] if lit is None else lit
    far = '<defs></defs>' + g31._sky(p, P["sky"], P["sun"]) + _clouds(p, P["cloud"], P["cloud2"], 5, 300, 4, .8)
    near = _ground(p, P, path=False) + _cave(p, P, 540, lit)
    return [("far", .3, far), ("near", 1.0, near)]


def card(p):
    """Verse card sky: deep blue at the top (white text reads), blazing gold horizon, sun and rays."""
    P = dict(PH["gold"])
    far = ('<defs></defs>' + g31._sky(p, ("#0f3fc0", "#2a86ff", "#ffd870", "#ffa020"), (540, 1250, "#fffbe8", "#ffc040", 640))
           + g31._rays(p, 540, 1250, "#fff3d0", ".2") + _clouds(p, "#ffffff", "#ffe4a0", 9, 1050, 5, .7) + g31._hills(P["hill"][0], 1330, 120, 1))
    near = g31._hills(P["hill"][1], 1460, 70, 2) + _ground(p, P, path=False)
    return [("far", .3, far), ("near", 1.0, near)]


# ---- props ----
def stone(p, o=None):
    """The round tomb stone, drawn about its centre (origin = centre) so `fall dir=1` rolls it; a groove shows the turn.
    Place it at the doorway centre y (~1320 at scale 1)."""
    o = o or {}
    r = float(o.get("r", 215))
    c1, c2, rim = o.get("c1", "#9a96c8"), o.get("c2", "#7c78b4"), o.get("rim", "#ffe0c0")
    art = (f'<circle cx="0" cy="0" r="{r:.0f}" fill="{c1}" stroke="{INK}" stroke-width="10"/>'
           f'<circle cx="0" cy="0" r="{r * .66:.0f}" fill="none" stroke="{c2}" stroke-width="14" opacity=".8"/>'
           f'<path d="M{-r * .9:.0f},0 L{r * .9:.0f},0" stroke="{c2}" stroke-width="12" stroke-linecap="round" opacity=".75"/>'
           f'<circle cx="{-r * .35:.0f}" cy="{-r * .4:.0f}" r="{r * .08:.0f}" fill="{c2}" opacity=".7"/>'
           f'<path d="M{-r * .75:.0f},{-r * .55:.0f} A{r:.0f},{r:.0f} 0 0 1 {r * .7:.0f},{-r * .6:.0f}" fill="none" stroke="{rim}" stroke-width="10" stroke-linecap="round" opacity=".8"/>')
    # art sits in the outer group (moves/rolls); the empty -up group keeps the engine's breathing off the rock
    return f'<g id="{p}">{art}<g id="{p}-up"></g></g>'


def mourners(p, o=None):
    """Veiled mourners standing at the back, soft cool silhouettes with a warm rim (John 11:31, 33)."""
    o = o or {}
    col, rim = o.get("color", "#5a5a9a"), o.get("rim", "#ffd0a0")
    out = ""
    for x, h, c in ((-300, 340, col), (-120, 380, "#6a5a9a"), (90, 350, "#4f6a9a"), (290, 320, col)):
        out += (f'<path d="M{x - 95},0 Q{x - 110},{-h * .7:.0f} {x - 30},{-h * .92:.0f} Q{x},{-h * 1.18:.0f} {x + 32},{-h * .92:.0f} Q{x + 110},{-h * .7:.0f} {x + 95},0 Z" fill="{c}" opacity=".92"/>'
                f'<ellipse cx="{x}" cy="{-h * .98:.0f}" rx="44" ry="52" fill="{c}"/>'
                f'<path d="M{x + 36},{-h * 1.04:.0f} Q{x + 54},{-h * .9:.0f} {x + 44},{-h * .7:.0f}" fill="none" stroke="{rim}" stroke-width="5" opacity=".75"/>'
                f'<path d="M{x - 30},{-h * .7:.0f} Q{x},{-h * .6:.0f} {x + 30},{-h * .7:.0f}" fill="none" stroke="{INK}" stroke-width="4" opacity=".35"/>')
    return f'<g id="{p}"><g id="{p}-up">{out}</g></g>'


def register():
    import palette
    import props
    import scenes
    M = palette.MOODS
    M.setdefault("x35_grey", dict(top="#5f7fd6", bot="#f4dcc8", haze="#e4ecff", rim="#ffe0c0", tint="#5a6aa8", ink="#2a2440", grade="#e0e8ff", g=0.03))
    M.setdefault("x35_warm", dict(top="#3f6ee0", bot="#ffe08a", haze="#ffe0d0", rim="#ffe08a", tint="#8a5a6a", ink="#3e2430", grade="#fff0e0", g=0.02))
    M.setdefault("x35_gold", dict(top="#1e8cff", bot="#ffb030", haze="#fff6d0", rim="#fffbd0", tint="#9a6a3a", ink="#4a2a1a", grade="#ffffff", g=0.0))
    for ph in ("grey", "warm", "gold"):
        scenes.SCENES.setdefault(f"x35_road_{ph}", lambda p, ph=ph: road(p, ph))
        scenes.SCENES.setdefault(f"x35_open_{ph}", lambda p, ph=ph: open_(p, ph))
        scenes.SCENES.setdefault(f"x35_tomb_{ph}", lambda p, ph=ph: tomb(p, ph))
        scenes.SCENES.setdefault(f"x35_door_{ph}", lambda p, ph=ph: door(p, ph))
    scenes.SCENES.setdefault("x35_tomb_open", lambda p: tomb(p, "warm", lit=.85))      # the moment it opens: warm light inside
    scenes.SCENES.setdefault("x35_door_open", lambda p: door(p, "warm", lit=.9))
    scenes.SCENES.setdefault("x35_card", card)
    props.PROPS.setdefault("x35_stone", stone)
    props.PROPS.setdefault("x35_mourners", mourners)
