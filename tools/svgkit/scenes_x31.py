"""x31 "Whom Seekest Thou" (John 20:11-16): the garden tomb, before dawn to sunrise.

One garden drawn in three light states (pre-dawn blue-violet mist, sunrise rose-gold, full golden morning), plus
detail shots: the empty tomb's doorway with the linen clothes, a lily that the first sun touches, and the sun
clearing the hills. Also registers three project moods and a soft warm-white `glow` prop (drawn after Jesus in
`chars`, it lays a screen-blended bloom over him). Loads automatically via explainer.register()."""
import math
import random

INK = "#2e2236"

# phase -> palette. Skies are 4-stop gradients (3+ stops asked for), never flat.
PH = {
    "predawn": dict(sky=("#141f78", "#2b3fc4", "#5a6cf0", "#62e0f0"), sun=None, hill=("#3a3fb0", "#2f5fb8"), mist="#9fd8ff",
                    rock="#8a90e0", rock2="#6670cc", door="#ffd86a", doorop=.8, grass="#2fb08a", leaf="#1f8a8a", leaf2="#33c0a8",
                    trunk="#5a3a8a", flower="#ff6fb5", ground="#3550b8", path="#7fa0ff", rim="#8ff4ff"),
    "sunrise": dict(sky=("#3f5ae8", "#ff6fa8", "#ff9a3c", "#ffe14a"), sun=(780, 1080, "#fffbe0", "#ffb030"), hill=("#c05ac0", "#e07aa0"),
                    mist="#ffc8e0", rock="#f0a878", rock2="#d47a6a", door="#fff3a0", doorop=.9, grass="#4cc84a", leaf="#2a9a4a",
                    leaf2="#6ad84a", trunk="#7a4a3a", flower="#ff3f6a", ground="#e08a6a", path="#ffd0a0", rim="#ffe46a"),
    "golden": dict(sky=("#1e9cff", "#5cc8ff", "#bfeeff", "#fff2a8"), sun=(780, 700, "#ffffff", "#ffe25a"), hill=("#6ad06a", "#9ae06a"),
                   mist="#ffffff", rock="#f6d08a", rock2="#e0a860", door="#ffffff", doorop=.95, grass="#3cc850", leaf="#22a848",
                   leaf2="#7ae05a", trunk="#8a5a32", flower="#ff3f6a", ground="#8cd860", path="#ffe8a8", rim="#fff6a0"),
}
FLOWERS = ("#ff3f6a", "#ffd23f", "#b86bff", "#ffffff", "#ff8a3f")


def _sky(p, c, sun):
    st = "".join(f'<stop offset="{o}" stop-color="{col}"/>' for o, col in zip((0, .38, .7, 1), c))
    s = (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient>'
         f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky)"/>')
    if sun:
        x, y, core, halo = sun[:4]
        rr = sun[4] if len(sun) > 4 else 900
        s += (f'<radialGradient id="{p}-sun"><stop offset="0" stop-color="{core}"/><stop offset=".12" stop-color="{core}" stop-opacity=".95"/>'
              f'<stop offset=".4" stop-color="{halo}" stop-opacity=".45"/><stop offset="1" stop-color="{halo}" stop-opacity="0"/></radialGradient>'
              f'<circle cx="{x}" cy="{y}" r="{rr}" fill="url(#{p}-sun)"/><circle cx="{x}" cy="{y}" r="78" fill="{core}"/>')
    return s


def _rays(p, x, y, col, op=".18", step=16, w=5):
    return (f'<g id="{p}-rays" opacity="0" transform="translate({x},{y})">' + "".join(
        f'<path d="M0,0 L{2000 * math.cos(math.radians(a)):.0f},{2000 * math.sin(math.radians(a)):.0f} '
        f'L{2000 * math.cos(math.radians(a + w)):.0f},{2000 * math.sin(math.radians(a + w)):.0f} Z" fill="{col}" opacity="{op}"/>'
        for a in range(180, 360, step)) + '</g>')


