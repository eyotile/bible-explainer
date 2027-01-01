"""x52 "Chose You First": a sunny park with a bench, a bright little dining room, and a phone screen for chat inserts.
Code-drawn (no paid art). House style: blue sky, white clouds, green hills, warm light.
Scenes:
  x52_park       sunny park: sky, clouds, hills, a lawn with a pale path, a low hedge line (trees via scatter)
  x52_park_cu    close-up backdrop: soft sky and hills, blurred hedge only (nothing busy behind heads)
  x52_park_gold  the park in warmer late light (the embrace)
  x52_room       a bright dining room: pastel wall, a big sunny window, bunting, warm floor
  x52_phone      chat insert: a big phone (UI header) on a soft blurred park backdrop; bubbles are props
Props (origin at the floor line y=0; wrapped <g id=p><g id=p-up>):
  x52_bench      wooden park bench, side-on three-quarter, centred on x=0 (seat top at -o.seat, default 190)
  x52_phone_flat a phone lying face-up (seen from the side, thin), screen glow when lit=1
  x52_table      a long table with a white cloth to the floor, centred on x=0, top at -o.h (default 330), width o.w
  x52_chair      a chair back seen behind a table (top rail + spindles), centred on x=0
  x52_bubble     a chat bubble with text: side=out (blue, drawn to the LEFT of x=0) | in (grey, drawn to the RIGHT of x=0);
                 name= small sender label; kind=seen draws only a small grey 'Seen' label. Pops in with `swing` from a thin flip.
Loads automatically via explainer.register()."""
import html

from scenes_x43 import _clouds, _hills, _sky

INK = "#3e2416"
FONT = "Montserrat, Arial, sans-serif"


def _lawn(p, y0=1380, c1="#86d070", c2="#5fb35a", path=True):
    out = (f'<defs><linearGradient id="{p}-glawn" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="2600">'
           f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
           f'<rect x="-700" y="{y0}" width="2480" height="1400" fill="url(#{p}-glawn)"/>')
    if path:
        out += (f'<path d="M-700,{y0 + 230} Q200,{y0 + 150} 540,{y0 + 190} Q900,{y0 + 230} 1780,{y0 + 160} L1780,{y0 + 330} '
                f'Q900,{y0 + 400} 540,{y0 + 350} Q200,{y0 + 310} -700,{y0 + 400} Z" fill="#f4e2bc" stroke="{INK}" stroke-width="5" opacity=".95"/>')
    # grass tufts
    for i, (x, y) in enumerate(((-200, y0 + 80), (60, y0 + 520), (980, y0 + 90), (1250, y0 + 560), (300, y0 + 700), (820, y0 + 640))):
        out += f'<path d="M{x},{y} l10,-34 l8,30 l10,-40 l8,40 l10,-28 l6,32" fill="none" stroke="#4a9a48" stroke-width="6" stroke-linecap="round"/>'
    return out


def _hedge(y=1380, c="#4fa552", blur=None, p=""):
    bumps = "".join(f'<circle cx="{x}" cy="{y - 40 - (x * 37 % 50)}" r="{90 + (x * 13 % 40)}" fill="{c}"/>' for x in range(-700, 1800, 130))
    g = f'<g{f" filter=url(#{p}-hb)" if blur else ""}>{bumps}<rect x="-700" y="{y - 60}" width="2480" height="80" fill="{c}"/></g>'
    if blur:
        g = f'<defs><filter id="{p}-hb" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="{blur}"/></filter></defs>' + g
    return g


def park(p, cu=False, gold=False):
    sky = ("#3a8fe0", "#86c2f0", "#ffe4b8", "#ffc98a") if gold else ("#2f8fe6", "#7cc4f2", "#d8f0fa", "#fff0c8")
    far = _sky(p, sky, sun=(860, 320)) + _clouds([(140, 240, 220), (780, 170, 240), (470, 520, 150), (1080, 460, 170)]) + _hills(1180)
    if cu:
        mid = _hedge(1500, "#56ad56", blur=14, p=p)
        return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, _lawn(p, 1520, path=False))]
    mid = _hedge(1400, "#52a854")
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, _lawn(p, 1400))]


