"""x40 "If I May Touch But His Clothes" (Mark 5:25-34): a bright, crowded Galilee street at mid-morning (three-stop blue sky,
clouds, green hills and a sliver of the lake past flat-roofed sandstone houses, striped awnings, a palm), a warmer, brighter
payoff version, soft bokeh backdrops for close-ups (crowd colours in the bokeh), a low "street-level" backdrop for the reach
to the hem, and code-drawn crowd props (back-view robed figures, and a soft foreground crowd for framing and depth).
Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2012"


def _glowdef(p, k, col, op=1.0):
    return (f'<radialGradient id="{p}-{k}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset=".45" stop-color="{col}" stop-opacity="{op * .45:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')


def _rays(p, op=".16", col="#fff6d8", cx=0, cy=0, step=20, w=8):
    return (f'<g id="{p}-rays" opacity="0" transform="translate({cx},{cy})">' + "".join(
        f'<path d="M0,0 L{1900 * math.cos(math.radians(a)):.0f},{1900 * math.sin(math.radians(a)):.0f} '
        f'L{1900 * math.cos(math.radians(a + w)):.0f},{1900 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(0, 360, step)) + '</g>')


def _sky3(p, stops):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<linearGradient id="{p}-sky3" gradientUnits="userSpaceOnUse" x1="0" y1="-600" x2="0" y2="1300">{st}</linearGradient>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky3)"/>')


def _clouds(spots, fill="#ffffff", shade="#ffe0ec"):
    return "".join(f'<g><ellipse cx="{x}" cy="{y + w * .1:.0f}" rx="{w * 1.05:.0f}" ry="{w * .3:.0f}" fill="{shade}" opacity=".8"/>'
                   f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .3:.0f}" fill="{fill}"/>'
                   f'<ellipse cx="{x - w * .38:.0f}" cy="{y - w * .16:.0f}" rx="{w * .44:.0f}" ry="{w * .34:.0f}" fill="{fill}"/>'
                   f'<ellipse cx="{x + w * .3:.0f}" cy="{y - w * .22:.0f}" rx="{w * .5:.0f}" ry="{w * .4:.0f}" fill="{fill}"/></g>' for x, y, w in spots)


def _house(x, y, w, h, wall, side, roof, door=True, win=2, awn=None):
    """A flat-roofed sandstone house: sunlit face, teal-violet shaded side, parapet, dark doorway, small windows."""
    out = (f'<g><path d="M{x + w},{y} L{x + w + side},{y - 26} L{x + w + side},{y + h - 20} L{x + w},{y + h} Z" fill="#8a7ab0" opacity=".85"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}" stroke="{INK}" stroke-width="5"/>'
           f'<rect x="{x - 8}" y="{y - 22}" width="{w + 16}" height="26" fill="{roof}" stroke="{INK}" stroke-width="5"/>'
           f'<rect x="{x}" y="{y + 4}" width="{w}" height="14" fill="#ffffff" opacity=".28"/>')
    if door:
        dw = w * .26
        out += f'<path d="M{x + w * .5 - dw / 2:.0f},{y + h} L{x + w * .5 - dw / 2:.0f},{y + h - 120} Q{x + w * .5:.0f},{y + h - 168} {x + w * .5 + dw / 2:.0f},{y + h - 120} L{x + w * .5 + dw / 2:.0f},{y + h} Z" fill="#5a3a5a" stroke="{INK}" stroke-width="5"/>'
    for k in range(win):
        wx = x + 22 + k * (w - 80)
        out += f'<rect x="{wx:.0f}" y="{y + 34}" width="36" height="40" rx="6" fill="#4a3f7a" stroke="{INK}" stroke-width="4"/>'
    if awn:
        n = max(3, int(w / 46))
        sw = w / n
        out += "".join(f'<path d="M{x + i * sw:.0f},{y + h - 190} L{x + (i + 1) * sw:.0f},{y + h - 190} L{x + (i + 1) * sw + 6:.0f},{y + h - 130} '
                       f'Q{x + (i + .5) * sw + 3:.0f},{y + h - 116} {x + i * sw + 6:.0f},{y + h - 130} Z" fill="{awn[i % len(awn)]}" stroke="{INK}" stroke-width="3"/>'
                       for i in range(n))
    return out + '</g>'


def _palm(x, y, s=1.0):
    fr = "".join(f'<path d="M0,0 Q{60 * math.cos(math.radians(a)):.0f},{60 * math.sin(math.radians(a)) - 40:.0f} {150 * math.cos(math.radians(a)):.0f},{150 * math.sin(math.radians(a)) + 30:.0f}" '
                 f'fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round"/>'
                 for a, c in ((200, "#3f9a4a"), (235, "#5bb55a"), (270, "#2f7d3e"), (305, "#5bb55a"), (340, "#3f9a4a"), (170, "#2f7d3e"), (10, "#2f7d3e")))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 Q-22,180 10,420" fill="none" stroke="#9a6a3a" stroke-width="26"/>'
            f'<path d="M0,0 Q-22,180 10,420" fill="none" stroke="#c48a50" stroke-width="10" opacity=".6"/>{fr}</g>')


def _street(p, warm=False):
    """The crowded street. warm=True: the payoff, the light turned golden and brighter."""
    import scenes as S
    if warm:
        sky = [("0", "#5ab4f2"), (".45", "#a9dcff"), (".75", "#ffe9b8"), ("1", "#ffc98a")]
        hill1, hill2, wall, road = "#9ad67a", "#74c064", "#fbe3b4", "#f2c48a"
    else:
        sky = [("0", "#3f9fe8"), (".5", "#8fd0ff"), (".8", "#d9f0ff"), ("1", "#ffe7b0")]
        hill1, hill2, wall, road = "#8fcf7a", "#6bb862", "#f5dcae", "#e9b98a"
    defs = S._defs(p) + _glowdef(p, "sunp", "#fff6c8") + _glowdef(p, "pool", "#ffe7a8")
    far = (defs + _sky3(p, sky)
           + f'<ellipse cx="860" cy="180" rx="{520 if warm else 380}" ry="{520 if warm else 380}" fill="url(#{p}-sunp)"/>'
           + _clouds([(160, 230, 130), (720, 140, 110), (1040, 330, 120), (430, 420, 80)])
           + f'<path d="M-600,1010 Q-150,880 300,980 Q700,900 1100,970 Q1400,930 1700,990 L1700,1460 L-600,1460 Z" fill="#b8a8e0"/>'
           + f'<path d="M-600,1050 L1700,1050 L1700,1100 L-600,1100 Z" fill="#46c6d0"/>'      # a sliver of the lake
           + f'<path d="M-600,1100 Q0,1040 520,1090 Q980,1050 1700,1100 L1700,1460 L-600,1460 Z" fill="{hill1}"/>'
           + f'<path d="M-600,1170 Q260,1120 760,1170 Q1200,1140 1700,1180 L1700,1460 L-600,1460 Z" fill="{hill2}"/>')
    awn = ["#e8574a", "#fff2d8", "#2fa7a0", "#ffd35a"]
    mid = (_house(-420, 920, 330, 540, wall, 0, "#d98a50", win=2)
           + _house(-60, 1010, 240, 450, "#f7e6c4", 30, "#c4643a", win=1, awn=awn)
           + _palm(260, 720, .95)
           + _house(780, 960, 260, 500, "#efd3a2", 0, "#c4643a", win=1, awn=awn[::-1])
           + _house(1060, 880, 380, 580, wall, 0, "#d98a50", win=2)
           + f'<ellipse cx="540" cy="1380" rx="560" ry="120" fill="url(#{p}-pool)" opacity="{.8 if warm else .55}"/>')
    near = (f'<linearGradient id="{p}-road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{road}"/><stop offset="1" stop-color="#c98a64"/></linearGradient>'
            f'<path d="M-600,1440 Q540,1420 1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-road)"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .45:.0f}" fill="#b9805a" opacity=".55"/>'
                      for x, y, r in ((80, 1620, 40), (420, 1700, 28), (930, 1660, 36), (700, 1900, 44), (200, 2050, 50), (1000, 2000, 38)))
            + f'<path d="M-600,1600 L1700,1600" stroke="#6a4aa0" stroke-width="140" opacity=".08"/>'
            + _rays(p, ".2" if warm else ".13", "#fff3cf", 860, 180))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def _close(p, warm=False):
    """Soft, out-of-focus street behind close-ups: sky, sandstone, the crowd's robe colours as bokeh."""
    import scenes as S
    r = random.Random(40)
    if warm:
        st = [("0", "#7cc8f6"), (".35", "#ffeec8"), (".7", "#ffc98a"), ("1", "#f29a6a")]
        cols = ["#ffd35a", "#ffb02e", "#fff1c0", "#f06aa8", "#ffe08a"]
    else:
        st = [("0", "#3f9fe8"), (".38", "#a9dcff"), (".62", "#f5dcae"), ("1", "#e9b98a")]
        cols = ["#2fa7a0", "#e8574a", "#ffd35a", "#6a7ad8", "#f06aa8", "#79c66a"]
    grad = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st)
    defs = (S._defs(p) + _glowdef(p, "sunp", "#fff6c8")
            + f'<linearGradient id="{p}-bg" gradientUnits="userSpaceOnUse" x1="0" y1="450" x2="0" y2="1800">{grad}</linearGradient>'
            + f'<filter id="{p}-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>')
    bok = "".join(f'<circle cx="{r.uniform(-250, 1330):.0f}" cy="{r.uniform(900, 1750):.0f}" r="{r.uniform(40, 90):.0f}" fill="{r.choice(cols)}" opacity="{r.uniform(.5, .85):.2f}"/>' for _ in range(26))
    shapes = ('<rect x="-200" y="560" width="420" height="1400" fill="#f5dcae"/><rect x="900" y="520" width="440" height="1400" fill="#efd3a2"/>'
              '<rect x="-200" y="540" width="420" height="40" fill="#c4643a"/><rect x="900" y="500" width="440" height="40" fill="#c4643a"/>'
              '<rect x="-160" y="1180" width="360" height="80" fill="#e8574a"/><rect x="940" y="1140" width="380" height="80" fill="#2fa7a0"/>')
    far = (defs + f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-bg)"/>'
           + f'<ellipse cx="{760 if warm else 860}" cy="{620 if warm else 700}" rx="{560 if warm else 420}" ry="{560 if warm else 420}" fill="url(#{p}-sunp)"/>'
           + f'<g filter="url(#{p}-soft)" opacity=".9">{shapes}{bok}</g>')
    return [("far", .5, far), ("near", 1.0, _rays(p, ".22" if warm else ".12", "#fffbe0", 760, 620))]


