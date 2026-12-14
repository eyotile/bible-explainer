"""Parametric, rigged SVG characters for kids' Bible stories (original designs).

Every character shares one skeleton, so every action in engine.js works on every character:
  {p}            root (engine: position, scale, flip, lean/fall)
  {p}-up         upper body (lean, breathing), pivot at the hips
  {p}-hipA/B  -> {p}-kneeA/B             legs
  {p}-shA/B   -> {p}-elA/B -> {p}-handA/B  arms (items hang in the hand group)
  {p}-head       head (eyes O/C/X, {p}-pup pupils, {p}-brows, mouths {p}-m0..m4)
A = screen-left limb, B = screen-right limb. Feet at (0,0); a default character is ~440 units tall.
Build one with character("david", PRESETS["david"]) or your own dict of options.
"""
import math
from palette import mood as _mood, cool_shadow

INK = "#4a2c1a"
STYLE = dict(_mood(None))   # set per shot by set_mood(); read at draw time


def set_mood(name):
    """Ink, rim light and shadow tint for the characters drawn next."""
    global INK
    STYLE.clear(); STYLE.update(_mood(name)); INK = STYLE["ink"]


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def shade(c, f):
    """f<1 darker, f>1 lighter."""
    r, g, b = _hex(c)
    if f < 1:
        r, g, b = (int(v * f) for v in (r, g, b))
    else:
        r, g, b = (int(v + (255 - v) * (f - 1)) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def S(w=6):
    return f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def limb(w, h, fill, rx=None):
    """A rounded limb from (0,0) down to (0,h), with soft shading and a highlight."""
    rx = w / 2 if rx is None else rx
    return (f'<rect x="{-w / 2:.1f}" y="-4" width="{w}" height="{h + 8}" rx="{rx:.1f}" fill="{fill}" {S()}/>'
            f'<rect x="{w * 0.08:.1f}" y="2" width="{w * 0.34:.1f}" height="{h - 4}" rx="{w * 0.17:.1f}" fill="{cool_shadow(fill, STYLE["tint"], .34)}" opacity=".6"/>'
            f'<rect x="{-w * 0.40:.1f}" y="4" width="{w * 0.16:.1f}" height="{h * .72:.1f}" rx="{w * 0.08:.1f}" fill="{STYLE["rim"]}" opacity=".55"/>')


# ----------------------------------------------------------------------------- presets
PRESETS = {
    # ---- Biblyn brand cast: LOCKED. Same face, hair, colours and clothes in every video (see video-studio/brand/cast.md) ----
    "jesus": dict(skin="#dfb08a", hair="flowing", part=True, drape=True, drape_len=.55, hair_color="#4e321f", beard="kind", beard_color="#4e321f",
                  eye="#3a2418", outfit="robe", plain=True, sleeves="wide", cloth="#f1e4c9", cloth2="#c0563a", belt="#7a4a32", feet="sandals"),
    "leah": dict(skin="#e2a882", hair="long", hair_color="#2a1a14", eye="#3a2418", outfit="modern", cloth="#6f8fb8",
                 cloth2="#3b3f5a", feet="shoes"),                       # 20s, the overthinker: anxiety, loneliness, plans
    "sam": dict(skin="#a8704c", hair="short", hair_color="#1d120b", beard="short", beard_color="#1d120b", eye="#2a1a10",
                outfit="modern", cloth="#d98a3c", cloth2="#2f3b4a", feet="shoes"),   # 30s dad, the busy one: work, money, anger
    "eli": dict(skin="#c48a62", hair="short", hair_color="#1d120b", eye="#2a1a10", outfit="modern", cloth="#4a6a5a",
                cloth2="#2f3340", feet="shoes", hoodie=True),            # 19, the guarded one: anger, family, forgiveness
    "maya": dict(skin="#b07850", hair="long", hair_color="#1a100a", eye="#2a1a10", outfit="modern", cloth="#d9708a",
                 cloth2="#3b3f5a", feet="shoes", braids=True),           # 17, the comparer: self-worth, social media
    "nana": dict(skin="#e8b48f", hair="long", hair_color="#d8d2ca", eye="#4a2c1a", outfit="modern", cloth="#b8577a",
                 cloth2="#5a4a6a", feet="shoes", head="scarf", scarf="#f2d8e0"),  # grandmother, the faithful one: wisdom, grief
    "david": dict(skin="#f2b88f", hair="curly", hair_color="#c0602c", eye="#6b3d1f", outfit="tunic", cloth="#fbe9c6",
                  cloth2="#3fa7d6", belt="#8a5a2b", feet="sandals", items={"A": "sling"}, bag=True),
    "goliath": dict(skin="#c98a5e", hair="none", beard="full", beard_color="#3a2418", eye="#3a2418", outfit="armor",
                    cloth="#d9a441", cloth2="#c0392b", belt="#6e4a1e", feet="sandals", head="helmet", bulk=1.45,
                    brows="angry", items={"A": "spear", "B": "shield"}),
    "saul": dict(skin="#e0a57c", hair="short", hair_color="#5a3a24", beard="short", beard_color="#6b4a32", eye="#4a2c1a",
                 outfit="robe", cloth="#c0392b", cloth2="#f1c40f", belt="#f1c40f", head="crown", bulk=1.1),
    "soldier": dict(skin="#e6ad84", hair="short", hair_color="#4a2c1a", beard="short", beard_color="#4a2c1a", eye="#4a2c1a",
                    outfit="tunic", cloth="#c8783c", cloth2="#8a5a2b", belt="#6e4a1e", head="cap", feet="sandals",
                    items={"B": "round_shield"}),
    "noah": dict(skin="#e8b48f", hair="long", hair_color="#f1ece4", beard="full", beard_color="#f4f0e8", eye="#4a2c1a",
                 outfit="robe", cloth="#5f86c9", cloth2="#efd9a3", belt="#8a5a2b", items={"A": "hammer"}),
    "noah_wife": dict(skin="#e3a986", hair="long", hair_color="#9c8e84", eye="#4a2c1a", outfit="robe", cloth="#c8577a",
                      cloth2="#f6d77a", belt="#7a3a4a", head="scarf", scarf="#f2e4c8"),
    "shem": dict(skin="#dfa27a", hair="short", hair_color="#5a3a24", beard="short", beard_color="#5a3a24", eye="#4a2c1a",
                 outfit="tunic", cloth="#6fb26a", cloth2="#f1c40f", belt="#6e4a1e", feet="sandals"),
    "shem_wife": dict(skin="#c98a5e", hair="long", hair_color="#2a1a10", eye="#3a2418", outfit="robe", cloth="#3fb0a8",
                      cloth2="#ffd24a", belt="#2a6a66", head="scarf", scarf="#ffb36b"),
    "mary": dict(skin="#e8b08a", hair="long", hair_color="#3a2418", eye="#4a2c1a", outfit="robe", cloth="#4f8fd8",
                 cloth2="#f2e4c8", belt="#2f5f9a", head="scarf", scarf="#9cc4f2"),
    "joseph": dict(skin="#d9a07a", hair="short", hair_color="#4a2c1a", beard="short", beard_color="#4a2c1a", eye="#4a2c1a",
                   outfit="robe", cloth="#a8743e", cloth2="#e9d8a6", belt="#6e4a1e", head="scarf", scarf="#e6d2a8", items={"A": "staff"}),
    "shepherd": dict(skin="#c98a5e", hair="short", hair_color="#3a2418", beard="short", beard_color="#3a2418", eye="#3a2418",
                     outfit="tunic", cloth="#c8a06a", cloth2="#8a5a2b", belt="#6e4a1e", head="scarf", scarf="#d96a4a", items={"A": "staff"}),
    "shepherd_boy": dict(skin="#e3a986", hair="short", hair_color="#5a3a24", eye="#4a2c1a", outfit="tunic", cloth="#8fb36a",
                         cloth2="#e8c07a", belt="#6e4a1e", head="scarf", scarf="#e8c07a", items={"A": "staff"}, scale_head=1.05),
    "angel": dict(skin="#f2c9a8", hair="long", hair_color="#f4d27a", eye="#4a6aa5", outfit="robe", cloth="#fffaf0", cloth2="#ffd86b",
                  belt="#ffd86b", wings=True, glow=True),
    "wise1": dict(skin="#8a5a3c", hair="short", hair_color="#1d120b", beard="full", beard_color="#1d120b", eye="#1d120b", outfit="robe",
                  cloth="#7a3fa0", cloth2="#ffd24a", belt="#ffd24a", head="turban", turban="#ffd24a", items={"A": "gift_gold"}),
    "wise2": dict(skin="#e0a57c", hair="short", hair_color="#b8b2a8", beard="full", beard_color="#d8d2c8", eye="#4a2c1a", outfit="robe",
                  cloth="#2f8f7a", cloth2="#f6c04a", belt="#f6c04a", head="crown", items={"A": "gift_jar"}),
    "wise3": dict(skin="#c98a5e", hair="short", hair_color="#2a1a10", eye="#2a1a10", outfit="robe", cloth="#c0392b", cloth2="#ffd86b",
                  belt="#ffd86b", head="turban", turban="#3fa7d6", items={"A": "gift_box"}),
    "herod": dict(skin="#e0a57c", hair="short", hair_color="#5a3a24", beard="short", beard_color="#5a3a24", eye="#4a2c1a", outfit="robe",
                  cloth="#6a2c8a", cloth2="#f1c40f", belt="#f1c40f", head="crown", brows="angry", bulk=1.2),
    "teacher": dict(skin="#e3a986", hair="short", hair_color="#e8e4dc", beard="full", beard_color="#ece8e0", eye="#4a2c1a", outfit="robe",
                    cloth="#6f7fa8", cloth2="#f2e4c8", belt="#4a5a80", head="scarf", scarf="#f6f2ea"),
    "jesus12": dict(skin="#d9a07a", hair="short", hair_color="#3a2418", eye="#4a2c1a", outfit="tunic", cloth="#f2e4c8", cloth2="#c0392b",
                    belt="#8a5a2b", feet="sandals", scale_head=1.06),
    "dad": dict(skin="#e3a986", hair="short", hair_color="#3b2416", beard="short", beard_color="#3b2416", eye="#4a2c1a", outfit="modern",
                cloth="#3fa7d6", cloth2="#3b3f5a", feet="shoes"),
    "girl": dict(skin="#c98a5e", hair="long", hair_color="#2a1a10", eye="#3a2418", outfit="modern", cloth="#ff7aa2", cloth2="#5b4a8a",
                 feet="shoes", scale_head=1.08),
    "kid": dict(skin="#f5c6a0", hair="short", hair_color="#3b2416", eye="#3b6ea5", outfit="pajamas", cloth="#5b8def",
                cloth2="#ffd24a", feet="bare", scale_head=1.08),
    "mom": dict(skin="#e8b08a", hair="long", hair_color="#5a3424", eye="#4a2c1a", outfit="modern", cloth="#9b6fd0",
                cloth2="#2f3b66", feet="shoes"),
}


# ----------------------------------------------------------------------------- parts
def _eyes_story(p, eye):
    opened = (f'<g id="{p}-eyesO"><g id="{p}-pup">'
              + "".join(f'<ellipse cx="{x}" cy="-80" rx="10" ry="13" fill="#1d120b"/><circle cx="{x + 3}" cy="-85" r="3.5" fill="#fff"/>' for x in (-30, 30))
              + '</g></g>')
    closed = f'<g id="{p}-eyesC" display="none"><path d="M-42,-78 Q-30,-70 -18,-78 M18,-78 Q30,-70 42,-78" fill="none" {S(5)}/></g>'
    xeyes = f'<g id="{p}-eyesX" display="none"><path d="M-38,-90 L-22,-70 M-22,-90 L-38,-70 M22,-90 L38,-70 M38,-90 L22,-70" {S(5)}/></g>'
    return opened + closed + xeyes


def _eyes(p, eye, scale=1.0):
    def eye_at(x):
        return (f'<ellipse cx="{x}" cy="-82" rx="18" ry="22" fill="#fff" {S(4)}/>'
                f'<circle cx="{x + 2}" cy="-79" r="12" fill="{eye}"/>'
                f'<circle cx="{x + 2}" cy="-79" r="7" fill="#1d120b"/>'
                f'<circle cx="{x + 6}" cy="-85" r="4.5" fill="#fff"/><circle cx="{x - 2}" cy="-73" r="2.2" fill="#fff"/>')
    opened = (f'<g id="{p}-eyesO"><ellipse cx="-30" cy="-82" rx="18" ry="22" fill="#fff" {S(4)}/>'
              f'<ellipse cx="30" cy="-82" rx="18" ry="22" fill="#fff" {S(4)}/>'
              f'<g id="{p}-pup">'
              + "".join(f'<circle cx="{x + 2}" cy="-79" r="12" fill="{eye}"/><circle cx="{x + 2}" cy="-79" r="7" fill="#1d120b"/>'
                        f'<circle cx="{x + 6}" cy="-85" r="4.5" fill="#fff"/><circle cx="{x - 2}" cy="-73" r="2.2" fill="#fff"/>'
                        for x in (-30, 30)) + '</g></g>')
    closed = (f'<g id="{p}-eyesC" display="none"><path d="M-46,-80 Q-30,-68 -14,-80 M14,-80 Q30,-68 46,-80" fill="none" {S(5)}/></g>')
    xeyes = (f'<g id="{p}-eyesX" display="none"><path d="M-42,-94 L-18,-70 M-18,-94 L-42,-70 M18,-94 L42,-70 M42,-94 L18,-70" {S(6)}/></g>')
    return opened + closed + xeyes


def _mouths(p, beard):
    lip = "#7a2d22"
    m0 = f'<path id="{p}-m0" d="M-16,-36 Q0,-24 16,-36" fill="none" {S(5)}/>'
    m1 = (f'<path id="{p}-m1" display="none" d="M-12,-38 Q0,-42 12,-38 Q9,-26 0,-25 Q-9,-26 -12,-38 Z" fill="{lip}" {S(4)}/>')
    m2 = (f'<g id="{p}-m2" display="none"><path d="M-15,-40 Q0,-45 15,-40 Q13,-18 0,-17 Q-13,-18 -15,-40 Z" fill="{lip}" {S(4)}/>'
          f'<ellipse cx="0" cy="-23" rx="8" ry="4" fill="#e8746a"/></g>')
    m3 = (f'<g id="{p}-m3" display="none"><path d="M-24,-42 Q0,-48 24,-42 Q20,-10 0,-8 Q-20,-10 -24,-42 Z" fill="{lip}" {S(5)}/>'
          f'<path d="M-18,-41 Q0,-45 18,-41 L16,-35 Q0,-38 -16,-35 Z" fill="#fff"/><ellipse cx="0" cy="-16" rx="11" ry="5" fill="#e8746a"/></g>')
    m4 = f'<path id="{p}-m4" display="none" d="M-14,-28 Q0,-38 14,-28" fill="none" {S(5)}/>'
    m5 = f'<ellipse id="{p}-m5" display="none" cx="0" cy="-32" rx="9" ry="12" fill="{lip}" {S(4)}/>'
    m6 = f'<path id="{p}-m6" display="none" d="M-14,-33 Q0,-30 14,-33" fill="none" {S(6)}/>'          # M B P: lips pressed
    m7 = f'<ellipse id="{p}-m7" display="none" cx="0" cy="-31" rx="6" ry="8" fill="{lip}" {S(4)}/>'     # W OO: pucker
    m8 = (f'<g id="{p}-m8" display="none"><path d="M-13,-38 Q0,-41 13,-38 Q10,-27 0,-27 Q-10,-27 -13,-38 Z" fill="{lip}" {S(4)}/>'
          f'<path d="M-10,-38 L10,-38 L9,-33 L-9,-33 Z" fill="#fff"/></g>')                               # F V: teeth on lip
    return m0 + m1 + m2 + m3 + m4 + m5 + m6 + m7 + m8


def _hair_back(o):
    st, c = o.get("hair", "short"), o.get("hair_color", "#4a2c1a")
    if st == "curly":
        return "".join(f'<circle cx="{86 * math.cos(a):.1f}" cy="{-88 + 82 * math.sin(a):.1f}" r="30" fill="{c}" {S()}/>'
                       for a in [math.radians(d) for d in range(150, 392, 20)])
    if st == "flowing":
        # Biblyn Jesus: fuller wavy hair to the shoulders, wider than the face, warm highlight strands
        hl = shade(c, 1.45)
        return (f'<path d="M-92,-110 Q-110,-30 -104,30 Q-110,58 -88,70 Q-74,56 -62,68 Q-50,52 -40,60 L40,60 Q50,52 62,68 Q74,56 88,70 '
                f'Q110,58 104,30 Q110,-30 92,-110 Z" fill="{c}" {S()}/>'
                + "".join(f'<path d="M{x},-60 Q{x + d * 10},0 {x - d * 3},{52}" fill="none" stroke="{hl}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
                          for x, d in ((-90, -1), (90, 1))))
    if st == "long":
        return (f'<path d="M-86,-100 Q-100,20 -70,40 L70,40 Q100,20 86,-100 Z" fill="{c}" {S()}/>'
                f'<path d="M-60,-20 Q-70,20 -56,34" fill="none" stroke="{shade(c, .75)}" stroke-width="5"/>')
    return ""


def _hair_front(o):
    st, c = o.get("hair", "short"), o.get("hair_color", "#4a2c1a")
    hl = shade(c, 1.35)
    if st == "curly":
        return ("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {S(5)}/>'
                        for x, y, r in [(-62, -132, 26), (-34, -154, 28), (0, -162, 29), (34, -154, 28), (62, -132, 26),
                                        (-80, -106, 20), (80, -106, 20)])
                + "".join(f'<path d="M{x - 8},{y - 6} Q{x},{y - 14} {x + 8},{y - 6}" fill="none" stroke="{hl}" stroke-width="4" stroke-linecap="round"/>'
                          for x, y in [(-34, -158), (0, -166), (34, -158)]))
    if st == "long" and o.get("braids"):
        bead = "".join(f'<ellipse cx="{d * 74}" cy="{-40 + j * 26}" rx="15" ry="16" fill="{c}" {S(4)}/>' for d in (-1, 1) for j in range(6))
        return (f'<path d="M-84,-96 Q-90,-170 0,-174 Q90,-170 84,-96 Q60,-140 0,-136 Q-50,-138 -84,-96 Z" fill="{c}" {S()}/>'
                f'<path d="M-40,-150 Q-10,-164 24,-156" fill="none" stroke="{hl}" stroke-width="6" stroke-linecap="round" opacity=".8"/>' + bead
                + "".join(f'<circle cx="{d * 74}" cy="{-40 + 6 * 26 - 6}" r="7" fill="#ffd23f" {S(3)}/>' for d in (-1, 1)))
    if st in ("long", "flowing") and o.get("part"):
        # middle part: two sweeps falling from the crown down both sides of the face (the classic Jesus look)
        return (f'<path d="M-86,-104 Q-90,-176 0,-178 Q90,-176 86,-104 Q62,-150 8,-156 L0,-146 L-8,-156 Q-62,-150 -86,-104 Z" fill="{c}" {S()}/>'
                + "".join(f'<path d="M0,-150 Q{d * 56},-150 {d * 80},-118 Q{d * 90},-80 {d * 92},-30 Q{d * 104},-100 {d * 92},-140 Q{d * 60},-180 0,-176 Z" fill="{c}" {S()}/>'
                        for d in (-1, 1))
                + "".join(f'<path d="M{d * 14},-164 Q{d * 52},-150 {d * 70},-104" fill="none" stroke="{hl}" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
                          for d in (-1, 1)))
    if st in ("short", "long"):
        return (f'<path d="M-84,-96 Q-90,-170 0,-174 Q90,-170 84,-96 Q60,-140 0,-136 Q-50,-138 -84,-96 Z" fill="{c}" {S()}/>'
                f'<path d="M-40,-150 Q-10,-164 24,-156" fill="none" stroke="{hl}" stroke-width="6" stroke-linecap="round" opacity=".8"/>')
    return ""


