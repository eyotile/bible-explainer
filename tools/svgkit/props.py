"""Animals and moving props (original designs). Each has a root <g id=p> and an inner {p}-up group, so
engine actions that move the root (move, hop, run bob, fall, shiver) work on them like on characters.
Feet at (0,0)."""
import chars as _c
from palette import cool_shadow


def S(w=6):
    return f'stroke="{_c.INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def _eye(x, y, r=9):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {S(3)}/><circle cx="{x + 2}" cy="{y + 1}" r="{r * .55:.1f}" fill="#1d120b"/>'
            f'<circle cx="{x + 4}" cy="{y - 2}" r="{r * .22:.1f}" fill="#fff"/>')


def sheep(p, o):
    wool = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf6" {S(5)}/>'
                   for x, y, r in [(-60, -90, 34), (-20, -110, 38), (24, -108, 36), (60, -88, 32), (-40, -60, 34), (10, -62, 38), (52, -60, 30)])
    legs = "".join(f'<rect x="{x}" y="-48" width="14" height="48" rx="7" fill="#5b4a42" {S(4)}/>' for x in (-48, -18, 18, 44))
    head = (f'<ellipse cx="-92" cy="-96" rx="30" ry="34" fill="#5b4a42" {S(5)}/>'
            f'<ellipse cx="-112" cy="-116" rx="16" ry="9" fill="#5b4a42" {S(4)} transform="rotate(-30 -112 -116)"/>'
            f'<circle cx="-84" cy="-128" r="16" fill="#fffdf6" {S(4)}/>' + _eye(-100, -98, 7) + _eye(-78, -98, 7)
            + '<path d="M-96,-76 Q-90,-70 -84,-76" fill="none" stroke="#fff" stroke-width="3"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="90" ry="12" fill="{_c.STYLE['tint']}" opacity=".26"/><g id="{p}-up">{legs}{wool}{head}</g></g>'


def lion(p, o):
    body = (f'<ellipse cx="20" cy="-70" rx="90" ry="46" fill="#e8a33c" {S()}/>'
            f'<path d="M100,-80 Q150,-110 140,-60" fill="none" stroke="#e8a33c" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="142" cy="-58" r="12" fill="#a8551f" {S(4)}/>'
            + "".join(f'<rect x="{x}" y="-40" width="22" height="42" rx="10" fill="#e8a33c" {S(5)}/>' for x in (-40, -6, 46, 80)))
    mane = "".join(f'<circle cx="{-70 + 46 * __import__("math").cos(a / 10):.0f}" cy="{-100 + 46 * __import__("math").sin(a / 10):.0f}" r="22" fill="#a8551f" {S(4)}/>'
                   for a in range(0, 63, 7))
    face = (f'<circle cx="-70" cy="-100" r="36" fill="#f2b84f" {S()}/>' + _eye(-82, -108, 8) + _eye(-58, -108, 8)
            + f'<path d="M-76,-90 L-64,-90 L-70,-82 Z" fill="#4a2c1a"/><path d="M-80,-78 Q-70,-70 -60,-78" fill="none" {S(4)}/>')
    return f'<g id="{p}"><ellipse cx="20" cy="4" rx="110" ry="12" fill="{_c.STYLE['tint']}" opacity=".26"/><g id="{p}-up">{body}{mane}{face}</g></g>'


def bear(p, o):
    body = (f'<ellipse cx="10" cy="-80" rx="96" ry="60" fill="#8b5a3c" {S()}/>'
            + "".join(f'<rect x="{x}" y="-46" width="30" height="48" rx="14" fill="#8b5a3c" {S(5)}/>' for x in (-60, -20, 30, 70)))
    head = (f'<circle cx="-88" cy="-112" r="44" fill="#9c6a48" {S()}/><circle cx="-116" cy="-150" r="16" fill="#9c6a48" {S(5)}/>'
            f'<circle cx="-62" cy="-152" r="16" fill="#9c6a48" {S(5)}/><ellipse cx="-104" cy="-98" rx="20" ry="15" fill="#e0b48a" {S(4)}/>'
            + _eye(-100, -122, 7) + _eye(-74, -122, 7) + '<ellipse cx="-110" cy="-104" rx="7" ry="5" fill="#2a1a10"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="110" ry="12" fill="{_c.STYLE['tint']}" opacity=".26"/><g id="{p}-up">{body}{head}</g></g>'


def pip(p, o):
    """Pip the lamb: the recurring guide who asks the questions (original design).
    Same joint names as the characters, so wave / point / talk / hop / look / blink / lip sync all work.
    Ears are the {p}-hairB group, so they swing with follow-through."""
    wool, wool2, face = "#fffaf0", _c.STYLE and cool_shadow("#fffaf0", _c.STYLE["tint"], .22), "#f7c9a3"
    rim = _c.STYLE["rim"]
    legs = "".join(f'<g transform="translate({x},-70)"><g id="{p}-hip{n}"><rect x="-11" y="-4" width="22" height="74" rx="11" fill="{face}" {S(5)}/>'
                   f'<rect x="-13" y="52" width="26" height="20" rx="8" fill="#6b4a3a" {S(5)}/></g></g>' for n, x in (("B", 26), ("A", -26)))
    def arm(n, x):
        return (f'<g transform="translate({x},-150)"><g id="{p}-sh{n}"><rect x="-10" y="-4" width="20" height="60" rx="10" fill="{face}" {S(5)}/>'
                f'<g transform="translate(0,56)"><g id="{p}-el{n}"><circle cx="0" cy="0" r="12" fill="#6b4a3a" {S(4)}/></g></g></g></g>')
    body = ("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{wool}" {S(5)}/>' for x, y, r in
                    [(-52, -112, 34), (52, -112, 34), (-40, -160, 34), (40, -160, 34), (0, -178, 36), (0, -100, 44), (-30, -80, 30), (30, -80, 30)])
            + f'<ellipse cx="0" cy="-130" rx="60" ry="58" fill="{wool}"/>'
            + f'<path d="M30,-170 Q66,-130 40,-84" fill="none" stroke="{wool2}" stroke-width="18" stroke-linecap="round" opacity=".8"/>'
            + f'<path d="M-50,-164 Q-70,-130 -56,-96" fill="none" stroke="{rim}" stroke-width="8" stroke-linecap="round" opacity=".7"/>'
            # signature: blue ribbon + golden bell
            + f'<path d="M-36,-196 Q0,-180 36,-196" fill="none" stroke="#3fa7f0" stroke-width="12" stroke-linecap="round"/>'
            + f'<circle cx="0" cy="-176" r="13" fill="#ffc93c" {S(4)}/><circle cx="0" cy="-170" r="3" fill="{_c.INK}"/>')
    ears = (f'<g transform="translate(0,-300)"><g id="{p}-hairB"><g transform="translate(0,300)">'
            f'<ellipse cx="-74" cy="-286" rx="34" ry="15" fill="{face}" {S(5)} transform="rotate(28 -74 -286)"/>'
            f'<ellipse cx="74" cy="-286" rx="34" ry="15" fill="{face}" {S(5)} transform="rotate(-28 74 -286)"/>'
            f'<ellipse cx="-72" cy="-286" rx="20" ry="7" fill="#ff9fb0" transform="rotate(28 -72 -286)"/>'
            f'<ellipse cx="72" cy="-286" rx="20" ry="7" fill="#ff9fb0" transform="rotate(-28 72 -286)"/></g></g></g>')
    tuft = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{wool}" {S(4)}/>' for x, y, r in [(-24, -356, 20), (0, -366, 22), (24, -356, 20)])
    eyes = (f'<g id="{p}-eyesO"><ellipse cx="-22" cy="-296" rx="15" ry="19" fill="#fff" {S(4)}/><ellipse cx="22" cy="-296" rx="15" ry="19" fill="#fff" {S(4)}/>'
            f'<g id="{p}-pup">' + "".join(f'<circle cx="{x}" cy="-293" r="10" fill="#4a2c1a"/><circle cx="{x + 3}" cy="-298" r="4" fill="#fff"/>' for x in (-22, 22)) + '</g></g>'
            f'<g id="{p}-eyesC" display="none"><path d="M-36,-294 Q-22,-284 -8,-294 M8,-294 Q22,-284 36,-294" fill="none" {S(5)}/></g>'
            f'<g id="{p}-eyesX" display="none"/>')
    brows = f'<path id="{p}-brows" d="M-34,-322 Q-22,-328 -10,-322 M10,-322 Q22,-328 34,-322" fill="none" {S(5)}/>'
    mouths = f'<g transform="translate(0,-214) scale(.75)">{_c._mouths(p, None)}</g>'
    head = (f'<g transform="translate(0,-210)"><g id="{p}-head"><g transform="translate(0,210)">{ears}'
            f'<ellipse cx="0" cy="-280" rx="62" ry="64" fill="{face}" {S()}/>'
            f'<path d="M30,-330 Q66,-290 46,-238 Q70,-290 30,-330 Z" fill="{cool_shadow(face, _c.STYLE["tint"], .3)}" opacity=".6"/>'
            f'{tuft}<ellipse cx="-38" cy="-258" rx="11" ry="7" fill="#ff7f6e" opacity=".45"/><ellipse cx="38" cy="-258" rx="11" ry="7" fill="#ff7f6e" opacity=".45"/>'
            f'{eyes}{brows}<ellipse cx="0" cy="-266" rx="9" ry="6" fill="#6b4a3a"/>{mouths}</g></g></g>')
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="70" ry="12" fill="{_c.STYLE["tint"]}" opacity=".26"/>'
            f'{legs}<g id="{p}-up">{arm("B", 52)}{body}{head}{arm("A", -52)}</g></g>')


