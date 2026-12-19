"""x24-elijah: code-drawn scenes, props and moods for Elijah under the juniper and at the cave (1 Kings 19:4-15). No paid art.

Palette rule for this project: lit painted scenes, warm/cool complementary (amber key vs teal / blue-violet shadow),
skies with 3+ gradient stops, soft bloom on light sources, never flat paper, never crushed blacks.

Moods:
- noon: harsh but bright desert noon (azure -> pale gold), light grade.
- cave_night: deep blue-violet night with warm fire pools.
- storm_mount: violet-teal storm light on the mountain.
- dawn_gold: the payoff; visibly warmer and brighter than the opening.

Scenes:
- juniper_noon: blazing sun with bloom, amber dunes with teal-violet shadows, a lone juniper (broom tree) with a shade pool.
- cave_night: inside the cave looking out: violet rock walls, a starry night through the mouth, a warm fire pool on the floor.
- mount_storm: the mountain outside the cave at night under a churning violet-teal sky (wind, earthquake, fire happen here).
- cave_dawn: from inside the cave mouth out to a soft rose-gold dawn over the mountains; warm light spills into the cave.

Props (feet at y=0, wrapped <g id=p><g id=p-up> so the engine can move them):
- hand_staff: close-up of a weary open hand on the sand beside a fallen wooden staff.
- mantle_hands: close-up of two hands gripping the olive mantle cloth.
- godlight: God's presence as light only: a soft warm shaft with bloom (no face, no body). Option r= (width).
- rocks: a cluster of broken rock chunks (move it to fling it).
- crack: a jagged glowing crack in the ground (park off-frame, move in).
- flames: a wall of fire with bloom (park off-frame, move in).
- firepit: a small campfire with a warm light pool (the cave fire).
- quiet: a gentle warm halo at the cave mouth for the still small voice.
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


def _stars(n, y0, y1, seed=5):
    out = []
    for k in range(n):
        x = (k * 397 + seed * 131) % 2200 - 560
        y = y0 + (k * 211 + seed * 71) % (y1 - y0)
        r = 2 + (k * 7) % 4
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6e0" opacity="{.45 + (k % 5) * .1:.2f}"/>')
    return "".join(out)


def _ridge(pts, base, fill, stroke=None):
    d = f"M-600,{base} " + " ".join(f"L{x},{y}" for x, y in pts) + f" L1700,{base} L1700,2600 L-600,2600 Z"
    return f'<path d="{d}" fill="{fill}"' + (f' {_s(5, stroke)}' if stroke else '') + '/>'


# ------------------------------------------------------------------ scenes
def juniper_noon(p):
    """Harsh noon in the wilderness: blazing sun with bloom, amber dunes with teal-violet shadow, one juniper."""
    defs = f'<defs>{_bloom(p + "-gsun", "#fff6d0")}{_bloom(p + "-gshade", "#3a5a7a", .55)}</defs>'
    sky = _sky(p, [(0, "#2a78c8"), (.38, "#5fb0e0"), (.7, "#bfe0e8"), (1, "#ffe6b0")])
    sun = (f'<circle cx="820" cy="380" r="430" fill="url(#{p}-gsun)"/><circle cx="820" cy="380" r="210" fill="url(#{p}-gsun)"/>'
           '<circle cx="820" cy="380" r="88" fill="#fffbea"/>')
    far = (defs + sky + sun
           + _ridge([(-300, 1150), (0, 1080), (260, 1120), (520, 1040), (760, 1100), (1000, 1050), (1300, 1110)], 1300, "#c9a0a8")
           + _ridge([(-300, 1230), (100, 1190), (420, 1240), (700, 1200), (1000, 1250), (1300, 1210)], 1350, "#d9a27a"))
    mid = (_ridge([(-300, 1330), (150, 1290), (500, 1340), (850, 1300), (1300, 1340)], 1500, "#e9b36e")
           + '<path d="M-600,1340 Q150,1300 500,1345 Q850,1310 1700,1345 L1700,1360 Q900,1330 500,1362 Q100,1330 -600,1360 Z" fill="#fff0c8" opacity=".5"/>')
    # the juniper (broom tree): a twisted trunk, sparse spray-like blue-green foliage, a cool shade pool
    trunk = (f'<path d="M300,1560 C290,1460 330,1380 300,1280 C280,1220 240,1180 210,1120 M300,1340 C350,1280 420,1250 470,1190 '
             f'M300,1300 C250,1260 180,1250 130,1210" fill="none" stroke="#5a3a2a" stroke-width="30" stroke-linecap="round"/>'
             f'<path d="M300,1560 C290,1460 330,1380 300,1280" fill="none" stroke="#8a5a3a" stroke-width="10" stroke-linecap="round" opacity=".7"/>')
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {_s(5, "#24404a")} transform="rotate({a} {x} {y})"/>'
                     for x, y, rx, ry, a, c in [(210, 1110, 120, 46, -18, "#4f8a7a"), (470, 1170, 130, 48, 14, "#4f8a7a"),
                                                (130, 1200, 100, 40, -6, "#5f9a82"), (330, 1080, 150, 52, 4, "#6aa68a"),
                                                (420, 1060, 90, 36, 20, "#7ab894"), (240, 1030, 100, 38, -12, "#7ab894")])
    blossom = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff4f0" opacity=".9"/>' for x, y in
                      [(200, 1095), (260, 1020), (340, 1065), (430, 1050), (480, 1160), (150, 1190), (390, 1090)])
    near = (f'<path d="M-600,1500 Q100,1460 600,1510 Q1100,1550 1700,1500 L1700,2600 L-600,2600 Z" fill="#f2c27e"/>'
            f'<ellipse cx="420" cy="1700" rx="640" ry="150" fill="url(#{p}-gshade)"/><ellipse cx="420" cy="1700" rx="420" ry="90" fill="#4a6a8a" opacity=".18"/>'
            f'<path d="M-600,1720 Q300,1680 900,1740 Q1300,1770 1700,1730 L1700,2600 L-600,2600 Z" fill="#e8ad68" opacity=".75"/>'
            + "".join(f'<path d="M{x},{y} q34,-16 68,0" fill="none" stroke="#c98a52" stroke-width="6" stroke-linecap="round"/>'
                      for x, y in ((700, 1640), (900, 1820), (120, 1880), (560, 1960), (980, 1600)))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .55:.0f}" fill="#b98a6a" {_s(5, "#6a4a4a")}/>'
                      f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" rx="{r * .3:.0f}" ry="{r * .15:.0f}" fill="#ffe8c0" opacity=".6"/>'
                      for x, y, r in ((860, 1700, 34), (1000, 1900, 46), (90, 1780, 28)))
            + '<g transform="translate(380,1640) scale(1.6) translate(-300,-1560)">' + trunk + leaves + blossom + '</g>')
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def _cave_frame(p, wall, wall_hi, rim):
    """Cave walls framing an opening (open area roughly x 200-880, y 300-1420)."""
    d = ("M-600,-600 L1700,-600 L1700,2600 L-600,2600 Z "
         "M210,1440 C150,1100 170,760 300,520 C400,340 560,290 700,330 C840,380 930,560 920,820 C910,1080 900,1260 870,1440 Z")
    return (f'<path d="{d}" fill-rule="evenodd" fill="{wall}"/>'
            f'<path d="M210,1440 C150,1100 170,760 300,520 C400,340 560,290 700,330 C840,380 930,560 920,820 C910,1080 900,1260 870,1440" '
            f'fill="none" stroke="{rim}" stroke-width="18" opacity=".75"/>'
            + "".join(f'<path d="{d2}" fill="none" stroke="{wall_hi}" stroke-width="12" stroke-linecap="round" opacity=".6"/>'
                      for d2 in ("M40,300 Q90,600 60,900", "M1010,420 Q980,760 1040,1060", "M-20,1200 Q80,1350 40,1500", "M980,1200 Q1060,1300 1020,1460")))


def cave_night(p):
    """Inside the cave at night: bright teal twilight walls, glowing evening sky in the mouth, a warm fire pool on the floor."""
    defs = f'<defs>{_bloom(p + "-gfire", "#ffb060", .8)}{_bloom(p + "-gmoon", "#dfe6ff", .7)}</defs>'
    sky = _sky(p, [(0, "#2a6ab0"), (.4, "#3fa0c8"), (.75, "#8ad0cc"), (1, "#ffc8a8")])
    outside = (sky + _stars(30, -200, 1100) + f'<circle cx="700" cy="560" r="160" fill="url(#{p}-gmoon)"/>'
               '<circle cx="700" cy="560" r="42" fill="#f4f0ff"/>'
               + _ridge([(-300, 1180), (100, 1060), (360, 1140), (620, 1020), (900, 1120), (1300, 1080)], 1440, "#3f78a0")
               + _ridge([(-300, 1300), (200, 1240), (500, 1290), (800, 1250), (1300, 1300)], 1460, "#356a92"))
    far = defs + outside
    walls = _cave_frame(p, "#5a7aa8", "#9ac0d8", "#ffc080")
    floor = ('<path d="M-600,1440 Q300,1400 1700,1450 L1700,2600 L-600,2600 Z" fill="#9a8aa8"/>'
             f'<ellipse cx="540" cy="1700" rx="760" ry="260" fill="url(#{p}-gfire)" opacity=".9"/>'
             '<path d="M-600,1800 Q400,1760 1700,1820" fill="none" stroke="#c0aac0" stroke-width="10" opacity=".5"/>')
    warm = f'<ellipse cx="540" cy="1560" rx="900" ry="620" fill="url(#{p}-gfire)" opacity=".35"/>'
    return [("far", .4, far), ("near", 1.0, walls + floor + warm)]


def mount_storm(p):
    """The mount before the LORD at night under a churning violet-teal sky; rocky crags in the foreground."""
    defs = f'<defs>{_bloom(p + "-gglow", "#8ad0e0", .5)}</defs>'
    sky = _sky(p, [(0, "#3a6ab8"), (.35, "#5a9ad0"), (.7, "#8ac8d8"), (1, "#f2c8a8")])
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .38:.0f}" fill="{c}" opacity=".85"/>' for x, y, r, c in
                     [(-80, 260, 380, "#5a78b8"), (560, 180, 420, "#6a88c0"), (1160, 300, 360, "#5a78b8"),
                      (200, 520, 300, "#7a98c8"), (900, 560, 320, "#86a4cc")])
    far = (defs + sky + clouds + f'<ellipse cx="540" cy="700" rx="700" ry="300" fill="url(#{p}-gglow)"/>'
           + _ridge([(-300, 1000), (120, 760), (380, 900), (560, 640), (760, 860), (1000, 720), (1300, 940)], 1300, "#5a80b8", "#2a3a6a"))
    mid = _ridge([(-300, 1260), (160, 1120), (420, 1220), (700, 1100), (1000, 1200), (1300, 1150)], 1480, "#6a92c0", "#2a3a6a")
    def boulder(x, y, w, h):
        return (f'<path d="M{x - w},{y} C{x - w},{y - h * .7:.0f} {x - w * .5:.0f},{y - h} {x},{y - h} C{x + w * .6:.0f},{y - h} {x + w},{y - h * .6:.0f} {x + w},{y} Z" '
                f'fill="#7d93c0" {_s(6, "#2a3a6a")}/>'
                f'<path d="M{x - w * .7:.0f},{y - h * .55:.0f} C{x - w * .5:.0f},{y - h * .9:.0f} {x},{y - h * .95:.0f} {x + w * .35:.0f},{y - h * .85:.0f}" '
                f'fill="none" stroke="#c8e4f0" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
                f'<ellipse cx="{x}" cy="{y + 6}" rx="{w * 1.1:.0f}" ry="{h * .12:.0f}" fill="#2a3a6a" opacity=".18"/>')
    near = (f'<defs>{_grad(p + "-gground", [(0, "#9ab0d4"), (.5, "#a8b8d8"), (1, "#c8b8c8")])}</defs>'
            f'<path d="M-600,1440 Q-100,1380 300,1420 Q700,1460 1100,1400 Q1400,1370 1700,1410 L1700,2600 L-600,2600 Z" fill="url(#{p}-gground)" stroke="#2a3a6a" stroke-width="6"/>'
            '<path d="M-600,1520 Q300,1480 1700,1530" fill="none" stroke="#d8e6f4" stroke-width="8" opacity=".35"/>'
            + "".join(boulder(*b) for b in ((60, 1640, 190, 170), (1010, 1600, 170, 190), (560, 1980, 230, 130)))
            + "".join(f'<path d="M{x},{y} q-10,-40 -22,-56 M{x},{y} q4,-46 2,-64 M{x},{y} q14,-38 30,-50" fill="none" stroke="#5a8a7a" stroke-width="6" stroke-linecap="round"/>'
                      for x, y in ((300, 1560), (760, 1600), (200, 1820), (880, 1840))))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def cave_dawn(p):
    """From inside the cave mouth out to a soft rose-gold dawn: the warmest, brightest shot."""
    defs = f'<defs>{_bloom(p + "-gsun", "#fff2c8")}{_bloom(p + "-gspill", "#ffc880", .7)}</defs>'
    sky = _sky(p, [(0, "#6a8ad8"), (.35, "#c9a0d0"), (.62, "#ffb8a0"), (.85, "#ffd89a"), (1, "#fff0c8")])
    sun = (f'<circle cx="560" cy="1060" r="520" fill="url(#{p}-gsun)"/><circle cx="560" cy="1060" r="240" fill="url(#{p}-gsun)"/>'
           '<circle cx="560" cy="1060" r="84" fill="#fffbea"/>')
    rays = "".join(f'<path d="M560,1060 L{560 + 1800 * math.cos(math.radians(a)):.0f},{1060 + 1800 * math.sin(math.radians(a)):.0f} '
                   f'L{560 + 1800 * math.cos(math.radians(a + 5)):.0f},{1060 + 1800 * math.sin(math.radians(a + 5)):.0f} Z" fill="#fff4d8" opacity=".14"/>'
                   for a in range(190, 350, 16))
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .3:.0f}" fill="{c}" opacity=".8"/>' for x, y, r, c in
                     [(200, 520, 220, "#ffc8c0"), (860, 440, 260, "#ffd0b8"), (520, 700, 180, "#ffe0c0")])
    outside = (sky + rays + clouds + sun
               + _ridge([(-300, 1180), (100, 1100), (360, 1150), (620, 1080), (900, 1140), (1300, 1110)], 1440, "#c98aa0")
               + _ridge([(-300, 1290), (200, 1240), (500, 1280), (800, 1250), (1300, 1290)], 1460, "#b0789a"))
    far = defs + outside
    walls = _cave_frame(p, "#7a5a8a", "#c9a0b8", "#ffd88a")
    floor = ('<path d="M-600,1440 Q300,1400 1700,1450 L1700,2600 L-600,2600 Z" fill="#b08a8a"/>'
             f'<ellipse cx="560" cy="1520" rx="700" ry="300" fill="url(#{p}-gspill)"/>'
             '<path d="M-600,1800 Q400,1760 1700,1820" fill="none" stroke="#d8b0a0" stroke-width="10" opacity=".5"/>')
    return [("far", .4, far), ("near", 1.0, walls + floor)]


# ------------------------------------------------------------------ props
def _hand_open(x, y, rot, skin="#d89a6a", sleeve="#a8875a"):
    sh = "#b07850"
    arm = f'<path d="M-60,30 L-300,260 L-200,340 L40,90 Z" fill="{skin}" {_s(7)}/><path d="M-200,170 L-420,380 L-290,470 L-90,270 Z" fill="{sleeve}" {_s(7)}/>'
    palm = f'<path d="M-70,-10 Q-80,70 0,90 Q80,96 96,20 L90,-20 Q20,-50 -70,-10 Z" fill="{skin}" {_s(7)}/>'
    fingers = "".join(f'<path d="M{fx},-10 Q{fx + 10 * dx},{-90 + dy} {fx + 30 * dx},{-130 + dy} Q{fx + 50 * dx},{-140 + dy} {fx + 46 * dx},{-110 + dy} Q{fx + 30 * dx},{-60 + dy} {fx + 32},0 Z" '
                      f'fill="{skin}" {_s(6)}/>' for fx, dx, dy in ((-60, .6, 30), (-24, .8, 0), (12, 1, 6), (48, 1.2, 30)))
    thumb = f'<path d="M-70,40 Q-130,10 -150,-30 Q-150,-50 -128,-46 Q-100,-10 -50,10 Z" fill="{skin}" {_s(6)}/>'
    crease = f'<path d="M-40,40 Q10,60 60,30" fill="none" stroke="{sh}" stroke-width="5" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) rotate({rot})">{arm}{palm}{fingers}{thumb}{crease}</g>'


def hand_staff(p, o):
    """Close-up: a weary hand open on the sand, the staff fallen beside it, a little drift of sand."""
    staff = (f'<g transform="rotate(-14)"><rect x="-620" y="-30" width="1240" height="56" rx="26" fill="#8a5a32" {_s(8)}/>'
             '<path d="M-600,-14 L600,-14" stroke="#c08a52" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
             + "".join(f'<path d="M{x},-26 q10,24 0,48" fill="none" stroke="#5a3a1e" stroke-width="5"/>' for x in (-380, -120, 160, 420)) + '</g>')
    sand = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6d39a" opacity=".85"/>' for x, y, r in
                   ((-240, 80, 10), (-180, 110, 7), (120, 120, 9), (220, 90, 6), (300, 140, 8), (-60, 150, 6)))
    shade = '<ellipse cx="0" cy="60" rx="560" ry="90" fill="#3a5a7a" opacity=".22"/>'
    return f'<g id="{p}"><g id="{p}-up"><g transform="translate(0,-420)">{shade}{staff}{_hand_open(120, -60, 18)}{sand}</g></g></g>'


def staff(p, o):
    """A plain wooden staff lying on the sand (pair it with a close-up of the puppet's own hand)."""
    body = (f'<g transform="rotate(-8)"><rect x="-420" y="-22" width="840" height="40" rx="19" fill="#8a5a32" {_s(7)}/>'
            '<path d="M-400,-10 L400,-10" stroke="#c08a52" stroke-width="8" stroke-linecap="round" opacity=".7"/>'
            + "".join(f'<path d="M{x},-18 q8,18 0,36" fill="none" stroke="#5a3a1e" stroke-width="4"/>' for x in (-260, -80, 120, 300)) + '</g>')
    shade = '<ellipse cx="0" cy="22" rx="440" ry="26" fill="#3a5a7a" opacity=".25"/>'
    return f'<g id="{p}"><g id="{p}-up">{shade}{body}</g></g>'


def mantle_hands(p, o):
    """Close-up: two hands gripping the folds of the olive mantle, lit warm from the fire on one side."""
    cloth = ('<path d="M-560,-520 Q-300,-600 0,-560 Q300,-600 560,-520 L600,420 Q300,480 0,440 Q-300,480 -600,420 Z" fill="#5a6a32" stroke="#1e2410" stroke-width="8"/>'
             + "".join(f'<path d="M{x},-540 Q{x + 40},-100 {x - 10},430" fill="none" stroke="#3e4a22" stroke-width="14" stroke-linecap="round" opacity=".8"/>'
                       for x in (-420, -220, 40, 260, 450))
             + "".join(f'<path d="M{x},-540 Q{x + 50},-100 {x + 10},430" fill="none" stroke="#8a9a52" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
                       for x in (-400, -200, 60, 280)))
    fists = ""
    for x, y, rot in ((-170, -40, -12), (190, 20, 10)):
        skin = "#d89a6a"
        fingers = "".join(f'<rect x="{fx}" y="-46" width="40" height="70" rx="19" fill="{skin}" {_s(6)}/>' for fx in (-80, -40, 0, 40))
        thumb = f'<path d="M-86,40 Q-60,-4 6,4 Q30,8 26,30 Q20,46 -4,42 Q-46,40 -72,64 Z" fill="{skin}" {_s(6)}/>'
        bunch = f'<path d="M-110,-70 Q0,-110 110,-70 L90,80 Q0,110 -90,80 Z" fill="#6a7a3a" stroke="#1e2410" stroke-width="6"/>'
        fists += f'<g transform="translate({x},{y}) rotate({rot})">{bunch}{fingers}{thumb}</g>'
    warm = '<ellipse cx="-300" cy="0" rx="420" ry="520" fill="#ffb060" opacity=".16"/>'
    return f'<g id="{p}"><g id="{p}-up"><g transform="translate(0,-480)">{cloth}{warm}{fists}</g></g></g>'


def godlight(p, o):
    """God's presence: light only. A soft warm shaft from above with bloom rings; no figure."""
    r = float(o.get("r", 360))
    defs = f'<defs>{_bloom(p + "-b", "#fff4d0", .8)}{_grad(p + "-shaft", [(0, "#fff6dc"), (.6, "#ffe6b0"), (1, "#ffe6b0")])}</defs>'
    shaft = (f'<path d="M{-r * .35:.0f},-2400 L{r * .35:.0f},-2400 L{r:.0f},0 L{-r:.0f},0 Z" fill="url(#{p}-shaft)" opacity=".22"/>'
             f'<path d="M{-r * .15:.0f},-2400 L{r * .15:.0f},-2400 L{r * .5:.0f},0 L{-r * .5:.0f},0 Z" fill="#fffaf0" opacity=".18"/>')
    bloom = f'<ellipse cx="0" cy="{-r * .8:.0f}" rx="{r * 1.4:.0f}" ry="{r * 1.8:.0f}" fill="url(#{p}-b)" opacity=".7"/>'
    return f'<g id="{p}"><g id="{p}-up">{defs}{shaft}{bloom}</g></g>'


def gusts(p, o):
    """Wind made visible: long curved pale streaks with dust (move it across the frame)."""
    st = "".join(f'<path d="M{x},{y} q260,-{a} 520,0 t520,0" fill="none" stroke="#e8f6ff" stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>'
                 for x, y, a, sw, op in ((-900, -1400, 60, 14, .55), (-600, -1150, 40, 9, .45), (-1100, -900, 70, 16, .5),
                                         (-700, -650, 50, 10, .4), (-1000, -420, 60, 12, .5), (-500, -200, 30, 8, .35)))
    dust = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d8c8e8" opacity=".6"/>' for x, y, r in
                   ((-300, -1250, 10), (100, -980, 8), (-200, -700, 12), (300, -520, 9), (-500, -300, 7), (500, -1100, 8)))
    return f'<g id="{p}"><g id="{p}-up">{st}{dust}</g></g>'


