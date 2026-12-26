"""x39-hagar: code-drawn scenes, props and moods for Hagar in the wilderness of Beersheba (Genesis 21:14-19) and the
flashback by the spring on the way to Shur (Genesis 16:7-13). No paid art.

Palette (house style): lit painted scenes, 3+ stop gradient skies, warm amber key light against teal / blue-violet shadow,
rim light and bloom. The payoff (well) is visibly warmer and brighter than the opening.

Scenes (layers: far .35, mid .65, near 1.0):
- beer_noon: blazing noon over the wilderness: azure sky with clouds, olive-green far hills, amber dunes, desert shrubs.
- beer_gold: the same wilderness in late golden light: peach-gold sky, long teal-violet shadows (the weeping beat).
- beer_well: beer_gold plus a stone well in a small green oasis on the MID layer (x ~760), so a `dof: {rack: [1.0, 0.65]}`
  pulls focus from Hagar to it ("God opened her eyes").
- beer_glory: the payoff: the well oasis in warm rose-gold light with sun rays (brightest shot).
- heaven_sky: high bright sky with sun bloom and soft clouds for the angel calling "out of heaven".
- shur_spring: flashback: a spring pool with palms and reeds in soft rose-gold memory light.

Props (feet at y=0, wrapped <g id=p><g id=p-up> so the engine can move them):
- waterskin: the bottle of Genesis 21:14, a brown leather water-skin; o.full=1 draws it plump and beaded with water.
- shrub: a low wide desert broom bush with a cool shade pool (the boy lies behind it).
- glint: a soft warm halo (o.r) to light a face or the well.
"""
import math

INK = "#2a1a24"


def _s(w, c=INK):
    return f'stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def _grad(id_, stops, vertical=True):
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return (f'<linearGradient id="{id_}" {xy}>' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
            + '</linearGradient>')


def _bloom(id_, c, a=.9):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{c}" stop-opacity="{a}"/>'
            f'<stop offset=".45" stop-color="{c}" stop-opacity="{a * .35:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')


def _sky(p, stops):
    return f'<defs>{_grad(p + "-sky3", stops)}</defs><rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky3)"/>'


def _ridge(pts, base, fill, stroke=None, op=1):
    d = f"M-600,{base} " + " ".join(f"L{x},{y}" for x, y in pts) + f" L1700,{base} L1700,2600 L-600,2600 Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}"' + (f' {_s(5, stroke)}' if stroke else '') + '/>'


def _hills(pts, base, fill, op=1):
    """Rounded hills (quadratic humps through the given crest points)."""
    d = f"M-600,{base} L-600,{pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d += f" Q{(x0 + x1) / 2:.0f},{min(y0, y1) - 70} {x1},{y1}"
    d += f" L1700,{pts[-1][1]} L1700,{base} Z"
    return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'


def _clouds(spec, c="#ffffff", op=.9):
    out = ""
    for x, y, r in spec:
        out += (f'<g opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .34:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x - r * .35:.0f}" cy="{y - r * .16:.0f}" rx="{r * .45:.0f}" ry="{r * .28:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x + r * .25:.0f}" cy="{y - r * .22:.0f}" rx="{r * .38:.0f}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x}" cy="{y + r * .14:.0f}" rx="{r * .9:.0f}" ry="{r * .12:.0f}" fill="#c8d8f0" opacity=".45"/></g>')
    return out


def _bush(x, y, s=1.0, c1="#5f9a6a", c2="#7ab884", shade="#3a5a7a"):
    """A small desert shrub (scene dressing)."""
    blobs = "".join(f'<ellipse cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" rx="{rx * s:.0f}" ry="{ry * s:.0f}" fill="{c}" {_s(4 * s, "#24404a")}/>'
                    for dx, dy, rx, ry, c in ((-40, -30, 50, 34, c1), (30, -36, 56, 38, c1), (0, -62, 48, 34, c2), (-10, -20, 70, 26, c1)))
    return f'<ellipse cx="{x + 30 * s:.0f}" cy="{y + 4:.0f}" rx="{110 * s:.0f}" ry="{18 * s:.0f}" fill="{shade}" opacity=".28"/>' + blobs


