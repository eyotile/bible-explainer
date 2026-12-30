"""x43 "Two Doors": a bright open hall, a glossy gold door, a small plain wooden door, a garden path. Code-drawn (no paid art).

House style: blue sky with clouds and green hills seen through tall white arches, a warm cream-and-sand marble floor.
Scenes:
  x43_hall      the hall: three tall arches onto sky and hills, cream walls, gold trim, marble floor in perspective
  x43_hall_cu   close-up backdrop: soft sky and hills, blurred arch edges only at the frame edges (nothing behind heads)
  x43_hall_dim  the hall a little cooler (the breath beat: the gold door's glow falters)
  x43_garden    the reveal: a bright garden path winding into green hills under a big sky (flowers via scatter)
Props (origin at the floor line, y=0; wrapped <g id=p><g id=p-up>):
  x43_gold      the glossy gold door in an ornate frame, centred on x=0 (anchors: handle). o.w, o.h
  x43_crack     a jagged hairline crack with darkness inside; drawn from x=0 to the right, grows with `swing to=` > 1
  x43_pframe    the plain door's frame with bright light inside (seen when the leaf swings open), centred on x=0
  x43_pleaf     the plain wooden leaf, hinged at x=0 and drawn to the LEFT (-w..0): `swing` opens it toward the hinge
Loads automatically via explainer.register()."""
import math
import random

INK = "#3e2416"
SKY = ("#2f8fe6", "#7cc4f2", "#d8f0fa", "#fff0c8")


def _sky(p, sky=SKY, sun=(820, 300)):
    a, b, c, d = sky
    sx, sy = sun
    return (f'<defs><linearGradient id="{p}-gsky" gradientUnits="userSpaceOnUse" x1="0" y1="-600" x2="0" y2="1400">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".4" stop-color="{b}"/><stop offset=".78" stop-color="{c}"/>'
            f'<stop offset="1" stop-color="{d}"/></linearGradient>'
            f'<radialGradient id="{p}-gsun"><stop offset="0" stop-color="#fffdf0" stop-opacity="1"/>'
            f'<stop offset=".35" stop-color="#fff2c0" stop-opacity=".55"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient></defs>'
            f'<rect x="-700" y="-600" width="2480" height="3120" fill="url(#{p}-gsky)"/>'
            f'<circle cx="{sx}" cy="{sy}" r="520" fill="url(#{p}-gsun)"/><circle cx="{sx}" cy="{sy}" r="70" fill="#fffef4"/>')


def _clouds(spec, c="#ffffff"):
    out = ""
    for x, y, r in spec:
        out += (f'<g opacity=".92"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .34:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x - r * .35:.0f}" cy="{y - r * .16:.0f}" rx="{r * .45:.0f}" ry="{r * .3:.0f}" fill="{c}"/>'
                f'<ellipse cx="{x + r * .25:.0f}" cy="{y - r * .24:.0f}" rx="{r * .4:.0f}" ry="{r * .32:.0f}" fill="{c}"/></g>')
    return out


def _hills(y0=1100, h1="#7cc46a", h2="#5aa85a"):
    return (f'<path d="M-700,{y0 + 40} Q-200,{y0 - 140} 200,{y0 - 30} Q560,{y0 - 170} 900,{y0 - 50} Q1300,{y0 - 150} 1780,{y0 - 20} L1780,1700 L-700,1700 Z" fill="{h2}" opacity=".8"/>'
            f'<path d="M-700,{y0 + 100} Q-100,{y0 - 30} 300,{y0 + 40} Q700,{y0 - 70} 1100,{y0 + 30} Q1400,{y0 - 20} 1780,{y0 + 60} L1780,1700 L-700,1700 Z" fill="{h1}"/>')