def rocks(p, o):
    """Broken rock pieces torn loose by the wind ('brake in pieces the rocks'): rounded stones with a dust trail."""
    out = ""
    for x, y, r, a in ((0, -60, 62, 10), (-170, -150, 40, -30), (150, -190, 48, 40), (-60, -310, 30, 15), (230, -50, 36, -20), (-250, -30, 26, 60)):
        out += (f'<ellipse cx="{x + 70}" cy="{y + 10}" rx="{r * 2.4:.0f}" ry="{r * .7:.0f}" fill="#e8f0f8" opacity=".35"/>'
                f'<path d="M{x - r},{y} C{x - r},{y - r * .8:.0f} {x - r * .3:.0f},{y - r} {x + r * .2:.0f},{y - r} C{x + r * .9:.0f},{y - r * .9:.0f} {x + r},{y - r * .2:.0f} {x + r * .8:.0f},{y + r * .4:.0f} '
                f'C{x + r * .4:.0f},{y + r * .8:.0f} {x - r * .6:.0f},{y + r * .7:.0f} {x - r},{y} Z" fill="#8d9fc6" {_s(5, "#2a3a6a")} transform="rotate({a} {x} {y})"/>'
                f'<path d="M{x - r * .5:.0f},{y - r * .6:.0f} Q{x},{y - r * .9:.0f} {x + r * .4:.0f},{y - r * .6:.0f}" fill="none" stroke="#d8ecf6" stroke-width="5" stroke-linecap="round" opacity=".7" transform="rotate({a} {x} {y})"/>')
    return f'<g id="{p}"><g id="{p}-up">{out}</g></g>'


