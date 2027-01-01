"""x45 "Thank You Day" (CT3 flow, 1 Thess 5:18): one ordinary day of thank-yous, bed -> kitchen -> desk -> park -> dinner -> bed.
Code-drawn (no paid art). House style: flat colours, warm dark-brown ink, bright palette (even the dusk room is warm and lit).
Kai's bed is painted into his poses (kai_bed asleep, kai_wake sitting up): the rooms have NO bed; place the pose with its
legs on the floor (y ~1830).
Scenes:
  x45_bed_morn   the bedroom (x48 window + morning view), floor, rug, nightstand with a plant and an unlit lamp (right)
  x45_bed_dusk   the same room at dusk: orange-pink sky and a low sun in the window, lamp lit (scenes.light), warm wall glow
  x45_kitchen    a bright kitchen: mint tiles, a window with sky, upper cabinets, a shelf with jars (counter = prop)
  x45_study      a small study: soft blue wall, window, bookshelf, wall clock, a cork board (desk = prop)
  x45_dine       a warm dining room at evening: peach wall, dusk window, a pendant lamp, pictures (table = prop)
Props (origin at the floor line y=0, centred on x=0; wrapped <g id=p><g id=p-up>):
  x45_counter    kitchen counter with cabinet doors, a sink and a chrome tap (top at -o.h, default 360; width o.w 900)
  x45_water      the running water stream from the tap (separate so it can `shiver`); place at the counter's tap mouth
  x45_desk       a desk with a laptop seen from the back (glow on the face side), a mug and a notebook (top at -o.h 300)
  x45_table      a dinner table with a cloth to the floor, plates with food, glasses, a bread basket (top at -o.h 300)
  x45_nightstand nightstand with a lamp (lit=1 glows) and a plant
Loads automatically via explainer.register()."""
import scenes_x48 as X48

INK = "#3a2418"


def _light(*a, **k):
    import scenes
    return scenes.light(*a, **k)


def _grad(p, gid, stops, y0=-600, y1=1500):
    return X48._grad(p, gid, stops, y0, y1)


def _floor(y=1780, c="#d89a62", c2="#c4884f", rug="#f4b8a0", rug2="#fff0e0", rx=520):
    return (f'<rect x="-700" y="{y}" width="2480" height="1000" fill="{c}"/>'
            + "".join(f'<path d="M-700,{yy} L1780,{yy}" stroke="{c2}" stroke-width="5" opacity=".8"/>' for yy in range(y + 60, 2700, 80))
            + f'<path d="M-700,{y} L1780,{y}" stroke="{INK}" stroke-width="6"/>'
            + (f'<ellipse cx="560" cy="1900" rx="{rx}" ry="74" fill="{rug}" stroke="{INK}" stroke-width="5"/>'
               f'<ellipse cx="560" cy="1900" rx="{rx - 70}" ry="54" fill="none" stroke="{rug2}" stroke-width="6" stroke-dasharray="18 12"/>' if rug else ""))


def _dusk_view(p):
    sky = [(0, "#5a64c8"), (.38, "#b080c8"), (.66, "#ff9aa0"), (.86, "#ffb870"), (1, "#ffd890")]
    return (f'<defs>{_grad(p, "gs", sky, 300, 1500)}'
            f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fff4d0"/><stop offset=".3" stop-color="#ffc880" stop-opacity=".7"/>'
            f'<stop offset="1" stop-color="#ffb070" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="-700" y="-600" width="2480" height="2700" fill="url(#{p}-gs)"/>'
            + X48._stars(5, 24, (-100, 350, 1180, 800), big=.1, op=.7)
            + f'<circle cx="600" cy="1440" r="480" fill="url(#{p}-gsun)"/><circle cx="600" cy="1450" r="80" fill="#fff0c8"/>'
            + X48._clouds([(200, 760, 150), (840, 680, 170), (1000, 1000, 110)], c="#ffd0c0", op=.85, under="#e0809a")
            + X48._hills(1380, "#7a5aa0", "#9a72b0", "#b48ac4") + X48._houses(1350, True, col="#5a3e80"))