def _stars(n, seed, op):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(-500, 1600)}" cy="{r.randint(-500, 700)}" r="{r.choice((1.5, 2, 2.5, 3))}" fill="#f4f0ff" opacity="{op * r.choice((.5, .8, 1)):.2f}"/>'
                   for _ in range(n))


def _mist(p, col, y, op=.5, seed=1):
    """Soft horizontal mist bands (radial ellipses, no blur filter: cheap to render)."""
    r = random.Random(seed)
    g = (f'<radialGradient id="{p}-mist{seed}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
         f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    return '<defs>' + g + '</defs>' + "".join(
        f'<ellipse cx="{r.randint(-300, 1400)}" cy="{y + r.randint(-60, 60)}" rx="{r.randint(420, 700)}" ry="{r.randint(60, 110)}" fill="url(#{p}-mist{seed})"/>'
        for _ in range(7))


def _hills(c, base, amp, seed=0, stroke=None):
    pts = " ".join(f"Q{x + 160},{base - amp * (1 + ((x // 320 + seed) % 3)) * .5:.0f} {x + 320},{base}" for x in range(-600, 1700, 320))
    return f'<path d="M-600,{base} {pts} L1700,2600 L-600,2600 Z" fill="{c}"/>'


def _olive(x, y, s, leaf, leaf2, trunk, rim=None):
    """A soft olive tree: twisted trunk and a clustered canopy, optional rim light on the sun side."""
    k = s
    trunk_p = (f'<path d="M{x - 26 * k},{y} C{x - 30 * k},{y - 120 * k} {x + 20 * k},{y - 140 * k} {x - 6 * k},{y - 250 * k} '
               f'L{x + 18 * k},{y - 250 * k} C{x + 44 * k},{y - 150 * k} {x + 10 * k},{y - 110 * k} {x + 30 * k},{y} Z" fill="{trunk}" stroke="{INK}" stroke-width="5"/>')
    blobs = [(-120, -300, 120), (0, -360, 140), (120, -300, 118), (-60, -240, 100), (70, -240, 100), (-170, -230, 80), (170, -230, 80)]
    can = "".join(f'<circle cx="{x + dx * k:.0f}" cy="{y + dy * k:.0f}" r="{r * k:.0f}" fill="{leaf}" stroke="{INK}" stroke-width="5"/>' for dx, dy, r in blobs)
    can += "".join(f'<circle cx="{x + dx * k:.0f}" cy="{y + (dy - 18) * k:.0f}" r="{r * .62 * k:.0f}" fill="{leaf2}"/>' for dx, dy, r in blobs[:5])
    if rim:
        can += "".join(f'<path d="M{x + dx * k - r * .5 * k:.0f},{y + (dy - r * .85) * k:.0f} q{r * .5 * k:.0f},-{r * .25 * k:.0f} {r * k:.0f},0" fill="none" stroke="{rim}" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
                       for dx, dy, r in blobs[:3])
    return trunk_p + can


def _cypress(x, y, s, c, rim=None):
    d = f'M{x},{y - 420 * s} C{x + 70 * s},{y - 260 * s} {x + 60 * s},{y - 60 * s} {x},{y} C{x - 60 * s},{y - 60 * s} {x - 70 * s},{y - 260 * s} {x},{y - 420 * s} Z'
    out = f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="5"/>'
    if rim:
        out += f'<path d="M{x + 8 * s},{y - 400 * s} C{x + 64 * s},{y - 250 * s} {x + 56 * s},{y - 80 * s} {x + 20 * s},{y - 20 * s}" fill="none" stroke="{rim}" stroke-width="6" opacity=".75"/>'
    return out


def _lilies(pts, c, stem):
    """Small wild flowers: a stem, two leaves and a round five-petal head with a gold centre."""
    out = []
    for i, (x, y, s) in enumerate(pts):
        c = FLOWERS[i % len(FLOWERS)] if c == "multi" else c
        hx, hy = x + 4 * s, y - 86 * s
        pet = "".join(f'<circle cx="{hx + 15 * s * math.cos(math.radians(a)):.0f}" cy="{hy + 15 * s * math.sin(math.radians(a)):.0f}" r="{11 * s:.0f}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                      for a in range(-90, 270, 72))
        out.append(f'<path d="M{x},{y} q-6,-46 {4 * s:.0f},-{86 * s:.0f}" fill="none" stroke="{stem}" stroke-width="5" stroke-linecap="round"/>'
                   f'<path d="M{x - 2},{y - 30 * s:.0f} q-26,-10 -34,-30 q24,4 34,22 Z M{x + 1},{y - 44 * s:.0f} q24,-10 30,-30 q-22,6 -30,22 Z" fill="{stem}"/>'
                   + pet + f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="{8 * s:.0f}" fill="#f2c64a" stroke="{INK}" stroke-width="3"/>')
    return "".join(out)


def _tomb(p, P, x=150, w=560):
    """A rock face with a round doorway; light inside; the stone rolled away to the right."""
    cx = x + w / 2
    g = (f'<radialGradient id="{p}-door"><stop offset="0" stop-color="{P["door"]}" stop-opacity="1"/>'
         f'<stop offset=".6" stop-color="{P["door"]}" stop-opacity=".55"/><stop offset="1" stop-color="{P["door"]}" stop-opacity="0"/></radialGradient>')
    rock = (f'<path d="M{x - 220},1470 C{x - 240},1080 {x - 60},760 {cx},740 C{x + w + 80},740 {x + w + 260},1000 {x + w + 240},1470 Z" fill="{P["rock"]}" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M{x - 120},1300 C{x - 100},1050 {x},900 {x + 120},860" fill="none" stroke="{P["rock2"]}" stroke-width="22" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M{x + w + 140},1380 C{x + w + 150},1160 {x + w + 60},980 {x + w - 40},900" fill="none" stroke="{P["rock2"]}" stroke-width="18" stroke-linecap="round" opacity=".6"/>'
            f'<path d="M{x - 120},820 C{x},760 {x + w},740 {x + w + 100},800" fill="none" stroke="{P["rim"]}" stroke-width="9" stroke-linecap="round" opacity=".7"/>')
    door = (f'<path d="M{cx - 120},1470 L{cx - 120},1180 Q{cx},1060 {cx + 120},1180 L{cx + 120},1470 Z" fill="#2a1e2a" stroke="{INK}" stroke-width="8"/>'
            f'<ellipse cx="{cx}" cy="1300" rx="210" ry="260" fill="url(#{p}-door)" opacity="{P["doorop"]}"/>'
            f'<path d="M{cx - 100},1470 L{cx - 100},1190 Q{cx},1090 {cx + 100},1190 L{cx + 100},1470 Z" fill="{P["door"]}" opacity="{P["doorop"] * .55:.2f}"/>')
    stone = (f'<circle cx="{x + w + 150}" cy="1330" r="160" fill="{P["rock2"]}" stroke="{INK}" stroke-width="9"/>'
             f'<circle cx="{x + w + 150}" cy="1330" r="104" fill="none" stroke="{P["rock"]}" stroke-width="10" opacity=".7"/>'
             f'<path d="M{x + w + 40},1220 q100,-70 210,0" fill="none" stroke="{P["rim"]}" stroke-width="8" stroke-linecap="round" opacity=".75"/>')
    return '<defs>' + g + '</defs>' + rock + door + stone


def garden(p, phase="predawn", tomb=True, card=False):
    """The garden: sky, soft hills, olive trees and cypresses, the tomb, lilies, mist.
    card=True: a deep blue upper sky so white verse text reads (still a sunrise gradient)."""
    P = dict(PH[phase])
    if card:
        P["sky"] = ("#0f3fc0", "#2a86ff", "#8fd8ff", "#fff2a8")
        P["sun"] = (800, 1120, "#fffbe8", "#ffc07a", 560)
    far = '<defs></defs>' + _sky(p, P["sky"], P["sun"])
    if phase == "predawn":
        far += _stars(70, 31, .9)
        # the first teal-gold glow on the horizon, behind the hills
        far += (f'<defs><radialGradient id="{p}-hz"><stop offset="0" stop-color="#ffe0b8" stop-opacity=".55"/><stop offset=".5" stop-color="#a8e0e0" stop-opacity=".25"/>'
                f'<stop offset="1" stop-color="#a8e0e0" stop-opacity="0"/></radialGradient></defs><ellipse cx="780" cy="1120" rx="900" ry="300" fill="url(#{p}-hz)"/>')
    if P["sun"]:
        far += _rays(p, P["sun"][0], P["sun"][1], "#fff3d0", ".16")
    far += _hills(P["hill"][0], 1130, 120, 1) + _mist(p, P["mist"], 1110, .55, 1)
    mid = (_hills(P["hill"][1], 1250, 70, 2)
           + _cypress(80, 1260, .9, P["leaf"], P["rim"]) + _cypress(1010, 1250, 1.0, P["leaf"], P["rim"])
           + _olive(880, 1330, .9, P["leaf"], P["leaf2"], P["trunk"], P["rim"])
           + _mist(p, P["mist"], 1280, .45, 2))
    near = (f'<defs><linearGradient id="{p}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["mist"]}"/><stop offset=".12" stop-color="{P["grass"]}"/>'
            f'<stop offset=".55" stop-color="{P["ground"]}"/><stop offset="1" stop-color="{P["leaf"]}"/></linearGradient>'
            f'<linearGradient id="{p}-pa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["path"]}" stop-opacity="0"/><stop offset=".25" stop-color="{P["path"]}" stop-opacity=".55"/>'
            f'<stop offset="1" stop-color="{P["path"]}" stop-opacity=".35"/></linearGradient></defs>'
            f'<path d="M-600,1450 Q200,1410 700,1460 Q1100,1500 1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-gr)"/>'
            f'<path d="M380,2600 Q470,1900 540,1470 L620,1470 Q700,1900 860,2600 Z" fill="url(#{p}-pa)"/>')
    if tomb:
        near += _tomb(p, P, 60, 420)
    near += ("".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="{P["grass"]}" stroke-width="6" stroke-linecap="round"/>'
                     for x, y in ((40, 1640), (260, 1720), (820, 1600), (1000, 1740), (160, 1900), (900, 1920)))
             + _lilies([(110, 1700, 1.0), (180, 1760, .8), (930, 1680, 1.0), (1010, 1780, .85), (860, 1820, .9), (40, 1860, .9), (300, 1820, .8)], "multi", P["grass"])
             + _mist(p, P["mist"], 1500, .35, 3))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def garden_open(p, phase="predawn"):
    """Same garden without the tomb in the near layer: a clean backdrop for close-ups (no rock shapes behind heads)."""
    return garden(p, phase, tomb=False)


def tomb_inside(p, phase="predawn"):
    """Detail: inside the empty sepulchre, the linen clothes lying and the napkin folded apart (John 20:5-7), light from the door."""
    P = PH[phase]
    lit = {"predawn": "#b8c8f0", "sunrise": "#ffd8b0", "golden": "#fff0c8"}[phase]
    far = (f'<defs><radialGradient id="{p}-in" cx=".5" cy=".3" r=".9"><stop offset="0" stop-color="{lit}"/><stop offset=".5" stop-color="{P["rock2"]}"/>'
           f'<stop offset="1" stop-color="#3a3050"/></radialGradient></defs>'
           f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-in)"/>'
           f'<path d="M-600,1500 L1700,1500 L1700,2600 L-600,2600 Z" fill="{P["rock2"]}"/>'
           f'<path d="M80,1380 L1000,1380 L1040,1520 L40,1520 Z" fill="{P["rock"]}" stroke="{INK}" stroke-width="8"/>')
    linen = (f'<path d="M180,1370 C300,1320 520,1330 760,1350 C800,1360 790,1390 740,1392 C520,1398 300,1400 190,1392 C160,1390 160,1376 180,1370 Z" fill="#f6efe2" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M250,1360 q60,14 120,0 M420,1362 q70,14 140,0 M600,1366 q60,12 110,0" fill="none" stroke="#d8ccb8" stroke-width="5"/>'
             f'<path d="M850,1320 l120,0 l10,52 l-140,0 Z" fill="#f6efe2" stroke="{INK}" stroke-width="6"/>'
             f'<path d="M860,1336 l112,0" stroke="#d8ccb8" stroke-width="5"/>'
             f'<path d="M-600,-600 L300,-600 L700,1380 L80,1380 Z" fill="{lit}" opacity=".22"/>')
    return [("far", .5, far), ("near", 1.0, linen)]


def lily_dawn(p, phase="predawn"):
    """Detail: one lily with dew, close; the light behind it changes with the phase."""
    P = PH[phase]
    far = '<defs></defs>' + _sky(p, P["sky"], (760, 900, P["sun"][2], P["sun"][3]) if P["sun"] else None)
    if not P["sun"]:
        far += _stars(40, 32, .8)
    far += (f'<defs><radialGradient id="{p}-bok"><stop offset="0" stop-color="{P["rim"]}" stop-opacity=".6"/><stop offset="1" stop-color="{P["rim"]}" stop-opacity="0"/></radialGradient></defs>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-bok)"/>' for x, y, r in ((160, 700, 120), (920, 560, 90), (300, 1200, 80), (860, 1300, 140))))
    far += _hills(P["hill"][1], 1500, 60, 3)
    near = (f'<path d="M540,2600 C520,2100 560,1700 540,1360" fill="none" stroke="{P["grass"]}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M540,1900 C420,1820 360,1700 300,1620 C420,1650 500,1760 540,1860 Z" fill="{P["leaf2"]}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M540,2050 C660,1960 740,1860 800,1760 C680,1800 590,1920 540,2010 Z" fill="{P["leaf2"]}" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<path d="M540,1360 C{540 + 150 * math.cos(math.radians(a)):.0f},{1360 + 150 * math.sin(math.radians(a)):.0f} '
                      f'{540 + 260 * math.cos(math.radians(a + 12)):.0f},{1360 + 260 * math.sin(math.radians(a + 12)):.0f} {540 + 300 * math.cos(math.radians(a + 4)):.0f},{1360 + 300 * math.sin(math.radians(a + 4)):.0f} '
                      f'C{540 + 230 * math.cos(math.radians(a - 14)):.0f},{1360 + 230 * math.sin(math.radians(a - 14)):.0f} {540 + 90 * math.cos(math.radians(a - 18)):.0f},{1360 + 90 * math.sin(math.radians(a - 18)):.0f} 540,1360 Z" '
                      f'fill="{P["flower"]}" stroke="{INK}" stroke-width="7"/>' for a in (-150, -90, -30, -120, -60))
            + f'<circle cx="540" cy="1330" r="30" fill="#f2c64a" stroke="{INK}" stroke-width="6"/>'
            + f'<ellipse cx="640" cy="1250" rx="12" ry="16" fill="#ffffff" opacity=".85"/><ellipse cx="452" cy="1180" rx="9" ry="12" fill="#ffffff" opacity=".8"/>'
            + f'<path d="M-600,2300 Q540,2200 1700,2300 L1700,2600 L-600,2600 Z" fill="{P["ground"]}"/>')
    return [("far", .35, far), ("near", 1.0, near)]


