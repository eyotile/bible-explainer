"""Colourful backgrounds for kids' Bible stories. Each scene returns layers far -> near:
[(name, depth, svg)]; depth < 1 moves/zooms less with the camera (parallax), and far layers are
softened by atmospheric haze toward the sky colour (added by compile.py; no live blur filters, they are slow). Characters and effects go on the 'stage' layer (depth 1).
Coordinates are the 1080x1920 frame; the ground line is around y=1500."""
import math

INK = "#4a2c1a"


def _clouds(p, spots):
    return "".join(f'<g opacity=".95"><ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .32:.0f}" fill="#fff"/>'
                   f'<ellipse cx="{x - w * .35:.0f}" cy="{y - w * .18:.0f}" rx="{w * .45:.0f}" ry="{w * .36:.0f}" fill="#fff"/>'
                   f'<ellipse cx="{x + w * .3:.0f}" cy="{y - w * .24:.0f}" rx="{w * .52:.0f}" ry="{w * .42:.0f}" fill="#fff"/></g>'
                   for x, y, w in spots)


def _defs(p):
    return (f'<defs><filter id="{p}-blur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>'
            f'<filter id="{p}-blur2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.5"/></filter>'
            f'<radialGradient id="{p}-sun"><stop offset="0" stop-color="#fffbe6"/><stop offset=".35" stop-color="#fff1a8"/><stop offset="1" stop-color="#fff1a8" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{p}-bok"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".9"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{p}-vig" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0d05" stop-opacity=".35"/></radialGradient>'
            '</defs>')


SKY = {}   # set by compile.py from the shot's mood: {"top":..,"bot":..}; empty = the scene's own sky
MARK_LIGHTS = False   # set by compile.py while a shot with reel `lights` builds its scene


def light(x, y, r=90, color="#ffd77a", refl=None, flicker=False):
    """Declare a lamp / window / fire of the scene at (x, y) in the layer whose markup this is placed in. With reel
    `lights` on (motion_preset: cinematic, night/lamp/storm/dusk moods) compile.py turns it into a real glow (halo +
    hot core, optional reflection streak at y=refl, optional flicker); otherwise it adds nothing (old pages unchanged)."""
    if not MARK_LIGHTS:
        return ""
    return f'<g data-light="{x:g},{y:g},{r:g},{color},{"" if refl is None else f"{refl:g}"},{1 if flicker else 0}"/>'


def scatter(kind="tree", n=20, seed=1, band=(1150, 1450), x=(-500, 1580), scale=(.35, 1.0), jitter=.06, haze=None,
            haze_amt=.55, color=None, op=1.0):
    """Seeded instancing with depth (reel step 1): n copies of a small shape (tree, pine, palm, bush, rock, flower, grass,
    star) spread over x and the band y0..y1. Size grows with y (perspective: scale[0] at y0, scale[1] at y1), colour is
    jittered, and copies are blended toward the mood `haze` with distance, drawn far to near. Pure markup: baked with the
    layer, costs nothing at render time. Example (shot key): scatter: [{kind: pine, n: 40, seed: 3, band: [1150, 1420], layer: mid}]"""
    import random, colorsys
    r = random.Random(seed)
    y0, y1 = band
    base = {"tree": "#4f9d3a", "pine": "#2f7a4a", "palm": "#3f8f4a", "bush": "#5f9a4f", "rock": "#b8a48a", "flower": None,
            "grass": "#6aa84f", "star": "#fff6d0"}.get(kind, "#6aa84f")
    flowers = ("#ff7aa2", "#ffd34d", "#b48cff", "#ffffff", "#ff9b5a")

    def hx(c):
        c = c.lstrip("#")
        return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def tone(c, k, t):
        h, l, sa = colorsys.rgb_to_hls(*hx(c))
        rgb = colorsys.hls_to_rgb(h, min(1, max(0, l + k)), sa)
        if haze:
            hz = hx(haze); rgb = tuple(a + (b - a) * t for a, b in zip(rgb, hz))
        return "#" + "".join(f"{int(round(v * 255)):02x}" for v in rgb)
    items = sorted(((r.uniform(*x), r.uniform(y0, y1), r.random(), r.uniform(-jitter, jitter)) for _ in range(n)), key=lambda q: q[1])
    out = []
    for px, py, rr, jj in items:
        d = (py - y0) / max(1, y1 - y0)                     # 0 = far edge of the band, 1 = near edge
        sc = scale[0] + (scale[1] - scale[0]) * d
        hz = haze_amt * (1 - d) if haze else 0
        c = tone(color or base or flowers[int(rr * len(flowers))], jj, hz)
        dk = tone(color or base or "#6aa84f", jj - .1, hz)
        ink = tone(INK, 0, hz * .8)
        sw = max(1.5, 5 * sc)
        opa = f' opacity="{op}"' if op != 1 else ""
        g = f'<g transform="translate({px:.0f},{py:.0f}) scale({sc:.3f})"{opa}>'
        if kind == "pine":
            g += (f'<rect x="-7" y="-26" width="14" height="28" fill="{tone("#7a4a2a", jj, hz)}"/>'
                  + "".join(f'<path d="M0,{-170 + k * 46} L{40 + k * 16},{-82 + k * 40} L{-40 - k * 16},{-82 + k * 40} Z" fill="{c if k % 2 else dk}" stroke="{ink}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>' for k in range(3)))
        elif kind == "tree":
            g += (f'<rect x="-8" y="-60" width="16" height="62" fill="{tone("#8a5a2b", jj, hz)}" stroke="{ink}" stroke-width="{sw:.1f}"/>'
                  f'<circle cx="0" cy="-96" r="54" fill="{dk}" stroke="{ink}" stroke-width="{sw:.1f}"/><circle cx="-18" cy="-112" r="30" fill="{c}"/>')
        elif kind == "palm":
            g += (f'<path d="M0,0 Q10,-80 -6,-170" fill="none" stroke="{tone("#9a6a3a", jj, hz)}" stroke-width="14" stroke-linecap="round"/>'
                  + "".join(f'<path d="M-6,-170 q{a * 40},-30 {a * 90},{20 + abs(a) * 10}" fill="none" stroke="{c}" stroke-width="16" stroke-linecap="round"/>' for a in (-1.2, -.6, .6, 1.2)))
        elif kind == "bush":
            g += "".join(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{dk if k == 0 else c}" stroke="{ink}" stroke-width="{sw:.1f}"/>'
                         for k, (cx, cy, rad) in enumerate(((0, -34, 38), (-34, -22, 26), (32, -20, 28))))
        elif kind == "rock":
            w = 40 + rr * 40
            g += (f'<path d="M{-w:.0f},0 Q{-w * .9:.0f},{-w * .7:.0f} {-w * .2:.0f},{-w * .8:.0f} Q{w * .7:.0f},{-w * .75:.0f} {w:.0f},0 Z" fill="{c}" stroke="{ink}" stroke-width="{sw:.1f}"/>'
                  f'<path d="M{-w * .5:.0f},{-w * .55:.0f} Q0,{-w * .72:.0f} {w * .35:.0f},{-w * .6:.0f}" fill="none" stroke="#ffffff" stroke-width="{max(2, 6 * sc):.1f}" opacity=".35" stroke-linecap="round"/>')
        elif kind == "flower":
            g += (f'<path d="M0,0 q-4,-22 2,-38" fill="none" stroke="{tone("#5f9a4f", jj, hz)}" stroke-width="6" stroke-linecap="round"/>'
                  f'<circle cx="2" cy="-42" r="11" fill="{c}" stroke="{ink}" stroke-width="{max(1.5, 3 * sc):.1f}"/><circle cx="2" cy="-42" r="4" fill="#ffd34d"/>')
        elif kind == "grass":
            g += f'<path d="M0,0 q-6,-26 -16,-34 M0,0 q0,-30 2,-42 M0,0 q8,-24 18,-30" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
        elif kind == "star":
            rad = 2 + rr * 4
            g += (f'<circle r="{rad:.1f}" fill="{c}" opacity="{.5 + rr * .5:.2f}"/>' if rr < .8 else
                  f'<path d="M0,{-rad * 2.2:.1f} L{rad * .5:.1f},{-rad * .5:.1f} L{rad * 2.2:.1f},0 L{rad * .5:.1f},{rad * .5:.1f} L0,{rad * 2.2:.1f} '
                  f'L{-rad * .5:.1f},{rad * .5:.1f} L{-rad * 2.2:.1f},0 L{-rad * .5:.1f},{-rad * .5:.1f} Z" fill="{c}"/>')
        out.append(g + "</g>")
    return "".join(out)


