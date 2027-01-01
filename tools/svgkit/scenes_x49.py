"""x49 "But He's Good": a bright park at golden hour. Code-drawn (no paid art).

House style: deep blue sky warming to peach at the horizon, a low sun, soft clouds, rolling green hills, round trees, a winding
sand path, a wooden park bench and flower beds (more flowers via `scatter:`).
Scenes:
  x49_park      wide: sky, sun low on the right, hills, trees, the path winding in, a bench on the left, lamp post far right
  x49_park_r    reverse angle: the sun on the left, trees and hills mirrored, the bench far right (Jesus's side of the two-shot)
  x49_park_cu   close-up backdrop: soft sky, hills and blurred trees only at the frame edges (nothing behind heads)
  x49_park_cu_r the close-up backdrop for the reverse angle (sun on the left)
  x49_park_cool close-up backdrop, the sun behind a cloud (the quiet "hard to hear" beat)
Moods: x49_gold, x49_cool, x49_glory. Loads automatically via explainer.register()."""
import random

INK = "#3e2416"
SKY = ("#2f86e0", "#79bff0", "#ffe2bc", "#ffc88a")
SKY_COOL = ("#3a7fcf", "#86b8e2", "#f2dcc8", "#f0c8a0")


def _sky(p, sky=SKY, sun=(860, 820), sun_op=1.0):
    a, b, c, d = sky
    sx, sy = sun
    return (f'<defs><linearGradient id="{p}-gsky" gradientUnits="userSpaceOnUse" x1="0" y1="-600" x2="0" y2="1300">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".42" stop-color="{b}"/><stop offset=".8" stop-color="{c}"/>'
            f'<stop offset="1" stop-color="{d}"/></linearGradient>'
            f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffbe8" stop-opacity="1"/>'
            f'<stop offset=".3" stop-color="#ffe4a8" stop-opacity=".6"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="-700" y="-600" width="2480" height="3200" fill="url(#{p}-gsky)"/>'
            f'<g opacity="{sun_op}"><circle cx="{sx}" cy="{sy}" r="560" fill="url(#{p}-gsun)"/>'
            f'<circle cx="{sx}" cy="{sy}" r="78" fill="#fff8e0"/></g>')


def _clouds(spec, c="#fff8f0", shade="#ffd8b8"):
    out = ""
    for x, y, r in spec:
        out += (f'<g opacity=".93"><ellipse cx="{x}" cy="{y + r * .08:.0f}" rx="{r * 1.02:.0f}" ry="{r * .3:.0f}" fill="{shade}"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .32:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x - r * .35:.0f}" cy="{y - r * .16:.0f}" rx="{r * .45:.0f}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x + r * .25:.0f}" cy="{y - r * .24:.0f}" rx="{r * .4:.0f}" ry="{r * .32:.0f}" fill="{c}"/></g>')
    return out


def _hills(y0=1130, far="#8cc878", near="#6cb45e", rim="#ffe6a0"):
    return (f'<path d="M-700,{y0 + 20} Q-250,{y0 - 150} 180,{y0 - 40} Q560,{y0 - 190} 940,{y0 - 60} Q1320,{y0 - 160} 1780,{y0 - 30} '
            f'L1780,1800 L-700,1800 Z" fill="{far}" opacity=".85"/>'
            f'<path d="M-700,{y0 + 20} Q-250,{y0 - 150} 180,{y0 - 40} Q560,{y0 - 190} 940,{y0 - 60} Q1320,{y0 - 160} 1780,{y0 - 30}" '
            f'fill="none" stroke="{rim}" stroke-width="6" opacity=".55"/>'
            f'<path d="M-700,{y0 + 110} Q-120,{y0 - 20} 320,{y0 + 50} Q720,{y0 - 60} 1120,{y0 + 40} Q1420,{y0 - 10} 1780,{y0 + 70} '
            f'L1780,1800 L-700,1800 Z" fill="{near}"/>')


def _tree(x, y, s=1.0, c1="#4fa04e", c2="#6cc060", trunk="#8a5a36"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-14,0 L-10,-150 L10,-150 L14,0 Z" fill="{trunk}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="0" cy="-230" r="110" fill="{c1}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-70" cy="-180" r="72" fill="{c1}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="72" cy="-185" r="74" fill="{c1}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-24" cy="-262" r="62" fill="{c2}"/><circle cx="50" cy="-220" r="40" fill="{c2}" opacity=".8"/>'
            f'<ellipse cx="0" cy="4" rx="90" ry="14" fill="#3a6a30" opacity=".25"/></g>')