def _sun(p, cx, cy, big, core="#fffbea"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{big}" fill="url(#{p}-gsun)"/><circle cx="{cx}" cy="{cy}" r="{big * .5:.0f}" fill="url(#{p}-gsun)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{big * .2:.0f}" fill="{core}"/>')


def _rays(cx, cy, a0, a1, step, c="#fff4d8", op=.12, L=2400):
    return "".join(f'<path d="M{cx},{cy} L{cx + L * math.cos(math.radians(a)):.0f},{cy + L * math.sin(math.radians(a)):.0f} '
                   f'L{cx + L * math.cos(math.radians(a + step * .35)):.0f},{cy + L * math.sin(math.radians(a + step * .35)):.0f} Z" fill="{c}" opacity="{op}"/>'
                   for a in range(a0, a1, step))


def _well(x, y, s=1.0, sparkle=False):
    """A round stone well with a wooden beam, rope and bucket, in a small green oasis."""
    S = lambda v: f"{v * s:.0f}"
    grass = "".join(f'<path d="M{x + dx * s:.0f},{y + 10} q{-8 * s:.0f},{-50 * s:.0f} {-22 * s:.0f},{-70 * s:.0f} M{x + dx * s:.0f},{y + 10} q{6 * s:.0f},{-56 * s:.0f} {2 * s:.0f},{-80 * s:.0f} '
                    f'M{x + dx * s:.0f},{y + 10} q{12 * s:.0f},{-44 * s:.0f} {30 * s:.0f},{-60 * s:.0f}" fill="none" stroke="#4f9a5a" stroke-width="{7 * s:.0f}" stroke-linecap="round"/>'
                    for dx in (-210, -150, 150, 210, 260))
    pad = (f'<ellipse cx="{x}" cy="{y + 6}" rx="{S(330)}" ry="{S(70)}" fill="#7ac07a"/>'
           f'<ellipse cx="{x}" cy="{y}" rx="{S(260)}" ry="{S(48)}" fill="#9ad48a" opacity=".8"/>')
    wall = (f'<path d="M{x - 130 * s:.0f},{y} L{x - 130 * s:.0f},{y - 120 * s:.0f} Q{x},{y - 160 * s:.0f} {x + 130 * s:.0f},{y - 120 * s:.0f} L{x + 130 * s:.0f},{y} '
            f'Q{x},{y + 40 * s:.0f} {x - 130 * s:.0f},{y} Z" fill="#c9a088" {_s(6 * s)}/>'
            + "".join(f'<path d="M{x - 130 * s:.0f},{y - k * 40 * s:.0f} Q{x},{y - k * 40 * s + 38 * s:.0f} {x + 130 * s:.0f},{y - k * 40 * s:.0f}" fill="none" stroke="#8a6a5a" stroke-width="{4 * s:.0f}"/>'
                      for k in (1, 2))
            + f'<ellipse cx="{x}" cy="{y - 122 * s:.0f}" rx="{S(130)}" ry="{S(36)}" fill="#e0bca0" {_s(6 * s)}/>'
            f'<ellipse cx="{x}" cy="{y - 118 * s:.0f}" rx="{S(100)}" ry="{S(24)}" fill="#3aa8c8"/>'
            f'<ellipse cx="{x - 30 * s:.0f}" cy="{y - 122 * s:.0f}" rx="{S(40)}" ry="{S(7)}" fill="#c8f4ff" opacity=".9"/>')
    beam = (f'<rect x="{x - 150 * s:.0f}" y="{y - 330 * s:.0f}" width="{S(22)}" height="{S(220)}" fill="#8a5a3a" {_s(5 * s)}/>'
            f'<rect x="{x + 128 * s:.0f}" y="{y - 330 * s:.0f}" width="{S(22)}" height="{S(220)}" fill="#8a5a3a" {_s(5 * s)}/>'
            f'<rect x="{x - 170 * s:.0f}" y="{y - 350 * s:.0f}" width="{S(340)}" height="{S(28)}" rx="{S(8)}" fill="#a06a42" {_s(5 * s)}/>'
            f'<path d="M{x + 20 * s:.0f},{y - 322 * s:.0f} L{x + 20 * s:.0f},{y - 200 * s:.0f}" stroke="#d8c08a" stroke-width="{5 * s:.0f}"/>'
            f'<path d="M{x - 4 * s:.0f},{y - 200 * s:.0f} L{x + 44 * s:.0f},{y - 200 * s:.0f} L{x + 38 * s:.0f},{y - 160 * s:.0f} L{x + 2 * s:.0f},{y - 160 * s:.0f} Z" fill="#7a4a2a" {_s(4 * s)}/>')
    palm = (f'<path d="M{x + 230 * s:.0f},{y} C{x + 250 * s:.0f},{y - 200 * s:.0f} {x + 210 * s:.0f},{y - 380 * s:.0f} {x + 260 * s:.0f},{y - 520 * s:.0f}" fill="none" stroke="#7a5a3a" stroke-width="{20 * s:.0f}" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x + 260 * s:.0f},{y - 520 * s:.0f} q{dx * s:.0f},{dy * s:.0f} {ex * s:.0f},{ey * s:.0f}" fill="none" stroke="{c}" stroke-width="{26 * s:.0f}" stroke-linecap="round"/>'
                      for dx, dy, ex, ey, c in ((-80, -60, -190, 30, "#3f8a5a"), (80, -70, 200, 20, "#3f8a5a"), (-40, -90, -110, -60, "#5aa86a"),
                                                (50, -100, 120, -70, "#5aa86a"), (-100, 0, -160, 90, "#4f9a5a"), (100, 0, 170, 90, "#4f9a5a"))))
    a = .09 if sparkle else .04
    glow = "".join(f'<ellipse cx="{x}" cy="{y - 140 * s:.0f}" rx="{320 * s * k:.0f}" ry="{220 * s * k:.0f}" fill="#fff4c8" opacity="{a:.2f}"/>' for k in (1.0, .8, .62, .46))
    return pad + glow + palm + grass + wall + beam


# ------------------------------------------------------------------ scenes
def _desert(p, sky_stops, sun_xy, far_hill, far_hill2, dune1, dune2, sand, shadow, clouds_c, gold=False):
    defs = f'<defs>{_bloom(p + "-gsun", "#fff6d0")}{_bloom(p + "-gshade", shadow, .5)}</defs>'
    sky = _sky(p, sky_stops)
    sx, sy = sun_xy
    far = (defs + sky + _sun(p, sx, sy, 420) + _rays(sx, sy, 0, 360, 24, op=.07)
           + _clouds([(120, 300, 230), (760, 200, 260), (420, 560, 170), (1040, 520, 190)], clouds_c, .85)
           + _hills([(-300, 1110), (120, 1060), (460, 1100), (820, 1040), (1300, 1090)], 1350, far_hill)
           + _hills([(-300, 1180), (260, 1150), (640, 1190), (1000, 1140), (1300, 1170)], 1380, far_hill2))
    mid = (_ridge([(-300, 1290), (150, 1250), (500, 1300), (850, 1260), (1300, 1300)], 1520, dune1)
           + '<path d="M-600,1300 Q150,1258 500,1305 Q850,1270 1700,1305 L1700,1318 Q900,1290 500,1320 Q100,1290 -600,1318 Z" fill="#fff0c8" opacity=".55"/>'
           + _bush(80, 1310, .7) + _bush(980, 1300, .6))
    near = (f'<path d="M-600,1460 Q100,1420 600,1470 Q1100,1510 1700,1460 L1700,2600 L-600,2600 Z" fill="{sand}"/>'
            f'<path d="M-600,1700 Q300,1660 900,1720 Q1300,1750 1700,1710 L1700,2600 L-600,2600 Z" fill="{dune2}" opacity=".75"/>'
            + "".join(f'<path d="M{x},{y} q34,-16 68,0" fill="none" stroke="#c98a52" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
                      for x, y in ((700, 1600), (880, 1800), (120, 1860), (560, 1960), (980, 1560), (300, 1560)))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .55:.0f}" fill="#c99a7a" {_s(5, "#6a4a4a")}/>'
                      f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" rx="{r * .3:.0f}" ry="{r * .15:.0f}" fill="#ffe8c0" opacity=".6"/>'
                      for x, y, r in ((900, 1660, 30), (1010, 1900, 44), (60, 1760, 26)))
            + (f'<ellipse cx="540" cy="1560" rx="900" ry="260" fill="#ffc890" opacity=".18"/>' if gold else ""))
    return far, mid, near


