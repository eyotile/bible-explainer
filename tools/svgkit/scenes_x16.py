"""x16 (Zacharias, Luke 1): the holy place of the temple and Zacharias' house in the hill country.

holy_place        dim gold room: the embroidered veil behind, the golden lampstand on the left, the altar of incense
                  on the right with smoke rising (Luke 1:9-11). Plain veil cloth sits behind close-up heads.
holy_place_glory  the same room flooded with warm light for the angel.
judea_home        a clay house at dusk, lamp in a niche, small window with the hill country (no Bethlehem star).
judea_home_night  the same, deep night: for the silent months and word-by-word verses.
"""


def _altar(x, base, s=1.0, smoke=True):
    import scenes as S
    w, h = 200 * s, 230 * s
    g = (f'<g><rect x="{x - w / 2:.0f}" y="{base - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#e8b23a" stroke="{S.INK}" stroke-width="7"/>'
         f'<rect x="{x - w / 2 - 14:.0f}" y="{base - h - 26:.0f}" width="{w + 28:.0f}" height="30" fill="#f4c430" stroke="{S.INK}" stroke-width="6"/>'
         + "".join(f'<path d="M{x + dx:.0f},{base - h - 26:.0f} l-12,-30 l24,0 Z" fill="#f4c430" stroke="{S.INK}" stroke-width="5"/>'
                   for dx in (-w / 2 - 2, w / 2 + 2))
         + f'<rect x="{x - w / 2 + 24:.0f}" y="{base - h + 40:.0f}" width="{w - 48:.0f}" height="{h - 80:.0f}" fill="none" stroke="#b8841a" stroke-width="6"/>'
         f'<ellipse cx="{x:.0f}" cy="{base - h - 30:.0f}" rx="{w * .32:.0f}" ry="12" fill="#ff9a3a"/>'
         f'<ellipse cx="{x:.0f}" cy="{base - h - 34:.0f}" rx="{w * .18:.0f}" ry="7" fill="#fff1a8"/></g>')
    if smoke:
        g += "".join(f'<path d="M{x + dx:.0f},{base - h - 40:.0f} q{-40 * k},-120 0,-240 q{40 * k},-120 0,-260" fill="none" stroke="#f6ead8" '
                     f'stroke-width="{18 - 4 * i}" stroke-linecap="round" opacity="{.42 - .1 * i:.2f}"/>'
                     for i, (dx, k) in enumerate(((0, 1), (-24, -1), (26, 1.4))))
    return g


def _lampstand(x, base):
    import scenes as S
    arms = "".join(f'<path d="M{x},{base - 300} Q{x + d},{base - 300} {x + d},{base - 300 - abs(d) * 1.1:.0f}" fill="none" stroke="#e8b23a" stroke-width="16" stroke-linecap="round"/>'
                   for d in (-150, -100, -50, 50, 100, 150))
    flames = "".join(f'<path d="M{x + d},{base - 330 - abs(d) * 1.1:.0f} q-12,-26 0,-50 q12,24 0,50 Z" fill="#ffcf5a" stroke="{S.INK}" stroke-width="3"/>'
                     for d in (-150, -100, -50, 0, 50, 100, 150))
    return (f'<g><rect x="{x - 9}" y="{base - 640}" width="18" height="600" fill="#e8b23a" stroke="{S.INK}" stroke-width="6"/>' + arms
            + f'<path d="M{x - 90},{base} L{x - 30},{base - 60} L{x + 30},{base - 60} L{x + 90},{base} Z" fill="#e8b23a" stroke="{S.INK}" stroke-width="6"/>'
            + flames + '</g>')