def _sky(p, top, bot):
    top, bot = SKY.get("top", top), SKY.get("bot", bot)
    return (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky)"/>')


def valley(p, mood="day"):
    """The Valley of Elah: soft sky, far hills and tents, green-gold mid hills with a stream, warm ground."""
    top, bot = {"day": ("#5fb8f0", "#ffe7b0"), "gold": ("#f6b26b", "#ffe7b0")}[mood]
    far = (_sky(p, top, bot)
           + f'<circle cx="820" cy="460" r="260" fill="url(#{p}-sun)"/><circle cx="820" cy="460" r="70" fill="#fffbe6"/>'
           + _clouds(p, [(200, 330, 130), (640, 240, 100), (980, 380, 110)])
           + f'<g><path d="M-600,1180 Q-100,960 300,1080 Q620,940 900,1050 Q1200,980 1700,1100 L1700,1500 L-600,1500 Z" fill="#a8c98a"/>'
           + "".join(f'<path d="M{x},{1060 - (x % 7) * 3} l20,-34 l20,34 Z" fill="#fff6e0"/>' for x in range(560, 860, 52))
           + '</g>')
    mid = (f'<g><path d="M-600,1320 Q-100,1170 380,1270 Q760,1180 1100,1260 Q1400,1220 1700,1290 L1700,1600 L-600,1600 Z" fill="#7cbf5a"/>'
           + "".join(f'<g><rect x="{x - 6}" y="{y - 10}" width="12" height="44" fill="#8a5a2b"/><circle cx="{x}" cy="{y - 26}" r="{r}" fill="#4f9d3a"/>'
                     f'<circle cx="{x - r * .4:.0f}" cy="{y - 34}" r="{r * .55:.0f}" fill="#62b54a"/></g>'
                     for x, y, r in [(80, 1290, 44), (300, 1260, 36), (960, 1270, 40), (1040, 1290, 30)])
           + '<path d="M-600,1420 Q-100,1380 300,1430 Q600,1470 900,1430 Q1200,1400 1700,1440" fill="none" stroke="#8fd3ef" stroke-width="40" stroke-linecap="round"/>'
           '<path d="M-200,1418 Q200,1400 500,1426" fill="none" stroke="#e6f8ff" stroke-width="6" stroke-linecap="round" opacity=".8"/></g>')
    near = ('<path d="M-600,1470 Q-100,1430 400,1470 Q800,1500 1700,1460 L1700,2600 L-600,2600 Z" fill="#f2cf8a"/>'
            '<path d="M-600,1600 Q200,1560 700,1610 Q1100,1650 1700,1600 L1700,2600 L-600,2600 Z" fill="#e8bd74" opacity=".6"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .62:.0f}" fill="#c9b49a" stroke="{INK}" stroke-width="5"/>'
                      f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" rx="{r * .35:.0f}" ry="{r * .18:.0f}" fill="#fff" opacity=".35"/>'
                      for x, y, r in [(70, 1720, 40), (990, 1680, 30), (760, 1880, 46), (260, 1900, 26)])
            + "".join(f'<g><path d="M{x},{y} q-6,-26 -16,-34 M{x},{y} q0,-30 2,-42 M{x},{y} q8,-24 18,-30" fill="none" stroke="#6aa84f" stroke-width="6" stroke-linecap="round"/>'
                      f'<circle cx="{x + 18}" cy="{y - 32}" r="7" fill="{c}"/></g>'
                      for x, y, c in [(40, 1560, "#ff7aa2"), (430, 1640, "#ffd34d"), (880, 1560, "#ff7aa2"), (1020, 1800, "#b48cff"), (560, 1790, "#ffd34d")]))
    return [("far", .35, _defs(p) + far), ("mid", .65, mid), ("near", 1.0, near)]