def nightstand(p, o):
    lit = bool(o.get("lit"))
    out = (f'<rect x="-85" y="-226" width="170" height="226" rx="10" fill="#b07a4a" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="-69" y="-166" width="138" height="60" rx="6" fill="#c48a58" stroke="{INK}" stroke-width="4"/>'
           f'<circle cx="0" cy="-136" r="7" fill="#f2d08a" stroke="{INK}" stroke-width="3"/>'
           # a small plant on the left, the lamp on the right
           f'<rect x="-70" y="-270" width="50" height="44" rx="6" fill="#e8866a" stroke="{INK}" stroke-width="4"/>'
           f'<path d="M-45,-270 Q-70,-320 -80,-336 M-45,-270 Q-44,-330 -40,-350 M-45,-270 Q-20,-320 -6,-334" fill="none" stroke="#4fa552" stroke-width="12" stroke-linecap="round"/>'
           f'<rect x="26" y="-316" width="24" height="90" fill="#e8d8b8" stroke="{INK}" stroke-width="5"/>'
           f'<ellipse cx="38" cy="-226" rx="40" ry="10" fill="#d8c8a8" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M-22,-308 L6,-400 L70,-400 L98,-308 Z" fill="{"#ffe08a" if lit else "#fff4dc"}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    if lit:
        out += (f'<path d="M-8,-314 L14,-390 L62,-390 L84,-314 Z" fill="#fff4c0" opacity=".75"/>'
                f'<ellipse cx="38" cy="-290" rx="150" ry="40" fill="#ffd98a" opacity=".25"/>' + _light(38, -350, 180, "#ffd98a"))
    return f'<g id="{p}"><g id="{p}-up">{out}</g></g>'


def bedroom(p, phase="morning"):
    if phase == "dusk":
        far = _dusk_view(p)
        mid = X48._window(p, "night").replace("#4a5596", "#6a5a9e").replace("#3c4684", "#5a4a8a")
        near = _floor(1690, c="#8a5a52", c2="#7a4c48", rug="#b07aa8", rug2="#d8a8cc")
    else:
        far = X48._view(p, "morning")
        mid = X48._window(p, "morning")
        near = _floor(1690)
    return [("far", .5, far), ("mid", .75, mid), ("near", 1.0, near)]


def kitchen(p):
    wall, tile, tile2 = "#f8efe0", "#bfe8d8", "#a6dcc8"
    far = (f'<defs><linearGradient id="{p}-gwin" gradientUnits="userSpaceOnUse" x1="0" y1="560" x2="0" y2="1080"><stop offset="0" stop-color="#4fa8ee"/>'
           f'<stop offset="1" stop-color="#d8f0fa"/></linearGradient></defs>'
           f'<rect x="-700" y="-600" width="2480" height="2200" fill="{wall}"/>'
           # tile splashback band behind the counter height
           f'<rect x="-700" y="1120" width="2480" height="560" fill="{tile}"/>'
           + "".join(f'<path d="M-700,{y} L1780,{y}" stroke="{tile2}" stroke-width="5"/>' for y in range(1190, 1680, 70))
           + "".join(f'<path d="M{x},1120 L{x},1680" stroke="{tile2}" stroke-width="5"/>' for x in range(-680, 1780, 90))
           + f'<path d="M-700,1120 L1780,1120" stroke="{INK}" stroke-width="5"/>'
           # window over the sink with sky, a hill and a little sun
           f'<rect x="330" y="560" width="420" height="520" rx="12" fill="url(#{p}-gwin)" stroke="{INK}" stroke-width="8"/>'
           f'<circle cx="660" cy="680" r="42" fill="#fff3b0"/>'
           f'<path d="M334,980 Q440,910 540,950 Q650,900 746,940 L746,1076 L334,1076 Z" fill="#7cc46a"/>'
           + X48._clouds([(440, 700, 70), (620, 800, 60)], under="#cfe2f6")
           + f'<path d="M540,560 L540,1080 M330,820 L750,820" stroke="#fffaf0" stroke-width="14"/>'
             f'<path d="M540,560 L540,1080 M330,820 L750,820" stroke="{INK}" stroke-width="3" opacity=".5"/>'
             f'<rect x="300" y="1070" width="480" height="28" rx="6" fill="#fffaf0" stroke="{INK}" stroke-width="6"/>'
             # a little plant on the sill
             f'<rect x="680" y="1030" width="44" height="40" rx="5" fill="#e8866a" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M702,1030 Q680,990 672,980 M702,1030 Q702,985 706,970 M702,1030 Q724,990 736,984" fill="none" stroke="#4fa552" stroke-width="10" stroke-linecap="round"/>')
    # upper cabinets left and right of the window
    for x0 in (-260, 820):
        far += (f'<rect x="{x0}" y="480" width="420" height="380" rx="10" fill="#f6c07a" stroke="{INK}" stroke-width="7"/>'
                f'<path d="M{x0 + 210},480 L{x0 + 210},860" stroke="{INK}" stroke-width="5"/>'
                + "".join(f'<rect x="{x0 + dx}" y="510" width="170" height="320" rx="8" fill="none" stroke="#dca05e" stroke-width="6"/>' for dx in (25, 225))
                + f'<circle cx="{x0 + 190}" cy="800" r="9" fill="#8a5a38"/><circle cx="{x0 + 230}" cy="800" r="9" fill="#8a5a38"/>')
    # shelf with jars under the left cabinet
    far += (f'<rect x="-240" y="980" width="380" height="18" rx="4" fill="#c48a58" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="{980 - h}" width="52" height="{h}" rx="10" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                      f'<rect x="{x - 3}" y="{980 - h - 10}" width="58" height="14" rx="4" fill="#c48a58" stroke="{INK}" stroke-width="4"/>'
                      for x, h, c in ((-210, 70, "#ffe0a0"), (-140, 90, "#ffc8c0"), (-70, 60, "#d8f0c0"), (0, 80, "#fff0d8"), (70, 66, "#c8e0ff"))))
    near = _floor(1680, "#e9c49a", "#d8ae84", rug=None)
    return [("far", .6, far), ("near", 1.0, near)]


