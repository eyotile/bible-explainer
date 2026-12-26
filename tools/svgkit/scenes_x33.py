"""x33 "A Woman of a Sorrowful Spirit" (1 Samuel 1): Shiloh at dusk, Ramah through the seasons, Shiloh in spring gold.

Colour arc: dusk violet with warm lamp pools (the prayer) -> blue-teal rain -> pink blossom -> spring gold (the answer).
Skies are 4-stop gradients, never flat; night is blue-violet with warm pools, never grey-black.
Scenes:
  x33_shiloh_dusk / x33_shiloh_gold   the sanctuary court at Shiloh: linen court wall, the tent door with two posts,
                                      a seven-branch lampstand, oil lamps, distant hills
  x33_shiloh_cu_dusk / _gold          the same light with nothing busy behind heads (close-ups)
  x33_ramah_rain / _bloom / _gold     Hannah's home at Ramah: house corner, fig tree, hills, in three seasons
  x33_card                            deep sky for the verse card (white text reads)
Props: x33_seat (Eli's stone seat; list it AFTER the puppet in `chars` so it hides the legs = seated),
       x33_post (the door post Eli sits by; list it BEFORE Eli), x33_glow (warm bloom laid over a puppet).
Loads automatically via explainer.register()."""
import math
import random

INK = "#2e2236"

PH = {
    "dusk": dict(sky=("#2a2a9e", "#6a3fd0", "#e06ab8", "#ffb36a"), sun=(860, 1150, "#ffe6b0", "#ff8a5a", 700), hill=("#5a3ab0", "#4a52b8"),
                 mist="#c8a8ff", wall="#e8c8e8", wall2="#b89ad8", stone="#9a86d0", stone2="#7a6ab8", ground="#5a5ac0", ground2="#3f6ab0",
                 tent="#7a4ab0", tent2="#5a3a98", lamp=True, rim="#ffd27a", leaf="#2f7a9a", leaf2="#3fa0a8", stars=True),
    "gold": dict(sky=("#1e9cff", "#6cd0ff", "#c8f0ff", "#fff0a0"), sun=(820, 760, "#ffffff", "#ffe25a", 900), hill=("#6ad06a", "#9ae06a"),
                 mist="#ffffff", wall="#fff6e6", wall2="#f0dcc0", stone="#f2d29a", stone2="#e0b070", ground="#8cd860", ground2="#5cc050",
                 tent="#d86a4a", tent2="#b8503a", lamp=False, rim="#fff2a0", leaf="#22a848", leaf2="#7ae05a", stars=False),
}
SEASON = {
    "dusk": dict(sky=("#2a2a9e", "#6a3fd0", "#e06ab8", "#ffb36a"), hill=("#5a3ab0", "#4a52b8"), ground="#4a6ac0", ground2="#3a50a8",
                 house="#c8b0e0", house2="#a890c8", roof="#7a5aa8", leaf="#2f7a9a", leaf2="#3fa0a8", blossom=None, rim="#ffd27a",
                 sun=(860, 1150, "#ffe6b0", "#ff8a5a", 700)),
    "rain": dict(sky=("#2f5fd0", "#4a8ae0", "#8ac8e8", "#d8e8ff"), hill=("#3a8ab0", "#3aa0a0"), ground="#3faa8a", ground2="#2a8a8a",
                 house="#c8b8e0", house2="#a898c8", roof="#7a6aa8", leaf="#2a8a7a", leaf2="#3fb09a", blossom=None, rim="#bfe8ff", sun=None),
    "bloom": dict(sky=("#3a8aff", "#8ac0ff", "#ffc8e8", "#fff0d0"), hill=("#7ac87a", "#9ad88a"), ground="#7ad86a", ground2="#5ac05a",
                  house="#fff0e0", house2="#f0d0c0", roof="#d88a6a", leaf="#3aa84a", leaf2="#7ae06a", blossom="#ff9ac8", rim="#fff0f8",
                  sun=(800, 820, "#ffffff", "#ffd0e0", 800)),
    "gold": dict(sky=("#1e9cff", "#6cd0ff", "#ffe8a0", "#ffc860"), hill=("#8ad04a", "#b8e05a"), ground="#9ade5a", ground2="#6ac84a",
                 house="#fff2d8", house2="#f2d8a8", roof="#e08a4a", leaf="#2aa848", leaf2="#9ae05a", blossom="#ffe04a", rim="#fff2a0",
                 sun=(820, 900, "#ffffff", "#ffd85a", 950)),
}


