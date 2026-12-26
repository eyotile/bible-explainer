"""x36 "What Wilt Thou?" (Mark 10:46-52): the roadside outside Jericho, the city of palm trees.

Bright noon palette (house style): a 4-stop blue sky with soft clouds, green hills and the blue-violet hills of Moab,
Jericho's sandstone walls with palms, a warm dusty road. Scenes: a wide road (`x36_road`), a close-up backdrop
(`x36_road_cu`), a low insert on the road surface for the thrown cloak (`x36_ground`) and a softer verse-card backdrop.
Props: a colourful crowd seen from behind/side (no faces), the beggar's patched cloak (flying or in a heap), a clay
begging bowl, and a warm back glow for Jesus. Loads automatically via explainer.register()."""
import math
import random

INK = "#3a2a1e"
SKY = ("#1f8cff", "#55b8ff", "#b8e6ff", "#fff1bf")
ROBES = ("#e8574a", "#2fa7a0", "#f2b33d", "#7a5cc8", "#3d8ee0", "#e07ab0", "#6fbf4a", "#f08a3c", "#c94a7a", "#ffffff")
HEADS = ("#fff4e0", "#f2d6a2", "#e05a4a", "#4a7ad0", "#e8c05a", "#9a6ad0", "#ffffff")


def _sky(p, c=SKY, sun=(820, 420)):
    st = "".join(f'<stop offset="{o}" stop-color="{col}"/>' for o, col in zip((0, .35, .72, 1), c))
    s = f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient><rect x="-700" y="-700" width="2480" height="3320" fill="url(#{p}-sky)"/>'
    if sun:
        x, y = sun
        s += (f'<radialGradient id="{p}-sun"><stop offset="0" stop-color="#ffffff"/><stop offset=".1" stop-color="#fffbe0" stop-opacity=".95"/>'
              f'<stop offset=".4" stop-color="#ffe27a" stop-opacity=".35"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient>'
              f'<circle cx="{x}" cy="{y}" r="820" fill="url(#{p}-sun)"/><circle cx="{x}" cy="{y}" r="70" fill="#fffef4"/>')
    return s


def _clouds(seed, y0, y1, n=6, op=.95, s=1.0):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, k = r.randint(-500, 1550), r.randint(y0, y1), r.uniform(.7, 1.3) * s
        blobs = [(-90, 10, 60), (-30, -20, 80), (50, -10, 70), (110, 15, 52), (10, 25, 64)]
        out.append(f'<g opacity="{op:.2f}">' + "".join(
            f'<circle cx="{x + dx * k:.0f}" cy="{y + dy * k:.0f}" r="{rr * k:.0f}" fill="#ffffff"/>' for dx, dy, rr in blobs)
            + f'<ellipse cx="{x + 10 * k:.0f}" cy="{y + 46 * k:.0f}" rx="{170 * k:.0f}" ry="{18 * k:.0f}" fill="#d8ecff" opacity=".7"/></g>')
    return "".join(out)


def _hills(c, base, amp, seed=0, w=320):
    pts = " ".join(f"Q{x + w / 2:.0f},{base - amp * (1 + ((x // w + seed) % 3)) * .5:.0f} {x + w},{base}" for x in range(-700, 1800, w))
    return f'<path d="M-700,{base} {pts} L1800,2700 L-700,2700 Z" fill="{c}"/>'


