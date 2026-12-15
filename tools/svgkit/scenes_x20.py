"""x20-manger-quiz: code-drawn props (no paid art).

- child_glow: the young child in the house (Matthew 2:11), shown as a soft golden light, never a manger.
- gift_gold / gift_incense / gift_myrrh: the three named gifts for the counting quiz (pivot at the bottom centre).
"""
INK = "#2a1a10"


def _s(w):
    return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def child_glow(p, o):
    rings = "".join(f'<circle cx="0" cy="-120" r="{r}" fill="#fff1b8" opacity="{a}"/>'
                    for r, a in ((230, .10), (160, .16), (105, .26), (62, .45)))
    return f'<g id="{p}"><g id="{p}-up">{rings}<circle cx="0" cy="-120" r="30" fill="#fffbe6" opacity=".9"/></g></g>'


def gift_gold(p, o):
    coins = "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#ffd23f" {_s(4)}/>' for x, y in ((-40, -112), (-8, -124), (26, -116), (52, -106)))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="-80" y="-100" width="160" height="100" rx="10" fill="#9a5a2a" {_s(6)}/>'
            f'{coins}<path d="M-84,-100 Q0,-150 84,-100" fill="#b8742f" {_s(6)}/>'
            f'<rect x="-84" y="-104" width="168" height="18" rx="6" fill="#e3b341" {_s(5)}/>'
            f'<rect x="-14" y="-74" width="28" height="30" rx="5" fill="#e3b341" {_s(4)}/></g></g>')


def gift_incense(p, o):
    smoke = ('<path d="M0,-190 Q-24,-220 0,-250 Q24,-280 0,-310" fill="none" stroke="#d8d4e8" stroke-width="12" '
             'stroke-linecap="round" opacity=".8"/>')
    return (f'<g id="{p}"><g id="{p}-up">{smoke}'
            f'<path d="M-60,-150 L60,-150 L44,-30 L-44,-30 Z" fill="#c9ccd6" {_s(6)}/>'
            f'<ellipse cx="0" cy="-150" rx="66" ry="16" fill="#e4e6ee" {_s(5)}/>'
            f'<path d="M-30,-160 Q0,-200 30,-160 Z" fill="#c9ccd6" {_s(5)}/>'
            f'<rect x="-40" y="-30" width="80" height="30" rx="8" fill="#a9adbb" {_s(5)}/></g></g>')


def gift_myrrh(p, o):
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<path d="M-34,-200 L34,-200 L34,-170 Q74,-140 64,-60 Q58,0 0,0 Q-58,0 -64,-60 Q-74,-140 -34,-170 Z" fill="#7a3b2a" {_s(6)}/>'
            f'<rect x="-42" y="-222" width="84" height="26" rx="8" fill="#e3b341" {_s(5)}/>'
            f'<path d="M-50,-90 Q0,-70 50,-90" fill="none" stroke="#e3b341" stroke-width="10"/></g></g>')


def register():
    import props
    props.PROPS.setdefault("child_glow", child_glow)
    props.PROPS.setdefault("gift_gold", gift_gold)
    props.PROPS.setdefault("gift_incense", gift_incense)
    props.PROPS.setdefault("gift_myrrh", gift_myrrh)