def glory(p):
    """Warm heavenly backdrop for a verse moment: golden gradient, slow rays, soft hills."""
    far = (_defs(p) + _sky(p, "#ffb85c", "#fff2c6")
           + f'<g id="{p}-rays" opacity="0">' + "".join(
               f'<path d="M0,0 L{1700 * math.cos(math.radians(a)):.0f},{1700 * math.sin(math.radians(a)):.0f} '
               f'L{1700 * math.cos(math.radians(a + 8)):.0f},{1700 * math.sin(math.radians(a + 8)):.0f} Z" fill="#fffbe8" opacity=".5"/>'
               for a in range(0, 360, 20)) + '</g>'
           + _clouds(p, [(180, 420, 120), (900, 330, 110)])
           + f'<g><path d="M-600,1400 Q-100,1200 400,1320 Q800,1220 1700,1340 L1700,2600 L-600,2600 Z" fill="#e9b872"/></g>')
    near = ('<ellipse cx="540" cy="1880" rx="620" ry="250" fill="#b58f6b" stroke="#4a2c1a" stroke-width="7"/>'
            '<ellipse cx="420" cy="1780" rx="220" ry="40" fill="#fff" opacity=".18"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def bedroom_night(p):
    """Cozy kids' bedroom at night: window with moon and stars, warm lamp bokeh, soft depth of field."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#2b2f5e"/>'
           + f'<g><rect x="560" y="260" width="420" height="520" rx="24" fill="#18204a" stroke="#f3e2c0" stroke-width="18"/>'
           f'<circle cx="860" cy="380" r="54" fill="#fff6d0"/><circle cx="884" cy="366" r="50" fill="#18204a"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6d0"/>' for x, y, r in [(620, 330, 4), (700, 420, 3), (760, 300, 5), (650, 560, 3), (900, 560, 4)])
           + f'<rect x="80" y="300" width="300" height="180" rx="12" fill="#6a4a8c"/><rect x="100" y="320" width="60" height="140" fill="#ff9b71"/>'
           f'<rect x="170" y="330" width="50" height="130" fill="#6ec6ff"/><rect x="230" y="320" width="70" height="140" fill="#ffd34d"/></g>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-bok)"/>' for x, y, r in [(180, 900, 90), (360, 760, 60), (950, 1000, 110), (120, 1200, 70)]))
    near = ('<path d="M-600,1460 L1700,1460 L1700,2600 L-600,2600 Z" fill="#7a5a8c"/>'
            '<rect x="-60" y="1180" width="820" height="420" rx="40" fill="#5b8def" stroke="#4a2c1a" stroke-width="7"/>'
            '<rect x="-60" y="1130" width="280" height="140" rx="50" fill="#fff6e5" stroke="#4a2c1a" stroke-width="7"/>'
            '<rect x="860" y="1200" width="160" height="260" rx="16" fill="#a0632e" stroke="#4a2c1a" stroke-width="7"/>'
            '<path d="M900,1200 L940,1090 L1000,1200 Z" fill="#ffd34d" stroke="#4a2c1a" stroke-width="6"/>'
            '<circle cx="950" cy="1140" r="120" fill="#ffe9a8" opacity=".25"/>' + light(950, 1150, 160, "#ffe9a8"))
    return [("far", .35, far), ("near", 1.0, near)]


SCENES = {"valley": valley, "valley_gold": lambda p: valley(p, "gold"), "glory": glory, "bedroom_night": bedroom_night}


def tent(p):
    """Inside King Saul's army tent: warm lantern light, draped red cloth, a throne and spears."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#7a3b2a"/>'
           + f'<g><path d="M-600,-100 L540,-300 L1700,-100 L1700,1500 L-600,1500 Z" fill="#c9553d"/>'
           + "".join(f'<path d="M{x},-200 Q{x + 40},700 {x},1500" fill="none" stroke="#a5402e" stroke-width="26" opacity=".7"/>' for x in range(-300, 1500, 220))
           + '<path d="M240,1500 L540,300 L840,1500 Z" fill="#f2c98a" opacity=".55"/>'
           + "".join(f'<g><rect x="{x}" y="700" width="14" height="760" fill="#7a4a22"/><path d="M{x + 7},640 l16,70 l-32,0 Z" fill="#e8c06a"/></g>' for x in (60, 120, 980))
           + '</g>'
           + f'<circle cx="300" cy="560" r="160" fill="url(#{p}-bok)"/><circle cx="820" cy="520" r="140" fill="url(#{p}-bok)"/>')
    near = ('<path d="M-600,1460 L1700,1460 L1700,2600 L-600,2600 Z" fill="#a26b3f"/>'
            '<ellipse cx="560" cy="1640" rx="520" ry="120" fill="#b83a2e" stroke="#4a2c1a" stroke-width="7"/>'
            '<ellipse cx="560" cy="1640" rx="420" ry="80" fill="none" stroke="#f4c430" stroke-width="10" opacity=".8"/>'
            '<rect x="700" y="1080" width="300" height="420" rx="30" fill="#8a5a2b" stroke="#4a2c1a" stroke-width="7"/>'
            '<rect x="730" y="980" width="240" height="160" rx="40" fill="#a0632e" stroke="#4a2c1a" stroke-width="7"/>'
            '<g transform="translate(300,600)"><rect x="-6" y="0" width="12" height="60" fill="#4a2c1a"/><rect x="-34" y="60" width="68" height="90" rx="12" fill="#f4c430" stroke="#4a2c1a" stroke-width="6"/>'
            '<circle cx="0" cy="105" r="26" fill="#fff3b0"/></g>' + light(300, 705, 150, "#ffcf7a", flicker=True))
    return [("far", .4, far), ("near", 1.0, near)]


def brook(p):
    """By the brook: a wide sparkling stream in front, smooth stones on the bank, soft hills behind."""
    lay = valley(p)
    near = ('<path d="M-600,1430 Q-100,1400 400,1430 Q800,1460 1700,1420 L1700,2600 L-600,2600 Z" fill="#cfe9a8"/>'
            '<path d="M-600,1560 Q0,1500 540,1580 Q1000,1640 1700,1560 L1700,1900 Q1000,1960 540,1900 Q0,1840 -600,1900 Z" fill="#7cc8ea" stroke="#4a2c1a" stroke-width="6"/>'
            + "".join(f'<path d="M{x},{y} q30,-10 60,0" fill="none" stroke="#e8fbff" stroke-width="7" stroke-linecap="round" opacity=".9"/>' for x, y in [(80, 1650), (420, 1720), (760, 1690), (260, 1820), (900, 1800)])
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="#c9cdd3" stroke="#4a2c1a" stroke-width="5"/><ellipse cx="{x - r * .3:.0f}" cy="{y - r * .25:.0f}" rx="{r * .3:.0f}" ry="{r * .15:.0f}" fill="#fff" opacity=".6"/>'
                      for x, y, r in [(150, 1990, 30), (300, 2030, 24), (720, 2000, 28), (860, 2040, 22), (520, 2060, 26)])
            + '<path d="M-600,1950 Q0,1930 600,1960 Q1100,1980 1700,1950 L1700,2600 L-600,2600 Z" fill="#e9c98c" opacity=".0"/>')
    return [lay[0], lay[1], ("near", 1.0, near)]


def hill_dusk(p):
    """A memory: shepherd's hillside at dusk, warm sepia sky, soft glow (used for flashbacks)."""
    far = (_defs(p) + _sky(p, "#f3a25a", "#ffe2b0")
           + f'<circle cx="760" cy="760" r="300" fill="url(#{p}-sun)"/><circle cx="760" cy="760" r="80" fill="#fff4d0"/>'
           + f'<g><path d="M-600,1250 Q0,1050 520,1180 Q1000,1080 1700,1220 L1700,1600 L-600,1600 Z" fill="#c7a46a"/></g>')
    near = ('<path d="M-600,1400 Q100,1300 640,1390 Q1100,1460 1700,1380 L1700,2600 L-600,2600 Z" fill="#9cc56b"/>'
            + "".join(f'<g><path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="#6aa84f" stroke-width="6" stroke-linecap="round"/></g>'
                      for x, y in [(60, 1600), (380, 1660), (820, 1600), (1000, 1760)])
            + '<rect x="-600" y="-600" width="2280" height="3120" fill="#f0b46a" opacity=".12"/>')
    return [("far", .35, far), ("near", 1.0, near)]


SCENES.update({"tent": tent, "brook": brook, "hill_dusk": hill_dusk})


# ----------------------------------------------------------------------------- Noah's ark
def _hills(color, base, amp, seed=0):
    pts = " ".join(f"Q{x + 140},{base - amp * (1 + ((x // 280 + seed) % 3)) * .5:.0f} {x + 280},{base}" for x in range(-600, 1700, 280))
    return f'<path d="M-600,{base} {pts} L1700,2600 L-600,2600 Z" fill="{color}"/>'