def _sky(p, c, sun, sid="sky"):
    st = "".join(f'<stop offset="{o}" stop-color="{col}"/>' for o, col in zip((0, .4, .72, 1), c))
    s = (f'<linearGradient id="{p}-{sid}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient>'
         f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{p}-{sid})"/>')
    if sun:
        x, y, core, halo, rr = sun
        s += (f'<radialGradient id="{p}-sun"><stop offset="0" stop-color="{core}"/><stop offset=".1" stop-color="{core}" stop-opacity=".95"/>'
              f'<stop offset=".4" stop-color="{halo}" stop-opacity=".42"/><stop offset="1" stop-color="{halo}" stop-opacity="0"/></radialGradient>'
              f'<circle cx="{x}" cy="{y}" r="{rr}" fill="url(#{p}-sun)"/>')
    return s


def _stars(n, seed, op):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(-500, 1600)}" cy="{r.randint(-500, 760)}" r="{r.choice((1.5, 2, 2.5, 3))}" fill="#fff6e8" opacity="{op * r.choice((.5, .8, 1)):.2f}"/>'
                   for _ in range(n))


def _hills(c, base, amp, seed=0):
    pts = " ".join(f"Q{x + 160},{base - amp * (1 + ((x // 320 + seed) % 3)) * .5:.0f} {x + 320},{base}" for x in range(-600, 1700, 320))
    return f'<path d="M-600,{base} {pts} L1700,2600 L-600,2600 Z" fill="{c}"/>'


