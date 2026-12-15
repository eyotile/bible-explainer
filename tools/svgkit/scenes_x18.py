"""Scenes for x18 "The Night They Ran" (Matthew 2:13-23). Loaded automatically by explainer.register()."""


def _sky(p, top, bot):
    """Like scenes._sky but ignores the shot mood, so a shot can set `mood:` for character light and keep this sky."""
    return (f'<linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
            f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-sky)"/>')


def desert_moon(p):
    """The road to Egypt by night: a big full moon, stars, low flat ridges (no peaks), a pale winding road."""
    import scenes as S
    far = (S._defs(p) + _sky(p, "#121a40", "#34407a") + S._stars(90, -300, 1050, 7)
           + '<circle cx="780" cy="380" r="230" fill="#dfe8ff" opacity=".12"/><circle cx="780" cy="380" r="150" fill="#dfe8ff" opacity=".18"/>'
           + f'<circle cx="780" cy="380" r="96" fill="#fbf6e2" stroke="{S.INK}" stroke-width="5"/>'
           + '<circle cx="752" cy="356" r="16" fill="#e6dfc4"/><circle cx="806" cy="410" r="11" fill="#e6dfc4"/><circle cx="800" cy="348" r="8" fill="#e6dfc4"/>'
           + S._hills("#2c3462", 1200, 50))
    mid = (S._hills("#46507e", 1340, 40, 1)
           + "".join(f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 L0,-90" stroke="#1c2142" stroke-width="12"/>'
                     f'<ellipse cx="0" cy="-100" rx="80" ry="22" fill="#1c2142"/><ellipse cx="-30" cy="-82" rx="40" ry="12" fill="#1c2142"/></g>'
                     for x, y, s in ((90, 1330, 1.0), (1010, 1320, .8))))
    near = ('<path d="M-600,1450 Q200,1420 700,1460 Q1100,1500 1700,1450 L1700,2600 L-600,2600 Z" fill="#5a628e"/>'
            '<path d="M380,1450 Q520,1600 420,1800 Q300,2050 560,2600 L900,2600 Q620,2050 720,1800 Q800,1600 620,1450 Z" fill="#8a8fb4" opacity=".55"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .45:.0f}" fill="#3e4572" stroke="{S.INK}" stroke-width="5"/>' for x, y, r in ((60, 1700, 46), (980, 1660, 38), (180, 2050, 30))))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def _palm(x, y, s=1.0, c="#3a5a3a", trunk="#7a5a3a"):
    import scenes as S
    fr = "".join(f'<path d="M0,-300 Q{dx * .5:.0f},{-330 + dy * .3:.0f} {dx},{-300 + dy}" fill="none" stroke="{c}" stroke-width="26" stroke-linecap="round"/>'
                 for dx, dy in ((-150, 40), (-110, 90), (150, 40), (110, 90), (-60, -40), (70, -30)))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-10,0 Q-24,-150 0,-300 L14,-300 Q-4,-150 14,0 Z" fill="{trunk}" stroke="{S.INK}" stroke-width="5"/>'
            + fr + '</g>')


def egypt_dawn(p):
    """Egypt at sunrise: pink-gold sky, low sun, two small far pyramids, the Nile shining, palms and flat-roofed houses."""
    import scenes as S
    far = (S._defs(p) + _sky(p, "#8fa8e8", "#ffc9a0")
           + f'<circle cx="300" cy="1060" r="340" fill="url(#{p}-sun)"/><circle cx="300" cy="1060" r="90" fill="#fff3d6"/>'
           + "".join(f'<path d="M{x - w},1150 L{x},{1150 - h} L{x + w},1150 Z" fill="#d9a070" stroke="{S.INK}" stroke-width="5"/>'
                     f'<path d="M{x},{1150 - h} L{x + w},1150 L{x + w * .2:.0f},1150 Z" fill="#b98060"/>' for x, w, h in ((760, 120, 120), (940, 80, 80)))
           + S._hills("#e8b088", 1160, 20))
    mid = ('<rect x="-600" y="1160" width="2280" height="110" fill="#6fa8d0"/>'
           + "".join(f'<path d="M{x},{y} l60,0" stroke="#ffe8b0" stroke-width="7" stroke-linecap="round" opacity=".9"/>' for x, y in ((160, 1190), (300, 1215), (440, 1185), (240, 1245), (560, 1230)))
           + '<path d="M-600,1270 Q540,1250 1700,1270 L1700,1400 L-600,1400 Z" fill="#8fae6a"/>'
           + "".join(S._house(x, y, w, h, "#e0b888", lit=False) for x, y, w, h in ((-80, 1180, 200, 160), (700, 1170, 220, 170), (900, 1200, 180, 140)))
           + _palm(140, 1300, .9) + _palm(620, 1290, 1.0) + _palm(1040, 1310, .8))
    near = ('<path d="M-600,1440 Q300,1410 700,1450 Q1100,1490 1700,1440 L1700,2600 L-600,2600 Z" fill="#e8c08a"/>'
            + "".join(f'<path d="M{x},{y} q30,-16 60,0" fill="none" stroke="#d8a870" stroke-width="6" stroke-linecap="round"/>' for x, y in ((80, 1650), (500, 1760), (880, 1640))))
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def egypt_room(p):
    """A small rented room in Egypt at dawn: clay walls, an arched window with palms and pink sky, a soft light shaft."""
    import scenes as S
    far = (S._defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#d8a878"/>'
           + "".join(f'<path d="M-600,{y} Q540,{y - 16} 1700,{y}" fill="none" stroke="#c89868" stroke-width="10" opacity=".6"/>' for y in range(200, 1400, 180))
           + '<linearGradient id="%s-win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8b8f0"/><stop offset="1" stop-color="#ffd0a8"/></linearGradient>' % p
           + f'<rect x="700" y="260" width="300" height="420" rx="150" fill="url(#{p}-win)" stroke="#5a3a24" stroke-width="12"/>'
           + f'<g clip-path="none">{_palm(800, 690, .55, "#4a6a4a")}</g>'
           + '<path d="M700,680 L1000,680 L1000,700 L700,700 Z" fill="#a8744a" stroke="#5a3a24" stroke-width="6"/>'
           + '<path d="M720,690 L980,690 L620,1500 L-60,1500 Z" fill="#fff2c8" opacity=".18"/>'
           + f'<circle cx="850" cy="470" r="300" fill="url(#{p}-bok)" opacity=".7"/>'
           + '<rect x="60" y="560" width="200" height="60" rx="8" fill="#a8744a" stroke="#5a3a24" stroke-width="6"/>'
           + '<path d="M100,560 Q110,500 140,500 Q170,500 180,560 Z" fill="#c0703a" stroke="#5a3a24" stroke-width="5"/>')
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#b8865a"/>'
            '<rect x="80" y="1560" width="920" height="200" rx="20" fill="#e0c070" stroke="#5a3a24" stroke-width="6" opacity=".9"/>'
            + "".join(f'<path d="M{x},1570 L{x},1750" stroke="#c8a050" stroke-width="5"/>' for x in range(120, 1000, 40)))
    return [("far", .4, far), ("near", 1.0, near)]