def _shd(c, k=.3):
    return cool_shadow(c, _c.STYLE["tint"], k)


def ark(p, o):
    """Noah's ark, side view, keel at y=0. Options: frame=True (being built: ribs, planks appear with fx 'build'),
    ramp=True (a ramp down from the door), door starts open; fx 'door' closes it."""
    wood, dark, roof = "#b8763f", "#8a5a2b", "#7a4a26"
    rim = _c.STYLE["rim"]
    hull = "M-470,-200 Q-480,-40 -380,0 L380,0 Q480,-40 470,-200 Z"
    planks = "".join(f'<path id="{p}-pl{i}" d="M{-470 + i * 4},{-200 + i * 25} L{470 - i * 4},{-200 + i * 25}" stroke="{dark}" stroke-width="5" opacity=".7"/>'
                     for i in range(1, 8))
    ribs = "".join(f'<path d="M{x},-200 Q{x * 1.02:.0f},-60 {x * .82:.0f},0" fill="none" stroke="{dark}" stroke-width="16" stroke-linecap="round"/>'
                   for x in range(-440, 460, 110))
    if o.get("frame"):
        # unfinished: a keel and ribs; each plank row and the house appear in turn (fx: build)
        body = (f'<path d="M-400,0 L400,0" stroke="{_c.INK}" stroke-width="22" stroke-linecap="round"/>'
                f'<path d="M-400,0 L400,0" stroke="{wood}" stroke-width="12" stroke-linecap="round"/>{ribs}'
                + "".join(f'<g id="{p}-pl{i}" opacity="0"><path d="M{-470 + i * 6},{-200 + i * 25 - 12} L{470 - i * 6},{-200 + i * 25 - 12} '
                          f'L{466 - i * 6},{-200 + i * 25 + 12} L{-466 + i * 6},{-200 + i * 25 + 12} Z" fill="{wood if i % 2 else shade_(wood)}" {S(5)}/></g>'
                          for i in range(8))
                + f'<g id="{p}-pl8" opacity="0">{_house(p, wood, dark, roof, rim)}</g>')
    else:
        body = (_house(p, wood, dark, roof, rim)
                + f'<path d="{hull}" fill="{wood}" {S(7)}/>' + planks
                + f'<path d="M-440,-180 Q-450,-60 -370,-14" fill="none" stroke="{rim}" stroke-width="12" stroke-linecap="round" opacity=".6"/>'
                + f'<path d="M300,-190 Q440,-150 400,-20" fill="none" stroke="{_shd(wood)}" stroke-width="40" stroke-linecap="round" opacity=".45"/>'
                + f'<path d="M-470,-200 L470,-200" {S(9)}/>')
        if o.get("ramp"):
            body += (f'<path d="M-60,-192 L-330,14 L-210,30 L60,-192 Z" fill="{shade_(wood)}" {S(6)}/>'
                     + "".join(f'<path d="M{-60 - k * 45},{-192 + k * 34} l{120 - k * 0:.0f},{k * 3:.0f}" stroke="{dark}" stroke-width="5"/>' for k in range(1, 6)))
    return f'<g id="{p}"><ellipse cx="0" cy="6" rx="470" ry="26" fill="{_c.STYLE["tint"]}" opacity=".22"/><g id="{p}-up">{body}</g></g>'