def village(p):
    """Long ago, before the flood: flat-roofed mud houses under a grey sky (mood: grey)."""
    far = (_defs(p) + _sky(p, "#8d95a8", "#cfc9bd") + _clouds(p, [(220, 300, 160), (760, 220, 150), (980, 420, 120)])
           + _hills("#a7a48f", 1200, 90))
    houses = "".join(f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c9a77a" stroke="{INK}" stroke-width="6"/>'
                     f'<rect x="{x - 8}" y="{y - 16}" width="{w + 16}" height="20" fill="#a8845a" stroke="{INK}" stroke-width="6"/>'
                     f'<rect x="{x + w * .4:.0f}" y="{y + h - 70}" width="{w * .22:.0f}" height="70" fill="#5a3a24"/>'
                     f'<rect x="{x + 16}" y="{y + 24}" width="30" height="26" fill="#5a3a24"/></g>'
                     for x, y, w, h in [(-140, 1180, 260, 240), (180, 1220, 200, 200), (700, 1170, 280, 250), (1000, 1230, 220, 190)])
    mid = _hills("#b7ab86", 1380, 40, 1) + houses
    near = ('<path d="M-600,1460 Q0,1430 540,1470 Q1100,1500 1700,1450 L1700,2600 L-600,2600 Z" fill="#d6c094"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="#b8a888" stroke="{INK}" stroke-width="5"/>' for x, y, r in [(90, 1760, 34), (930, 1700, 28), (600, 1900, 40)]))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def meadow(p):
    """A bright green hillside with trees: where the ark is built, and where everyone comes out after the flood."""
    far = (_defs(p) + _sky(p, "#5fb8f0", "#e8f6ff") + f'<circle cx="840" cy="430" r="240" fill="url(#{p}-sun)"/><circle cx="840" cy="430" r="64" fill="#fffbe6"/>'
           + _clouds(p, [(180, 320, 130), (620, 230, 100), (1000, 360, 110)]) + _hills("#9fd08a", 1180, 120))
    trees = "".join(f'<g><rect x="{x - 9}" y="{y - 70}" width="18" height="80" fill="#8a5a2b" stroke="{INK}" stroke-width="5"/>'
                    f'<circle cx="{x}" cy="{y - 110}" r="{r}" fill="#4fa83c" stroke="{INK}" stroke-width="6"/>'
                    f'<circle cx="{x - r * .35:.0f}" cy="{y - 122}" r="{r * .45:.0f}" fill="#6cc152"/></g>'
                    for x, y, r in [(-60, 1330, 70), (130, 1300, 56), (930, 1310, 64), (1120, 1340, 70)])
    mid = _hills("#7cc35e", 1350, 50, 2) + trees
    near = ('<path d="M-600,1450 Q-100,1410 400,1450 Q800,1480 1700,1440 L1700,2600 L-600,2600 Z" fill="#8fd16a"/>'
            '<path d="M-600,1620 Q200,1580 700,1630 Q1100,1660 1700,1610 L1700,2600 L-600,2600 Z" fill="#7cc35e" opacity=".7"/>'
            + "".join(f'<g><path d="M{x},{y} q-6,-26 -16,-34 M{x},{y} q0,-30 2,-42 M{x},{y} q8,-24 18,-30" fill="none" stroke="#4f9d3a" stroke-width="6" stroke-linecap="round"/>'
                      f'<circle cx="{x + 18}" cy="{y - 32}" r="8" fill="{c}"/></g>'
                      for x, y, c in [(40, 1560, "#ff7aa2"), (430, 1680, "#ffd34d"), (880, 1570, "#ff7aa2"), (1020, 1820, "#b48cff"), (260, 1880, "#ffd34d"), (720, 1900, "#ff9f4a")]))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def _sea(y, c1, c2, n=9, amp=26):
    waves = " ".join(f"q60,{-amp} 120,0 q60,{amp} 120,0" for _ in range(n))
    return (f'<path d="M-700,{y} {waves} L1900,2600 L-700,2600 Z" fill="{c1}" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<path d="M{x},{y + 50 + k * 70} q30,-12 60,0" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
                      for k in range(4) for x in range(-500 + k * 70, 1700, 260)))


def storm_sea(p):
    """The flood: dark rolling clouds, rain and a wide wild sea (mood: storm). Add fx: rain, waves."""
    far = (_defs(p) + _sky(p, "#28304e", "#4f5d82")
           + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .5:.0f}" fill="{c}"/>' for x, y, r, c in
                     [(100, 260, 260, "#3a4466"), (600, 200, 300, "#323b5c"), (1000, 320, 240, "#3e4a70"), (300, 480, 220, "#465278"), (860, 520, 260, "#404c72")])
           + _sea(1250, "#3b5f8a", "#8fb3d9", amp=30))
    mid = _sea(1400, "#2f6fa3", "#a8d4f0", amp=36)
    near = _sea(1700, "#2a5d8f", "#cfe8ff", amp=44)
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def calm_sea(p):
    """After the rain: a sunrise over still water, the first mountain tops peeking out (mood: dawn)."""
    far = (_defs(p) + _sky(p, "#8fa8e8", "#ffd2b0") + f'<circle cx="540" cy="900" r="320" fill="url(#{p}-sun)"/><circle cx="540" cy="900" r="90" fill="#fff3d6"/>'
           + _clouds(p, [(200, 360, 120), (880, 300, 110)])
           + "".join(f'<path d="M{x - w},1240 L{x},{1240 - h} L{x + w},1240 Z" fill="#8f86a8" stroke="{INK}" stroke-width="6"/>'
                     f'<path d="M{x - w * .25:.0f},{1240 - h * .75:.0f} L{x},{1240 - h} L{x + w * .25:.0f},{1240 - h * .75:.0f} Z" fill="#fff6ea"/>'
                     for x, w, h in [(180, 160, 150), (860, 200, 190)])
           + _sea(1240, "#7fb0d8", "#e8f6ff", amp=10))
    near = _sea(1500, "#5c9ccc", "#e8f6ff", amp=14)
    return [("far", .35, far), ("near", 1.0, near)]


def mountain(p):
    """The mountains of Ararat: a green slope where the ark rests, the valley below drying out (mood: midday)."""
    far = (_defs(p) + _sky(p, "#5fb8f0", "#eaf6ff") + _clouds(p, [(220, 300, 120), (900, 260, 120)])
           + "".join(f'<path d="M{x - w},1300 L{x},{1300 - h} L{x + w},1300 Z" fill="#9a9fc2" stroke="{INK}" stroke-width="6"/>'
                     f'<path d="M{x - w * .3:.0f},{1300 - h * .7:.0f} L{x},{1300 - h} L{x + w * .3:.0f},{1300 - h * .7:.0f} Z" fill="#fff"/>'
                     for x, w, h in [(120, 260, 420), (620, 330, 560), (1020, 240, 380)]))
    mid = ('<path d="M-600,1420 Q100,1240 600,1330 Q1000,1400 1700,1300 L1700,2600 L-600,2600 Z" fill="#7cc35e"/>'
           + '<path d="M-600,1520 Q300,1480 1700,1530 L1700,2600 L-600,2600 Z" fill="#9cc9e6" opacity=".55"/>')
    near = ('<path d="M-600,1500 Q200,1440 700,1480 Q1100,1520 1700,1470 L1700,2600 L-600,2600 Z" fill="#8fd16a"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .3:.0f}" fill="#9fd4f0" stroke="{INK}" stroke-width="4" opacity=".9"/>' for x, y, r in [(160, 1760, 70), (820, 1820, 90), (500, 1960, 60)]))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


SCENES.update({"village": village, "meadow": meadow, "storm_sea": storm_sea, "calm_sea": calm_sea, "mountain": mountain})


# ----------------------------------------------------------------------------- Christmas and New Year
def _stars(n=40, y0=-200, y1=1000, seed=3):
    import random
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(-500, 1600)}" cy="{r.randint(y0, y1)}" r="{r.choice((2, 3, 3, 4, 5))}" fill="#fff6d0" opacity="{r.choice((.6, .8, 1))}"/>'
                   for _ in range(n))


