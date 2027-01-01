"""x48 "Morning Comes" (AN3 flow, Psalm 30:5): a small bedroom with one big window, night -> sunrise -> morning.
Code-drawn (no paid art). House style: flat colours, warm dark-brown ink, bright palette even at night (deep blue sky,
blue-violet wall warmed by a lamp).

Room layout (stage px): big window x 120-860, y 520-1480 (sky seen through it); the bed right under it, its top
surface y 1560-1640 and its blue quilt front y 1640-1780 (same blue as jesus_sit_bed's block, so he sits on the bed
edge: place jesus_sit_bed with its feet at y ~1807, scale 1); nightstand + lamp on the right (lamp glow at 990,1430);
wooden floor from y 1780. Leah (leah_sit) sits on the bed top, feet/seat line y ~1610.
Scenes:
  x48_room_night    deep-blue starry sky, crescent moon, lamp lit, blue-violet wall
  x48_room_sunrise  gold sunrise over green hills in the window, sun low, lamp off, warm wall
  x48_room_morning  bright morning (sun higher, blue sky), warm cream wall, gold light
  x48_sky_night     outside, full frame: starry sky over dark hills, one lit window (her house)
  x48_sky_dawn      the same sky at first light: pink/gold horizon, stars faded, sun about to rise
  x48_card          bright morning sky and hills for the verse card (mid layer so the push reads)
Layers: far (window view / sky) .5 or .3, mid (wall + window / hills) .75 or .65, near 1.0.
Loads automatically via explainer.register()."""
import math
import random

INK = "#3a2418"
QUILT, QUILT_TOP, QUILT_SH = "#7e98d6", "#a9bdf0", "#6a82c0"


def _light(*a, **k):
    import scenes
    return scenes.light(*a, **k)


def _stars(seed, n, box, big=0.12, op=1.0, col="#fff6d8"):
    r = random.Random(seed)
    x0, y0, x1, y1 = box
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if r.random() < big:
            k = r.uniform(7, 12)
            out += (f'<path d="M{x:.0f},{y - k:.0f} Q{x + k * .18:.0f},{y - k * .18:.0f} {x + k:.0f},{y:.0f} Q{x + k * .18:.0f},{y + k * .18:.0f} '
                    f'{x:.0f},{y + k:.0f} Q{x - k * .18:.0f},{y + k * .18:.0f} {x - k:.0f},{y:.0f} Q{x - k * .18:.0f},{y - k * .18:.0f} {x:.0f},{y - k:.0f} Z" '
                    f'fill="{col}" opacity="{op:.2f}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{k * 1.6:.0f}" fill="{col}" opacity="{op * .12:.2f}"/>')
        else:
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.6, 3.6):.1f}" fill="{col}" opacity="{op * r.uniform(.55, 1):.2f}"/>'
    return out