NOON = dict(sky_stops=[(0, "#2a78c8"), (.35, "#5fb0e4"), (.68, "#bfe4ec"), (1, "#ffe6b0")], sun_xy=(820, 330),
            far_hill="#8ab08a", far_hill2="#a8b88a", dune1="#eab670", dune2="#e8ad68", sand="#f4c880", shadow="#3a5a7a", clouds_c="#ffffff")
GOLD = dict(sky_stops=[(0, "#3a70c8"), (.3, "#7aa8e0"), (.58, "#f0c0b0"), (.8, "#ffcf90"), (1, "#ffe2a8")], sun_xy=(300, 900),
            far_hill="#9a8ab0", far_hill2="#c09aa0", dune1="#f0a868", dune2="#e89a5e", sand="#f6bc78", shadow="#4a4a8a", clouds_c="#fff0e0", gold=True)


def beer_noon(p):
    far, mid, near = _desert(p, **NOON)
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def beer_gold(p):
    far, mid, near = _desert(p, **GOLD)
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def beer_well(p):
    far, mid, near = _desert(p, **GOLD)
    return [("far", .35, far), ("mid", .65, mid + _well(780, 1330, .9, sparkle=True)), ("near", 1.0, near)]


def beer_glory(p):
    g = dict(GOLD, sky_stops=[(0, "#5a90e0"), (.3, "#9ac0f0"), (.55, "#ffd0c0"), (.8, "#ffe0a0"), (1, "#fff2c8")], sun_xy=(540, 760),
             far_hill="#8ab89a", far_hill2="#b0c49a", sand="#f8cc88")
    far, mid, near = _desert(p, **g)
    far += _rays(540, 760, 0, 360, 18, op=.1)
    return [("far", .35, far), ("mid", .65, mid + _well(780, 1330, .9, sparkle=True)), ("near", 1.0, near)]