def _beard(o):
    b, c = o.get("beard"), o.get("beard_color", "#4a2c1a")
    if b == "full":
        return (f'<path d="M-80,-80 Q-90,40 0,58 Q90,40 80,-80 Q60,-30 0,-34 Q-60,-30 -80,-80 Z" fill="{c}" {S()}/>'
                f'<path d="M-30,10 Q-20,30 -4,36 M30,10 Q20,30 4,36" fill="none" stroke="{shade(c, 1.5)}" stroke-width="4"/>')
    if b == "kind":
        # a full but neat beard along the jaw, leaving the cheeks and smile clear
        return (f'<path d="M-76,-44 Q-80,18 -38,44 Q0,62 38,44 Q80,18 76,-44 Q60,-20 30,-16 Q14,-28 0,-26 Q-14,-28 -30,-16 Q-60,-20 -76,-44 Z" fill="{c}" {S(5)}/>'
                f'<path d="M-22,22 Q-12,34 -4,40 M22,22 Q12,34 4,40" fill="none" stroke="{shade(c, 1.45)}" stroke-width="4" stroke-linecap="round"/>')
    if b == "short":
        return f'<path d="M-74,-60 Q-74,10 0,20 Q74,10 74,-60 Q50,-20 0,-22 Q-50,-20 -74,-60 Z" fill="{c}" {S(5)}/>'
    return ""