def _palm(x, y, s, lean=0, rim="#fff3a0", leaf="#2fa84a", leaf2="#7ad85a", trunk="#9a6a3a"):
    """A date palm: a curved ringed trunk and a crown of arched fronds, rim-lit on the sun side."""
    k, tx = s, x + lean * s
    top = (tx, y - 520 * k)
    tr = (f'<path d="M{x - 18 * k:.0f},{y} Q{x + lean * .3 * k - 30 * k:.0f},{y - 280 * k:.0f} {top[0] - 12 * k:.0f},{top[1]:.0f} '
          f'L{top[0] + 12 * k:.0f},{top[1]:.0f} Q{x + lean * .3 * k + 26 * k:.0f},{y - 280 * k:.0f} {x + 20 * k:.0f},{y} Z" fill="{trunk}" stroke="{INK}" stroke-width="5"/>')
    tr += "".join(f'<path d="M{x + (lean * .3 * k) * (i / 9) - 22 * k:.0f},{y - i * 52 * k:.0f} q{22 * k:.0f},{-10 * k:.0f} {44 * k:.0f},0" fill="none" stroke="#6a4424" stroke-width="4"/>'
                  for i in range(1, 9))
    fr = ""
    for a, ln in ((-170, 300), (-140, 330), (-105, 280), (-75, 280), (-40, 330), (-10, 300), (-200, 220), (20, 220)):
        ra = math.radians(a)
        ex, ey = top[0] + math.cos(ra) * ln * k, top[1] + math.sin(ra) * ln * k + 110 * k
        cx, cy = top[0] + math.cos(ra) * ln * .5 * k, top[1] + math.sin(ra) * ln * .5 * k - 60 * k
        fr += (f'<path d="M{top[0]:.0f},{top[1]:.0f} Q{cx:.0f},{cy:.0f} {ex:.0f},{ey:.0f} Q{cx + 14 * k:.0f},{cy + 40 * k:.0f} {top[0]:.0f},{top[1] + 16 * k:.0f} Z" '
               f'fill="{leaf}" stroke="{INK}" stroke-width="5"/>'
               f'<path d="M{top[0]:.0f},{top[1]:.0f} Q{cx:.0f},{cy:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="{leaf2}" stroke-width="{7 * k:.1f}"/>')
    fr += f'<circle cx="{top[0]:.0f}" cy="{top[1] + 20 * k:.0f}" r="{22 * k:.0f}" fill="#c8682a" stroke="{INK}" stroke-width="4"/>'
    fr += f'<path d="M{top[0] - 120 * k:.0f},{top[1] - 70 * k:.0f} q{120 * k:.0f},{-60 * k:.0f} {240 * k:.0f},0" fill="none" stroke="{rim}" stroke-width="8" stroke-linecap="round" opacity=".85"/>'
    return tr + fr


def _walls(y, x0, x1, col="#f2c27a", shade="#d89a5a", rim="#fff0b0"):
    """Jericho's sandstone wall with square towers and a gate, sun on the top edge."""
    out = f'<path d="M{x0},{y} L{x0},{y - 150} L{x1},{y - 150} L{x1},{y} Z" fill="{col}" stroke="{INK}" stroke-width="6"/>'
    out += f'<path d="M{x0},{y - 150} L{x1},{y - 150}" stroke="{rim}" stroke-width="8"/>'
    out += "".join(f'<rect x="{x}" y="{y - 176}" width="34" height="28" fill="{col}" stroke="{INK}" stroke-width="5"/>' for x in range(x0 + 10, x1 - 30, 70))
    for tx in range(x0 + 60, x1 - 100, 360):
        out += (f'<rect x="{tx}" y="{y - 260}" width="130" height="260" fill="{col}" stroke="{INK}" stroke-width="6"/>'
                f'<rect x="{tx + 90}" y="{y - 260}" width="40" height="260" fill="{shade}" opacity=".7"/>'
                f'<rect x="{tx + 48}" y="{y - 210}" width="22" height="40" rx="11" fill="#6a3a2a"/>'
                + "".join(f'<rect x="{tx + 4 + j * 34}" y="{y - 284}" width="24" height="26" fill="{col}" stroke="{INK}" stroke-width="5"/>' for j in range(4))
                + f'<path d="M{tx},{y - 260} L{tx + 130},{y - 260}" stroke="{rim}" stroke-width="7"/>')
    gx = (x0 + x1) // 2
    out += (f'<path d="M{gx - 70},{y} L{gx - 70},{y - 110} Q{gx},{y - 190} {gx + 70},{y - 110} L{gx + 70},{y} Z" fill="#7a4a2e" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{gx - 46},{y} L{gx - 46},{y - 100} Q{gx},{y - 150} {gx + 46},{y - 100} L{gx + 46},{y} Z" fill="#ffd98a" opacity=".85"/>')
    return out