def _low(p):
    """Street level, looking along the road through the crowd: soft houses far, robes and feet near, warm sun pool in the middle."""
    import scenes as S
    r = random.Random(11)
    defs = (S._defs(p) + _glowdef(p, "sunp", "#fff6c8") + _glowdef(p, "pool", "#ffe7a8")
            + f'<filter id="{p}-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>')
    far = (defs + _sky3(p, [("0", "#3f9fe8"), (".55", "#a9dcff"), ("1", "#ffe7b0")])
           + f'<g filter="url(#{p}-soft)">'
           + _house(-300, 780, 420, 700, "#f5dcae", 0, "#d98a50", win=2) + _house(880, 740, 480, 740, "#efd3a2", 0, "#c4643a", win=2)
           + "".join(f'<ellipse cx="{r.uniform(-100, 1180):.0f}" cy="{r.uniform(1150, 1400):.0f}" rx="{r.uniform(60, 120):.0f}" ry="{r.uniform(160, 260):.0f}" '
                     f'fill="{r.choice(["#2fa7a0", "#e8574a", "#ffd35a", "#6a7ad8", "#c98a50", "#f06aa8"])}" opacity=".7"/>' for _ in range(14))
           + '</g><ellipse cx="560" cy="1150" rx="520" ry="420" fill="url(#%s-sunp)" opacity=".9"/>' % p)
    near = (f'<linearGradient id="{p}-road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2c48a"/><stop offset="1" stop-color="#c98a64"/></linearGradient>'
            f'<path d="M-600,1440 Q540,1430 1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-road)"/>'
            f'<ellipse cx="620" cy="1560" rx="560" ry="140" fill="url(#{p}-pool)" opacity=".8"/>'
            + _rays(p, ".16", "#fff3cf", 560, 900))
    return [("far", .4, far), ("near", 1.0, near)]