def _house(x, y, w, h, wall="#d9b98a", lit=True):
    win = "#ffd77a" if lit else "#3a3050"
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - 8}" y="{y - 16}" width="{w + 16}" height="20" fill="{_dark(wall)}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x + w * .4:.0f}" y="{y + h - 70}" width="{w * .22:.0f}" height="70" fill="#5a3a24" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{x + 16}" y="{y + 24}" width="34" height="30" fill="{win}" stroke="{INK}" stroke-width="5"/>'
            + (f'<rect x="{x + w - 50}" y="{y + 24}" width="34" height="30" fill="{win}" stroke="{INK}" stroke-width="5"/>' if w > 160 else "")
            + ((light(x + 33, y + 39, 95) + (light(x + w - 33, y + 39, 95) if w > 160 else "")) if lit else "") + '</g>')


def _dark(c):
    c = c.lstrip("#"); r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return f"#{int(r * .8):02x}{int(g * .8):02x}{int(b * .8):02x}"


def bethlehem_night(p):
    """Bethlehem at night: a little hill town, every window lit (every room full), a starry sky."""
    far = (_defs(p) + _sky(p, "#1e2550", "#4a4f8a") + _stars(60) + f'<circle cx="860" cy="300" r="60" fill="#fff6d0"/><circle cx="884" cy="286" r="56" fill="#2a3060"/>'
           + _hills("#3a3f6a", 1150, 110))
    mid = ("".join(_house(x, y, w, h, "#b89a7a") for x, y, w, h in [(-120, 1060, 220, 200), (140, 1000, 180, 260), (380, 1050, 240, 210), (680, 1010, 200, 250), (930, 1070, 220, 190)])
           + _hills("#4a4f78", 1300, 30, 1))
    near = ('<path d="M-600,1460 Q100,1430 600,1470 Q1100,1500 1700,1450 L1700,2600 L-600,2600 Z" fill="#6a5a78"/>'
            + "".join(_house(x, y, w, h, "#c9a77a") for x, y, w, h in [(-300, 1240, 260, 260), (980, 1220, 280, 280)]))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def stable(p):
    """Where the animals slept: wooden beams, hay, a warm lantern, the night sky through the opening."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#5a3a2a"/>'
           + '<path d="M140,300 L540,120 L940,300 L940,1300 L140,1300 Z" fill="#1e2550"/>' + _stars(18, 200, 1100, 5)
           + '<path d="M-600,-100 L540,-300 L1700,-100" fill="none" stroke="#3e2418" stroke-width="60"/>'
           + "".join(f'<rect x="{x}" y="-200" width="44" height="1800" fill="#7a4a2e" stroke="{INK}" stroke-width="6"/>' for x in (100, 920))
           + '<rect x="-600" y="260" width="2280" height="40" fill="#7a4a2e" stroke="#4a2c1a" stroke-width="6"/>'
           + f'<circle cx="250" cy="520" r="220" fill="url(#{p}-bok)"/>'
           + '<g transform="translate(250,380)"><rect x="-6" y="0" width="12" height="60" fill="#4a2c1a"/><rect x="-34" y="60" width="68" height="90" rx="12" fill="#f4c430" stroke="#4a2c1a" stroke-width="6"/><circle cx="0" cy="105" r="26" fill="#fff3b0"/></g>' + light(250, 485, 150, "#ffcf7a", flicker=True))
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#9a6a3e"/>'
            + "".join(f'<path d="M{x},{y} l{(x * 3) % 17 - 8},-30" stroke="#e8c45a" stroke-width="7" stroke-linecap="round"/>' for x in range(-200, 1300, 23) for y in (1470, 1560, 1700))
            + '<ellipse cx="160" cy="1500" rx="200" ry="60" fill="#e8c45a" stroke="#4a2c1a" stroke-width="6"/><ellipse cx="960" cy="1520" rx="220" ry="70" fill="#e8c45a" stroke="#4a2c1a" stroke-width="6"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def fields_night(p):
    """Shepherds' fields outside Bethlehem at night: dark rolling hills, tiny town lights far away, a campfire glow."""
    far = (_defs(p) + _sky(p, "#141a3e", "#2f3870") + _stars(80) + _hills("#273058", 1150, 90)
           + "".join(f'<rect x="{x}" y="{1110 - (x % 3) * 10}" width="16" height="14" fill="#ffd77a"/>' + light(x + 8, 1117 - (x % 3) * 10, 30) for x in range(640, 860, 40)))
    mid = _hills("#2f4a3a", 1320, 60, 2)
    near = ('<path d="M-600,1440 Q100,1400 600,1450 Q1100,1480 1700,1430 L1700,2600 L-600,2600 Z" fill="#3a5a40"/>'
            f'<circle cx="540" cy="1640" r="330" fill="url(#{p}-bok)"/>'
            + "".join(f'<ellipse cx="{x}" cy="1700" rx="40" ry="14" fill="#5a3a24" stroke="{INK}" stroke-width="5" transform="rotate({a} {x} 1700)"/>' for x, a in ((510, 20), (570, -20)))
            + light(540, 1660, 200, "#ffb45a", flicker=True))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def angel_sky(p):
    """The night sky splits open with light: gold glow over the dark fields (for the angels' song)."""
    far = (_defs(p) + _sky(p, "#2a2a6a", "#ffcf7a") + _stars(40, -200, 600)
           + f'<circle cx="540" cy="700" r="700" fill="url(#{p}-sun)" opacity=".9"/>'
           + f'<g id="{p}-rays" opacity="0">' + "".join(
               f'<path d="M0,0 L{1700 * math.cos(math.radians(a)):.0f},{1700 * math.sin(math.radians(a)):.0f} L{1700 * math.cos(math.radians(a + 8)):.0f},{1700 * math.sin(math.radians(a + 8)):.0f} Z" fill="#fffbe8" opacity=".35"/>'
               for a in range(0, 360, 20)) + '</g>' + _hills("#273058", 1250, 80))
    near = '<path d="M-600,1440 Q100,1400 600,1450 Q1100,1480 1700,1430 L1700,2600 L-600,2600 Z" fill="#3a5a40"/>'
    return [("far", .4, far), ("near", 1.0, near)]