def _flowers(n, x0, x1, y0, y1, seed, cols=("#ff4f7a", "#ffd23f", "#ffffff", "#b86bff", "#ff8a3f")):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(x0, x1)}" cy="{r.randint(y0, y1)}" r="{r.randint(8, 15)}" fill="{r.choice(cols)}" stroke="{INK}" stroke-width="3"/>' for _ in range(n))


def _rocks(spec):
    return "".join(f'<path d="M{x - w},{y} Q{x - w * .9},{y - h} {x - w * .2},{y - h * 1.05} Q{x + w * .6},{y - h * 1.1} {x + w},{y} Z" fill="{c}" stroke="{INK}" stroke-width="6"/>'
                   f'<path d="M{x - w * .6},{y - h * .85} q{w * .4},{-h * .25} {w * .8},{-h * .1}" fill="none" stroke="#fff2c0" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
                   for x, y, w, h, c in spec)


def road(p, card=False):
    """Wide: the Jericho road at noon. Walls and palms behind, the road comes toward us, rocks where a beggar sits."""
    far = '<defs></defs>' + _sky(p) + _clouds(36, 80, 620, 7) + _hills("#9a8ae0", 1180, 160, 1, 380) + _hills("#7fc0e8", 1230, 90, 2)
    mid = (_hills("#7ad06a", 1330, 80, 0, 300) + _walls(1320, 40, 1060)
           + _palm(-20, 1360, .95, -30) + _palm(150, 1350, .75, 20) + _palm(960, 1340, .85, 30) + _palm(1110, 1370, 1.0, -20)
           + _flowers(18, -200, 1300, 1330, 1400, 5))
    near = (f'<path d="M-700,1420 Q540,1380 1800,1420 L1800,2700 L-700,2700 Z" fill="#5cc45a"/>'
            f'<path d="M420,1400 Q560,1396 680,1400 Q900,1700 1400,2700 L-300,2700 Q200,1700 420,1400 Z" fill="#f4cf8a" stroke="#d8a860" stroke-width="6"/>'
            f'<path d="M520,1420 Q480,1900 300,2700 M640,1420 Q760,1900 1050,2700" fill="none" stroke="#e2b46e" stroke-width="10" opacity=".7"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .4:.0f}" fill="#d8a860" opacity=".7"/>' for x, y, w in ((470, 1600, 14), (700, 1720, 18), (380, 1900, 20), (820, 2050, 16), (560, 2200, 22)))
            + _rocks([(110, 1800, 150, 110, "#e8b878"), (-60, 1760, 110, 90, "#d8a068"), (1000, 1780, 130, 90, "#e8b878")])
            + _flowers(26, -300, 360, 1470, 1760, 11) + _flowers(24, 880, 1400, 1470, 1760, 12)
            + "".join(f'<path d="M{x},{y} l-12,-40 M{x},{y} l0,-48 M{x},{y} l12,-40" stroke="#2f9a3e" stroke-width="6" stroke-linecap="round"/>'
                      for x, y in ((-120, 1560), (260, 1520), (330, 1640), (880, 1560), (1180, 1620), (240, 1900), (930, 1900))))
    if card:   # verse card: keep the middle calm
        near = f'<path d="M-700,1420 Q540,1380 1800,1420 L1800,2700 L-700,2700 Z" fill="#5cc45a"/>' + _flowers(30, -300, 1400, 1480, 1900, 13)
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def road_cu(p):
    """Close-up backdrop: sky, soft clouds, one big palm and a warm wall low in frame. Colour through y 700-1650."""
    far = '<defs></defs>' + _sky(p, sun=(860, 520)) + _clouds(7, 200, 900, 5, .9, 1.3)
    mid = (_hills("#8fd870", 1500, 70, 1, 340) + _walls(1560, -600, 1700, col="#f6cc88") + _palm(-60, 1700, 1.35, 40) + _palm(1150, 1720, 1.2, -40)
           + _flowers(20, -300, 1400, 1560, 1640, 21))
    near = (f'<path d="M-700,1700 Q540,1660 1800,1700 L1800,2700 L-700,2700 Z" fill="#f2c884"/>'
            + _rocks([(-80, 1900, 200, 160, "#e8b878"), (1180, 1920, 210, 150, "#e0aa70")]))
    return [("far", .25, far), ("mid", .55, mid), ("near", 1.0, near)]