def _headwear(o):
    h = o.get("head")
    if h == "helmet":
        return (f'<path d="M-90,-104 Q-92,-206 0,-212 Q92,-206 90,-104 L72,-106 Q66,-170 0,-174 Q-66,-170 -72,-106 Z" fill="#e0ac4a" {S()}/>'
                f'<path d="M-60,-178 Q0,-200 60,-178" fill="none" stroke="#fff3c4" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
                f'<path d="M-84,-108 L-90,-40 L-66,-44 L-64,-106 Z M84,-108 L90,-40 L66,-44 L64,-106 Z" fill="#e0ac4a" {S()}/>'
                f'<path d="M-56,-204 Q0,-310 70,-210 Q44,-250 0,-252 Q-34,-248 -56,-204 Z" fill="#d6402f" {S()}/>')
    if h == "crown":
        return (f'<path d="M-62,-150 L-62,-200 L-36,-174 L-14,-214 L0,-178 L14,-214 L36,-174 L62,-200 L62,-150 Z" fill="#f4c430" {S()}/>'
                + "".join(f'<circle cx="{x}" cy="-160" r="7" fill="{col}" {S(3)}/>' for x, col in [(-36, "#e74c3c"), (0, "#3498db"), (36, "#2ecc71")]))
    if h == "scarf":
        c = o.get("scarf", "#f2e4c8")
        return (f'<path d="M-92,-80 Q-100,-190 0,-196 Q100,-190 92,-80 Q96,-20 76,10 Q70,-90 60,-120 Q0,-150 -60,-120 Q-70,-90 -76,10 Q-96,-20 -92,-80 Z" fill="{c}" {S()}/>'
                f'<path d="M-50,-170 Q0,-186 50,-170" fill="none" stroke="{shade(c, 1.2)}" stroke-width="8" stroke-linecap="round" opacity=".7"/>')
    if h == "turban":
        c = o.get("turban", "#ffd24a")
        return (f'<path d="M-92,-110 Q-100,-200 0,-206 Q100,-200 92,-110 Q60,-128 0,-130 Q-60,-128 -92,-110 Z" fill="{c}" {S()}/>'
                + "".join(f'<path d="M-86,{y} Q0,{y - 26} 86,{y}" fill="none" stroke="{shade(c, .8)}" stroke-width="6"/>' for y in (-140, -166))
                + f'<circle cx="0" cy="-150" r="13" fill="#e74c3c" {S(4)}/>')
    if h == "cap":
        return (f'<path d="M-86,-110 Q-86,-190 0,-192 Q86,-190 86,-110 Z" fill="#b5651d" {S()}/>'
                f'<path d="M-90,-112 L90,-112" {S(8)}/>')
    return ""