def _mist(p, col, y, op=.5, seed=1):
    r = random.Random(seed)
    g = (f'<radialGradient id="{p}-mist{seed}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
         f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    return '<defs>' + g + '</defs>' + "".join(
        f'<ellipse cx="{r.randint(-300, 1400)}" cy="{y + r.randint(-50, 50)}" rx="{r.randint(420, 700)}" ry="{r.randint(60, 100)}" fill="url(#{p}-mist{seed})"/>'
        for _ in range(7))


def _pool(p, x, y, rx, ry, col="#ffcf70", op=.55, k=0):
    """A warm light pool (lamp light on stone): radial gradient, screen-free so it is cheap."""
    return (f'<defs><radialGradient id="{p}-pool{k}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset=".55" stop-color="{col}" stop-opacity="{op * .35:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{p}-pool{k})"/>')


def _lamp(x, y, s=1.0):
    """A small clay oil lamp with a flame."""
    return (f'<path d="M{x - 34 * s},{y} q34,{-26 * s} {68 * s},0 q-10,{18 * s} -34,{18 * s} q-24,0 -34,{-18 * s} Z" fill="#c8784a" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x + 30 * s},{y - 6 * s} q14,{-30 * s} 2,{-46 * s} q-4,{18 * s} -14,{26 * s} q-6,{10 * s} 12,{20 * s} Z" fill="#ffd25a" stroke="#ff8a2a" stroke-width="3"/>'
            f'<path d="M{x + 32 * s},{y - 14 * s} q6,{-14 * s} 0,{-24 * s}" fill="none" stroke="#fff6c0" stroke-width="4" stroke-linecap="round"/>')


def _lampstand(x, base, lit):
    """The seven-branch golden lampstand (Exodus 25:31-37), flames lit at dusk."""
    out = [f'<path d="M{x},{base} L{x},{base - 300}" stroke="#e8b040" stroke-width="16" stroke-linecap="round"/>',
           f'<path d="M{x - 60},{base} q60,-40 120,0 Z" fill="#e8b040" stroke="{INK}" stroke-width="5"/>']
    for i, r in enumerate((60, 120, 180)):
        out.append(f'<path d="M{x - r},{base - 300} Q{x - r},{base - 150 + i * 20} {x},{base - 130 + i * 20} Q{x + r},{base - 150 + i * 20} {x + r},{base - 300}" '
                   f'fill="none" stroke="#e8b040" stroke-width="12" stroke-linecap="round"/>')
    for dx in (-180, -120, -60, 0, 60, 120, 180):
        out.append(f'<rect x="{x + dx - 14}" y="{base - 316}" width="28" height="16" rx="5" fill="#f2c64a" stroke="{INK}" stroke-width="4"/>')
        if lit:
            out.append(f'<path d="M{x + dx},{base - 318} q14,-26 0,-48 q-14,22 0,48 Z" fill="#ffd25a" stroke="#ff8a2a" stroke-width="3"/>')
    return "".join(out)


def _court(p, P, cu=False):
    """The linen court wall of the sanctuary with the tent door and its two posts."""
    out = []
    # linen hangings between posts (Exodus 27), a soft violet/cream at dusk, white in day
    out.append(f'<rect x="-600" y="1020" width="2280" height="450" fill="{P["wall"]}"/>')
    out.append("".join(f'<path d="M{x},1020 q40,220 0,450" fill="none" stroke="{P["wall2"]}" stroke-width="10" opacity=".7"/>' for x in range(-560, 1700, 120)))
    out.append(f'<rect x="-600" y="1010" width="2280" height="22" fill="{P["stone2"]}"/>')
    out.append("".join(f'<rect x="{x - 16}" y="990" width="32" height="490" rx="6" fill="{P["stone"]}" stroke="{INK}" stroke-width="5"/>'
                       f'<circle cx="{x}" cy="984" r="20" fill="#e8b040" stroke="{INK}" stroke-width="4"/>' for x in range(-480, 1700, 360)))
    if not cu:
        # the tent of meeting behind, roof of rams' skins, the door curtain
        out.append(f'<path d="M260,1020 L330,760 L870,760 L940,1020 Z" fill="{P["tent"]}" stroke="{INK}" stroke-width="7"/>'
                   f'<path d="M330,760 L870,760 L840,800 L360,800 Z" fill="{P["tent2"]}"/>'
                   f'<path d="M500,1020 L500,840 L700,840 L700,1020 Z" fill="{P["tent2"]}" stroke="{INK}" stroke-width="6"/>')
        out.append("".join(f'<path d="M{x},842 L{x},1018" stroke="{c}" stroke-width="16"/>'
                           for x, c in ((530, "#5a6ae0"), (570, "#c84a8a"), (610, "#e04a4a"), (650, "#f2e6d0"), (680, "#5a6ae0"))))
    return "".join(out)


def shiloh(p, phase="dusk", cu=False):
    P = PH[phase]
    far = '<defs></defs>' + _sky(p, P["sky"], P["sun"])
    if P["stars"]:
        far += _stars(60, 33, .85)
    far += _hills(P["hill"][0], 1000, 110, 1) + _mist(p, P["mist"], 990, .45, 1)
    mid = _court(p, P, cu)
    if not cu:
        mid += _lampstand(150, 1440, P["lamp"])
    near = (f'<defs><linearGradient id="{p}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["stone"]}"/>'
            f'<stop offset=".3" stop-color="{P["ground"]}"/><stop offset="1" stop-color="{P["ground2"]}"/></linearGradient></defs>'
            f'<path d="M-600,1460 L1700,1460 L1700,2600 L-600,2600 Z" fill="url(#{p}-gr)"/>'
            + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="{P["stone2"]}" stroke-width="4" opacity=".35"/>' for y in (1560, 1700, 1880, 2100)))
    if P["lamp"]:
        mid += _pool(p, 150, 1160, 360, 300, "#ffcf70", .5, 1)
        near += _pool(p, 150, 1520, 420, 120, "#ffcf70", .5, 2) + _pool(p, 900, 1560, 380, 110, "#ffcf70", .4, 3)
        near += _lamp(-20, 1480, 1.0) + _lamp(1020, 1490, 1.0)
    else:
        near += _pool(p, 540, 1560, 700, 160, "#fff2c0", .35, 4)
        near += "".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="#3cc850" stroke-width="6" stroke-linecap="round"/>'
                        for x, y in ((-40, 1500), (1090, 1510), (40, 1900), (1040, 1880)))
    return [("far", .3, far), ("mid", .7, mid), ("near", 1.0, near)]


def _fig(x, y, s, S):
    k = s
    tr = (f'<path d="M{x - 22 * k},{y} C{x - 30 * k},{y - 140 * k} {x + 20 * k},{y - 160 * k} {x - 4 * k},{y - 260 * k} L{x + 18 * k},{y - 260 * k} '
          f'C{x + 40 * k},{y - 160 * k} {x + 12 * k},{y - 120 * k} {x + 26 * k},{y} Z" fill="#7a4a3a" stroke="{INK}" stroke-width="5"/>')
    blobs = [(-120, -320, 120), (0, -380, 140), (120, -320, 118), (-60, -250, 100), (70, -250, 100)]
    can = "".join(f'<circle cx="{x + dx * k:.0f}" cy="{y + dy * k:.0f}" r="{r * k:.0f}" fill="{S["leaf"]}" stroke="{INK}" stroke-width="5"/>' for dx, dy, r in blobs)
    can += "".join(f'<circle cx="{x + dx * k:.0f}" cy="{y + (dy - 18) * k:.0f}" r="{r * .6 * k:.0f}" fill="{S["leaf2"]}"/>' for dx, dy, r in blobs)
    if S["blossom"]:
        r = random.Random(7)
        can += "".join(f'<circle cx="{x + r.randint(-220, 220) * k:.0f}" cy="{y + r.randint(-500, -170) * k:.0f}" r="{r.choice((9, 11, 13)) * k:.0f}" fill="{S["blossom"]}" stroke="{INK}" stroke-width="2"/>'
                       for _ in range(34))
    return tr + can


def ramah(p, season="rain", house=True):
    """Hannah's home at Ramah: a flat-roofed house corner, a fig tree, terraced hills; one season per variant."""
    S = SEASON[season]
    far = '<defs></defs>' + _sky(p, S["sky"], S["sun"])
    if season == "rain":
        # soft rain clouds, blue-white (never grey)
        far += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e8f2ff" opacity=".8"/>' for x, y, rx, ry in
                       ((120, 300, 340, 110), (420, 240, 300, 120), (820, 320, 380, 120), (1060, 220, 260, 100)))
    if season == "dusk":
        far += _stars(50, 34, .8)
    far += _hills(S["hill"][0], 1080, 130, 2) + _mist(p, "#ffffff" if season != "dusk" else "#c8a8ff", 1070, .35, 2)
    mid = _hills(S["hill"][1], 1230, 70, 3)
    if not house:
        mid += _fig(160, 1450, .8, S) + _fig(980, 1430, .9, S)
        near = (f'<defs><linearGradient id="{p}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{S["ground"]}"/>'
                f'<stop offset="1" stop-color="{S["ground2"]}"/></linearGradient></defs>'
                f'<path d="M-600,1450 Q300,1420 700,1460 Q1100,1490 1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-gr)"/>'
                f'<path d="M-600,1720 Q300,1640 700,1680 Q1100,1720 1700,1650 L1700,1820 Q1100,1880 700,1840 Q300,1800 -600,1880 Z" fill="#e8b0c8" opacity=".55"/>'
                + _pool(p, 860, 1500, 600, 160, "#ffcf90", .35, 6))
        return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]
    mid += (f'<path d="M-80,1460 L-80,1000 L340,1000 L340,1460 Z" fill="{S["house"]}" stroke="{INK}" stroke-width="7"/>'
           + f'<path d="M-100,1000 L360,1000 L360,960 L-100,960 Z" fill="{S["roof"]}" stroke="{INK}" stroke-width="6"/>'
           + f'<path d="M120,1460 L120,1220 Q180,1160 240,1220 L240,1460 Z" fill="#5a3a5a" stroke="{INK}" stroke-width="6"/>'
           + f'<rect x="20" y="1080" width="70" height="70" rx="8" fill="{S["house2"]}" stroke="{INK}" stroke-width="5"/>'
           + _fig(920, 1460, 1.0, S))
    near = (f'<defs><linearGradient id="{p}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{S["ground"]}"/>'
            f'<stop offset="1" stop-color="{S["ground2"]}"/></linearGradient></defs>'
            f'<path d="M-600,1450 Q300,1420 700,1460 Q1100,1490 1700,1440 L1700,2600 L-600,2600 Z" fill="url(#{p}-gr)"/>'
            + "".join(f'<path d="M{x},{y} q-6,-24 -14,-30 M{x},{y} q0,-28 2,-38 M{x},{y} q8,-22 16,-26" fill="none" stroke="{S["leaf"]}" stroke-width="6" stroke-linecap="round"/>'
                      for x, y in ((-20, 1640), (1060, 1700), (60, 1900), (1000, 1920))))
    if season != "rain":
        near += _pool(p, 600, 1560, 700, 170, "#fff2c0", .35, 5)
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def card(p):
    far = '<defs></defs>' + _sky(p, ("#0f3fc0", "#2a86ff", "#ffd88a", "#ffb84a"), (540, 1500, "#fffbe8", "#ffc07a", 760))
    far += _hills("#6ad06a", 1600, 90, 2)
    return [("far", .3, far)]