def ground(p):
    """Low insert on the road: the horizon high, sun-warm dust in front; the cloak lands here."""
    far = '<defs></defs>' + _sky(p, sun=(760, 640)) + _clouds(17, 260, 760, 5) + _hills("#9a8ae0", 1000, 90, 2, 420)
    mid = _hills("#7ad06a", 1080, 50, 1, 300) + _walls(1090, 150, 900) + _palm(80, 1100, .55, 10) + _palm(1000, 1110, .6, -10)
    near = (f'<path d="M-700,1110 Q540,1090 1800,1110 L1800,2700 L-700,2700 Z" fill="#f4cf8a"/>'
            f'<path d="M-700,1110 Q540,1090 1800,1110" fill="none" stroke="#5cc45a" stroke-width="26"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .45:.0f}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                      for x, y, w, c in ((120, 1500, 26, "#d8a060"), (860, 1450, 20, "#e2b070"), (300, 1900, 34, "#c89050"), (980, 1880, 30, "#d8a060"),
                                         (640, 2200, 40, "#c89050"), (60, 2250, 28, "#e2b070")))
            + "".join(f'<path d="M{x},{y} q30,-10 60,0" fill="none" stroke="#d8a860" stroke-width="7"/>' for x, y in ((200, 1300), (700, 1360), (420, 1650), (900, 1700), (150, 2050), (760, 2000))))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