# ---- props (feet / base at y=0) ----
_ROBES = ["#2fa7a0", "#e8574a", "#d9a441", "#6a7ad8", "#b8577a", "#5a9a5a", "#c9703a", "#8a6ac8", "#3f7fc8"]
_SKIN = ["#c98f62", "#b97a50", "#d9a070", "#a86a44"]


def _figure(x, s, robe, skin, head, seed, rim="#ffd9a0", face=0):
    """A robed figure seen from behind (three-quarter back), feet at y=0, about 760*s tall: flared robe with sleeves,
    a big head (puppet proportions) with hair, a draped veil or a wrapped turban. face=-1/1 shows a sliver of cheek and ear
    on that side (turned toward the centre of the action)."""
    r = random.Random(seed)
    sw = 1.0 if r.random() < .5 else -1.0
    w = 140 * s * r.uniform(.92, 1.1)
    h = 520 * s * r.uniform(.94, 1.06)
    hr = 88 * s
    hy = -h - hr * .62
    lw = 4.5 * s + 1
    sh = -h + 26 * s
    out = (  # robe: shoulders, slight waist, flared hem; shaded far side; warm rim on the lit side; a sash
        f'<path d="M{x - w * 1.08:.0f},0 Q{x - w * .86:.0f},{-h * .45:.0f} {x - w * .98:.0f},{sh:.0f} Q{x - w * .7:.0f},{-h - 6 * s:.0f} {x:.0f},{-h - 10 * s:.0f} '
        f'Q{x + w * .7:.0f},{-h - 6 * s:.0f} {x + w * .98:.0f},{sh:.0f} Q{x + w * .86:.0f},{-h * .45:.0f} {x + w * 1.08:.0f},0 Z" fill="{robe}" stroke="{INK}" stroke-width="{lw:.1f}" stroke-linejoin="round"/>'
        f'<path d="M{x - w * 1.08:.0f},0 Q{x - w * .86:.0f},{-h * .45:.0f} {x - w * .98:.0f},{sh:.0f} L{x - w * .55:.0f},{sh - 8 * s:.0f} Q{x - w * .62:.0f},{-h * .45:.0f} {x - w * .7:.0f},0 Z" fill="#2a2a7a" opacity=".2"/>'
        f'<path d="M{x + w * .98:.0f},{sh:.0f} Q{x + w * .86:.0f},{-h * .45:.0f} {x + w * 1.08:.0f},0" fill="none" stroke="{rim}" stroke-width="{8 * s:.1f}" opacity=".75"/>'
        f'<path d="M{x - w * .9:.0f},{-h * .5:.0f} Q{x:.0f},{-h * .46:.0f} {x + w * .9:.0f},{-h * .5:.0f}" fill="none" stroke="{r.choice(["#ffd35a", "#c4643a", "#fff2d8", "#6a3a2a"])}" stroke-width="{16 * s:.1f}" opacity=".9"/>'
        # sleeves hanging at the sides
        + "".join(f'<path d="M{x + k * w * .96:.0f},{sh + 10 * s:.0f} Q{x + k * w * 1.18:.0f},{-h * .62:.0f} {x + k * w * 1.06:.0f},{-h * .36:.0f} L{x + k * w * .8:.0f},{-h * .36:.0f}" '
                  f'fill="{robe}" stroke="{INK}" stroke-width="{lw * .8:.1f}" stroke-linejoin="round"/>' for k in (-1, 1))
        + f'<path d="M{x - w * .3:.0f},{-h * .44:.0f} L{x - w * .36:.0f},0 M{x + w * .28:.0f},{-h * .44:.0f} L{x + w * .34:.0f},0" stroke="{INK}" stroke-width="{2.5 * s + .5:.1f}" opacity=".22"/>')
    hair = r.choice(["#4a2c1a", "#3a2214", "#5a3a24", "#2e1c12"])
    cheek = ""
    if face:
        fx = x + face * hr * .78
        cheek = (f'<path d="M{fx:.0f},{hy - hr * .55:.0f} Q{fx + face * hr * .32:.0f},{hy:.0f} {fx:.0f},{hy + hr * .78:.0f} Q{fx - face * hr * .12:.0f},{hy:.0f} {fx:.0f},{hy - hr * .55:.0f} Z" '
                 f'fill="{skin}" stroke="{INK}" stroke-width="{lw * .8:.1f}"/>'
                 f'<ellipse cx="{x + face * hr * .62:.0f}" cy="{hy + hr * .05:.0f}" rx="{hr * .16:.0f}" ry="{hr * .24:.0f}" fill="{skin}" stroke="{INK}" stroke-width="{lw * .7:.1f}"/>')
    neck = f'<rect x="{x - hr * .36:.0f}" y="{hy + hr * .55:.0f}" width="{hr * .72:.0f}" height="{hr * .6:.0f}" fill="{skin}" stroke="{INK}" stroke-width="{lw * .7:.1f}"/>'
    if head == "veil":
        vc = r.choice(["#fff2d8", "#f0d0a0", "#c8e0f0", "#f6c6d0", "#e0f0d0"])
        out += (neck + cheek
                # the veil: over the crown, falling in folds onto the shoulders
                + f'<path d="M{x - hr * 1.2:.0f},{sh + 30 * s:.0f} Q{x - hr * 1.18:.0f},{hy - hr * .2:.0f} {x - hr * .9:.0f},{hy - hr * .8:.0f} Q{x:.0f},{hy - hr * 1.32:.0f} {x + hr * .9:.0f},{hy - hr * .8:.0f} '
                  f'Q{x + hr * 1.18:.0f},{hy - hr * .2:.0f} {x + hr * 1.2:.0f},{sh + 30 * s:.0f} Q{x:.0f},{sh + 50 * s:.0f} {x - hr * 1.2:.0f},{sh + 30 * s:.0f} Z" fill="{vc}" stroke="{INK}" stroke-width="{lw:.1f}" stroke-linejoin="round"/>'
                + f'<path d="M{x - hr * .35:.0f},{hy - hr * 1.0:.0f} Q{x - hr * .5:.0f},{hy + hr:.0f} {x - hr * .42:.0f},{sh + 36 * s:.0f} M{x + hr * .4:.0f},{hy - hr * .95:.0f} Q{x + hr * .55:.0f},{hy + hr:.0f} {x + hr * .5:.0f},{sh + 36 * s:.0f}" '
                  f'fill="none" stroke="{INK}" stroke-width="{2.5 * s + .5:.1f}" opacity=".28"/>'
                + f'<path d="M{x + hr * .9:.0f},{hy - hr * .8:.0f} Q{x + hr * 1.18:.0f},{hy - hr * .2:.0f} {x + hr * 1.2:.0f},{sh + 30 * s:.0f}" fill="none" stroke="{rim}" stroke-width="{7 * s:.1f}" opacity=".7"/>'
                + (cheek if face else ""))
    else:
        out += (neck + f'<ellipse cx="{x:.0f}" cy="{hy:.0f}" rx="{hr:.0f}" ry="{hr * 1.02:.0f}" fill="{hair}" stroke="{INK}" stroke-width="{lw:.1f}"/>'
                + f'<path d="M{x + hr * .62:.0f},{hy - hr * .6:.0f} Q{x + hr * 1.0:.0f},{hy:.0f} {x + hr * .7:.0f},{hy + hr * .62:.0f}" fill="none" stroke="{rim}" stroke-width="{6 * s:.1f}" opacity=".55"/>'
                + cheek)
        if head == "turban":
            tc = r.choice(["#fff2d8", "#e8c070", "#d0683a", "#f0e0c0", "#8ad0c8"])
            out += (f'<path d="M{x - hr * 1.04:.0f},{hy - hr * .05:.0f} Q{x - hr * 1.1:.0f},{hy - hr * 1.05:.0f} {x:.0f},{hy - hr * 1.12:.0f} Q{x + hr * 1.1:.0f},{hy - hr * 1.05:.0f} {x + hr * 1.04:.0f},{hy - hr * .05:.0f} '
                    f'Q{x:.0f},{hy + hr * .12:.0f} {x - hr * 1.04:.0f},{hy - hr * .05:.0f} Z" fill="{tc}" stroke="{INK}" stroke-width="{lw:.1f}"/>'
                    f'<path d="M{x - hr:.0f},{hy - hr * .45:.0f} Q{x:.0f},{hy - hr * .2:.0f} {x + hr:.0f},{hy - hr * .55:.0f} M{x - hr * .9:.0f},{hy - hr * .8:.0f} Q{x:.0f},{hy - hr * .6:.0f} {x + hr * .95:.0f},{hy - hr * .85:.0f}" '
                    f'fill="none" stroke="{INK}" stroke-width="{3 * s:.1f}" opacity=".35"/>')
    return out