def shade_(c):
    return _c.shade(c, .86)


def _house(p, wood, dark, roof, rim):
    win = "".join(f'<rect x="{x}" y="-330" width="44" height="40" rx="8" fill="#ffd77a" {S(5)}/>' for x in (-250, -170, 130, 210))
    return (f'<rect x="-310" y="-380" width="620" height="190" rx="12" fill="#c98a4a" {S(7)}/>'
            + "".join(f'<path d="M-306,{y} L306,{y}" stroke="{dark}" stroke-width="4" opacity=".5"/>' for y in (-345, -300, -255, -215))
            + f'<path d="M-350,-372 L0,-470 L350,-372 Z" fill="{roof}" {S(7)}/><path d="M-300,-380 L0,-462" stroke="{rim}" stroke-width="8" opacity=".5"/>'
            + win
            + f'<rect x="-60" y="-330" width="120" height="140" fill="#3a2414" {S(6)}/>'          # dark doorway
            + f'<g transform="translate(-60,-330)"><g id="{p}-door" transform="scale(.06,1)"><rect x="0" y="0" width="120" height="140" fill="#a0632e" {S(6)}/>'
            f'<path d="M20,20 L100,20 M20,70 L100,70 M20,120 L100,120" stroke="{dark}" stroke-width="5"/></g></g>')