# ---------------------------------------------------------------- props
def crowd(p, o=None):
    """A colourful crowd of townsfolk in robes and head cloths, simple faces turned toward Bartimaeus (left), feet at y=0.
    o: n, seed, spread, s, look (-1 left / 1 right)."""
    o = o or {}
    r = random.Random(int(o.get("seed", 3)))
    n, spread, s, look = int(o.get("n", 6)), float(o.get("spread", 480)), float(o.get("s", 1.0)), float(o.get("look", -1))
    skins = ("#c88a5a", "#b07448", "#d89a68", "#a86a40", "#e0a878")
    hairs = ("#3a2416", "#2a1a10", "#5a3a22", "#6a6a6a")
    order = sorted(range(n), key=lambda i: (i % 2, i))          # back row first, front row overlaps
    figs = []
    for i in order:
        back = i % 2 == 0
        x = (i - (n - 1) / 2) * (2 * spread / max(1, n - 1)) + r.uniform(-25, 25)
        h = r.uniform(440, 520) * s * (.9 if back else 1.0)
        y0 = -40 * s if back else 0
        robe, cloth = r.choice(ROBES), r.choice(HEADS)
        skin, hair = r.choice(skins), r.choice(hairs)
        w = h * .2
        hr = h * .095                                        # head radius
        hx, hy = x, y0 - h * .84
        ex = look * hr * .32                                 # face turned toward the look side
        sash = r.choice(("#ffd23f", "#2fa84a", "#c83a3a", "#3a6ad8", "#ffffff"))
        f = (f'<path d="M{x - w * 1.05:.0f},{y0:.0f} Q{x - w * 1.15:.0f},{y0 - h * .45:.0f} {x - w * .95:.0f},{y0 - h * .7:.0f} '
             f'Q{x:.0f},{y0 - h * .8:.0f} {x + w * .95:.0f},{y0 - h * .7:.0f} Q{x + w * 1.15:.0f},{y0 - h * .45:.0f} {x + w * 1.05:.0f},{y0:.0f} Z" '
             f'fill="{robe}" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M{x - w * 1.0:.0f},{y0 - h * .42:.0f} Q{x:.0f},{y0 - h * .38:.0f} {x + w * 1.0:.0f},{y0 - h * .42:.0f}" fill="none" stroke="{sash}" stroke-width="{h * .04:.0f}"/>'
             f'<path d="M{x + look * w * .2:.0f},{y0 - h * .68:.0f} L{x + look * w * .1:.0f},{y0 - 10:.0f}" stroke="#000" stroke-opacity=".12" stroke-width="{w * .3:.0f}"/>'
             f'<path d="M{x + look * w * .6:.0f},{y0 - h * .66:.0f} Q{x + look * w * 1.3:.0f},{y0 - h * .52:.0f} {x + look * w * .9:.0f},{y0 - h * .4:.0f}" '
             f'fill="none" stroke="{robe}" stroke-width="{w * .45:.0f}" stroke-linecap="round"/>'
             f'<circle cx="{x + look * w * .9:.0f}" cy="{y0 - h * .4:.0f}" r="{w * .2:.0f}" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="{hx - hr * .38:.0f}" y="{hy + hr * .6:.0f}" width="{hr * .76:.0f}" height="{hr * .6:.0f}" fill="{skin}"/>'
             f'<path d="M{hx - hr * 1.25:.0f},{hy + hr * 1.5:.0f} Q{hx - hr * 1.45:.0f},{hy - hr * 1.5:.0f} {hx:.0f},{hy - hr * 1.45:.0f} '
             f'Q{hx + hr * 1.45:.0f},{hy - hr * 1.5:.0f} {hx + hr * 1.25:.0f},{hy + hr * 1.5:.0f} Z" fill="{cloth}" stroke="{INK}" stroke-width="5"/>'
             f'<ellipse cx="{hx + ex:.0f}" cy="{hy + hr * .05:.0f}" rx="{hr * .82:.0f}" ry="{hr:.0f}" fill="{skin}" stroke="{INK}" stroke-width="4"/>'
             + (f'<path d="M{hx + ex - hr * .7:.0f},{hy + hr * .3:.0f} Q{hx + ex:.0f},{hy + hr * 1.55:.0f} {hx + ex + hr * .7:.0f},{hy + hr * .3:.0f} '
                f'Q{hx + ex:.0f},{hy + hr * .75:.0f} {hx + ex - hr * .7:.0f},{hy + hr * .3:.0f} Z" fill="{hair}"/>' if r.random() < .55 else "")
             + f'<path d="M{hx + ex - hr * .85:.0f},{hy - hr * .45:.0f} Q{hx + ex:.0f},{hy - hr * 1.2:.0f} {hx + ex + hr * .85:.0f},{hy - hr * .45:.0f}" fill="{cloth}" stroke="{INK}" stroke-width="4"/>'
             f'<circle cx="{hx + ex - hr * .3 + look * hr * .12:.0f}" cy="{hy - hr * .05:.0f}" r="{hr * .1:.0f}" fill="{INK}"/>'
             f'<circle cx="{hx + ex + hr * .3 + look * hr * .12:.0f}" cy="{hy - hr * .05:.0f}" r="{hr * .1:.0f}" fill="{INK}"/>'
             f'<path d="M{hx + ex - hr * .45:.0f},{hy - hr * .3:.0f} l{hr * .28:.0f},{hr * .04:.0f} M{hx + ex + hr * .17:.0f},{hy - hr * .26:.0f} l{hr * .28:.0f},{-hr * .04:.0f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
             f'<path d="M{x - w * .9:.0f},{y0 - h * .5:.0f} q{w * .4:.0f},{-h * .05:.0f} {w * .8:.0f},0" fill="none" stroke="#fff6d0" stroke-width="6" opacity=".55"/>')
        figs.append(f)
    return f'<g id="{p}"><g id="{p}-up">{"".join(figs)}</g></g>'