def _grad(p, gid, stops, y0=-600, y1=1500):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{p}-{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">{s}</linearGradient>'


def _clouds(spec, c="#ffffff", op=.9, under="#f6c8a0"):
    out = ""
    for x, y, r in spec:
        out += (f'<g opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x - r * .34:.0f}" cy="{y - r * .14:.0f}" rx="{r * .44:.0f}" ry="{r * .28:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x + r * .24:.0f}" cy="{y - r * .22:.0f}" rx="{r * .4:.0f}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x}" cy="{y + r * .13:.0f}" rx="{r * .88:.0f}" ry="{r * .1:.0f}" fill="{under}" opacity=".6"/></g>')
    return out


def _hills(y0, c1, c2, c3=None):
    out = (f'<path d="M-700,{y0} Q-300,{y0 - 120} 100,{y0 - 30} Q460,{y0 - 160} 820,{y0 - 50} Q1200,{y0 - 140} 1780,{y0 - 20} L1780,{y0 + 1400} L-700,{y0 + 1400} Z" fill="{c2}"/>'
           f'<path d="M-700,{y0 + 70} Q-150,{y0 - 30} 300,{y0 + 40} Q700,{y0 - 60} 1100,{y0 + 30} Q1450,{y0 - 10} 1780,{y0 + 50} L1780,{y0 + 1400} L-700,{y0 + 1400} Z" fill="{c1}"/>')
    if c3:
        out += f'<path d="M-700,{y0 + 90} Q-150,{y0 - 10} 300,{y0 + 60} Q700,{y0 - 40} 1100,{y0 + 50} Q1450,{y0 + 10} 1780,{y0 + 70}" fill="none" stroke="{c3}" stroke-width="8" opacity=".8"/>'
    return out


def _houses(y, lit, seed=4, col="#1c2452"):
    """A few tiny far houses on the hill line; lit windows glow warm at night."""
    r = random.Random(seed)
    out = ""
    for x in (60, 250, 610, 760):
        w, h = r.uniform(40, 60), r.uniform(30, 44)
        yy = y + r.uniform(-20, 10)
        out += (f'<rect x="{x:.0f}" y="{yy - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{col}"/>'
                f'<path d="M{x - 6:.0f},{yy - h:.0f} L{x + w / 2:.0f},{yy - h - 24:.0f} L{x + w + 6:.0f},{yy - h:.0f} Z" fill="{col}"/>')
        if lit:
            out += f'<rect x="{x + w * .35:.0f}" y="{yy - h * .7:.0f}" width="{w * .3:.0f}" height="{h * .35:.0f}" fill="#ffd98a"/>'
    return out


def _view(p, phase):
    """What the window shows (far layer)."""
    if phase == "night":
        return (f'<defs>{_grad(p, "gs", [(0, "#0a1440"), (.55, "#1a2a6e"), (1, "#34489a")], 300, 1500)}'
                f'<radialGradient id="{p}-gm"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient></defs>'
                f'<rect x="-700" y="-600" width="2480" height="2700" fill="url(#{p}-gs)"/>'
                + _stars(7, 120, (-100, 350, 1180, 1300))
                + f'<circle cx="690" cy="700" r="170" fill="url(#{p}-gm)"/><circle cx="690" cy="700" r="58" fill="#fff6d8"/>'
                  f'<circle cx="716" cy="684" r="52" fill="#16245e"/>'
                + _hills(1380, "#1e2a5e", "#27367a") + _houses(1350, True))
    if phase == "sunrise":
        sx, sy = 640, 1290
        sky = [(0, "#4f8ee0"), (.45, "#9fc4ee"), (.75, "#ffd8a8"), (1, "#ffb070")]
    else:   # morning
        sx, sy = 760, 880
        sky = [(0, "#3f98ea"), (.5, "#86c4f2"), (.82, "#e2f2fa"), (1, "#fff0c8")]
    return (f'<defs>{_grad(p, "gs", sky, 300, 1500)}'
            f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffdf0"/><stop offset=".3" stop-color="#ffe9a8" stop-opacity=".7"/>'
            f'<stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="-700" y="-600" width="2480" height="2700" fill="url(#{p}-gs)"/>'
            f'<circle cx="{sx}" cy="{sy}" r="560" fill="url(#{p}-gsun)"/><circle cx="{sx}" cy="{sy}" r="92" fill="#fffbe8"/>'
            + _clouds([(180, 640, 150), (820, 560, 170), (1000, 900, 110)], under="#ffc890" if phase == "sunrise" else "#cfe2f6")
            + _hills(1380, "#7cc66a", "#a6d88e", "#a6e08e"))


def _window(p, phase):
    """Wall with the window hole, frame, mullions, sill and curtains (mid layer)."""
    if phase == "night":
        wall, wall2, frame, frame2, cur, cur2 = "#4a5596", "#3c4684", "#e8dcc8", "#c8b8a0", "#8a78c8", "#7262b0"
        warm = "#ffb878"
    else:
        wall, wall2, frame, frame2, cur, cur2 = "#fbe2c6", "#f3cfae", "#fffaf0", "#eadcc6", "#f4a8a0", "#e2908a"
        warm = "#fff0b0"
    x0, y0, x1, y1 = 120, 520, 860, 1480
    hole = f"M-700,-700 L1780,-700 L1780,2700 L-700,2700 Z M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"
    out = (f'<defs><radialGradient id="{p}-gw" cx="990" cy="1430" r="900" gradientUnits="userSpaceOnUse">'
           f'<stop offset="0" stop-color="{warm}" stop-opacity="{.55 if phase == "night" else .35}"/><stop offset="1" stop-color="{warm}" stop-opacity="0"/></radialGradient></defs>'
           f'<path d="{hole}" fill="{wall}" fill-rule="evenodd"/>'
           f'<path d="{hole}" fill="url(#{p}-gw)" fill-rule="evenodd"/>'
           f'<rect x="-700" y="1500" width="2480" height="40" fill="{wall2}"/>'
           # frame, mullions
           f'<rect x="{x0 - 22}" y="{y0 - 22}" width="{x1 - x0 + 44}" height="{y1 - y0 + 44}" rx="8" fill="none" stroke="{frame}" stroke-width="36"/>'
           f'<rect x="{x0 - 40}" y="{y0 - 40}" width="{x1 - x0 + 80}" height="{y1 - y0 + 80}" rx="10" fill="none" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="{x0 - 4}" y="{y0 - 4}" width="{x1 - x0 + 8}" height="{y1 - y0 + 8}" fill="none" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M{(x0 + x1) / 2},{y0} L{(x0 + x1) / 2},{y1} M{x0},{y0 + 330} L{x1},{y0 + 330}" stroke="{frame}" stroke-width="22"/>'
           f'<path d="M{(x0 + x1) / 2 - 11},{y0} L{(x0 + x1) / 2 - 11},{y1} M{(x0 + x1) / 2 + 11},{y0} L{(x0 + x1) / 2 + 11},{y1} '
           f'M{x0},{y0 + 319} L{x1},{y0 + 319} M{x0},{y0 + 341} L{x1},{y0 + 341}" stroke="{INK}" stroke-width="3" opacity=".6"/>'
           f'<rect x="{x0 - 60}" y="{y1 + 10}" width="{x1 - x0 + 120}" height="34" rx="6" fill="{frame}" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="{x0 - 60}" y="{y1 + 34}" width="{x1 - x0 + 120}" height="10" fill="{frame2}"/>')
    # glass sheen
    out += (f'<path d="M{x0 + 40},{y0 + 60} L{x0 + 120},{y0 + 60} L{x0 + 40},{y0 + 200} Z" fill="#ffffff" opacity=".10"/>'
            f'<path d="M{(x0 + x1) / 2 + 50},{y0 + 380} L{(x0 + x1) / 2 + 110},{y0 + 380} L{(x0 + x1) / 2 + 50},{y0 + 480} Z" fill="#ffffff" opacity=".08"/>')
    # curtains, tied back at both sides (soft folds)
    for side in (-1, 1):
        cx = x0 - 70 if side < 0 else x1 + 70
        w = 130
        xa, xb = cx - w / 2, cx + w / 2
        tie = 1180
        inner = xb if side < 0 else xa
        outer = xa if side < 0 else xb
        d = (f"M{outer},{y0 - 90} L{inner + side * -10},{y0 - 90} Q{inner + side * 30},{tie - 200} {inner - side * 20},{tie} "
             f"Q{inner + side * 10},{tie + 160} {inner + side * 40},{y1 + 60} L{outer},{y1 + 60} Z")
        out += f'<path d="{d}" fill="{cur}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        for k in (.3, .62):
            fx = outer + (inner - outer) * k
            out += f'<path d="M{fx:.0f},{y0 - 80} Q{fx + side * 14:.0f},{tie - 150} {fx - side * 6:.0f},{tie - 10} Q{fx + side * 10:.0f},{tie + 180} {fx + side * 18:.0f},{y1 + 50}" fill="none" stroke="{cur2}" stroke-width="10" stroke-linecap="round"/>'
        out += f'<rect x="{min(inner, outer) - 6}" y="{tie - 14}" width="{w + 12}" height="26" rx="12" fill="{cur2}" stroke="{INK}" stroke-width="5"/>'
    # curtain rod
    out += (f'<rect x="{x0 - 170}" y="{y0 - 112}" width="{x1 - x0 + 340}" height="20" rx="10" fill="#c8a070" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x0 - 170}" cy="{y0 - 102}" r="18" fill="#c8a070" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x1 + 170}" cy="{y0 - 102}" r="18" fill="#c8a070" stroke="{INK}" stroke-width="5"/>')
    # a framed picture (a little sun over a hill) right of the window, and fairy-light garland over the rod
    out += (f'<rect x="950" y="700" width="170" height="210" rx="8" fill="{frame}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="968" y="718" width="134" height="174" fill="{"#8fb8e8" if phase != "night" else "#5a6cb0"}"/>'
            f'<path d="M968,850 Q1010,800 1050,830 Q1080,810 1102,826 L1102,892 L968,892 Z" fill="{"#7cc46a" if phase != "night" else "#3c5a8a"}"/>'
            f'<circle cx="1060" cy="770" r="20" fill="{"#ffd45a" if phase != "night" else "#c8b860"}"/>')
    gx = list(range(x0 - 150, x1 + 170, 52))
    out += (f'<path d="M{gx[0]},{y0 - 92} ' + " ".join(f"Q{x + 26},{y0 - 50} {x + 52},{y0 - 92}" for x in gx[:-1]) + '" fill="none" stroke="#2a1d2e" stroke-width="3" opacity=".7"/>')
    cols = ("#ffd45a", "#ff8a9a", "#8ad8ff", "#b8f08a")
    for i, x in enumerate(gx[:-1]):
        c = cols[i % 4]
        out += (f'<circle cx="{x + 26}" cy="{y0 - 64}" r="9" fill="{c}" opacity="{1 if phase == "night" else .75}"/>'
                + (f'<circle cx="{x + 26}" cy="{y0 - 64}" r="22" fill="{c}" opacity=".25"/>' if phase == "night" else ""))
    return out


def _bed_and_floor(p, phase):
    night = phase == "night"
    floor, floor2 = ("#6a4a52", "#5a3e48") if night else ("#d89a62", "#c4884f")
    out = (f'<rect x="-700" y="1780" width="2480" height="1000" fill="{floor}"/>'
           + "".join(f'<path d="M-700,{y} L1780,{y}" stroke="{floor2}" stroke-width="5" opacity=".8"/>' for y in range(1840, 2700, 80))
           + f'<path d="M-700,1780 L1780,1780" stroke="{INK}" stroke-width="6"/>')
    # rug under the bed edge
    out += (f'<ellipse cx="640" cy="1900" rx="520" ry="70" fill="{"#8a6aa8" if night else "#f4b8a0"}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="640" cy="1900" rx="450" ry="52" fill="none" stroke="{"#a888c4" if night else "#fff0e0"}" stroke-width="6" stroke-dasharray="18 12"/>')
    # the bed: top surface + quilt front
    out += (f'<rect x="-360" y="1560" width="1290" height="90" rx="30" fill="{QUILT_TOP}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-360" y="1630" width="1290" height="150" rx="20" fill="{QUILT}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-360,1690 L930,1690" stroke="{QUILT_SH}" stroke-width="5" opacity=".7"/>'
            + "".join(f'<circle cx="{x}" cy="1725" r="7" fill="{QUILT_TOP}" opacity=".8"/>' for x in range(-320, 930, 90))
            + f'<path d="M-360,1760 Q-300,1790 -240,1760 ' + " ".join(f"Q{x + 60},1790 {x + 120},1760" for x in range(-240, 900, 120)) + '" fill="none" stroke="#ffffff" stroke-width="4" opacity=".35"/>'
            # bed legs
            f'<rect x="-300" y="1776" width="26" height="30" fill="#8a5a38" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="880" y="1776" width="26" height="30" fill="#8a5a38" stroke="{INK}" stroke-width="4"/>')
    # pillow at the left end and a folded throw
    out += (f'<path d="M-250,1568 Q-260,1500 -180,1492 L40,1492 Q110,1500 100,1568 Z" fill="#fff4e8" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-170,1520 Q-40,1508 60,1522" fill="none" stroke="#ead8c4" stroke-width="6"/>'
            f'<rect x="700" y="1548" width="210" height="34" rx="12" fill="{"#e89ab0" if not night else "#c07a9a"}" stroke="{INK}" stroke-width="5"/>')
    # nightstand + lamp + book (right)
    lit = night
    out += (f'<rect x="920" y="1560" width="170" height="226" rx="10" fill="#b07a4a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="936" y="1620" width="138" height="60" rx="6" fill="#c48a58" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="1005" cy="1650" r="7" fill="#f2d08a" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="930" y="1538" width="80" height="22" rx="4" fill="#6fa86a" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="976" y="1470" width="28" height="90" fill="#e8d8b8" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="990" cy="1560" rx="48" ry="12" fill="#d8c8a8" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M925,1478 L955,1380 L1025,1380 L1055,1478 Z" fill="{"#ffe08a" if lit else "#fff4dc"}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            + (f'<path d="M940,1470 L962,1392 L1018,1392 L1040,1470 Z" fill="#fff4c0" opacity=".7"/>'
               f'<ellipse cx="990" cy="1500" rx="150" ry="40" fill="#ffd98a" opacity=".25"/>' + _light(990, 1430, 190, "#ffd98a") if lit else ""))
    return out