def seat_prop(p, o=None):
    """Eli's stone seat, front face (list AFTER Eli in `chars`, same x/y/scale as Eli: it hides him below the waist = seated)."""
    o = o or {}
    c, c2 = o.get("c", "#9a86d0"), o.get("c2", "#7a6ab8")
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-180,-232 L180,-232 L190,0 L-190,0 Z" fill="{c}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-196,-250 L196,-250 L196,-220 L-196,-220 Z" fill="{c2}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-140,-160 L140,-160 M-150,-80 L150,-80" stroke="{c2}" stroke-width="6" opacity=".6"/></g></g>')


def seatback_prop(p, o=None):
    """The seat's high stone back (list BEFORE Eli, same x/y/scale): frames him as an old man in his chair."""
    o = o or {}
    c, c2 = o.get("c", "#9a86d0"), o.get("c2", "#7a6ab8")
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-200,-220 L-200,-560 Q0,-660 200,-560 L200,-220 Z" fill="{c2}" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-160,-260 L-160,-540 Q0,-620 160,-540 L160,-260 Z" fill="{c}" opacity=".55"/></g></g>')


def post_prop(p, o=None):
    """The door post of the sanctuary that Eli sat by (1 Sam 1:9). List BEFORE Eli in `chars`."""
    o = o or {}
    c, c2 = o.get("c", "#b8a0e0"), o.get("c2", "#8a76c0")
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="-50" y="-980" width="100" height="980" rx="10" fill="{c}" stroke="{INK}" stroke-width="7"/>'
            f'<rect x="-66" y="-1010" width="132" height="44" rx="8" fill="{c2}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-66" y="-30" width="132" height="30" rx="6" fill="{c2}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-30,-940 L-30,-60" stroke="{c2}" stroke-width="8" opacity=".6"/></g></g>')