def _arches(wall="#fff2dc", wall2="#f2dcb8", trim="#f2c040", x0=-700, x1=1780, y_top=300, y_bot=1420):
    """A cream wall pierced by tall round-topped arches (sky shows through). Drawn as wall pieces between the openings."""
    openings = [(-420, 300), (120, 300), (660, 300), (1200, 300)]          # (left x, width)
    spring = 700                                                            # where the arch curve starts
    d = f"M{x0},{y_top - 200} L{x1},{y_top - 200} L{x1},{y_bot} L{x0},{y_bot} Z"
    for x, w in openings:   # holes (evenodd)
        d += (f" M{x},{y_bot} L{x},{spring} A{w / 2},{w / 2} 0 0 1 {x + w},{spring} L{x + w},{y_bot} Z")
    out = f'<path d="{d}" fill="{wall}" fill-rule="evenodd" stroke="{INK}" stroke-width="7"/>'
    for x, w in openings:
        out += (f'<path d="M{x - 18},{y_bot} L{x - 18},{spring} A{w / 2 + 18},{w / 2 + 18} 0 0 1 {x + w + 18},{spring} L{x + w + 18},{y_bot}" '
                f'fill="none" stroke="{trim}" stroke-width="16"/>'
                f'<rect x="{x - 34}" y="{y_bot - 60}" width="{w + 68}" height="60" fill="{wall2}" stroke="{INK}" stroke-width="5"/>')
    # pilasters' soft shading between the arches + a gold cornice
    out += f'<rect x="{x0}" y="{y_top - 120}" width="{x1 - x0}" height="40" fill="{trim}" stroke="{INK}" stroke-width="5"/>'
    for x, w in openings[:-1]:
        out += f'<rect x="{x + w + 60}" y="{y_top - 80}" width="120" height="{y_bot - y_top + 20}" fill="{wall2}" opacity=".55"/>'
    return out


def _floor(p, y0=1420, c1="#f6dcb0", c2="#e9c48c", joint="#d6aa74", pools=((540, 1700, 700, 170),)):
    out = (f'<defs><linearGradient id="{p}-gfl" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="2500">'
           f'<stop offset="0" stop-color="{c2}"/><stop offset=".35" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
           f'<radialGradient id="{p}-gpool"><stop offset="0" stop-color="#fff6d8" stop-opacity=".5"/>'
           f'<stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient></defs>'
           f'<rect x="-700" y="{y0}" width="2480" height="1300" fill="url(#{p}-gfl)"/>')
    y, h, k = y0, 40, 0
    while y < 2600:   # checkered marble rows in perspective
        out += f'<path d="M-700,{y:.0f} L1780,{y:.0f}" stroke="{joint}" stroke-width="{3 + h / 40:.1f}" opacity=".55"/>'
        n = 9
        for i in range(-3, n + 4):
            xa = 540 + (i + (k % 2) * .5 - n / 2) * (150 + (y - y0) * .55)
            out += f'<path d="M{xa:.0f},{y:.0f} L{xa:.0f},{y + h:.0f}" stroke="{joint}" stroke-width="{2.5 + h / 50:.1f}" opacity=".45"/>'
        y += h
        h *= 1.32
        k += 1
    for x, yy, rx, ry in pools:
        out += f'<ellipse cx="{x}" cy="{yy}" rx="{rx}" ry="{ry}" fill="url(#{p}-gpool)"/>'
    return out


def hall(p, cu=False, dim=False):
    sky = ("#3a86d8", "#7ab4e2", "#d0e6f2", "#f4e6c8") if dim else SKY
    far = _sky(p, sky) + _clouds([(120, 260, 230), (760, 170, 250), (420, 520, 160), (1060, 470, 180)]) + _hills(1150)
    if cu:
        mid = (f'<defs><filter id="{p}-fb" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur stdDeviation="16"/></filter></defs>'
               f'<g filter="url(#{p}-fb)" opacity=".9"><rect x="-700" y="200" width="520" height="1400" fill="#fff2dc"/>'
               f'<rect x="1260" y="200" width="520" height="1400" fill="#fff2dc"/>'
               f'<rect x="-190" y="200" width="24" height="1400" fill="#f2c040"/><rect x="1246" y="200" width="24" height="1400" fill="#f2c040"/></g>')
        return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, _floor(p, 1480, pools=((540, 1640, 760, 190),)))]
    mid = _arches()
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, _floor(p))]