def _head(p, o):
    skin, eye = o["skin"], o.get("eye", "#4a2c1a")
    blush = '<ellipse cx="-50" cy="-48" rx="15" ry="10" fill="#ff7f6e" opacity=".38"/><ellipse cx="50" cy="-48" rx="15" ry="10" fill="#ff7f6e" opacity=".38"/>'
    brows = {"angry": f'<path id="{p}-brows" d="M-50,-118 L-14,-104 M14,-104 L50,-118" {S(10)}/>'}.get(
        o.get("brows"), f'<path id="{p}-brows" d="M-46,-114 Q-30,-122 -14,-114 M14,-114 Q30,-122 46,-114" fill="none" {S(7)}/>')
    sc = o.get("scale_head", 1.0)
    return (f'<g transform="translate(0,-250)"><g id="{p}-head"><g transform="scale({sc},{sc * (1.1 if o.get("style") == "storybook" else 1.0):.3f})">'
            f'<rect x="-16" y="-30" width="32" height="36" fill="{skin}" {S()}/>'
            + f'<g transform="translate(0,-150)"><g id="{p}-hairB"><g transform="translate(0,150)">{_hair_back(o)}</g></g></g>'
            + f'<ellipse cx="-84" cy="-80" rx="15" ry="19" fill="{skin}" {S()}/><ellipse cx="84" cy="-80" rx="15" ry="19" fill="{skin}" {S()}/>'
            f'<ellipse cx="0" cy="-88" rx="84" ry="86" fill="{skin}" {S()}/>'
            f'<path d="M40,-150 Q80,-110 66,-40 Q50,-10 20,-6 Q70,-60 40,-150 Z" fill="{cool_shadow(skin, STYLE["tint"], .3)}" opacity=".55"/>'
            f'<path d="M-62,-148 Q-92,-100 -74,-40 Q-84,-100 -56,-146 Z" fill="{STYLE["rim"]}" opacity=".6"/>'
            + f'<g id="{p}-face">' + (blush.replace('.38', '.22') if o.get('style') == 'storybook' else blush) + (_eyes_story(p, eye) if o.get('style') == 'storybook' else _eyes(p, eye)) + brows
            + f'<g id="{p}-tears" display="none"><path d="M-34,-62 q-9,18 0,26 q9,-8 0,-26 Z M34,-62 q-9,18 0,26 q9,-8 0,-26 Z" fill="#8fd8ff" {S(3)}/></g>'
            + f'<path d="M-4,-62 Q8,-54 -2,-48" fill="none" {S(4)}/>'
            + f'<g transform="translate(0,-60)"><g id="{p}-beard"><g transform="translate(0,60)">{_beard(o)}</g></g></g>' + _mouths(p, o.get("beard")) + '</g>'
            + f'<g id="{p}-hairF">{_hair_front(o)}</g>' + _headwear(o)
            + f'<g id="{p}-stars" display="none">'
            + "".join(f'<path id="{p}-star{i}" d="M0,-18 L6,-6 18,0 6,6 0,18 -6,6 -18,0 -6,-6 Z" fill="#ffe066" {S(3)}/>' for i in range(3))
            + '</g></g></g></g>')