def room(p, phase="night"):
    return [("far", .5, _view(p, phase)), ("mid", .75, _window(p, phase)), ("near", 1.0, _bed_and_floor(p, phase))]


def sky(p, phase="night"):
    """Outside, full frame. night: stars + moon over dark hills with one lit window; dawn: first light, stars faded."""
    night = phase == "night"
    if night:
        stops = [(0, "#081238"), (.5, "#18286a"), (1, "#3a4ea0")]
    else:
        stops = [(0, "#3a5cb0"), (.38, "#8a9ad8"), (.66, "#f2b8c0"), (.86, "#ffd0a0"), (1, "#ffe6b0")]
    far = (f'<defs>{_grad(p, "gs", stops, -400, 1650)}'
           f'<radialGradient id="{p}-gm"><stop offset="0" stop-color="#fff6d8" stop-opacity=".5"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>'
           f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffdf0"/><stop offset=".35" stop-color="#ffe0a0" stop-opacity=".65"/>'
           f'<stop offset="1" stop-color="#ffe0a0" stop-opacity="0"/></radialGradient></defs>'
           f'<rect x="-700" y="-700" width="2480" height="3400" fill="url(#{p}-gs)"/>')
    if night:
        far += (_stars(11, 190, (-300, -300, 1380, 1500), big=.14)
                + f'<circle cx="760" cy="420" r="230" fill="url(#{p}-gm)"/><circle cx="760" cy="420" r="78" fill="#fff6d8"/>'
                  f'<circle cx="794" cy="398" r="70" fill="#122060"/>')
    else:
        far += (_stars(11, 60, (-300, -300, 1380, 700), big=.08, op=.45)
                + f'<circle cx="540" cy="1560" r="900" fill="url(#{p}-gsun)"/>'
                + _clouds([(160, 900, 170), (900, 780, 200), (620, 1120, 120)], c="#ffe4d0", op=.85, under="#f0a0a8"))
    mid = _hills(1500, "#1c2860" if night else "#6a8ab8", "#26347a" if night else "#8aa0c8")
    near_c = "#141c48" if night else "#4f6a9a"
    near = (f'<path d="M-700,1760 Q-100,1620 420,1680 Q860,1600 1780,1720 L1780,2700 L-700,2700 Z" fill="{near_c}"/>'
            # her house on the near hill, one window lit
            f'<g transform="translate(700,1668)"><rect x="-90" y="-120" width="180" height="120" fill="{near_c}"/>'
            f'<path d="M-112,-120 L0,-200 L112,-120 Z" fill="{near_c}"/><rect x="44" y="-196" width="26" height="48" fill="{near_c}"/>'
            f'<rect x="-50" y="-92" width="44" height="40" fill="{"#ffd98a" if night else "#ffe8b0"}"/>'
            + (_light(-28, -72, 70, "#ffd98a") if night else "") + '</g>')
    return [("far", .55, far), ("mid", .75, mid), ("near", 1.0, near)]   # far .55: the sky itself must move with the push