def crack(p, o):
    """A jagged crack splitting the ground with a hot glow inside."""
    d = "M-700,0 L-480,-20 L-380,30 L-200,-10 L-90,40 L60,-20 L200,30 L340,-10 L480,40 L700,0"
    return (f'<g id="{p}"><g id="{p}-up"><path d="{d}" fill="none" stroke="#ffb060" stroke-width="40" stroke-linejoin="round" opacity=".35"/>'
            f'<path d="{d}" fill="none" stroke="#3a2a4a" stroke-width="22" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linejoin="round" opacity=".9"/></g></g>')


def flames(p, o):
    """A wall of fire with bloom ('after the earthquake a fire'): two staggered rows of soft rounded tongues."""
    defs = f'<defs>{_bloom(p + "-b", "#ffb050", .8)}</defs>'
    tongues = ""
    for row, (x0, step, hb, w0) in enumerate(((-720, 180, 420, 120), (-630, 180, 300, 100))):
        for k, x in enumerate(range(x0, 780, step)):
            h = hb + (k * 97 + row * 53) % 220
            lean = ((k * 37) % 60) - 30
            for j, (c, sc) in enumerate((("#ff5a2a", 1.0), ("#ff9a30", .74), ("#ffd45a", .5), ("#fff6c8", .28))):
                w, hh = w0 * sc, h * sc
                tongues += (f'<path d="M{x - w:.0f},{row * 40} C{x - w * 1.1:.0f},{-hh * .45:.0f} {x - w * .3 + lean * .5:.0f},{-hh * .7:.0f} {x + lean:.0f},{-hh:.0f} '
                            f'C{x + w * .5 + lean * .5:.0f},{-hh * .66:.0f} {x + w * 1.1:.0f},{-hh * .4:.0f} {x + w:.0f},{row * 40} Z" fill="{c}"/>')
    glow = f'<ellipse cx="0" cy="-300" rx="1150" ry="720" fill="url(#{p}-b)"/>'
    base = '<rect x="-900" y="0" width="1800" height="120" fill="#ff8a3a" opacity=".55"/>'
    return f'<g id="{p}"><g id="{p}-up">{defs}{glow}{tongues}{base}</g></g>'