def study(p):
    wall, wall2 = "#cfe4f6", "#b8d4ec"
    far = (f'<defs><linearGradient id="{p}-gwin" gradientUnits="userSpaceOnUse" x1="0" y1="500" x2="0" y2="1100"><stop offset="0" stop-color="#5aaaf0"/>'
           f'<stop offset="1" stop-color="#e2f4fc"/></linearGradient></defs>'
           f'<rect x="-700" y="-600" width="2480" height="2300" fill="{wall}"/>'
           f'<rect x="-700" y="1400" width="2480" height="30" fill="{wall2}"/>'
           # window (left), with a tree top
           f'<rect x="-120" y="520" width="400" height="560" rx="12" fill="url(#{p}-gwin)" stroke="{INK}" stroke-width="8"/>'
           f'<circle cx="60" cy="1000" r="120" fill="#6cc060"/><circle cx="180" cy="1040" r="90" fill="#5fb35a"/>'
           + X48._clouds([(40, 650, 70), (200, 760, 50)], under="#cfe2f6")
           + f'<path d="M80,520 L80,1080 M-120,800 L280,800" stroke="#fffaf0" stroke-width="14"/>'
             f'<rect x="-150" y="1070" width="460" height="28" rx="6" fill="#fffaf0" stroke="{INK}" stroke-width="6"/>'
             # wall clock
             f'<circle cx="640" cy="640" r="90" fill="#fffaf0" stroke="{INK}" stroke-width="9"/>'
             + "".join(f'<circle cx="{640 + 70 * __import__("math").sin(a * .5236):.0f}" cy="{640 - 70 * __import__("math").cos(a * .5236):.0f}" r="6" fill="{INK}"/>' for a in range(12))
             + f'<path d="M640,640 L640,584 M640,640 L684,660" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
               # cork board with notes
               f'<rect x="420" y="800" width="440" height="300" rx="10" fill="#d8a870" stroke="{INK}" stroke-width="7"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="110" height="100" fill="{c}" stroke="{INK}" stroke-width="4" transform="rotate({r} {x + 55} {y + 50})"/>'
                       f'<circle cx="{x + 55}" cy="{y + 12}" r="8" fill="#e8504a"/>'
                       for x, y, r, c in ((450, 830, -6, "#fff3a0"), (590, 850, 4, "#ffd0e0"), (720, 830, -3, "#c8f0c8"), (520, 960, 5, "#c8e8ff"), (680, 975, -5, "#fff3a0")))
             # bookshelf right
             + f'<rect x="950" y="560" width="320" height="560" rx="8" fill="#b07a4a" stroke="{INK}" stroke-width="7"/>')
    for k, y in enumerate((700, 840, 980, 1110)):
        far += f'<rect x="950" y="{y}" width="320" height="16" fill="#8a5a38" stroke="{INK}" stroke-width="4"/>'
        x = 970
        for j in range(6):
            w = 30 + (j * 17 + k * 11) % 22
            h = 90 + (j * 13 + k * 7) % 30
            c = ("#e8504a", "#4fa8ee", "#ffcf5a", "#5fb35a", "#b080c8", "#ff9a60")[(j + k) % 6]
            far += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="4" fill="{c}" stroke="{INK}" stroke-width="4"/>'
            x += w + 6
    near = _floor(1700, "#c9a27c", "#b58e68", rug=None)
    return [("far", .6, far), ("near", 1.0, near)]