def room(p):
    far = (f'<defs><linearGradient id="{p}-gw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fde6d2"/>'
           f'<stop offset="1" stop-color="#f7d2b8"/></linearGradient>'
           f'<linearGradient id="{p}-gwin" gradientUnits="userSpaceOnUse" x1="0" y1="500" x2="0" y2="1200"><stop offset="0" stop-color="#5fb0ee"/>'
           f'<stop offset="1" stop-color="#d8f0fa"/></linearGradient></defs>'
           f'<rect x="-700" y="-600" width="2480" height="2200" fill="url(#{p}-gw)"/>'
           # a big sunny window with sky and a hill
           f'<rect x="300" y="470" width="480" height="640" rx="14" fill="url(#{p}-gwin)" stroke="{INK}" stroke-width="8"/>'
           f'<path d="M304,1000 Q440,930 560,980 Q680,920 776,970 L776,1106 L304,1106 Z" fill="#7cc46a"/>'
           + _clouds([(430, 620, 90), (660, 700, 70)]) +
           f'<path d="M540,470 L540,1110 M300,790 L780,790" stroke="#fff6ea" stroke-width="16"/>'
           f'<path d="M540,470 L540,1110 M300,790 L780,790" stroke="{INK}" stroke-width="3" opacity=".5"/>'
           f'<rect x="270" y="1100" width="540" height="30" rx="6" fill="#fff6ea" stroke="{INK}" stroke-width="6"/>'
           # bunting
           + "".join(f'<path d="M{x},380 l40,0 l-20,52 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                     for x, c in zip(range(-100, 1200, 80), ["#ff7a8a", "#ffd23f", "#4fc3f7", "#7ed957"] * 5))
           + f'<path d="M-100,380 Q540,420 1200,380" fill="none" stroke="{INK}" stroke-width="4"/>'
           # a framed picture on the left, a lamp glow on the right
           f'<rect x="-40" y="600" width="200" height="240" rx="8" fill="#ffe9a8" stroke="{INK}" stroke-width="7"/>'
           f'<circle cx="60" cy="700" r="50" fill="#ffb347" opacity=".8"/>'
           f'<rect x="940" y="640" width="180" height="220" rx="8" fill="#c9ecff" stroke="{INK}" stroke-width="7"/>')
    near = (f'<rect x="-700" y="1380" width="2480" height="1400" fill="#e8b27a"/>'
            + "".join(f'<path d="M-700,{y} L1780,{y}" stroke="#d09560" stroke-width="5" opacity=".6"/>' for y in range(1440, 2700, 90))
            + f'<rect x="-700" y="1360" width="2480" height="30" fill="#fff2e0" stroke="{INK}" stroke-width="5"/>')
    return [("far", .3, far), ("near", 1.0, near)]


def phone_scene(p):
    far = (_sky(p, ("#5aa6ee", "#9bd0f4", "#e6f6fc", "#fff4d8"), sun=(900, 260)) + _clouds([(160, 300, 220), (900, 240, 200)]) + _hills(1250, "#9ad88a", "#78c070"))
    far = (f'<defs><filter id="{p}-fb" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter></defs>'
           f'<g filter="url(#{p}-fb)">{far}</g>')
    # the phone: centred at x=540, screen from y=380 to 1720
    x0, y0, w, h = 190, 300, 700, 1500
    near = (f'<rect x="{x0 + 18}" y="{y0 + 24}" width="{w}" height="{h}" rx="90" fill="#000" opacity=".18"/>'
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="90" fill="#2a2a36" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{x0 + 26}" y="{y0 + 26}" width="{w - 52}" height="{h - 52}" rx="66" fill="#f7f8fc"/>'
            f'<rect x="{x0 + 26}" y="{y0 + 26}" width="{w - 52}" height="190" rx="66" fill="#ffffff"/>'
            f'<rect x="{x0 + 26}" y="{y0 + 150}" width="{w - 52}" height="66" fill="#ffffff"/>'
            f'<path d="M{x0 + 26},{y0 + 216} L{x0 + w - 26},{y0 + 216}" stroke="#dde1ea" stroke-width="3"/>'
            f'<rect x="{540 - 70}" y="{y0 + 44}" width="140" height="34" rx="17" fill="#2a2a36"/>'
            f'<path d="M{x0 + 60},{y0 + 150} l-18,-18 l18,-18" fill="none" stroke="#3a7bfd" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    return [("far", .3, far), ("near", 1.0, near)]


def cover(p, o):
    """The bottom strip of the phone screen with the input bar, drawn OVER the bubbles (place at [540, 1800] after them):
    new bubbles wait hidden behind it and slide up into the chat, like a real messenger."""
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="-324" y="-240" width="648" height="214" rx="66" fill="#f7f8fc"/>'
            f'<rect x="-324" y="-240" width="648" height="110" fill="#f7f8fc"/>'
            f'<path d="M-324,-240 L324,-240" stroke="#e3e6ee" stroke-width="3"/>'
            f'<rect x="-290" y="-150" width="520" height="70" rx="35" fill="#ffffff" stroke="#d6dae4" stroke-width="3"/>'
            f'<text x="-260" y="-103" font-family="{FONT}" font-weight="600" font-size="28" fill="#a8aebb">Message</text>'
            f'<circle cx="270" cy="-115" r="34" fill="#3a7bfd"/>'
            f'<path d="M256,-115 l28,0 m-12,-12 l12,12 l-12,12" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
            '</g></g>')


def header(p, o):
    """The chat header (avatar + name), drawn as a prop so each insert has its own contact. Origin at the screen's top centre."""
    name = html.escape(str(o.get("name", "Maya")))
    col = o.get("color", "#ff9eb0")
    sub = html.escape(str(o.get("sub", "")))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<circle cx="-150" cy="0" r="40" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="-150" y="15" font-family="{FONT}" font-weight="800" font-size="40" fill="#fff" text-anchor="middle">{name[:1]}</text>'
            f'<text x="-92" y="{-2 if sub else 14}" font-family="{FONT}" font-weight="800" font-size="40" fill="#1e2230">{name}</text>'
            + (f'<text x="-92" y="38" font-family="{FONT}" font-weight="600" font-size="26" fill="#8a90a0">{sub}</text>' if sub else "")
            + '</g></g>')