def desert(p, night=False):
    """The long road from the east: golden dunes under a big sky (night=True: deep blue with stars)."""
    sky = ("#1e2550", "#5a4a8a") if night else ("#f6b26b", "#ffe7b0")
    far = (_defs(p) + _sky(p, *sky) + (_stars(60) if night else f'<circle cx="300" cy="700" r="260" fill="url(#{p}-sun)"/><circle cx="300" cy="700" r="80" fill="#fff3d6"/>')
           + _hills("#c98a5a" if not night else "#5a4a6a", 1200, 140)
           + "".join(f'<path d="M{x - 160},1200 L{x},{1200 - h} L{x + 160},1200 Z" fill="{"#a8786a" if not night else "#4a3f5e"}" stroke="{INK}" stroke-width="6"/>' for x, h in ((820, 300), (1050, 220))))
    mid = _hills("#e8b06a" if not night else "#6a5a7a", 1350, 70, 1)
    near = ('<path d="M-600,1450 Q200,1400 700,1470 Q1100,1520 1700,1450 L1700,2600 L-600,2600 Z" fill="' + ("#f2c98a" if not night else "#7a6a8a") + '"/>'
            + "".join(f'<path d="M{x},{y} q30,-16 60,0" fill="none" stroke="{"#e0a868" if not night else "#8a7a9a"}" stroke-width="6" stroke-linecap="round"/>' for x, y in ((80, 1650), (500, 1760), (880, 1640), (300, 1900))))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def palace(p):
    """King Herod's palace: purple drapes, gold columns, a cold shiny floor."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#4a2a5a"/>'
           + "".join(f'<path d="M{x},-100 Q{x + 60},700 {x},1500" fill="none" stroke="#6a3a7a" stroke-width="70" opacity=".8"/>' for x in range(-400, 1600, 260))
           + "".join(f'<rect x="{x}" y="200" width="90" height="1300" fill="#e0b04a" stroke="{INK}" stroke-width="7"/><rect x="{x - 20}" y="170" width="130" height="50" fill="#f4c430" stroke="{INK}" stroke-width="6"/>' for x in (60, 930)))
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#8a7aa8"/>'
            + "".join(f'<path d="M{x},1440 L{x * 1.6 - 324:.0f},2600" stroke="#7a6a98" stroke-width="5"/>' for x in range(-300, 1500, 150))
            + '<rect x="380" y="1080" width="320" height="380" rx="30" fill="#c0392b" stroke="#4a2c1a" stroke-width="7"/><rect x="420" y="980" width="240" height="160" rx="40" fill="#f4c430" stroke="#4a2c1a" stroke-width="7"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def house_star(p):
    """A small house in Bethlehem at night, with room for the star to stand right over it."""
    far = (_defs(p) + _sky(p, "#1e2550", "#3b3f7a") + _stars(70) + _hills("#30355e", 1250, 60))
    near = ('<path d="M-600,1450 Q200,1420 700,1460 Q1100,1490 1700,1440 L1700,2600 L-600,2600 Z" fill="#6a5a78"/>'
            + _house(300, 1080, 480, 380, "#d9b98a") + '<ellipse cx="540" cy="1390" rx="160" ry="40" fill="#ffd77a" opacity=".35"/>')
    return [("far", .35, far), ("near", 1.0, near)]


def jerusalem(p):
    """Busy Jerusalem: stone walls, towers and lots of houses, a warm afternoon."""
    far = (_defs(p) + _sky(p, "#7cc4f0", "#ffe7b0") + _clouds(p, [(200, 300, 120), (880, 240, 110)])
           + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1300 - y}" fill="#e8d2a8" stroke="{INK}" stroke-width="6"/>'
                     f'<path d="M{x},{y} ' + " ".join(f"l15,0 l0,-22 l15,0 l0,22" for _ in range(int(w // 30))) + '" fill="#e8d2a8" stroke="' + INK + '" stroke-width="6"/>'
                     for x, y, w in ((-200, 950, 300), (200, 880, 240), (520, 980, 300), (900, 900, 240))))
    mid = "".join(_house(x, y, w, h, c) for x, y, w, h, c in [(-150, 1140, 260, 200, "#d9b98a"), (160, 1100, 200, 240, "#e0c49a"), (420, 1160, 240, 180, "#cfae80"), (720, 1110, 220, 230, "#d9b98a"), (980, 1150, 240, 190, "#e0c49a")])
    near = '<path d="M-600,1450 Q200,1430 700,1460 Q1100,1480 1700,1440 L1700,2600 L-600,2600 Z" fill="#d6c094"/>'
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def temple(p):
    """The temple courts: tall cream columns, gold trim, big steps, soft light."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#f2dfb4"/>'
           + f'<circle cx="540" cy="500" r="500" fill="url(#{p}-sun)" opacity=".7"/>'
           + "".join(f'<rect x="{x}" y="160" width="110" height="1300" fill="#fff6e0" stroke="{INK}" stroke-width="7"/>'
                     f'<rect x="{x - 20}" y="130" width="150" height="50" fill="#f4c430" stroke="{INK}" stroke-width="6"/>'
                     f'<path d="M{x + 30},200 L{x + 30},1440 M{x + 80},200 L{x + 80},1440" stroke="#e8d2a8" stroke-width="6"/>' for x in (-120, 200, 760, 1080))
           + '<rect x="-600" y="60" width="2280" height="80" fill="#e0b04a" stroke="#4a2c1a" stroke-width="7"/>')
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#e8d2a8"/>'
            + "".join(f'<rect x="-600" y="{y}" width="2280" height="24" fill="#d9c094"/>' for y in (1500, 1600, 1720))
            + '<rect x="200" y="1560" width="680" height="60" rx="20" fill="#b8763f" stroke="#4a2c1a" stroke-width="6"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def living_xmas(p):
    """A cozy family living room at Christmas: a lit tree, a little nativity set, warm lamp light, night window."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#7a4a5a"/>'
           + '<rect x="560" y="280" width="420" height="520" rx="24" fill="#1e2550" stroke="#f3e2c0" stroke-width="18"/>' + _stars(12, 320, 760, 9).replace('cx="', 'cx="7').replace('cx="7-', 'cx="6')
           + '<g transform="translate(190,1450)"><rect x="-22" y="-80" width="44" height="80" fill="#8a5a2b" stroke="#4a2c1a" stroke-width="6"/>'
           + "".join(f'<path d="M{-w},{y} L0,{y - 230} L{w},{y} Z" fill="#3f9a4a" stroke="#4a2c1a" stroke-width="7"/>' for w, y in ((230, -80), (190, -240), (140, -390)))
           + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="#4a2c1a" stroke-width="4"/>' for x, y, c in ((-120, -120, "#ff5b5b"), (60, -150, "#ffd84d"), (-40, -300, "#4aa8ff"), (80, -330, "#ff9f40"), (-60, -450, "#ff5b5b"), (40, -470, "#5fd068"), (120, -200, "#9b6fe8")))
           + '<polygon points="0,-660 14,-628 48,-626 22,-604 30,-570 0,-588 -30,-570 -22,-604 -48,-626 -14,-628" fill="#ffe066" stroke="#4a2c1a" stroke-width="5"/></g>'
           + f'<circle cx="190" cy="1100" r="320" fill="url(#{p}-bok)"/>')
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#b08a6a"/>'
            '<ellipse cx="560" cy="1700" rx="520" ry="110" fill="#c0392b" stroke="#4a2c1a" stroke-width="7"/>'
            '<ellipse cx="560" cy="1700" rx="420" ry="74" fill="none" stroke="#f4c430" stroke-width="8" opacity=".8"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{w * .8:.0f}" rx="8" fill="{c}" stroke="#4a2c1a" stroke-width="5"/><path d="M{x + w / 2},{y} L{x + w / 2},{y + w * .8:.0f}" stroke="#ffd86b" stroke-width="7"/>'
                      for x, y, w, c in ((40, 1420, 90, "#3fa7d6"), (150, 1440, 70, "#ff7aa2"), (250, 1430, 80, "#5fd068"))))
    return [("far", .4, far), ("near", 1.0, near)]


def home_newyear(p):
    """New Year's Eve at home: a night window with soft sparkles, a big clock near midnight, a table with a Bible."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#3a3f7a"/>'
           + '<rect x="120" y="260" width="520" height="620" rx="24" fill="#141a3e" stroke="#f3e2c0" stroke-width="18"/>' + _stars(14, 300, 840, 11).replace('cx="', 'cx="2').replace('cx="2-', 'cx="1')
           + "".join(f'<g transform="translate({x},{y})">' + "".join(f'<path d="M0,0 L{60 * math.cos(math.radians(a)):.0f},{60 * math.sin(math.radians(a)):.0f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for a in range(0, 360, 30)) + '</g>'
                     for x, y, c in ((260, 420, "#ffd84d"), (480, 560, "#ff7aa2"), (330, 700, "#5fd068")))
           + '<g transform="translate(860,520)"><circle r="150" fill="#fff6e0" stroke="#4a2c1a" stroke-width="10"/>'
           + "".join(f'<rect x="-4" y="-140" width="8" height="22" fill="#4a2c1a" transform="rotate({a})"/>' for a in range(0, 360, 30))
           + '<path d="M0,0 L0,-110 M0,0 L-14,-80" stroke="#4a2c1a" stroke-width="12" stroke-linecap="round"/><circle r="12" fill="#c0392b"/></g>'
           + f'<circle cx="860" cy="520" r="300" fill="url(#{p}-bok)"/>')
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#8a6a8a"/>'
            '<rect x="620" y="1300" width="380" height="40" rx="12" fill="#a0632e" stroke="#4a2c1a" stroke-width="6"/>'
            '<rect x="700" y="1340" width="22" height="160" fill="#a0632e" stroke="#4a2c1a" stroke-width="5"/><rect x="900" y="1340" width="22" height="160" fill="#a0632e" stroke="#4a2c1a" stroke-width="5"/>'
            '<g transform="translate(800,1270)"><rect x="-80" y="-30" width="160" height="34" rx="6" fill="#7a2a2a" stroke="#4a2c1a" stroke-width="5"/><path d="M0,-30 L0,4" stroke="#f4c430" stroke-width="5"/>'
            '<path d="M-60,-16 L60,-16" stroke="#f4c430" stroke-width="3"/></g>')
    return [("far", .4, far), ("near", 1.0, near)]