def cloak(p, o=None):
    """Bartimaeus's mustard-ochre cloak with a rust and an olive patch. o.heap: crumpled on the ground (feet at y=0);
    otherwise spread out flying, centred on (0,-120)."""
    o = o or {}
    pt = lambda x, y, w, h, c: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="4" transform="rotate(-8 {x} {y})"/>'
                                f'<path d="M{x + 4},{y + 4} l6,6 M{x + w - 10},{y + h - 10} l6,6" stroke="{INK}" stroke-width="3"/>')
    if o.get("heap"):
        body = (f'<path d="M-230,0 Q-250,-60 -170,-90 Q-120,-150 -20,-120 Q60,-170 140,-110 Q240,-100 230,0 Z" fill="#e3a63a" stroke="{INK}" stroke-width="7"/>'
                f'<path d="M-150,-40 Q-60,-100 20,-60 M40,-30 Q120,-90 190,-40 M-200,-20 Q-120,-50 -60,-20" fill="none" stroke="#b87a22" stroke-width="7"/>'
                + pt(-120, -100, 46, 40, "#d0522a") + pt(90, -80, 40, 36, "#7a8a32")
                + '<path d="M-200,-60 q80,-60 170,-50" fill="none" stroke="#ffe49a" stroke-width="7" opacity=".8"/>')
    else:
        body = (f'<path d="M-260,-260 Q-60,-330 240,-250 Q300,-120 250,20 Q120,-20 20,40 Q-120,-10 -250,30 Q-320,-110 -260,-260 Z" fill="#e8ad40" stroke="{INK}" stroke-width="7"/>'
                f'<path d="M-180,-220 Q-140,-80 -170,0 M-40,-250 Q-10,-100 -30,10 M110,-240 Q150,-100 120,0" fill="none" stroke="#b87a22" stroke-width="8"/>'
                + pt(-150, -200, 54, 46, "#d0522a") + pt(140, -170, 48, 42, "#7a8a32")
                + '<path d="M-230,-250 Q-40,-310 220,-240" fill="none" stroke="#ffe49a" stroke-width="8" opacity=".85"/>')
    return f'<g id="{p}"><g id="{p}-up">{body}</g></g>'


def bowl(p, o=None):
    """A clay begging bowl with three coins, feet at y=0."""
    return (f'<g id="{p}"><g id="{p}-up"><ellipse cx="0" cy="4" rx="80" ry="14" fill="#000" opacity=".15"/>'
            f'<path d="M-70,-46 Q-64,4 0,6 Q64,4 70,-46 Z" fill="#c8683a" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-46" rx="70" ry="16" fill="#7a3a1e" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="6" fill="#ffd84a" stroke="{INK}" stroke-width="3"/>' for x, y in ((-20, -46), (12, -44), (30, -50)))
            + f'<path d="M-56,-30 q20,20 40,24" fill="none" stroke="#ffb07a" stroke-width="6" opacity=".7"/></g></g>')


def glow(p, o=None):
    """Warm back glow for Jesus: list it BEFORE him in `chars`."""
    o = o or {}
    op = float(o.get("op", .9))
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fffdf2" stop-opacity="{op}"/>'
            f'<stop offset=".4" stop-color="#fff0c0" stop-opacity="{op * .5:.2f}"/><stop offset="1" stop-color="#ffe0a0" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-330" rx="330" ry="430" fill="url(#{p}-g)"/></g></g>')


def register():
    import palette
    import props
    import scenes
    M = palette.MOODS
    M.setdefault("x36_noon", dict(top="#1f8cff", bot="#fff1bf", haze="#d8f0ff", rim="#fff0b0", tint="#8a5a4a", ink="#3a2a1e", grade="#ffffff", g=0.0))
    M.setdefault("x36_glory", dict(top="#1f8cff", bot="#fff6c8", haze="#fff6d8", rim="#fff6c0", tint="#9a6a4a", ink="#3a2a1e", grade="#fff2d0", g=0.03))
    scenes.SCENES.setdefault("x36_road", road)
    scenes.SCENES.setdefault("x36_road_card", lambda p: road(p, card=True))
    scenes.SCENES.setdefault("x36_road_cu", road_cu)
    scenes.SCENES.setdefault("x36_ground", ground)
    props.PROPS.setdefault("x36_crowd", crowd)
    props.PROPS.setdefault("x36_cloak", cloak)
    props.PROPS.setdefault("x36_bowl", bowl)
    props.PROPS.setdefault("x36_glow", glow)