def card(p):
    far = (f'<defs>{_grad(p, "gs", [(0, "#2f86e6"), (.45, "#7cc0f2"), (.8, "#ffe2b0"), (1, "#ffcf8a")], -400, 1650)}'
           f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffdf0"/><stop offset=".3" stop-color="#ffe9a8" stop-opacity=".7"/>'
           f'<stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient></defs>'
           f'<rect x="-700" y="-700" width="2480" height="3400" fill="url(#{p}-gs)"/>'
           f'<circle cx="540" cy="1460" r="760" fill="url(#{p}-gsun)"/><circle cx="540" cy="1470" r="100" fill="#fffbe8"/>'
           + _clouds([(140, 330, 200), (930, 440, 220)], under="#ffd8b0"))
    mid = _hills(1560, "#86c870", "#a8d898", "#a6e08e")
    near = "".join(f'<path d="M{x - 14},2000 Q{x - 6},{1960 - (x * 7) % 30} {x},{1950 - (x * 11) % 40} Q{x + 6},{1970} {x + 14},2000 Z" fill="#5aa852" opacity=".8"/>'
                   for x in range(-200, 1300, 70)) + '<rect x="-700" y="1995" width="2480" height="800" fill="#5fae55"/>'
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def register():
    import palette
    import scenes
    for ph in ("night", "sunrise", "morning"):
        scenes.SCENES.setdefault(f"x48_room_{ph}", (lambda ph_: (lambda p: room(p, ph_)))(ph))
    scenes.SCENES.setdefault("x48_sky_night", lambda p: sky(p, "night"))
    scenes.SCENES.setdefault("x48_sky_dawn", lambda p: sky(p, "dawn"))
    scenes.SCENES.setdefault("x48_card", card)
    palette.MOODS.setdefault("x48_night", dict(top="#0e1a4a", bot="#27367a", haze="#22307a", rim="#ffd9a0", tint="#1a1f4a",
                                               ink="#2a1d2e", grade="#6a70c0", g=0.10))
    palette.MOODS.setdefault("x48_dawn", dict(top="#3a5cb0", bot="#ffd0a0", haze="#f0c0b8", rim="#ffd0b0", tint="#5b3f8f",
                                              ink="#3e2416", grade="#ffc8a8", g=0.05))
    palette.MOODS.setdefault("x48_sunrise", dict(top="#4f8ee0", bot="#ffb070", haze="#ffd8b0", rim="#ffe0a0", tint="#7a5a8a",
                                                 ink="#3e2416", grade="#ffe0b8", g=0.05))
    palette.MOODS.setdefault("x48_morning", dict(top="#3f98ea", bot="#fff0c8", haze="#fff0d8", rim="#fff0b8", tint="#7a5a8a",
                                                 ink="#3e2416", grade="#fff4e0", g=0.03))