def firepit(p, o):
    """A small campfire ringed with stones, with a warm light pool."""
    defs = f'<defs>{_bloom(p + "-b", "#ffb060", .75)}</defs>'
    stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="22" fill="#6a5a7a" {_s(5)}/>' for x, y in ((-110, 0), (-50, 16), (20, 18), (90, 6), (130, -10), (-140, -14)))
    logs = f'<rect x="-100" y="-30" width="200" height="26" rx="12" fill="#6a3a22" {_s(5)} transform="rotate(14)"/><rect x="-100" y="-30" width="200" height="26" rx="12" fill="#7a4a2a" {_s(5)} transform="rotate(-14)"/>'
    fl = "".join(f'<path d="M{-70 * s:.0f},-10 C{-70 * s:.0f},{-90 * s:.0f} {-10 * s:.0f},{-120 * s:.0f} 0,{-200 * s:.0f} C{20 * s:.0f},{-120 * s:.0f} {70 * s:.0f},{-90 * s:.0f} {70 * s:.0f},-10 Z" fill="{c}"/>'
                 for s, c in ((1, "#ff7a2f"), (.7, "#ffb43c"), (.4, "#fff0a0")))
    return f'<g id="{p}"><g id="{p}-up">{defs}<ellipse cx="0" cy="-60" rx="420" ry="300" fill="url(#{p}-b)"/>{logs}{fl}{stones}</g></g>'