def bubble(p, o):
    if o.get("kind") == "seen":
        t = html.escape(str(o.get("text", "Seen")))
        return (f'<g id="{p}"><g id="{p}-up"><text x="0" y="0" font-family="{FONT}" font-weight="700" font-size="30" fill="#8a90a0" '
                f'text-anchor="end">{t}</text></g></g>')
    text = str(o.get("text", ""))
    out = o.get("side", "out") == "out"
    size = float(o.get("size", 44))
    w = float(o.get("w", max(160, len(text) * size * .56 + 64)))
    h = size * 1.9
    fill, tc = ("#3a7bfd", "#ffffff") if out else ("#e7e9f0", "#1e2230")
    x = -w if out else 0
    tail = (f'<path d="M-30,{-24} Q-6,{-6} 14,{-2} Q-14,{-4} -40,{-12} Z" fill="{fill}"/>' if out
            else f'<path d="M30,{-24} Q6,{-6} -14,{-2} Q14,{-4} 40,{-12} Z" fill="{fill}"/>')
    name = (f'<text x="{x + 24}" y="{-h - 14}" font-family="{FONT}" font-weight="700" font-size="28" fill="#8a90a0">{html.escape(str(o["name"]))}</text>'
            if o.get("name") else "")
    return (f'<g id="{p}"><g id="{p}-up">{name}'
            f'<rect x="{x}" y="{-h}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}"/>{tail}'
            f'<text x="{x + w / 2}" y="{-h / 2 + size * .36}" font-family="{FONT}" font-weight="700" font-size="{size}" fill="{tc}" text-anchor="middle">'
            f'{html.escape(text)}</text></g></g>')


def bench(p, o):
    w = float(o.get("w", 470))
    s = float(o.get("seat", 190))
    hw = w / 2
    wood, dark, iron = "#c98a4b", "#9a6330", "#3c3c46"
    slats = "".join(f'<rect x="{-hw}" y="{-s - 250 + k * 50}" width="{w}" height="34" rx="8" fill="{wood}" stroke="{INK}" stroke-width="5"/>' for k in range(3))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="4" rx="{hw + 40}" ry="16" fill="#2f5a2a" opacity=".25"/>'
            # back legs/uprights
            f'<rect x="{-hw + 30}" y="{-s - 270}" width="22" height="{s + 270}" rx="6" fill="{iron}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{hw - 52}" y="{-s - 270}" width="22" height="{s + 270}" rx="6" fill="{iron}" stroke="{INK}" stroke-width="4"/>'
            + slats +
            # seat (two slats seen a little from above) + front legs
            f'<path d="M{-hw - 10},{-s} L{hw + 10},{-s} L{hw - 10},{-s + 46} L{-hw + 10},{-s + 46} Z" fill="{wood}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{-hw + 4},{-s + 22} L{hw - 4},{-s + 22}" stroke="{dark}" stroke-width="5"/>'
            f'<rect x="{-hw}" y="{-s + 46}" width="{w}" height="26" rx="6" fill="{dark}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{-hw + 24},{-s + 70} L{-hw + 14},0 M{hw - 24},{-s + 70} L{hw - 14},0" stroke="{iron}" stroke-width="20" stroke-linecap="round"/>'
            f'<path d="M{-hw + 24},{-s + 70} L{-hw + 14},0 M{hw - 24},{-s + 70} L{hw - 14},0" stroke="{INK}" stroke-width="4" opacity=".0"/>'
            '</g></g>')