def sunrise_hills(p):
    """Wordless: the sun clearing the hills over the garden, a 4-stop rose-gold sky, light rays, mist in the valley."""
    P = PH["sunrise"]
    far = '<defs></defs>' + _sky(p, ("#3f5ae8", "#ff6fa8", "#ff9a3c", "#ffe14a"), (540, 1150, "#fffbe8", "#ffb030")) + _rays(p, 540, 1150, "#fff3d0", ".2")
    far += _hills("#c05ac0", 1220, 140, 1) + _mist(p, "#ffc8e0", 1210, .6, 4)
    mid = (_hills("#e07aa0", 1340, 90, 2) + _cypress(150, 1370, 1.0, "#2a9a4a", "#ffe46a") + _cypress(240, 1380, .75, "#2a9a4a", "#ffe46a")
           + _olive(880, 1420, 1.0, "#2a9a4a", "#6ad84a", "#7a4a3a", "#ffe46a") + _mist(p, "#ffc8e0", 1380, .5, 5))
    near = (f'<path d="M-600,1520 Q300,1480 700,1530 Q1100,1570 1700,1500 L1700,2600 L-600,2600 Z" fill="#4cc84a"/>'
            + _lilies([(120, 1760, 1.0), (920, 1720, 1.1), (1000, 1800, .8), (300, 1840, .9), (760, 1860, .9)], "multi", "#2a9a4a"))
    return [("far", .3, far), ("mid", .6, mid), ("near", 1.0, near)]