def bethlehem_mourning(p):
    """Bethlehem the night after: no moon, cold blue, the houses dark but for a few small candle windows. No people."""
    import scenes as S
    far = (S._defs(p) + _sky(p, "#0e1430", "#262c52") + S._stars(30, -300, 800, 11) + S._hills("#232848", 1150, 110))
    mid = ("".join(S._house(x, y, w, h, "#5a5468", lit=(i in (1, 3))) for i, (x, y, w, h) in enumerate([(-120, 1060, 220, 200), (140, 1000, 180, 260), (380, 1050, 240, 210), (680, 1010, 200, 250), (930, 1070, 220, 190)]))
           + f'<circle cx="190" cy="1040" r="80" fill="url(#{p}-bok)" opacity=".5"/><circle cx="730" cy="1050" r="80" fill="url(#{p}-bok)" opacity=".5"/>'
           + S._hills("#2e3256", 1300, 30, 1))
    near = ('<path d="M-600,1460 Q100,1430 600,1470 Q1100,1500 1700,1450 L1700,2600 L-600,2600 Z" fill="#3a3850"/>'
            + "".join(S._house(x, y, w, h, "#5e5670", lit=False) for x, y, w, h in [(-300, 1240, 260, 260), (980, 1220, 280, 280)])
            + '<g transform="translate(540,1560)"><rect x="-14" y="-60" width="28" height="60" rx="4" fill="#efe6d0" stroke="#231d3e" stroke-width="4"/>'
            '<path d="M0,-66 Q10,-84 0,-100 Q-10,-84 0,-66 Z" fill="#ffcf5a"/></g>'
            + f'<circle cx="540" cy="1480" r="160" fill="url(#{p}-bok)" opacity=".55"/>')
    return [("far", .35, far), ("mid", .65, mid), ("near", 1.0, near)]


def palace_night(p):
    """Herod's palace at night with no throne behind the king (a throne behind a close-up head reads as a hat)."""
    import scenes as S
    far = (S._defs(p) + '<rect x="-600" y="-600" width="2280" height="3120" fill="#2e1a3e"/>'
           + "".join(f'<path d="M{x},-100 Q{x + 60},700 {x},1500" fill="none" stroke="#4a2a5a" stroke-width="70" opacity=".8"/>' for x in range(-400, 1600, 260))
           + "".join(f'<rect x="{x}" y="200" width="90" height="1300" fill="#b08a3a" stroke="{S.INK}" stroke-width="7"/><rect x="{x - 20}" y="170" width="130" height="50" fill="#c9a030" stroke="{S.INK}" stroke-width="6"/>' for x in (40, 950))
           + f'<circle cx="130" cy="700" r="220" fill="url(#{p}-bok)" opacity=".5"/>'
           + '<g transform="translate(130,640)"><rect x="-8" y="0" width="16" height="80" fill="#4a2c1a"/><path d="M-30,0 Q0,-40 30,0 Z" fill="#c9a030" stroke="#4a2c1a" stroke-width="5"/><path d="M0,-30 Q12,-56 0,-78 Q-12,-56 0,-30 Z" fill="#ffcf5a"/></g>')
    near = ('<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="#5a4a78"/>'
            + "".join(f'<path d="M{x},1440 L{x * 1.6 - 324:.0f},2600" stroke="#4a3a68" stroke-width="5"/>' for x in range(-300, 1500, 150)))
    return [("far", .4, far), ("near", 1.0, near)]


def register():
    import scenes
    scenes.SCENES.setdefault("desert_moon", desert_moon)
    scenes.SCENES.setdefault("egypt_dawn", egypt_dawn)
    scenes.SCENES.setdefault("egypt_room", egypt_room)
    scenes.SCENES.setdefault("bethlehem_mourning", bethlehem_mourning)
    scenes.SCENES.setdefault("palace_night", palace_night)