def _item(p, kind, side):
    if kind == "sling":
        return (f'<g id="{p}-sling"><path d="M-3,0 Q-14,56 -8,108 M3,0 Q14,56 8,108" fill="none" stroke="#8a5a2b" stroke-width="7" stroke-linecap="round"/>'
                f'<ellipse cx="0" cy="116" rx="20" ry="13" fill="#8a5a2b" {S(5)}/>'
                f'<circle id="{p}-sstone" cx="0" cy="108" r="11" fill="#aab0b8" {S(4)}/></g>')
    if kind == "spear":
        return (f'<g id="{p}-spear" transform="rotate(-8)"><rect x="-8" y="-300" width="16" height="560" rx="7" fill="#9b6a3c" {S()}/>'
                f'<path d="M0,-400 L24,-300 L-24,-300 Z" fill="#f3d27a" {S()}/></g>')
    if kind == "shield":
        return (f'<g><circle cx="0" cy="20" r="92" fill="#e0ac4a" {S()}/><circle cx="0" cy="20" r="66" fill="none" stroke="#fff0b8" stroke-width="9" opacity=".8"/>'
                f'<circle cx="0" cy="20" r="22" fill="#c0392b" {S()}/></g>')
    if kind == "round_shield":
        return (f'<g><circle cx="0" cy="10" r="58" fill="#b5651d" {S()}/><circle cx="0" cy="10" r="16" fill="#f4c430" {S()}/>'
                f'<path d="M-58,10 L58,10 M0,-48 L0,68" stroke="#7a4a22" stroke-width="5"/></g>')
    if kind == "gift_gold":
        return (f'<g><rect x="-34" y="0" width="68" height="46" rx="6" fill="#f4c430" {S(5)}/><path d="M-34,0 Q0,-30 34,0" fill="#ffd86b" {S(5)}/>'
                f'<rect x="-6" y="12" width="12" height="14" fill="#a8741c"/></g>')
    if kind == "gift_jar":
        return (f'<g><path d="M-20,0 L20,0 L28,40 Q0,60 -28,40 Z" fill="#c98a5e" {S(5)}/><rect x="-14" y="-16" width="28" height="18" rx="5" fill="#f6c04a" {S(4)}/>'
                f'<path d="M-22,22 L22,22" stroke="#f6c04a" stroke-width="6"/></g>')
    if kind == "gift_box":
        return (f'<g><rect x="-30" y="0" width="60" height="50" rx="8" fill="#3fa7d6" {S(5)}/><path d="M0,0 L0,50 M-30,22 L30,22" stroke="#ffd86b" stroke-width="8"/>'
                f'<circle cx="0" cy="0" r="9" fill="#ffd86b" {S(3)}/></g>')
    if kind == "phone":
        return (f'<g transform="rotate(-10)"><rect x="-18" y="-34" width="36" height="64" rx="8" fill="#2a2d3a" {S(4)}/>'
                f'<rect x="-13" y="-27" width="26" height="48" rx="4" fill="#8fd0f0"/></g>')
    if kind == "hammer":
        return (f'<g id="{p}-hammer"><rect x="-6" y="-10" width="12" height="70" rx="5" fill="#9b6a3c" {S(5)}/>'
                f'<rect x="-26" y="52" width="52" height="26" rx="6" fill="#8a96a8" {S(5)}/></g>')
    if kind == "staff":
        return f'<g id="{p}-staff"><path d="M0,-240 Q0,-290 30,-290 Q54,-288 50,-262" fill="none" stroke="#8a5a2b" stroke-width="14" stroke-linecap="round"/><rect x="-7" y="-240" width="14" height="440" rx="7" fill="#9b6a3c" {S(5)}/></g>'
    return ""