def glow_prop(p, o=None):
    """A soft warm-white bloom laid over Jesus (list it after him in `chars`): he reads as light, not paint."""
    o = o or {}
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fffbe8" stop-opacity="{o.get("op", .5)}"/>'
            f'<stop offset=".5" stop-color="#fff0c8" stop-opacity="{o.get("op", .5) * .45:.2f}"/><stop offset="1" stop-color="#ffe0a0" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-300" rx="250" ry="340" fill="url(#{p}-g)" style="mix-blend-mode:screen"/></g></g>')


def halo_back(p, o=None):
    """Back-light behind Jesus (list it BEFORE him in `chars`): a warm-white aura, like the sun behind him."""
    o = o or {}
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fffdf2" stop-opacity="{o.get("op", .95)}"/>'
            f'<stop offset=".35" stop-color="#fff2c8" stop-opacity="{o.get("op", .95) * .6:.2f}"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-330" rx="330" ry="420" fill="url(#{p}-g)"/></g></g>')


def register():
    import palette
    import props
    import scenes
    M = palette.MOODS
    M.setdefault("x31_predawn", dict(top="#141f78", bot="#62e0f0", haze="#7fb8ff", rim="#8ff4ff", tint="#3e3a7e", ink="#2a2440", grade="#c8d0ff", g=0.06))
    M.setdefault("x31_sunrise", dict(top="#3f5ae8", bot="#ffe14a", haze="#ffc8e0", rim="#ffd8a8", tint="#8a4a7a", ink="#3e2430", grade="#ffe0c8", g=0.03))
    M.setdefault("x31_golden", dict(top="#1e9cff", bot="#fff2a8", haze="#d8f4ff", rim="#fff0c0", tint="#9a5a5a", ink="#4a2a1a", grade="#ffffff", g=0.0))
    for ph in ("predawn", "sunrise", "golden"):
        scenes.SCENES.setdefault(f"x31_garden_{ph}", lambda p, ph=ph: garden(p, ph))
        scenes.SCENES.setdefault(f"x31_open_{ph}", lambda p, ph=ph: garden_open(p, ph))
        scenes.SCENES.setdefault(f"x31_tomb_inside_{ph}", lambda p, ph=ph: tomb_inside(p, ph))
        scenes.SCENES.setdefault(f"x31_lily_{ph}", lambda p, ph=ph: lily_dawn(p, ph))
    scenes.SCENES.setdefault("x31_sunrise_hills", sunrise_hills)
    scenes.SCENES.setdefault("x31_garden_card", lambda p: garden(p, "golden", card=True))
    scenes.SCENES.setdefault("x31_open_card", lambda p: garden(p, "golden", tomb=False, card=True))   # close-ups under a verse card
    props.PROPS.setdefault("x31_glow", glow_prop)
    props.PROPS.setdefault("x31_halo", halo_back)