SCENES.update({"bethlehem_night": bethlehem_night, "stable": stable, "fields_night": fields_night, "angel_sky": angel_sky,
               "desert": desert, "desert_night": lambda p: desert(p, True), "palace": palace, "house_star": house_star,
               "jerusalem": jerusalem, "temple": temple, "living_xmas": living_xmas, "home_newyear": home_newyear})


def house_inside(p):
    """Inside a small Bethlehem house at night: clay walls, a lamp in a niche, a window with the star's light."""
    far = (_defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#c98a5a"/>'
           + "".join(f'<path d="M-600,{y} Q540,{y - 20} 1700,{y}" fill="none" stroke="#b8784a" stroke-width="10" opacity=".6"/>' for y in range(200, 1400, 180))
           + '<rect x="640" y="300" width="300" height="360" rx="150" fill="#1e2550" stroke="#4a2c1a" stroke-width="10"/>'
           + '<polygon points="790,400 802,428 832,430 808,448 816,478 790,462 764,478 772,448 748,430 778,428" fill="#ffe066" stroke="#4a2c1a" stroke-width="4"/>'
           + '<rect x="140" y="520" width="180" height="200" rx="90" fill="#8a5a3a" stroke="#4a2c1a" stroke-width="8"/>'
           + '<g transform="translate(230,660)"><path d="M-40,0 Q0,40 40,0 Z" fill="#c0703a" stroke="#4a2c1a" stroke-width="5"/><path d="M28,-4 Q34,-36 24,-46 Q16,-28 22,-6 Z" fill="#ffcf5a"/></g>'
           + f'<circle cx="230" cy="620" r="260" fill="url(#{p}-bok)"/><circle cx="790" cy="480" r="260" fill="url(#{p}-bok)" opacity=".6"/>'
           + light(254, 610, 130, "#ffcf7a", flicker=True))
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#a8744a"/>'
            '<ellipse cx="560" cy="1680" rx="520" ry="110" fill="#3fa7d6" stroke="#4a2c1a" stroke-width="7" opacity=".85"/>'
            '<ellipse cx="560" cy="1680" rx="420" ry="74" fill="none" stroke="#ffd86b" stroke-width="8" opacity=".8"/>')
    return [("far", .4, far), ("near", 1.0, near)]


SCENES["house_inside"] = house_inside


# ---- modern-day scenes for the Biblyn emotional stories (storybook style) ----
def city_dusk(p, warm=False):
    """A city street at dusk: tall buildings with lit windows, a street lamp, a long sidewalk (warm=True: golden hour, hope)."""
    top, mid = ("#f6b27a", "#ffd9a0") if warm else ("#3d3a6e", "#c9728a")
    far = (_defs(p) + f'<defs><linearGradient id="{p}-cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
           f'<stop offset="1" stop-color="{mid}"/></linearGradient></defs><rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-cs)"/>'
           + (f'<circle cx="760" cy="760" r="210" fill="#fff1c8" opacity=".55"/><circle cx="760" cy="760" r="120" fill="#fff8e0" opacity=".8"/>' if warm else "")
           + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1500 - y}" fill="{"#8a5a6a" if warm else "#2c2a52"}" opacity=".55"/>'
                     for x, y, w in ((-80, 520, 200), (140, 380, 170), (330, 600, 140), (500, 300, 190), (720, 470, 160), (900, 360, 230))))
    win = lambda x, y, w, h, c: "".join(f'<rect x="{x + 18 + i * 44}" y="{y + 30 + j * 70}" width="24" height="36" rx="3" fill="{c if (i * 7 + j * 3) % 5 else "#3a3560"}"/>'
                                        for i in range(int((w - 30) // 44)) for j in range(int((h - 60) // 70)))
    bld = [(-120, 640, 260, "#4b3f6e"), (150, 520, 220, "#5a4a7a"), (380, 700, 180, "#4b3f6e"), (570, 460, 240, "#5e4f80"), (830, 600, 330, "#4b3f6e")]
    if warm:
        bld = [(x, y, w, {"#4b3f6e": "#a86a5a", "#5a4a7a": "#b8786a", "#5e4f80": "#c08a6a"}[c]) for x, y, w, c in bld]
    mid_l = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1460 - y}" fill="{c}" stroke="#2a1a30" stroke-width="6"/>' + win(x, y, w, 1460 - y - 60, "#ffd98a")
                    for x, y, w, c in bld)
    near = ('<rect x="-600" y="1440" width="2280" height="60" fill="#7a6a8a"/><rect x="-600" y="1500" width="2280" height="1100" fill="#9a8a9e"/>'
            + "".join(f'<path d="M{x},1500 L{x - 140},2600" stroke="#7d6e86" stroke-width="5"/>' for x in range(-200, 1400, 260))
            + '<g transform="translate(940,1500)"><rect x="-10" y="-560" width="20" height="560" fill="#2a2440"/>'
            '<path d="M0,-560 Q0,-620 -70,-620" fill="none" stroke="#2a2440" stroke-width="16"/><rect x="-110" y="-625" width="70" height="30" rx="8" fill="#2a2440"/>'
            f'<ellipse cx="-75" cy="-585" rx="60" ry="26" fill="#ffe7a8" opacity="{.35 if warm else .8}"/></g>')
    return [("far", .3, far), ("mid", .6, mid_l), ("near", 1.0, near)]


SCENES.update({"city_dusk": city_dusk, "city_gold": lambda p: city_dusk(p, True)})


def apartment(p, warm=False):
    """A small apartment at night: a window full of city lights, a kitchen counter, a little table (warm=True: candle-warm, hopeful)."""
    wall, floor = ("#e9b98a", "#c48a62") if warm else ("#3b3a5e", "#4e4664")
    sky = "#2a2a55" if not warm else "#5a3a6a"
    lights = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1000 - y}" fill="#22224a"/>' for x, y, w in ((180, 520, 120), (310, 440, 90), (410, 560, 140), (560, 480, 110)))
    wins = "".join(f'<rect x="{x}" y="{y}" width="14" height="20" fill="#ffd98a" opacity=".85"/>' for x in range(196, 680, 34) for y in range(470, 980, 46) if (x * 3 + y) % 7 > 2)
    far = (_defs(p) + f'<rect x="-600" y="-600" width="2280" height="3120" fill="{wall}"/>'
           f'<rect x="140" y="360" width="600" height="660" rx="16" fill="{sky}" stroke="#2a1a30" stroke-width="14"/>'
           f'<g clip-path="url(#{p}-wc)"><clipPath id="{p}-wc"><rect x="140" y="360" width="600" height="660"/></clipPath>{lights}{wins}</g>'
           f'<path d="M440,360 L440,1020 M140,690 L740,690" stroke="#2a1a30" stroke-width="12"/>'
           + (f'<circle cx="540" cy="900" r="520" fill="url(#{p}-bok)" opacity=".7"/>' if warm else "")
           + '<rect x="800" y="420" width="200" height="16" fill="#6a4a3a"/><rect x="820" y="370" width="40" height="50" fill="#d9708a"/><rect x="880" y="380" width="30" height="40" fill="#7ab3d9"/>')
    near = (f'<rect x="-600" y="1420" width="2280" height="1200" fill="{floor}"/>'
            f'<rect x="-600" y="1400" width="2280" height="24" fill="#2a1a30" opacity=".35"/>'
            '<rect x="280" y="1560" width="520" height="34" rx="10" fill="#8a5a3e" stroke="#2a1a10" stroke-width="7"/>'
            '<rect x="320" y="1594" width="24" height="260" fill="#8a5a3e" stroke="#2a1a10" stroke-width="6"/>'
            '<rect x="736" y="1594" width="24" height="260" fill="#8a5a3e" stroke="#2a1a10" stroke-width="6"/>')
    return [("far", .35, far), ("near", 1.0, near)]