def dine(p):
    far = (f'<defs><linearGradient id="{p}-gw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd8b8"/>'
           f'<stop offset="1" stop-color="#f6b890"/></linearGradient>'
           f'<linearGradient id="{p}-gwin" gradientUnits="userSpaceOnUse" x1="0" y1="500" x2="0" y2="1100"><stop offset="0" stop-color="#6a6ad0"/>'
           f'<stop offset=".6" stop-color="#ff9aa0"/><stop offset="1" stop-color="#ffc880"/></linearGradient></defs>'
           f'<rect x="-700" y="-600" width="2480" height="2300" fill="url(#{p}-gw)"/>'
           f'<rect x="-700" y="1240" width="2480" height="420" fill="#e89a78"/>'
           f'<path d="M-700,1240 L1780,1240" stroke="{INK}" stroke-width="5"/>'
           + "".join(f'<path d="M{x},1250 L{x},1650" stroke="#d88a68" stroke-width="6"/>' for x in range(-680, 1780, 70))
           # dusk window in the middle
           + f'<rect x="330" y="470" width="420" height="560" rx="14" fill="url(#{p}-gwin)" stroke="{INK}" stroke-width="8"/>'
             f'<circle cx="540" cy="960" r="60" fill="#fff0c8" opacity=".9"/>'
             f'<path d="M334,960 Q440,900 540,940 Q650,890 746,930 L746,1026 L334,1026 Z" fill="#8a64a8"/>'
           + X48._stars(9, 14, (350, 490, 730, 760), big=.15, op=.8)
           + f'<path d="M540,470 L540,1030 M330,740 L750,740" stroke="#fff6ea" stroke-width="14"/>'
             f'<rect x="300" y="1022" width="480" height="28" rx="6" fill="#fff6ea" stroke="{INK}" stroke-width="6"/>'
             # pictures
             f'<rect x="-60" y="620" width="220" height="260" rx="8" fill="#fff3c8" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M-40,840 Q20,760 80,810 Q120,780 140,800 L140,860 L-40,860 Z" fill="#7cc46a"/><circle cx="90" cy="700" r="28" fill="#ffb347"/>'
             f'<rect x="930" y="640" width="200" height="240" rx="8" fill="#d8ecff" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M1030,690 L1030,830 M990,730 L1070,730" stroke="#c87a4a" stroke-width="10" stroke-linecap="round"/>'
             # pendant lamp cord (the shade + glow are drawn in near so it sits over the wall)
             f'<path d="M540,-600 L540,300" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M440,380 Q540,270 640,380 Z" fill="#ffcf5a" stroke="{INK}" stroke-width="6"/>'
             f'<ellipse cx="540" cy="382" rx="100" ry="14" fill="#fff4c0" stroke="{INK}" stroke-width="5"/>'
           + _light(540, 400, 220, "#ffd98a"))
    near = _floor(1660, "#c88a5a", "#b47a4c", rug=None)
    return [("far", .6, far), ("near", 1.0, near)]