def quiet(p, o):
    """The still small voice: a gentle warm halo, soft and slow."""
    defs = f'<defs>{_bloom(p + "-b", "#fff0c8", .75)}</defs>'
    return f'<g id="{p}"><g id="{p}-up">{defs}<ellipse cx="0" cy="-500" rx="520" ry="640" fill="url(#{p}-b)"/></g></g>'


def bread_jar(p, o):
    """A round cake baken on the coals and a cruse of water (1 Kings 19:6), on warm stones."""
    defs = f'<defs>{_bloom(p + "-b", "#ffc070", .7)}</defs>'
    glow = f'<ellipse cx="0" cy="-20" rx="300" ry="140" fill="url(#{p}-b)"/>'
    coals = "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="22" fill="{c}" {_s(4)}/>' for x, y, c in
                    ((-150, 20, "#8a7a8a"), (-80, 34, "#9a8a96"), (0, 38, "#8a7a8a"), (80, 34, "#9a8a96"), (150, 20, "#8a7a8a")))
    embers = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#ff8a3a" opacity=".9"/>' for x, y in ((-110, 16), (-30, 26), (50, 24), (120, 14)))
    cake = (f'<ellipse cx="-40" cy="-10" rx="120" ry="44" fill="#e8b06a" {_s(6)}/>'
            '<ellipse cx="-50" cy="-22" rx="86" ry="22" fill="#f6cf8e" opacity=".9"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#b07a3a"/>' for x, y in ((-90, -16), (-40, -6), (0, -18), (-60, 4))))
    jar = (f'<path d="M110,30 C70,30 66,-60 96,-110 L96,-150 L164,-150 L164,-110 C194,-60 190,30 150,30 Z" fill="#c86a3a" {_s(6)}/>'
           f'<rect x="88" y="-166" width="84" height="22" rx="10" fill="#d87a48" {_s(5)}/>'
           '<path d="M104,-80 C100,-40 104,-10 118,10" fill="none" stroke="#f0a070" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
           '<path d="M100,-60 L160,-60" stroke="#8a3a1a" stroke-width="5" opacity=".6"/>')
    return f'<g id="{p}"><g id="{p}-up">{defs}{glow}{coals}{embers}{cake}{jar}</g></g>'


