"""x19 "The Light Came Down": cosmic scenes (void, first light, glory nebula, starfield over the earth),
Bethlehem with a falling light, Bethlehem dark (doors shut), and the Jordan. Loads automatically via explainer.register()."""
import math
import random


def _rays(p, op=".32", col="#fffbe8", step=18, w=7):
    return (f'<g id="{p}-rays" opacity="0">' + "".join(
        f'<path d="M0,0 L{1800 * math.cos(math.radians(a)):.0f},{1800 * math.sin(math.radians(a)):.0f} '
        f'L{1800 * math.cos(math.radians(a + w)):.0f},{1800 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(0, 360, step)) + '</g>')


def _starfield(n, seed, y0=-600, y1=2500, big=False, op=(.35, .6, .9)):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.randint(-600, 1680), r.randint(y0, y1)
        rad = r.choice((1.5, 2, 2.5, 3, 4) if not big else (2, 3, 4, 5, 6))
        out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#fff8e0" opacity="{r.choice(op)}"/>')
        if big and rad >= 5:   # a few cross-sparkle stars
            out.append(f'<path d="M{x - 16},{y} L{x + 16},{y} M{x},{y - 16} L{x},{y + 16}" stroke="#fff8e0" stroke-width="2" opacity=".7"/>')
    return "".join(out)


def _bg(p, top, bot):
    return (f'<linearGradient id="{p}-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bg)"/>')


def _glow(p, gid, inner, outer="#ffd27a"):
    return (f'<radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{inner}"/><stop offset=".18" stop-color="{inner}" stop-opacity=".9"/>'
            f'<stop offset=".45" stop-color="{outer}" stop-opacity=".35"/><stop offset="1" stop-color="{outer}" stop-opacity="0"/></radialGradient>')


def _neb(p):
    return (f'<radialGradient id="{p}-n1"><stop offset="0" stop-color="#7a3fa8" stop-opacity=".55"/><stop offset="1" stop-color="#7a3fa8" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{p}-n2"><stop offset="0" stop-color="#2f7fa8" stop-opacity=".45"/><stop offset="1" stop-color="#2f7fa8" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{p}-n3"><stop offset="0" stop-color="#c8507a" stop-opacity=".35"/><stop offset="1" stop-color="#c8507a" stop-opacity="0"/></radialGradient>')


def cosmos_void(p):
    """Before time: almost black, a few dim stars."""
    far = '<defs></defs>' + _bg(p, "#020309", "#0a0d22") + _starfield(40, 7, op=(.2, .35, .5))
    return [("far", .3, far)]


def cosmos_first(p):
    """One point of light in the dark (John 1:1)."""
    far = ('<defs>' + _glow(p, "core", "#fffbe6", "#ffcf6a") + '</defs>' + _bg(p, "#03040c", "#0c0f26")
           + _starfield(50, 8, op=(.2, .35, .5))
           + f'<circle cx="540" cy="760" r="520" fill="url(#{p}-core)" opacity=".75"/>'
           + '<circle cx="540" cy="760" r="18" fill="#fffef4"/>'
           + _rays(p, ".18", "#fff3c8", 24, 4))
    return [("far", .3, far)]


def cosmos_glory(p):
    """The Word with God: deep nebula, dense stars, a golden core behind the figure, slow rays."""
    far = ('<defs>' + _neb(p) + _glow(p, "core", "#fff6d8", "#ffb85c") + '</defs>' + _bg(p, "#070a1e", "#1a1240")
           + f'<ellipse cx="200" cy="500" rx="700" ry="420" fill="url(#{p}-n1)"/>'
           + f'<ellipse cx="900" cy="1200" rx="650" ry="460" fill="url(#{p}-n2)"/>'
           + f'<ellipse cx="620" cy="300" rx="520" ry="300" fill="url(#{p}-n3)"/>'
           + _starfield(150, 9, big=True)
           + _rays(p, ".22", "#fff3c8", 18, 6)
           + f'<circle cx="540" cy="900" r="760" fill="url(#{p}-core)" opacity=".8"/>')
    return [("far", .3, far)]


def cosmos_stars(p):
    """All things made by him: a galaxy band across the sky over the dark curve of the earth, one warm light on it."""
    r = random.Random(11)
    band = "".join(f'<circle cx="{x}" cy="{int(1300 - x * .9 + r.gauss(0, 120))}" r="{r.choice((1.5, 2, 2.5, 3))}" fill="#fff4e0" opacity="{r.choice((.4, .6, .8))}"/>'
                   for x in [r.randint(-500, 1600) for _ in range(260)])
    far = ('<defs>' + _neb(p) + _glow(p, "dawn", "#fff3c8", "#ff9f5a") + '</defs>' + _bg(p, "#050820", "#1c1a48")
           + f'<ellipse cx="540" cy="820" rx="1100" ry="260" fill="url(#{p}-n1)" transform="rotate(-42 540 820)"/>'
           + f'<ellipse cx="540" cy="820" rx="900" ry="160" fill="url(#{p}-n2)" transform="rotate(-42 540 820)"/>'
           + band + _starfield(120, 12, big=True)
           + _rays(p, ".14", "#ffe7b0", 20, 5))
    near = (f'<circle cx="540" cy="1560" r="520" fill="url(#{p}-dawn)" opacity=".85"/>'
            '<path d="M-600,1700 Q540,1380 1680,1700 L1680,2600 L-600,2600 Z" fill="#0c1430"/>'
            '<path d="M-600,1700 Q540,1380 1680,1700" fill="none" stroke="#ffd98a" stroke-width="8" opacity=".75"/>')
    return [("far", .3, far), ("near", 1.0, near)]


def _bethlehem(p, lit=True, beam=False):
    import scenes as S
    far = (S._defs(p) + S._sky(p, "#141a44", "#3e4282") + S._stars(80) + _starfield(40, 21, y1=900, big=True)
           + S._hills("#2e3360", 1150, 110))
    if beam:
        far += ('<defs>' + _glow(p, "star", "#fffef0", "#ffe39a")
                + f'<linearGradient id="{p}-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c8" stop-opacity=".0"/>'
                  f'<stop offset=".25" stop-color="#fff3c8" stop-opacity=".55"/><stop offset="1" stop-color="#fff3c8" stop-opacity=".15"/></linearGradient></defs>'
                + f'<path d="M500,-400 L580,-400 L760,1300 L320,1300 Z" fill="url(#{p}-beam)"/>'
                + f'<circle cx="540" cy="160" r="260" fill="url(#{p}-star)"/>'
                + '<path d="M540,90 L556,144 610,160 556,176 540,230 524,176 470,160 524,144Z" fill="#fffef4"/>'
                + _rays(p, ".2", "#fff3c8", 20, 5))
    mid = ("".join(S._house(x, y, w, h, "#9a8070", lit) for x, y, w, h in [(-120, 1060, 220, 200), (140, 1000, 180, 260), (380, 1050, 240, 210), (680, 1010, 200, 250), (930, 1070, 220, 190)])
           + S._hills("#3a3f68", 1300, 30, 1))
    near = ('<path d="M-600,1460 Q100,1430 600,1470 Q1100,1500 1700,1450 L1700,2600 L-600,2600 Z" fill="#4e4466"/>'
            + "".join(S._house(x, y, w, h, "#a88a6a", lit) for x, y, w, h in [(-300, 1240, 260, 260), (980, 1220, 280, 280)]))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def jordan(p):
    """The Jordan at Bethabara: tan hills, a wide river, reeds on both banks, warm late light."""
    import scenes as S
    far = (S._defs(p) + S._sky(p, "#f3a25a", "#ffe2b0") + f'<circle cx="180" cy="380" r="300" fill="url(#{p}-sun)"/>'
           + S._hills("#d9a86e", 1180, 120) + S._hills("#c48f5a", 1260, 70, 2))
    reeds = "".join(f'<path d="M{x},{y} q{(x % 7) - 3},-60 {(x % 11) - 5},-{110 + x % 40}" fill="none" stroke="#6a7a3a" stroke-width="7" stroke-linecap="round"/>'
                    for x, y in [(x, 1470) for x in range(-200, 120, 26)] + [(x, 1470) for x in range(900, 1300, 26)])
    near = ('<path d="M-600,1440 Q100,1420 600,1450 Q1100,1470 1700,1430 L1700,2600 L-600,2600 Z" fill="#cfa46a"/>'
            '<path d="M-600,1540 Q0,1500 540,1560 Q1000,1610 1700,1540 L1700,1860 Q1000,1920 540,1870 Q0,1820 -600,1870 Z" fill="#5fa8c8" stroke="#4a2c1a" stroke-width="6"/>'
            + "".join(f'<path d="M{x},{y} q30,-10 60,0" fill="none" stroke="#e8fbff" stroke-width="7" stroke-linecap="round" opacity=".85"/>' for x, y in [(80, 1630), (420, 1700), (760, 1670), (260, 1790), (900, 1770)])
            + reeds)
    return [("far", .4, far), ("near", 1.0, near)]


def register():
    import scenes
    for name, fn, mood in [("cosmos_void", cosmos_void, "night"), ("cosmos_first", cosmos_first, "night"),
                           ("cosmos_glory", cosmos_glory, "night"), ("cosmos_stars", cosmos_stars, "night"),
                           ("bethlehem_light", lambda p: _bethlehem(p, True, True), "night"),
                           ("bethlehem_dark", lambda p: _bethlehem(p, False, False), "night"),
                           ("jordan", jordan, "golden")]:
        scenes.SCENES.setdefault(name, fn)