def _torso(p, o, w):
    out, c1, c2, belt = o.get("outfit", "tunic"), o.get("cloth", "#fbe9c6"), o.get("cloth2", "#3fa7d6"), o.get("belt", "#8a5a2b")
    sh = cool_shadow(c1, STYLE["tint"], .32)
    rim = f'<path d="M{-w + 4},-246 Q{-w - 2},-200 {-w + 2},-150" fill="none" stroke="{STYLE["rim"]}" stroke-width="9" stroke-linecap="round" opacity=".55"/>'

    def hem(d, stripe=""):   # lower cloth swings on its own (follow-through), pivot at the belt
        return (f'<g transform="translate(0,-172)"><g id="{p}-hem"><g transform="translate(0,172)">'
                f'<path d="{d}" fill="{c1}" {S()}/>{stripe}</g></g></g>')
    if out == "armor":
        scales = "".join(f'<path d="M{x - 14},{y} Q{x},{y + 18} {x + 14},{y}" fill="none" stroke="{shade(c1, .7)}" stroke-width="4"/>'
                         for y in range(-238, -150, 20) for x in range(int(-w + 18 + ((y // 20) % 2) * 14), int(w - 10), 28))
        return (f'<path d="M{-w - 20},-250 Q0,-290 {w + 20},-250 L{w + 30},-60 L{-w - 30},-60 Z" fill="{c2}" {S()}/>'
                f'<path d="M{-w},-250 Q0,-266 {w},-250 L{w - 6},-140 Q0,-132 {-w + 6},-140 Z" fill="{c1}" {S()}/>{scales}'
                f'<path d="M{-w},-250 Q0,-266 {w},-250 L{w - 6},-140 Q0,-132 {-w + 6},-140 Z" fill="none" {S()}/>'
                f'<rect x="{-w}" y="-150" width="{2 * w}" height="20" rx="8" fill="{belt}" {S()}/>'
                + "".join(f'<rect x="{x}" y="-132" width="{w * .42:.0f}" height="52" rx="7" fill="{c2}" {S(5)}/>'
                          for x in [int(-w + i * w * .48) for i in range(4)]))
    if out == "robe" and o.get("plain"):
        sk = o["skin"]
        return (hem(f"M{-w - 8},-182 L{w + 8},-182 L{w + 26},-14 Q0,-4 {-w - 26},-14 Z",
                    f'<path d="M{w * .5:.0f},-176 L{w + 12},-20" stroke="{sh}" stroke-width="16" opacity=".45"/>')
                + f'<path d="M{-w},-250 Q0,-264 {w},-250 L{w + 8},-170 L{-w - 8},-170 Z" fill="{c1}" {S()}/>'
                f'<path d="M{w * .3:.0f},-250 L{w * .5:.0f},-172" stroke="{sh}" stroke-width="16" opacity=".45"/>{rim}'
                f'<path d="M-20,-258 L0,-222 L20,-258 Z" fill="{sk}" {S(5)}/><path d="M-6,-226 L6,-214 M6,-226 L-6,-214" {S(4)}/>'
                f'<rect x="{-w - 2}" y="-178" width="{2 * w + 4}" height="16" rx="7" fill="{belt}" {S()}/>')
    if out == "robe":
        return (hem(f"M{-w - 8},-182 L{w + 8},-182 L{w + 26},-14 Q0,-4 {-w - 26},-14 Z",
                    f'<path d="M{w * .5:.0f},-176 L{w + 12},-20" stroke="{sh}" stroke-width="16" opacity=".5"/><path d="M-14,-176 L-8,-20 M14,-176 L8,-20" stroke="{c2}" stroke-width="14"/>')
                + f'<path d="M{-w},-250 Q0,-264 {w},-250 L{w + 8},-170 L{-w - 8},-170 Z" fill="{c1}" {S()}/>'
                f'<path d="M{w * .3:.0f},-250 L{w * .5:.0f},-172" stroke="{sh}" stroke-width="16" opacity=".5"/>{rim}'
                f'<path d="M-24,-254 L-14,-172 M24,-254 L14,-172" stroke="{c2}" stroke-width="14"/>'
                f'<rect x="{-w - 2}" y="-176" width="{2 * w + 4}" height="18" rx="8" fill="{belt}" {S()}/>')
    if out == "modern" and o.get("hoodie"):
        hood = (f'<path d="M-46,-262 Q0,-300 46,-262 Q30,-236 0,-234 Q-30,-236 -46,-262 Z" fill="{shade(c1, .85)}" {S(5)}/>'
                f'<path d="M-12,-238 L-16,-196 M12,-238 L16,-196" stroke="#f2efe8" stroke-width="5" stroke-linecap="round"/>')
        pocket = f'<path d="M{-w * .6:.0f},-170 L{w * .6:.0f},-170 L{w * .7:.0f},-128 L{-w * .7:.0f},-128 Z" fill="{shade(c1, .9)}" {S(4)}/>'
        return (f'<path d="M{-w},-252 Q0,-266 {w},-252 L{w + 4},-118 Q0,-108 {-w - 4},-118 Z" fill="{c1}" {S()}/>{pocket}'
                f'<path d="M{w * .25:.0f},-250 L{w * .6:.0f},-120" stroke="{sh}" stroke-width="18" opacity=".45"/>{rim}{hood}')
    if out in ("modern", "pajamas"):
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c2}"/>' for x in range(-36, 40, 24) for y in range(-230, -130, 28)) if out == "pajamas" else ""
        return (f'<path d="M{-w},-252 Q0,-266 {w},-252 L{w + 4},-118 Q0,-108 {-w - 4},-118 Z" fill="{c1}" {S()}/>{dots}'
                f'<path d="M{w * .25:.0f},-250 L{w * .6:.0f},-120" stroke="{sh}" stroke-width="18" opacity=".45"/>{rim}'
                f'<path d="M-22,-256 Q0,-236 22,-256" fill="none" {S(5)}/>')
    # tunic
    sash = (f'<path d="M{-w + 6},-246 L{-w + 20},-256 L{w + 6},-150 L{w - 8},-138 Z" fill="{c2}" {S(5)}/>'
            if c2 else "")
    bag = (f'<rect x="{w - 14}" y="-160" width="46" height="42" rx="12" fill="#a0632e" {S(5)}/>'
           f'<path d="M{w - 14},-146 Q{w + 9},-136 {w + 32},-146" fill="none" {S(4)}/>') if o.get("bag") else ""
    return (f'<path d="M{-w},-252 Q0,-266 {w},-252 L{w + 8},-166 L{-w - 8},-166 Z" fill="{c1}" {S()}/>'
            f'<path d="M{w * .3:.0f},-250 L{w * .62:.0f},-168" stroke="{sh}" stroke-width="18" opacity=".45"/>{rim}'
            + hem(f"M{-w - 9},-176 L{w + 9},-176 L{w + 18},-96 Q0,-86 {-w - 18},-96 Z",
                  f'<path d="M{w * .62:.0f},-174 L{w + 10},-100" stroke="{sh}" stroke-width="18" opacity=".45"/>')
            + f''
            f'<path d="M-20,-256 L0,-228 L20,-256" fill="none" {S(5)}/>{sash}'
            f'<rect x="{-w - 6}" y="-178" width="{2 * w + 12}" height="18" rx="8" fill="{belt}" {S()}/>{bag}')


def character(p, o):
    bulk = o.get("bulk", 1.0) * (.86 if o.get("style") == "storybook" else 1.0)
    w = 56 * bulk                     # half torso width
    skin = o["skin"]
    out = o.get("outfit", "tunic")
    legc = {"modern": o.get("cloth2", "#2f3b66"), "pajamas": o.get("cloth", "#5b8def")}.get(out, skin)
    feet = o.get("feet", "sandals")
    footc = {"sandals": "#8a5a2b", "shoes": "#3b2a22", "bare": skin}.get(feet, "#8a5a2b")
    lw = 30 * bulk                    # leg width
    hose_on = o.get("hose", True)     # rubber-hose limbs: one curved stroke per limb, bent by engine.js each frame

    def hose(n, w_, col, k):
        """Placeholder paths (outline, fill, coloured shadow, rim); engine.js writes their 'd' from the joint angles."""
        if not hose_on:
            return ""
        return (f'<g id="{p}-hose{k}{n}" class="hose">'
                f'<path d="M0,0" fill="none" stroke="{INK}" stroke-width="{w_ + 12:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M0,0" fill="none" stroke="{col}" stroke-width="{w_:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M0,0" fill="none" stroke="{cool_shadow(col, STYLE["tint"], .34)}" stroke-width="{w_ * .42:.1f}" stroke-linecap="round" opacity=".32" transform="translate({w_ * .2:.1f},0)"/>'
                f'<path d="M0,0" fill="none" stroke="{STYLE["rim"]}" stroke-width="{w_ * .12:.1f}" stroke-linecap="round" opacity=".45" transform="translate({-w_ * .3:.1f},0)"/></g>')

    def seg(w_, h, col):
        return "" if hose_on else limb(w_, h, col)

    def hands(n, has_item):
        r = 14 * bulk * (1.3 if o.get("sleeves") == "wide" else 1.0)
        fist = (f'<circle cx="0" cy="0" r="{r:.0f}" fill="{skin}" {S()}/><path d="M{-r * .6:.1f},{-r * .1:.1f} Q0,{r * .5:.1f} {r * .6:.1f},{-r * .1:.1f}" fill="none" {S(3)}/>')
        shapes = {
            "rest": fist if has_item else f'<circle cx="0" cy="0" r="{r:.0f}" fill="{skin}" {S()}/>',
            "fist": fist,
            "point": (f'<rect x="{-r * .32:.1f}" y="{r * .2:.1f}" width="{r * .64:.1f}" height="{r * 2:.1f}" rx="{r * .32:.1f}" fill="{skin}" {S(5)}/>'
                      f'<circle cx="0" cy="0" r="{r:.0f}" fill="{skin}" {S()}/>'),
            "open": ("".join(f'<rect x="{x - r * .2:.1f}" y="{r * .1:.1f}" width="{r * .4:.1f}" height="{r * 1.35:.1f}" rx="{r * .2:.1f}" fill="{skin}" {S(4)} transform="rotate({a} 0 0)"/>'
                             for x, a in ((-r * .55, 14), (-r * .18, 4), (r * .2, -4), (r * .58, -14)))
                     + f'<ellipse cx="0" cy="0" rx="{r * 1.05:.1f}" ry="{r:.1f}" fill="{skin}" {S()}/>'),
        }
        return "".join(f'<g id="{p}-hand{n}-{k}"{"" if k == "rest" else " display=\"none\""}>{v}</g>' for k, v in shapes.items())

    def leg(n, x):
        straps = (f'<path d="M{-lw / 2},32 L{lw / 2},38 M{-lw / 2},46 L{lw / 2},52" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/>'
                  if feet == "sandals" else "")
        greave = (f'<rect x="{-lw / 2 - 4:.0f}" y="2" width="{lw + 8:.0f}" height="46" rx="10" fill="#e0ac4a" {S(5)}/>' if out == "armor" else "")
        return (f'<g transform="translate({x:.0f},-120)">{hose(n, lw * .96, legc, "L")}<g id="{p}-hip{n}">{seg(lw, 62, legc)}'
                f'<g transform="translate(0,62)"><g id="{p}-knee{n}">{seg(lw * .92, 52, legc)}{straps}{greave}'
                f'<path d="M{-lw / 2 - 4:.0f},50 Q{-lw / 2 - 6:.0f},66 {-lw / 2 + 6:.0f},66 L{lw / 2 + 22:.0f},66 Q{lw / 2 + 32:.0f},58 {lw / 2 + 14:.0f},50 Z" fill="{footc}" {S()}/>'
                f'</g></g></g></g>')

    def arm(n, x):
        it = o.get("items", {}).get(n)
        sleeve = ((f'<path d="M-{18 * bulk:.0f},-12 Q0,-22 {18 * bulk:.0f},-12 L{34 * bulk:.0f},74 Q0,86 -{34 * bulk:.0f},74 Z" fill="{o.get("cloth", "#fbe9c6")}" {S(5)}/>'
                   f'<path d="M-{30 * bulk:.0f},70 Q0,80 {30 * bulk:.0f},70" fill="none" stroke="{cool_shadow(o.get("cloth", "#fbe9c6"), STYLE["tint"], .3)}" stroke-width="7" opacity=".6"/>')
                  if o.get("sleeves") == "wide" else
                  f'<path d="M-{17 * bulk:.0f},-10 Q0,-20 {17 * bulk:.0f},-10 L{15 * bulk:.0f},30 Q0,36 -{15 * bulk:.0f},30 Z" fill="{o.get("cloth", "#fbe9c6")}" {S(5)}/>'
                  if out in ("tunic", "robe", "modern", "pajamas") else f'<ellipse cx="0" cy="2" rx="{24 * bulk:.0f}" ry="18" fill="#e0ac4a" {S(5)}/>')
        return (f'<g transform="translate({x:.0f},-238)">{hose(n, 21 * bulk, skin, "A")}<g id="{p}-sh{n}">{seg(22 * bulk, 56, skin)}{sleeve}'
                f'<g transform="translate(0,56)"><g id="{p}-el{n}">{seg(20 * bulk, 50, skin)}'
                f'<g transform="translate(0,54)"><g id="{p}-hand{n}">{hands(n, bool(it))}{_item(p, it, n)}</g></g>'
                f'</g></g></g></g>')

    shadow = f'<ellipse cx="0" cy="4" rx="{70 * bulk:.0f}" ry="14" fill="{STYLE["tint"]}" opacity=".28"/>'
    legs_first = out != "robe"
    legs = leg("B", 22 * bulk) + leg("A", -22 * bulk)
    wings = ""
    if o.get("wings"):
        feather = lambda k: (f'<path d="M0,0 Q{k * 150},-150 {k * 210},-60 Q{k * 190},-40 {k * 200},-10 Q{k * 170},10 {k * 180},40 '
                             f'Q{k * 140},50 {k * 140},80 Q{k * 70},40 0,20 Z" fill="#fffdf6" {S(5)}/>'
                             f'<path d="M{k * 40},-20 Q{k * 120},-90 {k * 180},-50 M{k * 40},10 Q{k * 110},-30 {k * 170},10" fill="none" stroke="#e6dcc8" stroke-width="5"/>')
        wings = f'<g transform="translate(0,-220)"><g id="{p}-wings">{feather(-1)}{feather(1)}</g></g>'
    glow = (f'<ellipse cx="0" cy="-230" rx="{230 * bulk:.0f}" ry="270" fill="#fff6c8" opacity=".35"/>'
            f'<ellipse cx="0" cy="-230" rx="{160 * bulk:.0f}" ry="200" fill="#fffbe6" opacity=".35"/>') if o.get("glow") else ""
    drape = ""
    if o.get("drape"):
        c_, k_ = o.get("hair_color", "#4a2c1a"), (o.get("stretch", 1.6) if o.get("style") == "storybook" else 1.0)
        sc_ = o.get("scale_head", .8 if o.get("style") == "storybook" else 1.0)
        L = (190 if o.get("style") == "storybook" else 95) * o.get("drape_len", 1.0)
        hl = shade(c_, 1.4)
        drape = (f'<g transform="translate(0,{-250 * k_:.1f}) scale({sc_})">'
                 f'<path d="M-96,-120 Q-112,0 -110,{L - 40} Q-112,{L} -96,{L + 14} L-60,{L + 4} L-30,{L + 12} L0,{L + 2} L30,{L + 12} L60,{L + 4} L96,{L + 14} '
                 f'Q112,{L} 110,{L - 40} Q112,0 96,-120 Z" fill="{c_}" {S()}/>'
                 + "".join(f'<path d="M{x},-40 L{x + d * 4},{L - 6}" stroke="{hl}" stroke-width="5" stroke-linecap="round" opacity=".55"/>' for x, d in ((-92, -1), (-74, 1), (74, -1), (92, 1)))
                 + '</g>')
    pack = ""
    if o.get("backpack"):
        # a burden you can see: a huge pack behind the body with worry tags hanging off it ("shoulder": carried on one shoulder)
        k_ = o.get("stretch", 1.6) if o.get("style") == "storybook" else 1.0
        tags = o.get("tags", [])
        tg = "".join(f'<g transform="translate({tx},{ty}) rotate({rt})"><path d="M0,-34 L0,0" stroke="#4a3a30" stroke-width="4"/>'
                     f'<rect x="-62" y="0" width="124" height="40" rx="8" fill="#fff4dc" stroke="#3a2418" stroke-width="5"/>'
                     f'<text x="0" y="29" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="22" fill="#3a2418">{t}</text></g>'
                     for (tx, ty, rt), t in zip(((-150, -420, 8), (150, -470, -9), (-165, -330, -6), (165, -380, 7)), tags))
        body_ = (f'<path d="M-140,-430 Q-150,-470 0,-478 Q150,-470 140,-430 L150,-110 Q0,-90 -150,-110 Z" fill="#7a5a3e" stroke="#2a1a10" stroke-width="7"/>'
                 f'<path d="M-120,-360 L120,-360 M-128,-250 L128,-250" stroke="#5e4430" stroke-width="10"/>'
                 f'<rect x="-70" y="-330" width="140" height="70" rx="14" fill="#8e6a4a" stroke="#2a1a10" stroke-width="6"/>'
                 f'<path d="M-60,-478 Q0,-520 60,-478" fill="none" stroke="#2a1a10" stroke-width="9"/>{tg}')
        if o["backpack"] == "shoulder":
            pack = f'<g transform="translate(120,{-120 * k_:.0f}) rotate(14) scale(.62)">{body_}</g>'
        else:
            pack = f'<g transform="translate(0,{-95 * k_ + 60:.0f}) scale(.74,{.74 * (1 + (k_ - 1) * .35):.2f})">{body_}</g>'
    if o.get("style") == "storybook":
        # grown-up proportions on the same rig: smaller head, body stretched taller (same ids, so every action still works)
        k = o.get("stretch", 1.6)
        o.setdefault("scale_head", .8)
        legs = f'<g transform="scale(1,{k})">{legs}</g>'
        straps = (f'<path d="M{-w + 14},-252 L{-w + 18},-150 M{w - 14},-252 L{w - 18},-150" stroke="#5e4430" stroke-width="12" stroke-linecap="round"/>'
                  if o.get("backpack") is True else "")
        up = (f'<g id="{p}-up">{glow}{wings}{drape}{pack if o.get("backpack") is True else ""}<g transform="scale(1,{k})">{arm("B", w + 4)}{_torso(p, o, w)}{straps}</g>'
              f'<g transform="translate(0,{-250 * (k - 1):.1f})">{_head(p, o)}</g><g transform="scale(1,{k})">{arm("A", -w - 4)}</g>{pack if o.get("backpack") == "shoulder" else ""}</g>')
    else:
        up = (f'<g id="{p}-up">{glow}{wings}{drape}{arm("B", w + 4)}{_torso(p, o, w)}{_head(p, o)}{arm("A", -w - 4)}</g>')
    body = (legs + up) if legs_first else (legs + up)
    return f'<g id="{p}">{shadow}{body}</g>'