def elephant(p, o):
    g = o.get("color", "#9aa7c7")
    legs = "".join(f'<rect x="{x}" y="-90" width="40" height="92" rx="16" fill="{g}" {S(5)}/>' for x in (-90, -40, 40, 86))
    body = (f'<ellipse cx="10" cy="-140" rx="130" ry="90" fill="{g}" {S()}/>'
            f'<path d="M60,-200 Q140,-170 120,-80" fill="none" stroke="{_shd(g)}" stroke-width="40" stroke-linecap="round" opacity=".5"/>'
            f'<path d="M136,-150 Q160,-130 150,-110" fill="none" {S(6)}/>')
    head = (f'<path d="M-160,-150 Q-215,-60 -196,-4 Q-180,10 -160,-2 Q-176,-60 -120,-120 Z" fill="{g}" {S()}/>'
            f'<circle cx="-120" cy="-170" r="62" fill="{g}" {S()}/>'
            f'<ellipse cx="-70" cy="-170" rx="50" ry="64" fill="{_c.shade(g, 1.15)}" {S()}/><ellipse cx="-70" cy="-168" rx="30" ry="42" fill="#f2b8c6" opacity=".7"/>'
            + _eye(-140, -188, 9) + f'<path d="M-150,-128 Q-130,-110 -112,-130" fill="none" {S(4)}/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="150" ry="14" fill="{_c.STYLE["tint"]}" opacity=".26"/><g id="{p}-up">{legs}{body}{head}</g></g>'


def giraffe(p, o):
    y_, br = "#f2c14e", "#b8742a"
    legs = "".join(f'<rect x="{x}" y="-150" width="20" height="152" rx="9" fill="{y_}" {S(5)}/>' for x in (-60, -30, 30, 56))
    spots = "".join(f'<circle cx="{x}" cy="{yy}" r="{r}" fill="{br}" opacity=".85"/>' for x, yy, r in
                    [(-30, -190, 14), (10, -170, 12), (40, -196, 11), (-50, -168, 9), (-92, -260, 10), (-100, -320, 9), (-110, -380, 8)])
    body = f'<ellipse cx="0" cy="-180" rx="90" ry="50" fill="{y_}" {S()}/>'
    neck = f'<path d="M-60,-200 L-120,-430 L-84,-440 L-20,-210 Z" fill="{y_}" {S()}/>'
    head = (f'<ellipse cx="-128" cy="-450" rx="50" ry="30" fill="{y_}" {S()}/>'
            f'<path d="M-110,-476 l-4,-30 M-90,-474 l4,-30" {S(6)}/><circle cx="-114" cy="-508" r="7" fill="{br}" {S(3)}/><circle cx="-86" cy="-506" r="7" fill="{br}" {S(3)}/>'
            + _eye(-120, -458, 8) + f'<path d="M-170,-438 Q-160,-430 -150,-438" fill="none" {S(4)}/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="100" ry="12" fill="{_c.STYLE["tint"]}" opacity=".26"/><g id="{p}-up">{legs}{body}{neck}{spots}{head}</g></g>'


def rabbit(p, o):
    c = o.get("color", "#f4ede4")
    return (f'<g id="{p}"><ellipse cx="0" cy="4" rx="50" ry="8" fill="{_c.STYLE["tint"]}" opacity=".26"/><g id="{p}-up">'
            f'<ellipse cx="10" cy="-40" rx="50" ry="40" fill="{c}" {S(5)}/><circle cx="58" cy="-46" r="14" fill="#fff" {S(4)}/>'
            f'<circle cx="-34" cy="-70" r="30" fill="{c}" {S(5)}/>'
            f'<ellipse cx="-44" cy="-124" rx="11" ry="34" fill="{c}" {S(5)} transform="rotate(-12 -44 -124)"/>'
            f'<ellipse cx="-22" cy="-122" rx="11" ry="34" fill="{c}" {S(5)} transform="rotate(10 -22 -122)"/>'
            f'<ellipse cx="-44" cy="-124" rx="5" ry="24" fill="#f7b6c2" transform="rotate(-12 -44 -124)"/>'
            + _eye(-42, -74, 6) + f'<circle cx="-62" cy="-62" r="5" fill="#f08aa0"/></g></g>')


def dove(p, o):
    """A white dove (flies with action 'flap'; wings are the shA / shB joints). leaf=True: olive leaf in its beak."""
    w = "#ffffff"
    wing = lambda n, k: (f'<g transform="translate(6,-40)"><g id="{p}-sh{n}"><path d="M0,0 Q{-20 * k},-70 {50 * k if k > 0 else 40},-96 Q{30 if k > 0 else 20},-40 30,4 Z" '
                         f'fill="{w if n == "A" else _shd(w, .2)}" {S(5)}/></g></g>')
    leaf = (f'<g transform="translate(-62,-44) rotate(-20)"><path d="M0,0 L-14,6" {S(3)}/><ellipse cx="-30" cy="8" rx="20" ry="9" fill="#6db84a" {S(4)}/>'
            f'<path d="M-46,8 L-14,8" stroke="#3e7d2a" stroke-width="3"/></g>') if o.get("leaf") else ""
    return (f'<g id="{p}"><g id="{p}-up">{wing("B", 1)}'
            f'<ellipse cx="0" cy="-40" rx="46" ry="26" fill="{w}" {S(5)}/><path d="M40,-46 L84,-62 L80,-30 Z" fill="{w}" {S(5)}/>'
            f'<circle cx="-40" cy="-58" r="22" fill="{w}" {S(5)}/><path d="M-60,-56 L-76,-50 L-60,-46 Z" fill="#f2a33c" {S(3)}/>'
            + _eye(-46, -62, 5) + leaf + wing("A", 1) + '</g></g>')


def manger(p, o):
    """A wooden feeding box full of hay; baby=True puts baby Jesus in it, wrapped in swaddling clothes."""
    wood, dark = "#b8763f", "#8a5a2b"
    hay = "".join(f'<path d="M{x},-118 l{(x * 7) % 11 - 5},-26" stroke="#e8c45a" stroke-width="6" stroke-linecap="round"/>' for x in range(-110, 120, 14))
    baby = ""
    if o.get("baby"):
        baby = (f'<g id="{p}-up"><ellipse cx="0" cy="-150" rx="78" ry="34" fill="#fffaf0" {S(5)}/>'
                f'<path d="M-60,-160 Q0,-120 60,-160 M-40,-176 Q0,-140 40,-176" fill="none" stroke="#e6dcc8" stroke-width="5"/>'
                f'<circle cx="-62" cy="-164" r="30" fill="#e8b08a" {S(5)}/><path d="M-86,-178 Q-62,-204 -36,-180" fill="#5a3a24" {S(4)}/>'
                f'<path d="M-72,-166 q5,5 10,0 M-58,-166 q5,5 10,0" fill="none" {S(3)}/><path d="M-66,-150 q4,4 8,0" fill="none" {S(3)}/>'
                f'<ellipse cx="-78" cy="-156" rx="6" ry="4" fill="#ff7f6e" opacity=".5"/></g>')
    else:
        baby = f'<g id="{p}-up"></g>'
    glow = '<ellipse cx="0" cy="-130" rx="230" ry="150" fill="#fff6c8" opacity=".28"/>' if o.get("baby") else ""
    return (f'<g id="{p}">{glow}<ellipse cx="0" cy="4" rx="150" ry="14" fill="{_c.STYLE["tint"]}" opacity=".28"/>'
            f'<path d="M-120,0 L-90,-90 M120,0 L90,-90 M-120,-110 L-80,0 M120,-110 L80,0" stroke="{dark}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-130,-120 L130,-120 L110,-60 L-110,-60 Z" fill="{wood}" {S(6)}/>{hay}'
            f'<path d="M-120,-96 L120,-96" stroke="{dark}" stroke-width="5"/>{baby}</g>')


def camel(p, o):
    c = o.get("color", "#d9a45a")
    legs = "".join(f'<rect x="{x}" y="-150" width="22" height="152" rx="10" fill="{c}" {S(5)}/>' for x in (-90, -60, 50, 80))
    body = (f'<path d="M-110,-150 Q-100,-260 -30,-250 Q0,-310 40,-250 Q110,-250 120,-150 Q110,-120 -100,-120 Z" fill="{c}" {S()}/>'
            f'<rect x="-60" y="-250" width="110" height="40" rx="12" fill="#c0392b" {S(5)}/><path d="M-50,-226 L40,-226" stroke="#ffd24a" stroke-width="6"/>')
    neck = f'<path d="M-100,-170 Q-170,-220 -170,-300 L-130,-310 Q-130,-230 -80,-200 Z" fill="{c}" {S()}/>'
    head = (f'<ellipse cx="-180" cy="-318" rx="44" ry="26" fill="{c}" {S()}/><ellipse cx="-150" cy="-340" rx="10" ry="16" fill="{c}" {S(4)}/>'
            + _eye(-178, -326, 7) + f'<path d="M-218,-306 Q-208,-300 -198,-306" fill="none" {S(4)}/>')
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="130" ry="14" fill="{_c.STYLE["tint"]}" opacity=".26"/><g id="{p}-up">{legs}{body}{neck}{head}</g></g>'


def ox(p, o):
    c = o.get("color", "#9c6a48")
    legs = "".join(f'<rect x="{x}" y="-70" width="26" height="72" rx="10" fill="{c}" {S(5)}/>' for x in (-70, -36, 40, 70))
    body = f'<ellipse cx="10" cy="-110" rx="110" ry="60" fill="{c}" {S()}/><ellipse cx="40" cy="-120" rx="40" ry="26" fill="#fff6e5" opacity=".85"/>'
    head = (f'<ellipse cx="-100" cy="-130" rx="44" ry="40" fill="{c}" {S()}/><ellipse cx="-118" cy="-104" rx="30" ry="20" fill="#e8b4a0" {S(4)}/>'
            f'<path d="M-130,-164 Q-150,-196 -128,-200 M-74,-164 Q-56,-196 -78,-200" fill="none" stroke="#f2e4c8" stroke-width="10" stroke-linecap="round"/>'
            + _eye(-112, -138, 7) + _eye(-86, -138, 7))
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="120" ry="12" fill="{_c.STYLE["tint"]}" opacity=".26"/><g id="{p}-up">{legs}{body}{head}</g></g>'


def donkey(p, o):
    c = o.get("color", "#9a9aa6")
    legs = "".join(f'<rect x="{x}" y="-80" width="20" height="82" rx="9" fill="{c}" {S(5)}/>' for x in (-60, -32, 36, 60))
    body = f'<ellipse cx="0" cy="-110" rx="90" ry="46" fill="{c}" {S()}/>'
    head = (f'<path d="M-70,-130 L-120,-210 L-90,-222 L-40,-140 Z" fill="{c}" {S()}/><ellipse cx="-122" cy="-220" rx="40" ry="24" fill="{c}" {S()}/>'
            f'<ellipse cx="-148" cy="-214" rx="16" ry="14" fill="#d8d0d8" {S(4)}/>'
            f'<ellipse cx="-104" cy="-262" rx="10" ry="30" fill="{c}" {S(4)}/><ellipse cx="-86" cy="-258" rx="10" ry="30" fill="{c}" {S(4)}/>' + _eye(-118, -226, 7))
    return f'<g id="{p}"><ellipse cx="0" cy="4" rx="100" ry="12" fill="{_c.STYLE["tint"]}" opacity=".26"/><g id="{p}-up">{legs}{body}{head}</g></g>'


def star(p, o):
    """The bright star (pivot at its centre). Use with action 'float' or fx 'twinkle'."""
    r = 70
    import math
    pts = " ".join(f"{(r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5):.1f},{-(r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5):.1f}" for k in range(10))
    rays = "".join(f'<path d="M0,0 L{300 * math.sin(math.radians(a)):.0f},{-300 * math.cos(math.radians(a)):.0f}" stroke="#fff6c8" stroke-width="10" stroke-linecap="round" opacity=".35"/>'
                   for a in range(0, 360, 30))
    return (f'<g id="{p}"><g id="{p}-up"><circle r="190" fill="#fff6c8" opacity=".18"/><circle r="110" fill="#fff6c8" opacity=".3"/>{rays}'
            f'<polygon points="{pts}" fill="#ffe066" {S(6)}/><polygon points="{pts}" transform="scale(.45)" fill="#fffbe6"/></g></g>')


def cake(p, o):
    """A small birthday cake on a plate with one candle (lit=True: flame + warm glow)."""
    flame = (f'<circle cx="0" cy="-150" r="70" fill="#ffd88a" opacity=".28"/><circle cx="0" cy="-150" r="36" fill="#ffe7a8" opacity=".45"/>'
             f'<path d="M0,-176 Q14,-156 0,-140 Q-14,-156 0,-176 Z" fill="#ffb33c" {S(3)}/><path d="M0,-166 Q6,-156 0,-148 Q-6,-156 0,-166 Z" fill="#fff3c4"/>'
             if o.get("lit") else "")
    return (f'<g id="{p}"><g id="{p}-up"><ellipse cx="0" cy="-6" rx="110" ry="18" fill="#f4f0ea" {S(5)}/>'
            f'<path d="M-80,-90 L80,-90 L80,-14 Q0,0 -80,-14 Z" fill="#f7c6d4" {S(5)}/>'
            f'<path d="M-80,-90 Q-60,-70 -40,-90 Q-20,-70 0,-90 Q20,-70 40,-90 Q60,-70 80,-90" fill="#fff6f0" {S(4)}/>'
            f'<ellipse cx="0" cy="-90" rx="80" ry="16" fill="#fff6f0" {S(4)}/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>' for x, y, c in ((-50, -52, "#ef4b3c"), (-10, -40, "#3fa7f0"), (36, -56, "#43c46b"), (60, -32, "#ffd23f")))
            + f'<rect x="-6" y="-140" width="12" height="50" rx="4" fill="#9fd8ff" {S(3)}/>{flame}</g></g>')


def mirror(p, o):
    """A tall standing mirror (frame + soft reflection sheen). Feet at the floor."""
    return (f'<g id="{p}"><g id="{p}-up"><rect x="-150" y="-760" width="300" height="740" rx="150" fill="#c89a6a" {S(8)}/>'
            f'<rect x="-124" y="-734" width="248" height="690" rx="124" fill="#cfe0ea"/>'
            f'<path d="M-90,-600 L-20,-680 M-96,-520 L30,-660" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".55"/>'
            f'<rect x="-60" y="-24" width="120" height="24" rx="8" fill="#a0784e" {S(6)}/></g></g>')


def boat(p, o):
    """A Galilee fishing boat, side view, keel at y=0 (x12). Options: crew=N dark rowers' silhouettes behind the gunwale
    (default 3; crew=0 none), sail=False hides the mast. Put a puppet before the boat in `chars` to stand it inside the hull."""
    wood, dark = "#9a6a3c", "#6e4724"
    rim = _c.STYLE["rim"]
    hull = "M-380,-170 Q-400,-40 -300,0 L300,0 Q410,-50 420,-190 L380,-170 Z"
    planks = "".join(f'<path d="M{-388 + i * 6},{-140 + i * 34} L{404 - i * 10},{-150 + i * 34}" stroke="{dark}" stroke-width="5" opacity=".7"/>'
                     for i in range(4))
    n = int(o.get("crew", 3))
    crew = ""
    for k, x in enumerate((-250, -120, 170, 290)[:n]):
        h = -228 - (k % 2) * 14
        crew += (f'<path d="M{x - 52},-150 Q{x - 50},{h + 24} {x},{h + 18} Q{x + 50},{h + 24} {x + 52},-150 Z" fill="#2a2f45" {S(5)}/>'
                 f'<circle cx="{x}" cy="{h}" r="30" fill="#2a2f45" {S(5)}/>')
    oars = "".join(f'<path d="M{x},-175 L{x - 150},40" stroke="{_c.INK}" stroke-width="16" stroke-linecap="round"/>'
                   f'<path d="M{x},-175 L{x - 150},40" stroke="#c08a52" stroke-width="8" stroke-linecap="round"/>' for x in (-200, 120))
    mast = ""
    if o.get("sail", True):
        mast = (f'<path d="M40,-160 L40,-700" {S(14)}/><path d="M40,-160 L40,-700" stroke="{wood}" stroke-width="7"/>'
                f'<path d="M-170,-640 L250,-680" {S(12)}/><path d="M-170,-640 L250,-680" stroke="{wood}" stroke-width="6"/>'
                f'<path d="M-160,-640 Q40,-600 240,-676 L236,-650 Q40,-575 -156,-618 Z" fill="#e8dcc0" {S(5)}/>'
                f'<path d="M40,-700 L-330,-170 M40,-700 L400,-185" stroke="{_c.INK}" stroke-width="3" opacity=".6"/>')
    body = (mast + crew + oars + f'<path d="{hull}" fill="{wood}" {S(7)}/>' + planks
            + f'<path d="M-360,-150 Q-370,-50 -290,-12" fill="none" stroke="{rim}" stroke-width="10" stroke-linecap="round" opacity=".5"/>'
            + f'<path d="M-384,-170 L380,-170 L420,-190" fill="none" {S(12)}/><path d="M-384,-170 L380,-170 L420,-190" fill="none" stroke="#b9854f" stroke-width="5"/>')
    return f'<g id="{p}"><ellipse cx="0" cy="6" rx="380" ry="22" fill="{_c.STYLE["tint"]}" opacity=".22"/><g id="{p}-up">{body}</g></g>'


PROPS = {"sheep": sheep, "lion": lion, "bear": bear, "pip": pip, "ark": ark, "elephant": elephant, "giraffe": giraffe,
         "rabbit": rabbit, "dove": dove, "manger": manger, "camel": camel, "ox": ox, "donkey": donkey, "star": star}
PROPS.update({"cake": cake, "mirror": mirror, "boat": boat})