def holy_place(p, glory=False):
    import scenes as S
    wall, floor = ("#7a5236", "#9a6a42") if not glory else ("#c79a5e", "#d8b07a")
    far = (S._defs(p) + f'<rect x="-600" y="-600" width="2280" height="3120" fill="{wall}"/>'
           # panelled walls (cedar overlaid with gold)
           + "".join(f'<rect x="{x}" y="140" width="220" height="1240" fill="none" stroke="#c99a3a" stroke-width="8" opacity=".55"/>' for x in (-560, -300, 1100, 1360))
           # the veil: blue, purple and scarlet, hung across the back (Exodus 26:31)
           + '<rect x="40" y="80" width="1000" height="1340" fill="#3a4a8a" stroke="#2a1a10" stroke-width="8"/>'
           + "".join(f'<path d="M{x},80 L{x},1420" stroke="{c}" stroke-width="22" opacity=".55"/>'
                     for x, c in ((120, "#6a3a7a"), (300, "#9a2a2a"), (480, "#6a3a7a"), (660, "#6a3a7a"), (840, "#9a2a2a"), (980, "#6a3a7a")))
           + '<rect x="20" y="50" width="1040" height="50" fill="#e0b04a" stroke="#2a1a10" stroke-width="7"/>'
           + (f'<circle cx="540" cy="620" r="700" fill="url(#{p}-sun)" opacity=".85"/>' if glory else f'<circle cx="540" cy="760" r="520" fill="url(#{p}-bok)" opacity=".35"/>'))
    near = (f'<path d="M-600,1430 L1700,1430 L1700,2600 L-600,2600 Z" fill="{floor}"/>'
            + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="#7a5236" stroke-width="6" opacity=".5"/>' for y in (1520, 1650, 1820, 2040))
            + _lampstand(170, 1500) + f'<circle cx="170" cy="980" r="300" fill="url(#{p}-bok)"/>'
            + _altar(930, 1560, 1.0) + f'<circle cx="930" cy="1270" r="240" fill="url(#{p}-bok)" opacity=".8"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def judea_home(p, night=False):
    import scenes as S
    wall = "#c98a5a" if not night else "#6a4a4a"
    sky = ("#f6a86b", "#ffd9a0") if not night else ("#141a3a", "#2a3060")
    far = (S._defs(p) + f'<rect x="-600" y="-600" width="2280" height="3120" fill="{wall}"/>'
           + "".join(f'<path d="M-600,{y} Q540,{y - 20} 1700,{y}" fill="none" stroke="{S._dark(wall)}" stroke-width="10" opacity=".5"/>' for y in range(200, 1400, 180))
           # window to the hill country (left, away from close-up heads)
           + f'<defs><linearGradient id="{p}-win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
           + f'<rect x="40" y="340" width="300" height="340" rx="150" fill="url(#{p}-win)" stroke="#4a2c1a" stroke-width="10"/>'
           + (S._stars(8, 400, 560, 5).replace('cx="', 'cx="1') if night else "")
           + f'<path d="M50,640 Q140,560 220,610 Q280,570 330,620 L330,680 L50,680 Z" fill="{"#8a6a4a" if not night else "#2a2a4a"}"/>'
           # lamp in a niche (right)
           + '<rect x="840" y="560" width="180" height="200" rx="90" fill="#8a5a3a" stroke="#4a2c1a" stroke-width="8"/>'
           + '<g transform="translate(930,700)"><path d="M-40,0 Q0,40 40,0 Z" fill="#c0703a" stroke="#4a2c1a" stroke-width="5"/><path d="M28,-4 Q34,-36 24,-46 Q16,-28 22,-6 Z" fill="#ffcf5a"/></g>'
           + f'<circle cx="930" cy="660" r="{300 if night else 240}" fill="url(#{p}-bok)"/>')
    near = (f'<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="{"#a8744a" if not night else "#5a3e30"}"/>'
            f'<ellipse cx="540" cy="1690" rx="520" ry="110" fill="{"#8a3a2a" if not night else "#4a2a2a"}" stroke="#4a2c1a" stroke-width="7" opacity=".85"/>'
            '<ellipse cx="540" cy="1690" rx="420" ry="74" fill="none" stroke="#e0b04a" stroke-width="8" opacity=".6"/>')
    return [("far", .4, far), ("near", 1.0, near)]


def tablet(p, o=None):
    """A wooden writing table (Luke 1:63) with a wax face, base at y=0, 760 x 540. Write on it with a `words` fx."""
    import scenes as S
    return (f'<g id="{p}"><g id="{p}-up"><rect x="-380" y="-540" width="760" height="540" rx="26" fill="#9a6a3c" stroke="{S.INK}" stroke-width="10"/>'
            f'<rect x="-330" y="-490" width="660" height="440" rx="12" fill="#e8c98a" stroke="#6e4724" stroke-width="8"/>'
            '<path d="M-300,-470 L300,-470" stroke="#f6e2b0" stroke-width="8" opacity=".7"/>'
            f'<path d="M260,-20 L420,-300" stroke="#6e4724" stroke-width="16" stroke-linecap="round"/></g></g>')


def register():
    import props
    props.PROPS.setdefault("tablet", tablet)
    import scenes
    scenes.SCENES.setdefault("holy_place", holy_place)
    scenes.SCENES.setdefault("holy_place_glory", lambda p: holy_place(p, True))
    scenes.SCENES.setdefault("judea_home", judea_home)
    scenes.SCENES.setdefault("judea_home_night", lambda p: judea_home(p, True))