def counter(p, o):
    w, h = float(o.get("w", 900)), float(o.get("h", 360))
    hw = w / 2
    doors = ""
    n = max(2, int(w // 220))
    dw = (w - 40) / n
    for k in range(n):
        x = -hw + 20 + k * dw
        doors += (f'<rect x="{x + 8:.0f}" y="{-h + 80:.0f}" width="{dw - 16:.0f}" height="{h - 110:.0f}" rx="8" fill="#8fd0c0" stroke="{INK}" stroke-width="5"/>'
                  f'<rect x="{x + 26:.0f}" y="{-h + 100:.0f}" width="{dw - 52:.0f}" height="{h - 150:.0f}" rx="6" fill="none" stroke="#a8e0d2" stroke-width="5"/>'
                  f'<rect x="{x + dw / 2 - 30:.0f}" y="{-h + 96:.0f}" width="60" height="12" rx="6" fill="#d8d8e0" stroke="{INK}" stroke-width="3"/>')
    tap_x = float(o.get("tap", 0))
    dr = -1 if float(o.get("dir", 1)) < 0 else 1          # dir=-1: the spout points to the left
    sx = tap_x + 96 * dr                                    # spout mouth x (the water stream goes here)
    tap = (f'<g transform="translate({tap_x},{-h - 30}) scale({dr},1)">'
           f'<rect x="-18" y="-10" width="36" height="22" rx="6" fill="#c8ccd8" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M0,-6 L0,-120 Q0,-170 50,-170 Q96,-170 96,-124 L96,-100" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
           f'<path d="M0,-6 L0,-120 Q0,-170 50,-170 Q96,-170 96,-124 L96,-100" fill="none" stroke="#dde2ee" stroke-width="15" stroke-linecap="round"/>'
           f'<path d="M-6,-30 L-6,-118 Q-6,-160 40,-163" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
           f'<rect x="-40" y="-52" width="30" height="12" rx="6" fill="#dde2ee" stroke="{INK}" stroke-width="4"/>'
           f'<rect x="10" y="-52" width="30" height="12" rx="6" fill="#dde2ee" stroke="{INK}" stroke-width="4"/></g>')
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="6" rx="{hw + 30}" ry="18" fill="#7a4a20" opacity=".2"/>'
            f'<rect x="{-hw}" y="{-h + 40}" width="{w}" height="{h - 40}" fill="#7cc0ae" stroke="{INK}" stroke-width="7"/>'
            + doors +
            f'<rect x="{-hw}" y="-34" width="{w}" height="34" fill="#5a9e8e" stroke="{INK}" stroke-width="6"/>'
            # sink rim and basin shadow seen over the top edge, then the thick worktop
            f'<path d="M{sx - 190},{-h - 4} L{sx + 190},{-h - 4} L{sx + 170},{-h + 14} L{sx - 170},{-h + 14} Z" fill="#9aa4b8" stroke="{INK}" stroke-width="4"/>'
            + tap +
            f'<rect x="{-hw - 24}" y="{-h}" width="{w + 48}" height="46" rx="8" fill="#f4ece0" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M{-hw - 16},{-h + 12} L{hw + 16},{-h + 12}" stroke="#ffffff" stroke-width="5" opacity=".7"/>'
            # a dish towel over the edge and a soap bottle
            f'<path d="M{hw - 190},{-h + 40} L{hw - 110},{-h + 40} L{hw - 104},{-h + 180} L{hw - 196},{-h + 180} Z" fill="#ff8a8a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{hw - 190},{-h + 140} L{hw - 104},{-h + 140} M{hw - 192},{-h + 160} L{hw - 104},{-h + 160}" stroke="#fff0f0" stroke-width="6"/>'
            f'<rect x="{tap_x + 60}" y="{-h - 86}" width="40" height="86" rx="10" fill="#ffcf5a" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{tap_x + 72}" y="{-h - 110}" width="16" height="26" fill="#f4f4f8" stroke="{INK}" stroke-width="4"/>'
            '</g></g>')


def water(p, o):
    L = float(o.get("len", 150))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-9,{-L} L9,{-L} Q12,{-L * .4} 14,0 L-14,0 Q-12,{-L * .4} -9,{-L} Z" fill="#bfe6ff" stroke="#6aa8d8" stroke-width="3" opacity=".9"/>'
            f'<path d="M-2,{-L + 6} L-3,-10" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".9"/>'
            f'<ellipse cx="0" cy="-2" rx="34" ry="8" fill="#dff2ff" opacity=".8"/>'
            f'<circle cx="-26" cy="-14" r="5" fill="#dff2ff"/><circle cx="24" cy="-18" r="4" fill="#dff2ff"/><circle cx="12" cy="-28" r="3" fill="#dff2ff"/>'
            '</g></g>')


