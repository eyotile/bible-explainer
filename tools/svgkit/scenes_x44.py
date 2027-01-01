"""x44 "Too Busy" (CT2 flow, Matt 11:28): one day of "not now" (bed, front door, desk, couch), a montage, a collapse, rest.
Code-drawn (no paid art). House style: flat colours, warm dark-brown ink, bright palette. The bedroom is x48_room_* (bed
edge for kai_sit / jesus_sit_bed), the night floor is x48_room_night, the card x48_card.
Scenes:
  x44_street       bright morning street: Kai's house front with a blue front door (left, door centre x 250, sill y 1520),
                   a bus-stop sign and a low grey stone planter ledge on the right (ledge top y 1542, x 560-1500: jesus_sit
                   sits on it with feet 1700 at scale 1, its own painted stones match), sidewalk from y 1520.
  x44_street_dusk  the same street at 18:20, orange sky, lit windows, street lamp on
  x44_study_930    x45_study with the wall clock reading 9:30 (clock at 640,640)
  x44_study_1245   the same, 12:45
  x44_living       x45_dine (evening, pendant lamp lit) used as the living room; the couch is a prop
Props (origin at the floor line y=0, centred on x=0):
  x44_couch        a teal couch seen from the front (seat top at -o.seat, default 200; width o.w 760)
  x44_chair        an office-chair back (drawn behind a kai_sit at the desk): back top at -o.top (default 470)
Loads automatically via explainer.register()."""
import math

import scenes_x45 as X45
import scenes_x48 as X48

INK = "#3a2418"


def _light(*a, **k):
    import scenes
    return scenes.light(*a, **k)


def _grad(p, gid, stops, y0=-600, y1=1500):
    return X48._grad(p, gid, stops, y0, y1)