def bus_stop(p, sun=False):
    """A bus stop on a wet street: glass shelter, a timetable sign, puddles (sun=True: the rain has stopped, light breaks through)."""
    top, bot = ("#ffd7a0", "#f6efe0") if sun else ("#4b5872", "#8a96aa")
    far = (_defs(p) + f'<defs><linearGradient id="{p}-bs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
           f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bs)"/>'
           + (f'<circle cx="820" cy="420" r="260" fill="#fff4d0" opacity=".55"/><circle cx="820" cy="420" r="140" fill="#fffbe8" opacity=".8"/>' if sun else "")
           + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1460 - y}" fill="{"#c9a48a" if sun else "#5a6680"}" opacity=".8"/>'
                     for x, y, w in ((-60, 640, 220), (190, 520, 180), (400, 700, 160), (600, 560, 200), (840, 660, 260))))
    near = (f'<rect x="-600" y="1440" width="2280" height="1200" fill="{"#b8b0a8" if sun else "#5e6678"}"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="16" fill="{"#e8e0d0" if sun else "#8a9ab4"}" opacity=".7"/>' for x, y, rx in ((160, 1900, 120), (760, 1980, 160), (420, 2120, 90)))
            + f'<g transform="translate(620,1460)"><rect x="-10" y="-860" width="20" height="860" fill="#3a3f4a"/><rect x="470" y="-860" width="20" height="860" fill="#3a3f4a"/>'
            f'<rect x="-30" y="-880" width="540" height="40" rx="10" fill="#3a3f4a"/><rect x="10" y="-840" width="460" height="560" fill="#cfe6f2" opacity=".28" stroke="#3a3f4a" stroke-width="6"/>'
            f'<rect x="60" y="-300" width="360" height="26" rx="8" fill="#6a4a3a" stroke="#2a1a10" stroke-width="5"/></g>'
            '<g transform="translate(160,1460)"><rect x="-8" y="-620" width="16" height="620" fill="#3a3f4a"/><circle cx="0" cy="-640" r="54" fill="#3fa7f0" stroke="#2a1a10" stroke-width="6"/>'
            '<path d="M-14,-662 L-14,-618 L4,-618 Q18,-618 18,-630 Q18,-640 8,-641 Q16,-643 16,-652 Q16,-662 2,-662 Z M-4,-654 L2,-654 Q7,-654 7,-650 Q7,-646 2,-646 L-4,-646 Z M-4,-638 L4,-638 Q9,-638 9,-633 Q9,-627 4,-627 L-4,-627 Z" fill="#fff" fill-rule="evenodd"/></g>')
    return [("far", .35, far), ("near", 1.0, near)]


def bedroom_mirror(p, warm=False):
    """A teen's bedroom at night: fairy lights, posters, the bed corner, phone glow (warm=True: soft morning light)."""
    wall = "#f2c9b8" if warm else "#4a3d6a"
    far = (_defs(p) + f'<rect x="-600" y="-600" width="2280" height="3120" fill="{wall}"/>'
           + "".join(f'<circle cx="{x}" cy="{360 + 40 * math.sin(x / 90):.0f}" r="10" fill="#ffe7a8" opacity="{.6 if warm else .95}"/>' for x in range(-40, 1120, 70))
           + '<path d="M-40,360 Q540,440 1120,360" fill="none" stroke="#2a1a30" stroke-width="3" opacity=".5"/>'
           + f'<rect x="120" y="520" width="200" height="270" rx="8" fill="{"#ffd0a8" if warm else "#6a5a8a"}" transform="rotate(-4 220 655)"/>'
           + f'<rect x="760" y="560" width="180" height="230" rx="8" fill="{"#c8e0f0" if warm else "#5a6a9a"}" transform="rotate(5 850 675)"/>'
           + (f'<circle cx="540" cy="700" r="500" fill="url(#{p}-bok)" opacity=".6"/>' if warm else ""))
    near = (f'<rect x="-600" y="1420" width="2280" height="1200" fill="{"#d8a890" if warm else "#5a4a6e"}"/>'
            '<rect x="-200" y="1340" width="420" height="200" rx="40" fill="#f2efe8" stroke="#2a1a10" stroke-width="7"/>'
            f'<rect x="-200" y="1420" width="420" height="140" rx="30" fill="{"#7ab3d9" if warm else "#4a6a9a"}" stroke="#2a1a10" stroke-width="7"/>')
    return [("far", .35, far), ("near", 1.0, near)]


SCENES.update({"apartment_night": apartment, "apartment_warm": lambda p: apartment(p, True), "bus_stop_rain": bus_stop,
               "bus_stop_sun": lambda p: bus_stop(p, True), "bedroom_mirror": bedroom_mirror, "bedroom_morning": lambda p: bedroom_mirror(p, True)})