def desk(p, o):
    w, h = float(o.get("w", 800)), float(o.get("h", 300))
    hw = w / 2
    lx = float(o.get("laptop", -170))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="6" rx="{hw + 30}" ry="18" fill="#5a3a20" opacity=".22"/>'
            # solid front panel to the floor (hides the sitter's legs and seat) + a drawer unit on the right
            f'<rect x="{-hw - 10}" y="{-h + 20}" width="{w + 20}" height="{h - 20}" fill="#b27c4e" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{-hw + 30},{-h + 70} L{hw - 250},{-h + 70}" stroke="#9a6a40" stroke-width="6" opacity=".7"/>'
            f'<rect x="{hw - 230}" y="{-h + 30}" width="210" height="{h - 30}" rx="6" fill="#c48a58" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<rect x="{hw - 214}" y="{-h + 50 + k * 80}" width="178" height="64" rx="6" fill="#d49a66" stroke="{INK}" stroke-width="4"/>'
                      f'<rect x="{hw - 150}" y="{-h + 76 + k * 80}" width="50" height="10" rx="5" fill="#8a5a38"/>' for k in range(3))
            # desk top (front edge + top surface seen from slightly above)
            + f'<path d="M{-hw - 20},{-h - 34} L{hw + 20},{-h - 34} L{hw + 30},{-h} L{-hw - 30},{-h} Z" fill="#e0aa72" stroke="{INK}" stroke-width="6"/>'
              f'<rect x="{-hw - 30}" y="{-h}" width="{w + 60}" height="34" rx="6" fill="#c48a58" stroke="{INK}" stroke-width="6"/>'
              # notebook + pen, mug with steam
              f'<path d="M{hw - 250},{-h - 22} L{hw - 120},{-h - 22} L{hw - 112},{-h - 8} L{hw - 258},{-h - 8} Z" fill="#fff3c8" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M{hw - 240},{-h - 14} L{hw - 140},{-h - 17}" stroke="#4fa8ee" stroke-width="5" stroke-linecap="round"/>'
              f'<g transform="translate({hw - 60},{-h - 20})"><rect x="-26" y="-58" width="52" height="62" rx="8" fill="#ff8a6a" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M26,-44 Q48,-44 48,-26 Q48,-10 26,-10" fill="none" stroke="{INK}" stroke-width="6"/>'
              f'<path d="M-8,-70 Q-18,-86 -6,-100 M8,-72 Q-2,-90 10,-104" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".7"/></g>'
              # laptop seen from behind: base + open lid (back), with the screen's light spilling over the top edge
              f'<g transform="translate({lx},{-h - 20})">'
              f'<path d="M-130,0 L130,0 L120,-14 L-120,-14 Z" fill="#9aa0b0" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M-118,-12 L118,-12 L108,-168 L-108,-168 Z" fill="#c8ccd8" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
              f'<path d="M-100,-24 L100,-24 L92,-156 L-92,-156 Z" fill="none" stroke="#b0b6c4" stroke-width="4"/>'
              f'<circle cx="0" cy="-92" r="16" fill="#b0b6c4"/>'
              f'<ellipse cx="0" cy="-170" rx="110" ry="16" fill="#bfe6ff" opacity=".45"/></g>'
            '</g></g>')