def glow_prop(p, o=None):
    o = o or {}
    col = o.get("col", "#ffe8b0")
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<defs><radialGradient id="{p}-g"><stop offset="0" stop-color="#fffbe8" stop-opacity="{o.get("op", .5)}"/>'
            f'<stop offset=".5" stop-color="{col}" stop-opacity="{o.get("op", .5) * .45:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="0" cy="-300" rx="{o.get("r", 260)}" ry="{o.get("r", 260) * 1.35:.0f}" fill="url(#{p}-g)" style="mix-blend-mode:screen"/></g></g>')


def register():
    import palette
    import props
    import scenes
    M = palette.MOODS
    M.setdefault("x33_dusk", dict(top="#2a2a9e", bot="#ffb36a", haze="#c8a8ff", rim="#ffd27a", tint="#4a3a8e", ink="#2a2440", grade="#e8d8ff", g=0.03))
    M.setdefault("x33_rain", dict(top="#2f5fd0", bot="#d8e8ff", haze="#bfe8ff", rim="#bfe8ff", tint="#3a5a8e", ink="#22304a", grade="#e0f0ff", g=0.02))
    M.setdefault("x33_bloom", dict(top="#3a8aff", bot="#fff0d0", haze="#ffd8ec", rim="#fff0f8", tint="#8a5a7a", ink="#3a2430", grade="#fff0f6", g=0.0))
    M.setdefault("x33_gold", dict(top="#1e9cff", bot="#fff0a0", haze="#fff2c8", rim="#fff0c0", tint="#9a5a3a", ink="#4a2a1a", grade="#ffffff", g=0.0))
    for ph in ("dusk", "gold"):
        scenes.SCENES.setdefault(f"x33_shiloh_{ph}", lambda p, ph=ph: shiloh(p, ph))
        scenes.SCENES.setdefault(f"x33_shiloh_cu_{ph}", lambda p, ph=ph: shiloh(p, ph, cu=True))
    for s in SEASON:
        scenes.SCENES.setdefault(f"x33_ramah_{s}", lambda p, s=s: ramah(p, s))
    scenes.SCENES.setdefault("x33_road_dusk", lambda p: ramah(p, "dusk", house=False))
    scenes.SCENES.setdefault("x33_card", card)
    props.PROPS.setdefault("x33_seat", seat_prop)
    props.PROPS.setdefault("x33_post", post_prop)
    props.PROPS.setdefault("x33_seatback", seatback_prop)
    props.PROPS.setdefault("x33_glow", glow_prop)