def garden(p):
    far = (_sky(p, ("#2a88e6", "#70c0f4", "#d8f2fa", "#fff4cc"), sun=(560, 520)) + _clouds([(160, 240, 220), (860, 200, 240), (1100, 560, 160)])
           + _hills(1080, "#86d070", "#62b260"))
    # the path: a pale ribbon winding from the bottom of the frame into the sunlit hills
    mid = ('<path d="M-700,1180 Q-100,1060 300,1160 Q700,1040 1100,1140 Q1400,1080 1780,1150 L1780,1800 L-700,1800 Z" fill="#7cc86a"/>'
           '<path d="M520,1130 Q470,1200 560,1260 Q690,1340 580,1440 Q470,1540 560,1640 L760,1640 Q640,1540 760,1440 Q880,1330 700,1250 Q600,1190 600,1130 Z" '
           f'fill="#fff0cc" stroke="{INK}" stroke-width="5" opacity=".95"/>')
    near = ('<rect x="-700" y="1600" width="2480" height="1100" fill="#6cc060"/>'
            '<path d="M560,1600 Q470,1800 300,2000 Q180,2200 60,2600 L1020,2600 Q900,2200 840,2000 Q740,1800 760,1600 Z" '
            f'fill="#fff2d2" stroke="{INK}" stroke-width="7"/>'
            '<path d="M640,1640 Q560,1900 480,2200" stroke="#f2dcac" stroke-width="22" fill="none" stroke-linecap="round" opacity=".8"/>')
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ props
def gold(p, o):
    w, h = float(o.get("w", 400)), float(o.get("h", 760))
    gid = f"{p}-gg"
    hw = w / 2
    panels = ""
    for (px, py, pw, ph) in ((-hw + 46, -h + 70, w / 2 - 66, h * .42), (20, -h + 70, w / 2 - 66, h * .42),
                             (-hw + 46, -h * .5 + 30, w / 2 - 66, h * .42), (20, -h * .5 + 30, w / 2 - 66, h * .42)):
        panels += (f'<rect x="{px:.0f}" y="{py:.0f}" width="{pw:.0f}" height="{ph:.0f}" rx="10" fill="#f6c43a" stroke="#a8741a" stroke-width="6"/>'
                   f'<rect x="{px + 14:.0f}" y="{py + 14:.0f}" width="{pw - 28:.0f}" height="{ph - 28:.0f}" rx="6" fill="none" stroke="#fff0a8" stroke-width="4" opacity=".8"/>')
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff4b0"/><stop offset=".35" stop-color="#ffd23a"/>'
            f'<stop offset=".7" stop-color="#f0a818"/><stop offset="1" stop-color="#ffe680"/></linearGradient></defs>'
            # ornate frame
            f'<path d="M{-hw - 46},0 L{-hw - 46},{-h - 20} Q0,{-h - 150} {hw + 46},{-h - 20} L{hw + 46},0 Z" fill="#fbd65a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M{-hw - 20},0 L{-hw - 20},{-h - 6} Q0,{-h - 112} {hw + 20},{-h - 6} L{hw + 20},0 Z" fill="none" stroke="#fff2a8" stroke-width="6"/>'
            f'<circle cx="0" cy="{-h - 70}" r="26" fill="#fff4b0" stroke="{INK}" stroke-width="6"/>'
            # the door leaf
            f'<rect x="{-hw}" y="{-h}" width="{w}" height="{h}" rx="6" fill="url(#{gid})" stroke="{INK}" stroke-width="8"/>'
            + panels +
            f'<path d="M0,{-h} L0,0" stroke="#a8741a" stroke-width="6"/>'
            # glossy streaks
            f'<path d="M{-hw + 30},{-h + 40} L{-hw + 110},{-h + 40} L{-hw + 30},{-h * .45}" fill="#ffffff" opacity=".35"/>'
            f'<path d="M{hw - 90},{-h * .7} L{hw - 40},{-h * .7} L{hw - 120},{-h * .2}" fill="#ffffff" opacity=".22"/>'
            # handles (the one he pulls: left of centre) and gems
            f'<rect x="-52" y="{-h * .36 - 60}" width="22" height="120" rx="11" fill="#fff4c0" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="30" y="{-h * .36 - 60}" width="22" height="120" rx="11" fill="#fff4c0" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<circle cx="{x}" cy="{y:.0f}" r="12" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                      for x, y, c in ((-hw + 24, -h + 24, "#e8405a"), (hw - 24, -h + 24, "#3a9ae8"), (-hw + 24, -24, "#3a9ae8"), (hw - 24, -24, "#e8405a")))
            + f'<ellipse cx="0" cy="4" rx="{hw + 70}" ry="18" fill="#8a5a20" opacity=".22"/>'
            '</g></g>')


def crack(p, o):
    """A jagged hairline crack from x=0 to the right (grow it with `swing to=` from a thin start), darkness inside."""
    L = float(o.get("len", 300))
    r = random.Random(int(o.get("seed", 3)))
    pts, x, y = [(0, 0)], 0, 0
    while x < L:
        x += r.uniform(22, 40)
        y += r.uniform(-30, 30)
        pts.append((min(x, L), y))
    top = " ".join(f"{a:.0f},{b - 5 - 4 * math.sin(i):.0f}" for i, (a, b) in enumerate(pts))
    bot = " ".join(f"{a:.0f},{b + 5 + 4 * math.cos(i):.0f}" for i, (a, b) in reversed(list(enumerate(pts))))
    branch = f'M{pts[3][0]:.0f},{pts[3][1]:.0f} l30,40 l-12,30 M{pts[6][0]:.0f},{pts[6][1]:.0f} l26,-44 l18,-20'
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<polygon points="{top} {bot}" fill="#120a14" stroke="#5a3a10" stroke-width="3"/>'
            f'<path d="{branch}" fill="none" stroke="#1a0e18" stroke-width="5" stroke-linecap="round"/>'
            '</g></g>')