def heaven_sky(p):
    defs = f'<defs>{_bloom(p + "-gsun", "#fff8e0")}</defs>'
    sky = _sky(p, [(0, "#3f86e0"), (.35, "#7ab8f0"), (.65, "#c8e4f8"), (.88, "#ffe8c8"), (1, "#fff4dc")])
    far = (defs + sky + _sun(p, 540, 700, 620) + _rays(540, 700, 0, 360, 15, op=.1)
           + _clouds([(-40, 360, 300), (1100, 300, 320), (180, 1250, 380), (900, 1350, 420), (540, 1600, 520)], "#ffffff", .92))
    near = _clouds([(-120, 1900, 520), (1180, 1850, 540), (540, 2150, 700)], "#fff8f0", .95)
    return [("far", .35, far), ("near", 1.0, near)]


def shur_spring(p):
    defs = f'<defs>{_bloom(p + "-gsun", "#fff0d8")}{_bloom(p + "-gpool", "#c8f4ff", .6)}</defs>'
    sky = _sky(p, [(0, "#6a8ae0"), (.35, "#b8a8e8"), (.62, "#ffc0c8"), (.85, "#ffd8a8"), (1, "#fff0c8")])
    far = (defs + sky + _sun(p, 760, 820, 460) + _clouds([(200, 420, 220), (860, 360, 240)], "#fff0f0", .8)
           + _hills([(-300, 1120), (200, 1070), (560, 1110), (900, 1060), (1300, 1100)], 1350, "#b89ab8"))
    mid = (_hills([(-300, 1260), (300, 1230), (700, 1270), (1300, 1240)], 1500, "#d8a890")
           + "".join(f'<path d="M{x},{1300} C{x + 20},{1100} {x - 20},{950} {x + 30},{820}" fill="none" stroke="#7a5a3a" stroke-width="22" stroke-linecap="round"/>'
                     + "".join(f'<path d="M{x + 30},820 q{dx},{dy} {ex},{ey}" fill="none" stroke="{c}" stroke-width="28" stroke-linecap="round"/>'
                               for dx, dy, ex, ey, c in ((-80, -60, -200, 30, "#3f8a5a"), (80, -70, 210, 20, "#3f8a5a"), (-40, -90, -120, -60, "#5aa86a"),
                                                         (50, -100, 130, -70, "#5aa86a"), (-100, 0, -170, 90, "#4f9a5a"), (100, 0, 180, 90, "#4f9a5a")))
                     for x in (120, 960)))
    pool = (f'<ellipse cx="540" cy="1560" rx="520" ry="110" fill="#5ab0c8" {_s(6, "#3a6a7a")}/>'
            f'<ellipse cx="540" cy="1550" rx="420" ry="70" fill="url(#{p}-gpool)"/>'
            '<ellipse cx="420" cy="1540" rx="120" ry="12" fill="#e8fcff" opacity=".8"/><ellipse cx="660" cy="1575" rx="80" ry="9" fill="#e8fcff" opacity=".7"/>')
    reeds = "".join(f'<path d="M{x},{y} q-6,-70 -18,-110 M{x},{y} q6,-80 2,-130 M{x},{y} q12,-60 28,-96" fill="none" stroke="#5aa86a" stroke-width="8" stroke-linecap="round"/>'
                    for x, y in ((60, 1580), (150, 1600), (930, 1590), (1020, 1570), (860, 1620)))
    near = (f'<path d="M-600,1440 Q300,1400 1700,1450 L1700,2600 L-600,2600 Z" fill="#f0c8a0"/>'
            f'<path d="M-600,1720 Q400,1690 1700,1740 L1700,2600 L-600,2600 Z" fill="#e8b890" opacity=".8"/>' + pool + reeds
            + f'<ellipse cx="540" cy="1500" rx="900" ry="400" fill="#ffd8b0" opacity=".15"/>')
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ props
def waterskin(p, o):
    """The bottle of Gen 21:14: a rounded leather goatskin with its neck tied upward and a carrying cord.
    o.full=1 -> plump and beaded with water; default empty -> limp and creased."""
    full = str(o.get("full", 0)) in ("1", "true", "True")
    k = 1.0 if full else .78          # empty skins sag lower and flatter
    h = 150 if full else 96
    body = (f'<path d="M-95,-6 C-120,{-h * .5:.0f} -80,{-h:.0f} -20,{-h * 1.02:.0f} C10,{-h * 1.04:.0f} 30,{-h * 1.1:.0f} 40,{-h * 1.25:.0f} '
            f'L62,{-h * 1.22:.0f} C58,{-h * 1.02:.0f} 90,{-h * .85:.0f} 104,{-h * .55:.0f} C120,-30 80,6 0,8 C-50,8 -80,4 -95,-6 Z" fill="#9a5a32" {_s(6)}/>'
            f'<path d="M36,{-h * 1.25:.0f} L66,{-h * 1.22:.0f}" stroke="#e0c080" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M40,{-h * 1.25:.0f} L44,{-h * 1.42:.0f} L62,{-h * 1.40:.0f} L62,{-h * 1.22:.0f} Z" fill="#7a4428" {_s(5)}/>')
    if full:
        body += ('<path d="M-70,-100 C-40,-130 10,-140 50,-120" fill="none" stroke="#d8955a" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#c8f0ff" {_s(2, "#4a8aa8")}/>' for x, y in ((-50, -50), (10, -30), (60, -80), (-20, -95))))
    else:
        body += "".join(f'<path d="{d}" fill="none" stroke="#5a2e1a" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
                        for d in ("M-70,-30 C-40,-50 -10,-34 20,-48", "M-40,-14 C-10,-26 20,-16 60,-30", "M-20,-62 C0,-70 20,-64 40,-74"))
    strap = f'<path d="M-80,-20 C-120,{-h * 1.6:.0f} 20,{-h * 1.9:.0f} 52,{-h * 1.36:.0f}" fill="none" stroke="#6a3a22" stroke-width="7"/>'
    return f'<g id="{p}"><g id="{p}-up"><ellipse cx="0" cy="6" rx="{120 * k:.0f}" ry="14" fill="#3a3a6a" opacity=".22"/>{strap}{body}</g></g>'