def _bench(x, y, s=1.0):
    wood, wood2, iron = "#c07a44", "#a35f30", "#4a3a36"
    slats = "".join(f'<rect x="-150" y="{-150 + k * 26}" width="300" height="18" rx="4" fill="{wood}" stroke="{INK}" stroke-width="4"/>' for k in range(3))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="4" rx="190" ry="18" fill="#3a6a30" opacity=".25"/>'
            f'<path d="M-130,0 L-120,-70 M130,0 L120,-70 M-118,-70 L-128,-160 M118,-70 L128,-160" stroke="{iron}" stroke-width="12" stroke-linecap="round"/>'
            + slats +
            f'<rect x="-170" y="-76" width="340" height="20" rx="5" fill="{wood2}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-166" y="-56" width="332" height="14" rx="4" fill="{wood}" stroke="{INK}" stroke-width="4"/>'
            '</g>')


def _lamp(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-9" y="-380" width="18" height="380" fill="#3e3a40" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-34,-380 L34,-380 L22,-440 L-22,-440 Z" fill="#fff0b8" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-40,-440 L40,-440 L0,-470 Z" fill="#3e3a40" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-22" y="-10" width="44" height="12" fill="#3e3a40"/></g>')


def _flowerbed(x0, x1, y, seed=2, n=18):
    r = random.Random(seed)
    cols = ("#ff7a9a", "#ffd24a", "#ffffff", "#ff9a4a", "#c98aff")
    out = f'<path d="M{x0},{y} Q{(x0 + x1) / 2},{y - 40} {x1},{y} Q{(x0 + x1) / 2},{y + 30} {x0},{y} Z" fill="#4f9a48"/>'
    for _ in range(n):
        fx = r.uniform(x0 + 20, x1 - 20)
        fy = y - r.uniform(0, 26)
        c = r.choice(cols)
        out += (f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="11" fill="{c}" stroke="{INK}" stroke-width="2.5"/>'
                f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="4" fill="#ffb020"/>')
    return out


HEDGE = ((470, 6, 58, '#4f9a48'), (545, -4, 70, '#5aa852'), (625, 2, 66, '#4f9a48'), (700, 8, 54, '#5aa852'), (590, 12, 44, '#5aa852'))


def _ground(p, y0=1420, path_mirror=False):
    # lawn + the winding sand path coming toward camera
    m = -1 if path_mirror else 1
    def X(x):
        return 540 + (x - 540) * m
    path = (f'M{X(596)},{y0 - 215} Q{X(572)},{y0 - 120} {X(602)},{y0 - 40} Q{X(662)},{y0 + 80} {X(560)},{y0 + 200} Q{X(400)},{y0 + 420} {X(300)},2700 '
            f'L{X(980)},2700 Q{X(880)},{y0 + 420} {X(820)},{y0 + 200} Q{X(762)},{y0 + 80} {X(692)},{y0 - 40} Q{X(632)},{y0 - 120} {X(626)},{y0 - 215} Z')
    return (f'<defs><linearGradient id="{p}-glawn" gradientUnits="userSpaceOnUse" x1="0" y1="{y0 - 300}" x2="0" y2="2600">'
            f'<stop offset="0" stop-color="#82c868"/><stop offset=".4" stop-color="#6cbc5a"/><stop offset="1" stop-color="#58a84c"/></linearGradient>'
            f'<radialGradient id="{p}-gwarm"><stop offset="0" stop-color="#fff0b0" stop-opacity=".5"/><stop offset="1" stop-color="#fff0b0" stop-opacity="0"/></radialGradient></defs>'
            f'<path d="M-700,{y0 - 230} Q0,{y0 - 300} 540,{y0 - 250} Q1100,{y0 - 200} 1780,{y0 - 260} L1780,2700 L-700,2700 Z" fill="url(#{p}-glawn)"/>'
            f'<path d="{path}" fill="#f6dcaa" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{X(612)},{y0 - 190} Q{X(640)},{y0 + 60} {X(700)},{y0 + 260} Q{X(720)},{y0 + 500} {X(660)},2600" stroke="#fff0cc" stroke-width="18" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<ellipse cx="540" cy="{y0 + 300}" rx="820" ry="260" fill="url(#{p}-gwarm)"/>'
            + ''.join(f'<ellipse cx="{X(x)}" cy="{y0 - 196 + dy}" rx="{rx + 4}" ry="{rx * .62 + 4:.0f}" fill="{INK}"/>' for x, dy, rx, c in HEDGE)
            + ''.join(f'<ellipse cx="{X(x)}" cy="{y0 - 196 + dy}" rx="{rx}" ry="{rx * .62:.0f}" fill="{c}"/>' for x, dy, rx, c in HEDGE)
            + ''.join(f'<ellipse cx="{X(x) - 14 * m}" cy="{y0 - 210 + dy}" rx="{rx * .5:.0f}" ry="{rx * .28:.0f}" fill="#7ccc6a" opacity=".8"/>' for x, dy, rx, c in HEDGE))


def park(p, rev=False):
    m = -1 if rev else 1
    def X(x):
        return 540 + (x - 540) * m
    sun = (X(880), 840)
    far = (_sky(p, SKY, sun) + _clouds([(X(140), 230, 240), (X(780), 160, 260), (X(420), 470, 170), (X(1120), 520, 190)])
           + _hills(1130))
    mid = (_tree(X(-120), 1240, 1.15) + _tree(X(140), 1200, .8, "#5aa852", "#78c866") + _tree(X(1020), 1215, 1.0)
           + _tree(X(1300), 1250, 1.2, "#4a9848", "#64b85a") + _tree(X(820), 1150, .55, "#5aa852", "#78c866")
           + _lamp(X(900), 1290, .9))
    near = (_ground(p, 1420, rev) + _bench(X(60), 1330, .95)
            + _flowerbed(X(-300) if not rev else X(280), X(280) if not rev else X(-300), 1440, seed=3)
            + _flowerbed(X(880) if not rev else X(1380), X(1380) if not rev else X(880), 1470, seed=5))
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def park_cu(p, rev=False, cool=False):
    m = -1 if rev else 1
    def X(x):
        return 540 + (x - 540) * m
    sky = SKY_COOL if cool else SKY
    sun = (X(900), 980)
    far = (_sky(p, sky, sun, sun_op=.35 if cool else 1.0)
           + _clouds([(X(160), 260, 230), (X(820), 200, 250), (X(980), 900, 230 if cool else 150)])
           + _hills(1200, "#86c072" if cool else "#8cc878", "#64ac58" if cool else "#6cb45e"))
    mid = (f'<defs><filter id="{p}-fb" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter></defs>'
           f'<g filter="url(#{p}-fb)" opacity=".95">' + _tree(X(-160), 1420, 1.6) + _tree(X(1260), 1440, 1.7, "#4a9848", "#64b85a") + '</g>')
    near = (f'<rect x="-700" y="1440" width="2480" height="1300" fill="#6cbc5a"/>'
            f'<path d="M-700,1440 Q540,1400 1780,1450" stroke="#8ad070" stroke-width="30" fill="none" opacity=".6"/>')
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def register():
    import palette
    import scenes
    scenes.SCENES.setdefault("x49_park", lambda p: park(p))
    scenes.SCENES.setdefault("x49_park_r", lambda p: park(p, rev=True))
    scenes.SCENES.setdefault("x49_park_cu", lambda p: park_cu(p))
    scenes.SCENES.setdefault("x49_park_cu_r", lambda p: park_cu(p, rev=True))
    scenes.SCENES.setdefault("x49_park_cool", lambda p: park_cu(p, cool=True))
    scenes.SCENES.setdefault("x49_park_cool_r", lambda p: park_cu(p, rev=True, cool=True))
    palette.MOODS.setdefault("x49_gold", dict(top="#2f86e0", bot="#ffc88a", haze="#ffeed8", rim="#fff0c0", tint="#5a4f8f",
                                              ink="#3e2416", grade="#fff8ec", g=0.02))
    palette.MOODS.setdefault("x49_cool", dict(top="#3a7fcf", bot="#f0c8a0", haze="#e6eaf2", rim="#f4efe6", tint="#4b4f8f",
                                              ink="#3e2416", grade="#f6f8ff", g=0.02))
    palette.MOODS.setdefault("x49_glory", dict(top="#4aa0ea", bot="#ffe0a0", haze="#fff0d0", rim="#fff4c0", tint="#8a6a9a",
                                               ink="#3e2416", grade="#ffefd0", g=0.05))