def table(p, o):
    w, h = float(o.get("w", 900)), float(o.get("h", 300))
    hw = w / 2
    cloth, cloth2 = "#fff3e4", "#f0dcc8"

    def plate(x, food):
        f = ""
        if food == "pasta":
            f = (f'<ellipse cx="{x}" cy="{-h - 30}" rx="50" ry="14" fill="#ffd27a" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="{x - 14}" cy="{-h - 36}" r="8" fill="#e8504a"/><circle cx="{x + 16}" cy="{-h - 34}" r="7" fill="#e8504a"/>'
                 f'<path d="M{x - 30},{-h - 30} q10,-8 20,0 q10,8 20,0" fill="none" stroke="#f0b850" stroke-width="3"/>')
        elif food == "salad":
            f = (f'<ellipse cx="{x}" cy="{-h - 32}" rx="46" ry="15" fill="#7cc46a" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="{x - 18}" cy="{-h - 38}" r="7" fill="#ff7a6a"/><circle cx="{x + 10}" cy="{-h - 40}" r="6" fill="#ffcf5a"/>')
        return (f'<ellipse cx="{x}" cy="{-h - 24}" rx="78" ry="20" fill="#ffffff" stroke="{INK}" stroke-width="5"/>'
                f'<ellipse cx="{x}" cy="{-h - 26}" rx="56" ry="13" fill="#f4f4f8"/>' + f)

    def glass(x):
        return (f'<path d="M{x - 18},{-h - 96} L{x + 18},{-h - 96} L{x + 14},{-h - 22} L{x - 14},{-h - 22} Z" fill="#dff2ff" stroke="{INK}" stroke-width="4" opacity=".95"/>'
                f'<path d="M{x - 15},{-h - 60} L{x + 15},{-h - 60} L{x + 13},{-h - 24} L{x - 13},{-h - 24} Z" fill="#ffb0a0" opacity=".8"/>')

    pl = o.get("plates", [-230, 230])
    items = "".join(plate(x, ("pasta", "salad")[i % 2]) for i, x in enumerate(pl))
    items += "".join(glass(x + 120 * (1 if x < 0 else -1)) for x in pl)
    # bread basket + a small candle in the middle (low, so it never covers a face)
    items += (f'<path d="M-60,{-h - 20} L60,{-h - 20} L48,{-h - 60} L-48,{-h - 60} Z" fill="#c8884a" stroke="{INK}" stroke-width="5"/>'
              f'<ellipse cx="-14" cy="{-h - 66}" rx="30" ry="16" fill="#f0c070" stroke="{INK}" stroke-width="4"/>'
              f'<ellipse cx="20" cy="{-h - 64}" rx="26" ry="14" fill="#e8b060" stroke="{INK}" stroke-width="4"/>')
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="6" rx="{hw + 40}" ry="20" fill="#7a4a20" opacity=".25"/>'
            f'<path d="M{-hw - 30},{-h} L{hw + 30},{-h} L{hw + 50},0 L{-hw - 50},0 Z" fill="{cloth}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M{-hw * .4},{-h + 60} L{-hw * .45},-6 M{hw * .4},{-h + 60} L{hw * .45},-6" stroke="{cloth2}" stroke-width="6"/>'
            f'<path d="M{-hw - 40},{-h - 44} L{hw + 40},{-h - 44} L{hw + 30},{-h} L{-hw - 30},{-h} Z" fill="#fffaf2" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{-hw - 30},{-h} L{hw + 30},{-h}" stroke="#e8504a" stroke-width="10" opacity=".55"/>'
            + items + '</g></g>')


def shade(p, o):
    """Dark floor shadow under a painted bed: hides whatever stands behind the gap between the bed legs."""
    w, h, c = float(o.get("w", 300)), float(o.get("h", 80)), o.get("color", "#4a2c34")
    return (f'<g id="{p}"><g id="{p}-up"><path d="M{-w / 2},0 L{-w / 2},{-h + 16} Q{-w / 2},{-h} {-w / 2 + 16},{-h} L{w / 2 - 16},{-h} '
            f'Q{w / 2},{-h} {w / 2},{-h + 16} L{w / 2},0 Z" fill="{c}"/></g></g>')


def register():
    import palette
    import props
    import scenes
    scenes.SCENES.setdefault("x45_bed_morn", lambda p: bedroom(p, "morning"))
    scenes.SCENES.setdefault("x45_bed_dusk", lambda p: bedroom(p, "dusk"))
    scenes.SCENES.setdefault("x45_kitchen", kitchen)
    scenes.SCENES.setdefault("x45_study", study)
    scenes.SCENES.setdefault("x45_dine", dine)
    for k, f in (("x45_counter", counter), ("x45_water", water), ("x45_desk", desk), ("x45_table", table), ("x45_nightstand", nightstand), ("x45_shade", shade)):
        props.PROPS.setdefault(k, f)
    palette.MOODS.setdefault("x45_morn", dict(top="#3f98ea", bot="#fff0c8", haze="#fff0d8", rim="#fff0b8", tint="#7a5a8a",
                                              ink="#3e2416", grade="#fff4e0", g=0.03))
    palette.MOODS.setdefault("x45_day", dict(top="#2f8fe6", bot="#fff0c8", haze="#e2f2fa", rim="#fff2c8", tint="#4b4f8f",
                                             ink="#3e2416", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x45_soft", dict(top="#6aa8e0", bot="#eef2f8", haze="#e6eef6", rim="#f4f0e4", tint="#5a5f8f",
                                              ink="#3e2416", grade="#f4f6ff", g=0.03))
    palette.MOODS.setdefault("x45_warm", dict(top="#ffb890", bot="#ffe0b0", haze="#ffe4c8", rim="#ffe0a0", tint="#8a5a6a",
                                              ink="#3e2416", grade="#ffe8c8", g=0.05))
    palette.MOODS.setdefault("x45_dusk", dict(top="#6a64c8", bot="#ffc880", haze="#f0c0c0", rim="#ffd0a0", tint="#5b3f8f",
                                              ink="#3e2416", grade="#ffd8b8", g=0.06))