def shrub(p, o):
    """A low wide desert broom bush with a cool shade pool. The lying boy is listed BEFORE it in chars (it hides his legs)."""
    blobs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {_s(6, "#24404a")} transform="rotate({a} {x} {y})"/>'
                    for x, y, rx, ry, a, c in [(-210, -70, 150, 70, -10, "#4f8a6a"), (200, -80, 170, 76, 8, "#4f8a6a"), (-20, -150, 190, 84, 0, "#5f9a72"),
                                               (-120, -220, 130, 60, -14, "#6aa880"), (120, -230, 140, 62, 12, "#6aa880"), (0, -60, 260, 70, 0, "#5a9470")])
    twigs = "".join(f'<path d="M{x},0 q{dx},-60 {ex},-140" fill="none" stroke="#5a3a2a" stroke-width="14" stroke-linecap="round"/>' for x, dx, ex in ((-60, -20, -80), (20, 10, 40), (80, 30, 120)))
    flowers = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff4f0" opacity=".9"/>' for x, y in ((-200, -110), (-60, -210), (90, -190), (210, -120), (-130, -40), (40, -100)))
    return (f'<g id="{p}"><g id="{p}-up"><ellipse cx="0" cy="10" rx="420" ry="50" fill="#3a4a7a" opacity=".28"/>'
            f'{twigs}{blobs}{flowers}</g></g>')