def pframe(p, o):
    w, h = float(o.get("w", 250)), float(o.get("h", 470))
    hw = w / 2
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<defs><radialGradient id="{p}-gl" cx=".5" cy=".6" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#fff6c8"/>'
            f'<stop offset="1" stop-color="#ffe090"/></radialGradient></defs>'
            f'<rect x="{-hw - 26}" y="{-h - 26}" width="{w + 52}" height="{h + 26}" rx="4" fill="#b98a5a" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="{-hw}" y="{-h}" width="{w}" height="{h}" fill="url(#{p}-gl)" stroke="{INK}" stroke-width="5"/>'
            # a glimpse of green and a path inside the light
            f'<path d="M{-hw},{-h * .28} Q0,{-h * .36} {hw},{-h * .26} L{hw},0 L{-hw},0 Z" fill="#9ad87a" opacity=".85"/>'
            f'<path d="M-14,{-h * .3} Q-30,{-h * .15} -50,0 L50,0 Q24,{-h * .15} 14,{-h * .3} Z" fill="#fff4d8" opacity=".95"/>'
            f'<ellipse cx="0" cy="4" rx="{hw + 50}" ry="12" fill="#7a5a3a" opacity=".2"/>'
            '</g></g>')


def pleaf(p, o):
    w, h = float(o.get("w", 250)), float(o.get("h", 470))
    planks = "".join(f'<path d="M{-w + w * k / 4:.0f},{-h + 6} L{-w + w * k / 4:.0f},-6" stroke="#8a5a32" stroke-width="5" opacity=".7"/>' for k in (1, 2, 3))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="{-w}" y="{-h}" width="{w}" height="{h}" rx="3" fill="#c8945e" stroke="{INK}" stroke-width="7"/>'
            + planks +
            f'<rect x="{-w + 14}" y="{-h * .78}" width="{w - 28}" height="22" fill="#a8743e" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{-w + 14}" y="{-h * .26}" width="{w - 28}" height="22" fill="#a8743e" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{-w + 22},{-h * .76} L-22,{-h * .28}" stroke="#a8743e" stroke-width="16"/>'
            # hinges on the right (x=0), a simple round iron handle near the left edge
            f'<rect x="-30" y="{-h * .82}" width="34" height="14" rx="4" fill="#5a4a40"/><rect x="-30" y="{-h * .22}" width="34" height="14" rx="4" fill="#5a4a40"/>'
            f'<circle cx="{-w + 36}" cy="{-h * .5}" r="14" fill="#6a5a50" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{-w + 36}" cy="{-h * .5}" r="5" fill="#3a2a20"/>'
            '</g></g>')


def register():
    import palette
    import props
    import scenes
    scenes.SCENES.setdefault("x43_hall", lambda p: hall(p))
    scenes.SCENES.setdefault("x43_hall_cu", lambda p: hall(p, cu=True))
    scenes.SCENES.setdefault("x43_hall_dim", lambda p: hall(p, dim=True))
    scenes.SCENES.setdefault("x43_hall_cu_dim", lambda p: hall(p, cu=True, dim=True))
    scenes.SCENES.setdefault("x43_garden", garden)
    for k, f in (("x43_gold", gold), ("x43_crack", crack), ("x43_pframe", pframe), ("x43_pleaf", pleaf)):
        props.PROPS.setdefault(k, f)
    palette.MOODS.setdefault("x43_day", dict(top="#2f8fe6", bot="#fff0c8", haze="#e2f2fa", rim="#fff2c8", tint="#4b4f8f",
                                             ink="#3e2416", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x43_cool", dict(top="#3a86d8", bot="#f4e6c8", haze="#dceaf2", rim="#f0f0e0", tint="#4b4f8f",
                                              ink="#3e2416", grade="#f4f8ff", g=0.02))
    palette.MOODS.setdefault("x43_glory", dict(top="#4aa0ea", bot="#ffe0a0", haze="#fff0d0", rim="#fff4c0", tint="#8a6a9a",
                                               ink="#3e2416", grade="#ffefd0", g=0.05))
