"""x21-storm: code-drawn scenes, props and one mood for Jesus calming the storm (Mark 4:35-41). No paid art.

Mood:
- moonwarm: the storm is over; moonlit night with warm light (the "light turns warm" beat).

Scenes:
- galilee_calm: still sea under a full moon breaking through parting clouds, warm glow on the horizon, moon path on the water.

Props (all keel/feet at y=0, wrapped <g id=p><g id=p-up> so the engine can move them):
- glow: Jesus's warm-white light layer. Put it BEFORE jesus in `chars` so it sits behind him. Option r= (radius, default 420).
- bolt: a jagged lightning bolt with a white core. Keep it off-frame and `move` it in for a few frames to flash.
- flash: a frame-wide cold-white sheet (sky lit by lightning). Same trick: park it off-frame, move it in for ~0.1 s.
- rope_hands: close-up of two wet hands gripping a taut rope, with sleeve cuffs and spray.
- pillow: the cushion in the stern (Mark 4:38 "asleep on a pillow"); place it before jesus.
"""
INK = "#2a1a10"


def _s(w):
    return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def glow(p, o):
    r = float(o.get("r", 420))
    rings = "".join(f'<ellipse cx="0" cy="{-r * .9:.0f}" rx="{r * k:.0f}" ry="{r * k * 1.25:.0f}" fill="{c}" opacity="{a}"/>'
                    for k, a, c in ((1.0, .10, "#fff1c8"), (.78, .14, "#fff4d6"), (.58, .20, "#fff8e6"), (.40, .28, "#fffbf0")))
    return f'<g id="{p}"><g id="{p}-up">{rings}</g></g>'


def bolt(p, o):
    d = "M0,-1500 L-70,-1080 L40,-1060 L-90,-620 L20,-600 L-120,-120 L-20,-140 L-60,0"
    return (f'<g id="{p}"><g id="{p}-up"><path d="{d}" fill="none" stroke="#bcd8ff" stroke-width="44" stroke-linejoin="round" opacity=".35"/>'
            f'<path d="{d}" fill="none" stroke="#e8f3ff" stroke-width="18" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linejoin="round"/></g></g>')


def flash(p, o):
    return (f'<g id="{p}"><g id="{p}-up"><rect x="-1400" y="-3200" width="2800" height="3400" fill="#dbe9ff" opacity="{o.get("a", .42)}"/></g></g>')


def _fist(x, y, rot, skin="#c98f62", cuff="#5a4a6a"):
    """A fist closed round a horizontal rope (rope along x through 0,0 in local coords): four knuckles over the top,
    the thumb wrapped across them, the forearm and sleeve coming in from below."""
    sh = "#a06e4a"
    arm = (f'<path d="M-40,40 L-170,330 L-40,380 L60,60 Z" fill="{skin}" {_s(7)}/>'
           f'<path d="M-120,220 L-210,420 L-60,470 L10,260 Z" fill="{cuff}" {_s(7)}/>')
    palm = f'<path d="M-78,-6 Q-84,70 -10,84 Q70,92 82,20 L82,-6 Z" fill="{skin}" {_s(7)}/>'
    fingers = "".join(f'<rect x="{fx}" y="-46" width="36" height="62" rx="17" fill="{skin}" {_s(6)}/>'
                      f'<path d="M{fx + 8},-30 Q{fx + 18},-38 {fx + 28},-30" fill="none" stroke="{sh}" stroke-width="5" stroke-linecap="round"/>'
                      for fx in (-74, -38, -2, 34))
    thumb = f'<path d="M-82,36 Q-60,-4 6,4 Q30,8 26,28 Q20,44 -4,40 Q-46,38 -70,62 Z" fill="{skin}" {_s(6)}/>'
    return f'<g transform="translate({x},{y}) rotate({rot})">{arm}{palm}{fingers}{thumb}</g>'