def _clock(cx, cy, r, hh, mm):
    """An analog wall clock face (shapes only, no text) reading hh:mm."""
    ma = mm / 60 * 2 * math.pi
    ha = ((hh % 12) + mm / 60) / 12 * 2 * math.pi
    out = (f'<circle cx="{cx}" cy="{cy}" r="{r + 4}" fill="#cfe4f6"/>'
           f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fffaf0" stroke="{INK}" stroke-width="9"/>'
           + "".join(f'<circle cx="{cx + (r - 20) * math.sin(a * .5236):.0f}" cy="{cy - (r - 20) * math.cos(a * .5236):.0f}" r="6" fill="{INK}"/>' for a in range(12))
           + f'<path d="M{cx},{cy} L{cx + (r - 34) * math.sin(ha):.0f},{cy - (r - 34) * math.cos(ha):.0f}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
           f'<path d="M{cx},{cy} L{cx + (r - 18) * math.sin(ma):.0f},{cy - (r - 18) * math.cos(ma):.0f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
           f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>')
    return out


def study(p, hh, mm):
    layers = X45.study(p)
    name, d, far = layers[0]
    return [(name, d, far + _clock(640, 640, 90, hh, mm))] + layers[1:]


def street(p, dusk=False):
    if dusk:
        sky = _grad(p, "sky", [(0, "#5a4ea8"), (.55, "#e6829a"), (1, "#ffc27a")], -600, 1400)
        sun = '<circle cx="820" cy="1180" r="170" fill="#ffe0a0" opacity=".8"/>'
        bld, win_on = "#8a5a7a", "#ffd98a"
    else:
        sky = _grad(p, "sky", [(0, "#2f8fe6"), (.6, "#86c6f2"), (1, "#fff0c8")], -600, 1400)
        sun = '<circle cx="880" cy="300" r="150" fill="#fff6d0" opacity=".7"/><circle cx="880" cy="300" r="80" fill="#fffbe8"/>'
        bld, win_on = "#b8c8e0", "#e8f2fc"
    far = f'<defs>{sky}</defs><rect x="-800" y="-800" width="2680" height="2400" fill="url(#{p}-sky)"/>' + sun
    if not dusk:
        far += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .34:.0f}" fill="#ffffff" opacity=".92"/>'
                       f'<ellipse cx="{x - rx * .4:.0f}" cy="{y - rx * .18:.0f}" rx="{rx * .5:.0f}" ry="{rx * .3:.0f}" fill="#ffffff" opacity=".92"/>'
                       for x, y, rx in ((160, 260, 190), (620, 180, 160), (1100, 420, 170)))
    for i, (x, y, w) in enumerate(((-300, 820, 260), (-20, 700, 230), (240, 900, 200), (470, 640, 240), (740, 780, 220), (990, 680, 280))):
        far += f'<rect x="{x}" y="{y}" width="{w}" height="{1500 - y}" fill="{bld}" stroke="{INK}" stroke-width="4" opacity=".9"/>'
        far += "".join(f'<rect x="{x + 22 + c * 46}" y="{y + 34 + r * 74}" width="24" height="38" rx="3" fill="{win_on if (c * 5 + r * 3 + i) % 4 else bld}" opacity=".9"/>'
                       for c in range(int((w - 30) // 46)) for r in range(int((1440 - y) // 74)))
    # mid: Kai's house front (left) + street trees
    wall = "#f0b890" if not dusk else "#c88a7a"
    door = "#3f7fd0" if not dusk else "#35609e"
    mid = (f'<rect x="-700" y="860" width="1240" height="660" fill="{wall}" stroke="{INK}" stroke-width="7"/>'
           f'<path d="M-720,870 L560,870 L520,800 L-680,800 Z" fill="#c4643a" stroke="{INK}" stroke-width="7"/>'
           # window left of the door
           f'<rect x="-240" y="1010" width="240" height="220" rx="8" fill="{"#bfe2fa" if not dusk else "#ffd98a"}" stroke="{INK}" stroke-width="7"/>'
           f'<path d="M-120,1010 L-120,1230 M-240,1120 L0,1120" stroke="#fffaf0" stroke-width="10"/>'
           f'<rect x="-256" y="1226" width="272" height="20" rx="5" fill="#fffaf0" stroke="{INK}" stroke-width="5"/>'
           # front door with frame, step, lamp
           f'<rect x="126" y="1040" width="248" height="480" fill="#fffaf0" stroke="{INK}" stroke-width="7"/>'
           f'<rect x="146" y="1062" width="208" height="458" rx="6" fill="{door}" stroke="{INK}" stroke-width="7"/>'
           f'<rect x="172" y="1094" width="156" height="150" rx="6" fill="none" stroke="#2a5aa0" stroke-width="6"/>'
           f'<rect x="172" y="1290" width="156" height="190" rx="6" fill="none" stroke="#2a5aa0" stroke-width="6"/>'
           f'<circle cx="324" cy="1286" r="11" fill="#ffcf5a" stroke="{INK}" stroke-width="4"/>'
           f'<rect x="96" y="1512" width="308" height="26" rx="6" fill="#d8d0c4" stroke="{INK}" stroke-width="5"/>'
           f'<rect x="410" y="1060" width="40" height="56" rx="8" fill="#3a3f4a"/><rect x="416" y="1070" width="28" height="36" rx="6" fill="#ffe7a8"/>'
           # a street tree on the right, behind the ledge
           f'<rect x="1040" y="1060" width="34" height="470" fill="#8a5a36" stroke="{INK}" stroke-width="5"/>'
           f'<circle cx="1057" cy="1000" r="170" fill="{"#5fb35a" if not dusk else "#5a8a5a"}" stroke="{INK}" stroke-width="6"/>'
           f'<circle cx="980" cy="940" r="90" fill="{"#6cc060" if not dusk else "#6a9a62"}"/>')
    if dusk:
        mid += _light(430, 1088, 90, "#ffe2a0")
    # near: sidewalk, kerb, bus-stop sign, the stone planter ledge (right)
    near = (f'<rect x="-700" y="1520" width="2480" height="1200" fill="{"#d8d2ca" if not dusk else "#b8a8b0"}"/>'
            + "".join(f'<path d="M{x},1520 L{x - 160},2700" stroke="{"#c4beb6" if not dusk else "#a0909a"}" stroke-width="5"/>' for x in range(-300, 1700, 240))
            + f'<path d="M-700,1520 L1780,1520" stroke="{INK}" stroke-width="5"/>'
            # bus stop sign
            f'<g transform="translate(1320,1560)"><rect x="-9" y="-720" width="18" height="720" fill="#3a3f4a"/>'
            f'<circle cx="0" cy="-740" r="58" fill="#3fa7f0" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-30" y="-770" width="60" height="50" rx="10" fill="#fffaf0"/><rect x="-24" y="-764" width="48" height="20" rx="4" fill="#3fa7f0"/>'
            f'<circle cx="-16" cy="-716" r="7" fill="#fffaf0"/><circle cx="16" cy="-716" r="7" fill="#fffaf0"/></g>'
            # low stone planter ledge: two rows of light-grey blocks, top at y 1542, with a hedge behind
            + "".join(f'<circle cx="{x}" cy="{1530 - (x * 7 % 30)}" r="{56 + (x * 3 % 20)}" fill="#5aa852" stroke="{INK}" stroke-width="5"/>' for x in range(600, 1560, 90))
            + "".join(f'<rect x="{x}" y="1542" width="170" height="80" rx="14" fill="#c8c6c0" stroke="{INK}" stroke-width="6"/>' for x in range(560, 1560, 172))
            + "".join(f'<rect x="{x}" y="1620" width="170" height="80" rx="14" fill="#b4b2ac" stroke="{INK}" stroke-width="6"/>' for x in range(474, 1560, 172))
            + f'<rect x="-700" y="1700" width="2480" height="20" fill="{INK}" opacity=".12"/>')
    if dusk:
        near += ('<g transform="translate(-40,1720)"><rect x="-12" y="-880" width="24" height="880" fill="#2a2e44"/>'
                 '<path d="M-34,-880 L34,-880 L22,-960 L-22,-960 Z" fill="#2a2e44"/><rect x="-26" y="-946" width="52" height="60" rx="8" fill="#ffe7a8"/></g>'
                 + _light(-40, 800, 170, "#ffe2a0"))
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def couch(p, o):
    w, s = float(o.get("w", 760)), float(o.get("seat", 200))
    hw = w / 2
    c, c2, c3 = "#3fa3a0", "#338a88", "#58bcb8"
    cush = "".join(f'<rect x="{-hw + 70 + k * (w - 140) / 2:.0f}" y="{-s - 300}" width="{(w - 140) / 2 - 8:.0f}" height="290" rx="40" fill="{c3}" stroke="{INK}" stroke-width="6"/>' for k in range(2))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="6" rx="{hw + 30}" ry="18" fill="#5a3a20" opacity=".22"/>'
            f'<rect x="{-hw + 20}" y="{-s - 340}" width="{w - 40}" height="{340}" rx="50" fill="{c}" stroke="{INK}" stroke-width="7"/>'
            + cush +
            f'<rect x="{-hw + 50}" y="{-s - 20}" width="{w - 100}" height="90" rx="24" fill="{c3}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M0,{-s - 16} L0,{-s + 66}" stroke="{c2}" stroke-width="6"/>'
            f'<rect x="{-hw + 40}" y="{-s + 60}" width="{w - 80}" height="{s - 90}" rx="16" fill="{c2}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{-hw - 10}" y="{-s - 120}" width="90" height="{s + 90}" rx="36" fill="{c}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{hw - 80}" y="{-s - 120}" width="90" height="{s + 90}" rx="36" fill="{c}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{-hw + 20}" y="-34" width="26" height="34" rx="6" fill="#7a4a2a"/><rect x="{hw - 46}" y="-34" width="26" height="34" rx="6" fill="#7a4a2a"/>'
            '</g></g>')


def chair(p, o):
    top = float(o.get("top", 470))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="-150" y="{-top}" width="300" height="300" rx="60" fill="#4a4f66" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-120" y="{-top + 28}" width="240" height="240" rx="46" fill="#5a607a"/>'
            '</g></g>')


def register():
    import palette
    import props
    import scenes
    scenes.SCENES.setdefault("x44_street", lambda p: street(p))
    scenes.SCENES.setdefault("x44_street_dusk", lambda p: street(p, dusk=True))
    scenes.SCENES.setdefault("x44_study_930", lambda p: study(p, 9, 30))
    scenes.SCENES.setdefault("x44_study_1245", lambda p: study(p, 12, 45))
    scenes.SCENES.setdefault("x44_living", X45.dine)
    for k, f in (("x44_couch", couch), ("x44_chair", chair)):
        props.PROPS.setdefault(k, f)
    palette.MOODS.setdefault("x44_dusk", dict(top="#6a64c8", bot="#ffc880", haze="#f0c0c0", rim="#ffd0a0", tint="#5b3f8f",
                                              ink="#3e2416", grade="#ffd8b8", g=0.05))