def crowd(p, o):
    """A row of back-view figures. o: n (count), w (row width px), s (scale), seed. Feet at y=0, centred on x=0."""
    n, wd, s, seed = int(o.get("n", 6)), float(o.get("w", 1100)), float(o.get("s", 1.0)), int(o.get("seed", 1))
    r = random.Random(seed)
    figs = []
    for i in range(n):
        x = -wd / 2 + wd * (i + .5) / n + r.uniform(-30, 30) * s
        figs.append((r.uniform(-60, 0) * s, x, r.uniform(.88, 1.06) * s, r.choice(_ROBES), r.choice(_SKIN), r.choice(["veil", "turban", "hair", "veil", "turban"]), seed * 31 + i))
    figs.sort()
    cx = float(o.get("face_x", 0))
    body = "".join(f'<g transform="translate(0,{dy:.0f})">{_figure(x, sc, rb, sk, hd, sd, face=(1 if x < cx else -1))}</g>' for dy, x, sc, rb, sk, hd, sd in figs)
    return f'<g id="{p}"><g id="{p}-up">{body}</g></g>'


def crowd_fg(p, o):
    """Big, soft foreground figures (out of focus) that frame a shot: o: n, w, s, seed, blur (px)."""
    n, wd, s, seed = int(o.get("n", 3)), float(o.get("w", 1400)), float(o.get("s", 1.6)), int(o.get("seed", 5))
    blur = float(o.get("blur", 9))
    r = random.Random(seed)
    body = "".join(_figure(-wd / 2 + wd * (i + .5) / n + r.uniform(-40, 40), s * r.uniform(.92, 1.06), r.choice(_ROBES), r.choice(_SKIN),
                           r.choice(["veil", "turban", "hair"]), seed * 17 + i) for i in range(n))
    return (f'<g id="{p}"><g id="{p}-up"><defs><filter id="{p}-fb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{blur:.1f}"/></filter></defs>'
            f'<g filter="url(#{p}-fb)" opacity=".96">{body}</g></g></g>')