def glint(p, o):
    r = float(o.get("r", 420))
    return (f'<g id="{p}"><g id="{p}-up"><defs>{_bloom(p + "-b", "#fff2c8", .7)}</defs>'
            f'<ellipse cx="0" cy="{-r * .6:.0f}" rx="{r:.0f}" ry="{r * 1.1:.0f}" fill="url(#{p}-b)"/></g></g>')


def register():
    import props, scenes, palette
    palette.MOODS.setdefault("hagar_noon", dict(top="#2a78c8", bot="#ffe6b0", haze="#e8e0c8", rim="#fff4d0", tint="#2f5a7a",
                                                ink="#3a2418", grade="#fff2d8", g=0.0))
    palette.MOODS.setdefault("hagar_gold", dict(top="#3a70c8", bot="#ffe2a8", haze="#f0c8b0", rim="#ffd890", tint="#3f5a9a",
                                                ink="#3a2418", grade="#ffe8c8", g=0.03))
    palette.MOODS.setdefault("hagar_glory", dict(top="#5a90e0", bot="#fff2c8", haze="#ffe0c0", rim="#fff0b0", tint="#6a6aa8",
                                                 ink="#3a2418", grade="#ffe0b0", g=0.05))
    palette.MOODS.setdefault("hagar_memory", dict(top="#6a8ae0", bot="#fff0c8", haze="#ffc8c8", rim="#ffe0c0", tint="#7a6aa8",
                                                  ink="#3a2418", grade="#ffe0d0", g=0.05))
    for k, f in (("beer_noon", beer_noon), ("beer_gold", beer_gold), ("beer_well", beer_well), ("beer_glory", beer_glory),
                 ("heaven_sky", heaven_sky), ("shur_spring", shur_spring)):
        scenes.SCENES.setdefault(k, f)
    for k, f in (("waterskin", waterskin), ("shrub", shrub), ("glint", glint)):
        props.PROPS.setdefault(k, f)