def rope_hands(p, o):
    ang = 24
    rope = (f'<g transform="rotate({ang})"><rect x="-1100" y="-26" width="2200" height="52" rx="26" fill="#b8925a" {_s(8)}/>'
            + "".join(f'<path d="M{x},-22 l22,44" stroke="#7a5a32" stroke-width="7" stroke-linecap="round"/>' for x in range(-1080, 1100, 40))
            + "</g>")
    spray = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dceeff" opacity=".75"/>'
                    for x, y, r in ((-330, -330, 12), (-260, -420, 8), (300, 40, 14), (390, -60, 9), (-40, -260, 7), (470, 160, 11), (-470, -160, 10)))
    import math
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    hands = _fist(-170 * c, -170 * sn, ang) + _fist(170 * c, 170 * sn, ang)
    return f'<g id="{p}"><g id="{p}-up"><g transform="translate(0,-420)">{rope}{hands}{spray}</g></g></g>'


def pillow(p, o):
    return (f'<g id="{p}"><g id="{p}-up"><path d="M-170,-10 Q-190,-120 -120,-130 Q0,-150 120,-130 Q190,-120 170,-10 Q0,20 -170,-10 Z" '
            f'fill="#8a5a8a" {_s(7)}/><path d="M-120,-90 Q0,-110 120,-90" fill="none" stroke="#b98ab8" stroke-width="8" stroke-linecap="round"/></g></g>')




def galilee_calm(p):
    """After 'Peace, be still': a full moon through parting clouds, warm horizon, a still sea with a moon path."""
    from scenes import _defs, _sky
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .42:.0f}" fill="{c}" opacity=".9"/>' for x, y, r, c in
                     [(-40, 300, 300, "#3a3f6a"), (1120, 260, 320, "#3a3f6a"), (120, 560, 220, "#4a4a78"), (980, 600, 240, "#4a4a78")])
    moon = (f'<circle cx="540" cy="520" r="300" fill="#fff4d0" opacity=".10"/><circle cx="540" cy="520" r="200" fill="#fff4d0" opacity=".16"/>'
            f'<circle cx="540" cy="520" r="118" fill="#fff6dc" stroke="#e8d6a8" stroke-width="5"/>'
            f'<circle cx="500" cy="490" r="20" fill="#efe0b8" opacity=".8"/><circle cx="580" cy="560" r="14" fill="#efe0b8" opacity=".8"/>')
    horizon = '<rect x="-600" y="1080" width="2280" height="140" fill="#f0b27a" opacity=".45"/>'
    sea_far = '<path d="M-600,1200 L1680,1200 L1680,2600 L-600,2600 Z" fill="#33406e"/>'
    path_ = "".join(f'<rect x="{540 - w / 2:.0f}" y="{y}" width="{w}" height="10" rx="5" fill="#ffe9b8" opacity="{a}"/>'
                    for y, w, a in ((1220, 60, .9), (1250, 110, .8), (1290, 150, .7), (1340, 210, .6), (1400, 270, .5)))
    far = _defs(p) + _sky(p, "#1f2a55", "#7a6a8a") + moon + clouds + horizon + sea_far + path_
    near = ('<path d="M-600,1500 Q0,1488 540,1500 Q1080,1512 1680,1500 L1680,2600 L-600,2600 Z" fill="#2a3a66" stroke="#2a1d30" stroke-width="6"/>'
            + "".join(f'<rect x="{540 - w / 2:.0f}" y="{y}" width="{w}" height="12" rx="6" fill="#ffe2a8" opacity="{a}"/>'
                      for y, w, a in ((1540, 320, .45), (1620, 380, .35), (1720, 440, .25))))
    return [("far", .35, far), ("near", 1.0, near)]


def register():
    import props, scenes, palette
    palette.MOODS.setdefault("moonwarm", dict(top="#1f2a55", bot="#7a6a8a", haze="#6a5a7a", rim="#ffd9a0", tint="#3a2a5a",
                                              ink="#2a1d30", grade="#ffb070", g=0.14))
    scenes.SCENES.setdefault("galilee_calm", galilee_calm)
    for k, f in (("glow", glow), ("bolt", bolt), ("flash", flash), ("rope_hands", rope_hands), ("pillow", pillow)):
        props.PROPS.setdefault(k, f)