def glow(p, o):
    """A warm-white glow (Jesus as a different material; the hem's light on the touch)."""
    rr = float(o.get("r", 420))
    cy = float(o.get("cy", -420))
    return (f'<g id="{p}"><g id="{p}-up"><defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fffaf0" stop-opacity=".95"/>'
            f'<stop offset=".4" stop-color="#fff0c8" stop-opacity=".5"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="{cy:.0f}" rx="{rr:.0f}" ry="{rr * 1.1:.0f}" fill="url(#{p}-g)" style="mix-blend-mode:screen"/></g></g>')


def register():
    import palette
    import props
    import scenes
    scenes.SCENES.setdefault("x40_street", lambda p: _street(p))
    scenes.SCENES.setdefault("x40_street_warm", lambda p: _street(p, True))
    scenes.SCENES.setdefault("x40_close", lambda p: _close(p))
    scenes.SCENES.setdefault("x40_close_warm", lambda p: _close(p, True))
    scenes.SCENES.setdefault("x40_low", _low)
    props.PROPS.setdefault("x40_crowd", crowd)
    props.PROPS.setdefault("x40_crowd_fg", crowd_fg)
    props.PROPS.setdefault("x40_glow", glow)
    palette.MOODS.setdefault("x40_morning", dict(top="#3f9fe8", bot="#ffe7b0", haze="#d9eefa", rim="#fff1c8", tint="#4b3f8f", ink="#4a2c1a", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x40_gold", dict(top="#5ab4f2", bot="#ffc98a", haze="#ffe9c8", rim="#fff1c0", tint="#7a4a8a", ink="#4a2c1a", grade="#ffffff", g=0.0))