def register():
    import props, scenes, palette
    palette.MOODS.setdefault("noon", dict(top="#2a78c8", bot="#ffe6b0", haze="#e8e0c8", rim="#fff4d0", tint="#2f5a7a",
                                          ink="#3a2418", grade="#fff2d8", g=0.0))
    palette.MOODS.setdefault("cave_night", dict(top="#2a6ab0", bot="#ffc8a8", haze="#8ad0cc", rim="#ffc080", tint="#3f78a0",
                                                ink="#22304a", grade="#fff0dc", g=0.0))
    palette.MOODS.setdefault("storm_mount", dict(top="#3a6ab8", bot="#f2c8a8", haze="#8ac8d8", rim="#c8f0ff", tint="#4a6aa8",
                                                 ink="#2a3a6a", grade="#f0f6ff", g=0.0))
    palette.MOODS.setdefault("dawn_gold", dict(top="#6a8ad8", bot="#fff0c8", haze="#ffd8c0", rim="#ffe0a0", tint="#8a5a8a",
                                               ink="#4a2a2e", grade="#ffd8a8", g=0.06))
    for k, f in (("juniper_noon", juniper_noon), ("cave_night", cave_night), ("mount_storm", mount_storm), ("cave_dawn", cave_dawn)):
        scenes.SCENES.setdefault(k, f)
    for k, f in (("hand_staff", hand_staff), ("staff", staff), ("mantle_hands", mantle_hands), ("godlight", godlight), ("rocks", rocks), ("gusts", gusts),
                 ("crack", crack), ("flames", flames), ("firepit", firepit), ("quiet", quiet), ("bread_jar", bread_jar)):
        props.PROPS.setdefault(k, f)