def phone_flat(p, o):
    lit = o.get("lit")
    glow = ""   # the buzz glow is a short `fx: glow` in the shot (a permanent halo read as a puddle)
    return (f'<g id="{p}"><g id="{p}-up">{glow}'
            f'<path d="M-62,-4 L62,-4 L48,-18 L-48,-18 Z" fill="#2a2a36" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-50,-16 L50,-16 L42,-9 L-42,-9 Z" fill="{"#8fd0ff" if lit else "#4a5070"}"/>'
            f'<rect x="-62" y="-5" width="124" height="6" rx="2" fill="#1a1a24"/></g></g>')


def table(p, o):
    w, h = float(o.get("w", 900)), float(o.get("h", 330))
    hw = w / 2
    scallops = "".join(f'<path d="M{x},{-h + 80} q30,26 60,0" fill="none" stroke="#e6d6cc" stroke-width="5"/>' for x in range(int(-hw) + 20, int(hw) - 60, 60))
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<ellipse cx="0" cy="6" rx="{hw + 40}" ry="20" fill="#7a4a20" opacity=".25"/>'
            f'<path d="M{-hw - 30},{-h} L{hw + 30},{-h} L{hw + 50},0 L{-hw - 50},0 Z" fill="#ffffff" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M{-hw - 30},{-h} L{hw + 30},{-h} L{hw + 34},{-h + 90} L{-hw - 34},{-h + 90} Z" fill="#fff6f2" stroke="{INK}" stroke-width="5"/>'
            + scallops +
            f'<path d="M{-hw * .4},{-h + 100} L{-hw * .45},-6 M{hw * .4},{-h + 100} L{hw * .45},-6" stroke="#eee2da" stroke-width="6"/>'
            # tabletop edge seen from slightly above
            f'<path d="M{-hw - 40},{-h - 40} L{hw + 40},{-h - 40} L{hw + 30},{-h} L{-hw - 30},{-h} Z" fill="#fffaf6" stroke="{INK}" stroke-width="6"/>'
            '</g></g>')


def chair(p, o):
    c, d = o.get("color", "#d98f55"), "#a8643a"
    return (f'<g id="{p}"><g id="{p}-up">'
            f'<rect x="-100" y="-560" width="200" height="40" rx="14" fill="{c}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-100" y="-560" width="24" height="560" rx="8" fill="{c}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="76" y="-560" width="24" height="560" rx="8" fill="{c}" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="-520" width="14" height="200" fill="{d}" stroke="{INK}" stroke-width="3"/>' for x in (-50, -7, 36))
            + f'<rect x="-100" y="-330" width="200" height="30" rx="8" fill="{c}" stroke="{INK}" stroke-width="5"/>'
            '</g></g>')


def register():
    import palette
    import props
    import scenes
    scenes.SCENES.setdefault("x52_park", lambda p: park(p))
    scenes.SCENES.setdefault("x52_park_cu", lambda p: park(p, cu=True))
    scenes.SCENES.setdefault("x52_park_gold", lambda p: park(p, gold=True))
    scenes.SCENES.setdefault("x52_park_gold_cu", lambda p: park(p, cu=True, gold=True))
    scenes.SCENES.setdefault("x52_room", room)
    scenes.SCENES.setdefault("x52_phone", phone_scene)
    for k, f in (("x52_bench", bench), ("x52_phone_flat", phone_flat), ("x52_table", table), ("x52_chair", chair),
                 ("x52_bubble", bubble), ("x52_header", header), ("x52_cover", cover)):
        props.PROPS.setdefault(k, f)
    palette.MOODS.setdefault("x52_day", dict(top="#2f8fe6", bot="#fff0c8", haze="#e2f2fa", rim="#fff2c8", tint="#4b4f8f",
                                             ink="#3e2416", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x52_soft", dict(top="#4a98e0", bot="#f8ead0", haze="#e6eef6", rim="#f4f0e4", tint="#5a5f8f",
                                              ink="#3e2416", grade="#f8f8ff", g=0.02))
    palette.MOODS.setdefault("x52_glory", dict(top="#4aa0ea", bot="#ffe0a0", haze="#fff0d0", rim="#fff4c0", tint="#8a6a9a",
                                               ink="#3e2416", grade="#ffefd0", g=0.05))
