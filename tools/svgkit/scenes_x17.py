"""x17 "Be It Unto Me" (Luke 1:26-38): Mary's home in Nazareth.

nazareth_room(light):
  dawn  - a small mud-brick room at first light: a deep window on the left shows pale dawn over the Galilee hills,
          a clay oil lamp still burning in a wall niche on the right, a loom and water jar.
  glory - the same room when Gabriel is there: warm gold light floods from the upper right, soft shafts and bokeh.
  dim   - a darker, cooler version for word-by-word verse cards (text stays readable).
  after - warm morning after the angel left: the sun is up in the window.
The window and niche sit away from the frame centre (x 380-700) so close-up heads never sit in front of them.
"""


def nazareth_room(p, light="dawn"):
    import scenes as S
    wall, wall_ln = {"dawn": ("#c4906a", "#ad7a56"), "glory": ("#e0a86a", "#c98e54"),
                     "dim": ("#5e4a52", "#4e3c46"), "after": ("#d39c6c", "#bb8458")}[light]
    sky_top, sky_bot, hill = {"dawn": ("#7e8fd0", "#ffc2a0", "#8a6f86"), "glory": ("#ffd9a0", "#fff3d0", "#c9a07a"),
                              "dim": ("#2a3060", "#5a4a7a", "#3e3456"), "after": ("#8cc8f0", "#ffe6b8", "#a89a6a")}[light]
    ink = S.INK
    # window on the left: deep sill, dawn sky, two layers of Galilee hills, a few flat roofs of Nazareth
    win = (f'<clipPath id="{p}-nw"><rect x="70" y="380" width="300" height="470" rx="150"/></clipPath>'
           f'<linearGradient id="{p}-nws" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky_top}"/><stop offset="1" stop-color="{sky_bot}"/></linearGradient>'
           f'<g clip-path="url(#{p}-nw)"><rect x="70" y="380" width="300" height="470" fill="url(#{p}-nws)"/>'
           + (S._stars(8, 400, 600, 7).replace('cx="', 'cx="1').replace('cx="1-', 'cx="') if light == "dim" else "")
           + (f'<circle cx="250" cy="{720 if light == "dawn" else 560}" r="{40 if light == "dawn" else 54}" fill="#fff4d0" opacity="{.85 if light != "dim" else 0}"/>' if light != "glory" else "")
           + f'<path d="M70,720 Q150,660 230,700 Q300,670 370,690 L370,850 L70,850 Z" fill="{hill}" opacity=".75"/>'
           + f'<path d="M70,780 Q170,740 260,770 Q320,750 370,760 L370,850 L70,850 Z" fill="{hill}"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{"#d9b98a" if light != "dim" else "#4a3e5a"}" stroke="{ink}" stroke-width="4"/>'
                     for x, y, w, h in ((110, 780, 54, 40), (180, 795, 44, 30), (290, 785, 60, 36)))
           + '</g>'
           f'<rect x="70" y="380" width="300" height="470" rx="150" fill="none" stroke="{ink}" stroke-width="14"/>'
           f'<rect x="40" y="846" width="360" height="40" rx="10" fill="#9a6a44" stroke="{ink}" stroke-width="8"/>')
    # wall niche with a clay oil lamp, right side, high
    niche = (f'<rect x="820" y="560" width="170" height="190" rx="85" fill="#7a5236" stroke="{ink}" stroke-width="8"/>'
             f'<g transform="translate(905,712)"><path d="M-44,0 Q0,40 44,0 Q20,-10 -44,0 Z" fill="#c0703a" stroke="{ink}" stroke-width="5"/>'
             + ('<path d="M34,-6 Q42,-40 30,-52 Q20,-30 26,-8 Z" fill="#ffcf5a"/>' if light != "after" else "") + '</g>')
    glow = ""
    if light in ("dawn", "dim"):
        glow = f'<circle cx="905" cy="680" r="{240 if light == "dawn" else 300}" fill="url(#{p}-bok)" opacity="{.8 if light == "dawn" else .55}"/>'
    if light == "glory":
        glow = (f'<circle cx="760" cy="420" r="900" fill="url(#{p}-sun)" opacity=".75"/>'
                + "".join(f'<path d="M{x0},-200 L{x0 + 90},-200 L{x1 + 160},1500 L{x1},1500 Z" fill="#fff6d0" opacity=".16"/>'
                          for x0, x1 in ((640, 300), (820, 600), (1000, 900))))
    if light == "after":
        glow = f'<path d="M70,850 L370,850 L620,1440 L-80,1440 Z" fill="#fff3c4" opacity=".22"/><circle cx="220" cy="600" r="300" fill="url(#{p}-sun)" opacity=".5"/>'
    far = (S._defs(p) + f'<rect x="-600" y="-600" width="2280" height="3120" fill="{wall}"/>'
           + "".join(f'<path d="M-600,{y} L1700,{y}" stroke="{wall_ln}" stroke-width="6" opacity=".55"/>' for y in range(160, 1440, 120))
           + "".join(f'<path d="M{(x + (y // 120) % 2 * 90)},{y} l0,120" stroke="{wall_ln}" stroke-width="6" opacity=".45"/>'
                     for y in range(160, 1440, 120) for x in range(-540, 1700, 180))
           + f'<rect x="-600" y="-600" width="2280" height="150" fill="#5a3a24"/>'
           + "".join(f'<rect x="{x}" y="-460" width="40" height="80" fill="#7a5236" stroke="{ink}" stroke-width="5"/>' for x in range(-500, 1700, 220))
           + win + niche + glow)
    # near: packed-earth floor, a mat, water jar, small loom at the right edge
    floor = {"dawn": "#9a6c4a", "glory": "#c08a58", "dim": "#4a3a42", "after": "#a8784e"}[light]
    near = (f'<path d="M-600,1440 L1700,1440 L1700,2600 L-600,2600 Z" fill="{floor}"/>'
            f'<ellipse cx="540" cy="1700" rx="480" ry="96" fill="{"#7a4a6a" if light != "dim" else "#3a2a40"}" stroke="{ink}" stroke-width="7" opacity=".85"/>'
            f'<ellipse cx="540" cy="1700" rx="390" ry="66" fill="none" stroke="#e8c070" stroke-width="7" opacity=".6"/>'
            f'<g transform="translate(110,1540)"><path d="M-50,0 Q-70,-80 -30,-120 L-24,-150 L24,-150 L30,-120 Q70,-80 50,0 Z" fill="#b86a3a" stroke="{ink}" stroke-width="7"/>'
            f'<path d="M-40,-70 Q0,-58 40,-70" fill="none" stroke="{ink}" stroke-width="5"/></g>'
            f'<g transform="translate(990,1480)"><rect x="-70" y="-300" width="14" height="320" fill="#8a5a2b" stroke="{ink}" stroke-width="5"/>'
            f'<rect x="56" y="-300" width="14" height="320" fill="#8a5a2b" stroke="{ink}" stroke-width="5"/>'
            f'<rect x="-76" y="-310" width="152" height="16" fill="#8a5a2b" stroke="{ink}" stroke-width="5"/>'
            + "".join(f'<path d="M{x},-294 L{x},-40" stroke="#efe2c4" stroke-width="3"/>' for x in range(-50, 60, 14))
            + f'<rect x="-56" y="-150" width="112" height="110" fill="#3f7ab0" opacity=".8"/></g>')
    if light == "dim":
        near += '<rect x="-600" y="-600" width="2280" height="3200" fill="#120a20" opacity=".25"/>'
    return [("far", .4, far), ("near", 1.0, near)]


def register():
    import scenes
    for k in ("dawn", "glory", "dim", "after"):
        scenes.SCENES.setdefault(f"nazareth_{k}", (lambda kk: (lambda p: nazareth_room(p, kk)))(k))
