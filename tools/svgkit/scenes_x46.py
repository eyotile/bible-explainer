"""x46 "Eleven Minutes" (AN1 flow, 1 John 1:9): a young man's bedroom at 2 a.m., phone-screen and clock inserts, a verse card.
Code-drawn (no paid art). House style: flat colours, warm dark-brown ink, BRIGHT night (blue-violet wall warmed by a lamp,
a clear moonlit window), never muddy.

Room layout (stage px): window x 110-610, y 560-1250 (moon at 470,760); bed from x -420 to 790: top surface y 1548-1632,
quilt front y 1620-1780, so kai_sit sits on the front edge with its seat at y ~1626 (feet = 1626 + 151 x scale, e.g. scale
1.15 -> feet 1800, just in front of the floor line 1780). A phone lies face-up on the quilt at x ~705, y ~1590 (screen glow).
Nightstand x 850-1080 (top y 1540): lamp (glow at 985,1420) and a small digital clock (x 905) reading 2:04 (now; the 1:59 -> 2:00 inserts are the minutes before).
Scenes:
  x46_room        the bedroom at night, lamp on, moon in the window, phone glowing on the bed
  x46_phone_sun   SUNDAY memory insert: top-down phone on a light-oak nightstand in daylight; screen "App deleted" + a text from Sam
  x46_phone_dl    tonight insert: top-down phone on the blue quilt, dark screen, "Installing..." with NO drawn track: the `timeline`
                  callout (x 330-750, y 1090) draws the bar over the screen (phone centred at 540, 960; keep the push small)
  x46_clock_159   close-up of the bedside clock reading 1:59 (lamp glow, wall bokeh)
  x46_clock_200   the same framing reading 2:00 (hard-cut from 1:59 with the same camera = a digital flip)
  x46_card        verse card: moonlit sky, soft clouds, a far row of hills with a few lit windows (mid layer for parallax)
Layers: far .5 (window view) / .3, mid .75 / .6, near 1.0.
Loads automatically via explainer.register()."""
import random

INK = "#3a2418"
FONT = "Montserrat, Arial, sans-serif"
QUILT, QUILT_TOP, QUILT_SH = "#6f8fe0", "#9fb8f4", "#5c79c8"
WALL, WALL2 = "#5c67b0", "#4c579e"


def _light(*a, **k):
    import scenes
    return scenes.light(*a, **k)


def _grad(p, gid, stops, y0=-600, y1=1500):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (f'<linearGradient id="{p}-{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">{s}</linearGradient>')


def _radial(p, gid, color, op=1.0, mid=.45):
    return (f'<radialGradient id="{p}-{gid}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset="{mid}" stop-color="{color}" stop-opacity="{op * .4:.2f}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def _stars(seed, n, box, op=1.0, col="#fff6d8"):
    r = random.Random(seed)
    x0, y0, x1, y1 = box
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if r.random() < .12:
            s = r.uniform(7, 11)
            out += (f'<path d="M{x:.0f},{y - s:.0f} Q{x + s * .18:.0f},{y - s * .18:.0f} {x + s:.0f},{y:.0f} Q{x + s * .18:.0f},{y + s * .18:.0f} {x:.0f},{y + s:.0f} '
                    f'Q{x - s * .18:.0f},{y + s * .18:.0f} {x - s:.0f},{y:.0f} Q{x - s * .18:.0f},{y - s * .18:.0f} {x:.0f},{y - s:.0f} Z" fill="{col}" opacity="{op:.2f}"/>')
        else:
            out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice((2.5, 3, 4, 5))}" fill="{col}" opacity="{r.uniform(.55, 1) * op:.2f}"/>'
    return out


# ------------------------------------------------------------------ 7-segment digits (no font needed)
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcfgd"}


def _digit(ch, x, y, w, h, t, col, off):
    """One 7-segment digit, top-left (x, y), width w, height h, stroke t. Unlit segments drawn faintly (off colour)."""
    hh = h / 2
    segs = {"a": (x + t * .6, y, x + w - t * .6, y), "g": (x + t * .6, y + hh, x + w - t * .6, y + hh), "d": (x + t * .6, y + h, x + w - t * .6, y + h),
            "f": (x, y + t * .6, x, y + hh - t * .6), "b": (x + w, y + t * .6, x + w, y + hh - t * .6),
            "e": (x, y + hh + t * .6, x, y + h - t * .6), "c": (x + w, y + hh + t * .6, x + w, y + h - t * .6)}
    on = SEG.get(ch, "")
    out = ""
    for k, (a, b, c, d) in segs.items():
        out += (f'<path d="M{a:.1f},{b:.1f} L{c:.1f},{d:.1f}" stroke="{col if k in on else off}" stroke-width="{t:.1f}" stroke-linecap="round"'
                f'{"" if k in on else " opacity=&quot;.5&quot;"}/>').replace("&quot;", '"')
    return out


def _clock_face(text, cx, cy, s, col="#ff9a4a", off="#4a2a2a", glow=True, p="c"):
    """A digital clock reading `text` (e.g. '1:59'), body centred at (cx, cy), scale s (1 = 300 px wide)."""
    W, H = 300 * s, 150 * s
    x0, y0 = cx - W / 2, cy - H / 2
    out = (f'<rect x="{x0:.1f}" y="{y0 + H - 10 * s:.1f}" width="{W:.1f}" height="{22 * s:.1f}" rx="{8 * s:.1f}" fill="#20182a" opacity=".35"/>'
           f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{W:.1f}" height="{H:.1f}" rx="{26 * s:.1f}" fill="#2c2838" stroke="{INK}" stroke-width="{max(3, 6 * s):.1f}"/>'
           f'<rect x="{x0 + 16 * s:.1f}" y="{y0 + 16 * s:.1f}" width="{W - 32 * s:.1f}" height="{H - 32 * s:.1f}" rx="{14 * s:.1f}" fill="#16121e"/>'
           f'<path d="M{x0 + 30 * s:.1f},{y0 + 10 * s:.1f} L{x0 + W - 30 * s:.1f},{y0 + 10 * s:.1f}" stroke="#4a4458" stroke-width="{4 * s:.1f}" stroke-linecap="round"/>')
    if glow:
        out += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{W * .42:.1f}" ry="{H * .32:.1f}" fill="{col}" opacity=".16"/>'
    dw, dh, t, gap = 46 * s, 82 * s, 11 * s, 18 * s
    hours, mins = text.split(":")
    chars = list(hours) + [":"] + list(mins)
    total = sum(dw if c != ":" else 14 * s for c in chars) + gap * (len(chars) - 1)
    x = cx - total / 2
    yd = cy - dh / 2
    for c in chars:
        if c == ":":
            out += (f'<circle cx="{x + 7 * s:.1f}" cy="{yd + dh * .3:.1f}" r="{6 * s:.1f}" fill="{col}"/>'
                    f'<circle cx="{x + 7 * s:.1f}" cy="{yd + dh * .72:.1f}" r="{6 * s:.1f}" fill="{col}"/>')
            x += 14 * s + gap
        else:
            out += _digit(c, x, yd, dw, dh, t, col, off)
            x += dw + gap
    # AM/PM dot + alarm icon for realism
    out += (f'<circle cx="{x0 + W - 34 * s:.1f}" cy="{y0 + 40 * s:.1f}" r="{5 * s:.1f}" fill="{col}" opacity=".9"/>'
            f'<text x="{x0 + W - 34 * s:.1f}" y="{y0 + 62 * s:.1f}" font-family="{FONT}" font-weight="800" font-size="{12 * s:.1f}" fill="{col}" text-anchor="middle" opacity=".8">AM</text>')
    return out


# ------------------------------------------------------------------ the bedroom
def _view(p):
    return (f'<defs>{_grad(p, "gs", [(0, "#142472"), (.55, "#2c44a0"), (1, "#5a72c8")], 450, 1300)}'
            f'{_radial(p, "gm", "#fff6d8", .6)}</defs>'
            f'<rect x="-700" y="-600" width="2480" height="2700" fill="url(#{p}-gs)"/>'
            + _stars(7, 60, (-120, 480, 760, 1150))
            + f'<circle cx="470" cy="760" r="210" fill="url(#{p}-gm)"/><circle cx="470" cy="760" r="66" fill="#fff8dc"/>'
              f'<circle cx="498" cy="742" r="58" fill="#22368e"/>'
            # far rooftops with a few lit windows
            + '<path d="M-700,1180 L-40,1180 L-40,1120 L80,1120 L80,1150 L200,1150 L200,1090 L330,1090 L330,1140 L470,1140 L470,1100 '
              'L600,1100 L600,1160 L760,1160 L760,1120 L1780,1120 L1780,2700 L-700,2700 Z" fill="#1c2a6a"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="18" height="22" fill="#ffd98a" opacity=".9"/>' for x, y in ((20, 1140), (240, 1110), (270, 1150), (520, 1120), (650, 1130))))


def _wall(p):
    x0, y0, x1, y1 = 110, 560, 610, 1250
    hole = f"M-700,-700 L1780,-700 L1780,2700 L-700,2700 Z M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"
    frame, frame2, cur, cur2 = "#ece2d0", "#cdbfa6", "#8d7ccc", "#7565b4"
    out = (f'<defs><radialGradient id="{p}-gw" cx="985" cy="1420" r="1000" gradientUnits="userSpaceOnUse">'
           f'<stop offset="0" stop-color="#ffbf80" stop-opacity=".62"/><stop offset=".55" stop-color="#ffbf80" stop-opacity=".18"/>'
           f'<stop offset="1" stop-color="#ffbf80" stop-opacity="0"/></radialGradient>'
           f'<radialGradient id="{p}-gmn" cx="360" cy="1500" r="700" gradientUnits="userSpaceOnUse">'
           f'<stop offset="0" stop-color="#cfe0ff" stop-opacity=".22"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></radialGradient></defs>'
           f'<path d="{hole}" fill="{WALL}" fill-rule="evenodd"/>'
           f'<path d="{hole}" fill="url(#{p}-gw)" fill-rule="evenodd"/>'
           f'<path d="{hole}" fill="url(#{p}-gmn)" fill-rule="evenodd"/>'
           f'<rect x="-700" y="1490" width="2480" height="40" fill="{WALL2}"/>'
           f'<path d="M-700,1490 L1780,1490" stroke="{INK}" stroke-width="4" opacity=".5"/>'
           f'<rect x="{x0 - 20}" y="{y0 - 20}" width="{x1 - x0 + 40}" height="{y1 - y0 + 40}" rx="8" fill="none" stroke="{frame}" stroke-width="34"/>'
           f'<rect x="{x0 - 37}" y="{y0 - 37}" width="{x1 - x0 + 74}" height="{y1 - y0 + 74}" rx="10" fill="none" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="{x0 - 3}" y="{y0 - 3}" width="{x1 - x0 + 6}" height="{y1 - y0 + 6}" fill="none" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M{(x0 + x1) / 2},{y0} L{(x0 + x1) / 2},{y1} M{x0},{y0 + 300} L{x1},{y0 + 300}" stroke="{frame}" stroke-width="20"/>'
           f'<path d="M{(x0 + x1) / 2 - 10},{y0} L{(x0 + x1) / 2 - 10},{y1} M{(x0 + x1) / 2 + 10},{y0} L{(x0 + x1) / 2 + 10},{y1} '
           f'M{x0},{y0 + 290} L{x1},{y0 + 290} M{x0},{y0 + 310} L{x1},{y0 + 310}" stroke="{INK}" stroke-width="3" opacity=".55"/>'
           f'<rect x="{x0 - 56}" y="{y1 + 8}" width="{x1 - x0 + 112}" height="32" rx="6" fill="{frame}" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="{x0 - 56}" y="{y1 + 30}" width="{x1 - x0 + 112}" height="10" fill="{frame2}"/>'
           # glass sheen
           f'<path d="M{x0 + 36},{y0 + 50} L{x0 + 110},{y0 + 50} L{x0 + 36},{y0 + 180} Z" fill="#ffffff" opacity=".10"/>')
    # curtains tied back
    for side in (-1, 1):
        cx = x0 - 64 if side < 0 else x1 + 64
        w = 120
        xa, xb = cx - w / 2, cx + w / 2
        tie = 1000
        inner = xb if side < 0 else xa
        outer = xa if side < 0 else xb
        d = (f"M{outer},{y0 - 86} L{inner + side * -10},{y0 - 86} Q{inner + side * 28},{tie - 190} {inner - side * 18},{tie} "
             f"Q{inner + side * 10},{tie + 150} {inner + side * 36},{y1 + 56} L{outer},{y1 + 56} Z")
        out += f'<path d="{d}" fill="{cur}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        for k in (.3, .62):
            fx = outer + (inner - outer) * k
            out += (f'<path d="M{fx:.0f},{y0 - 76} Q{fx + side * 13:.0f},{tie - 140} {fx - side * 6:.0f},{tie - 10} Q{fx + side * 10:.0f},{tie + 170} '
                    f'{fx + side * 16:.0f},{y1 + 46}" fill="none" stroke="{cur2}" stroke-width="9" stroke-linecap="round"/>')
        out += f'<rect x="{min(inner, outer) - 6}" y="{tie - 13}" width="{w + 12}" height="24" rx="12" fill="{cur2}" stroke="{INK}" stroke-width="5"/>'
    out += (f'<rect x="{x0 - 160}" y="{y0 - 106}" width="{x1 - x0 + 320}" height="18" rx="9" fill="#c8a070" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x0 - 160}" cy="{y0 - 97}" r="16" fill="#c8a070" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x1 + 160}" cy="{y0 - 97}" r="16" fill="#c8a070" stroke="{INK}" stroke-width="5"/>')
    # right wall: a shelf with books and a small plant, a poster (mountain + sun), a cork board with notes
    out += (f'<rect x="770" y="640" width="230" height="300" rx="8" fill="#f2e6cf" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="788" y="658" width="194" height="264" fill="#7fa0e8"/>'
            f'<path d="M788,880 L850,790 L900,840 L940,770 L982,830 L982,922 L788,922 Z" fill="#4f6fc0"/>'
            f'<circle cx="930" cy="720" r="26" fill="#ffd970"/>'
            f'<rect x="740" y="1060" width="330" height="18" rx="4" fill="#b07a4a" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="{1060 - h}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                      for x, w, h, c in ((760, 30, 96, "#e86a5a"), (792, 24, 84, "#f2c14e"), (818, 34, 104, "#5ab58a"), (854, 26, 78, "#e8e0d0")))
            + f'<path d="M900,1060 L1000,1000" stroke="{INK}" stroke-width="0"/>'
              f'<rect x="990" y="1010" width="50" height="50" rx="8" fill="#d8875a" stroke="{INK}" stroke-width="4"/>'
              f'<path d="M1015,1010 Q995,970 985,950 M1015,1010 Q1015,960 1020,940 M1015,1010 Q1035,975 1050,960" fill="none" stroke="#5aa85a" stroke-width="9" stroke-linecap="round"/>')
    return out


def _bed_floor(p):
    out = (f'<rect x="-700" y="1780" width="2480" height="1000" fill="#7a5a6a"/>'
           + "".join(f'<path d="M-700,{y} L1780,{y}" stroke="#6a4c5c" stroke-width="5" opacity=".8"/>' for y in range(1840, 2700, 80))
           + f'<path d="M-700,1780 L1780,1780" stroke="{INK}" stroke-width="6"/>')
    # rug
    out += (f'<ellipse cx="470" cy="1905" rx="520" ry="70" fill="#d88a7a" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="470" cy="1905" rx="450" ry="52" fill="none" stroke="#f4b8a0" stroke-width="6" stroke-dasharray="18 12"/>')
    # headboard at the left, bed top + quilt front
    out += (f'<rect x="-470" y="1300" width="70" height="480" rx="20" fill="#b07a4a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-420" y="1548" width="1210" height="92" rx="30" fill="{QUILT_TOP}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-420" y="1620" width="1210" height="160" rx="20" fill="{QUILT}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-420,1690 L790,1690" stroke="{QUILT_SH}" stroke-width="5" opacity=".7"/>'
            + "".join(f'<circle cx="{x}" cy="1728" r="7" fill="{QUILT_TOP}" opacity=".85"/>' for x in range(-380, 790, 90))
            + f'<path d="M-420,1762 Q-360,1790 -300,1762 ' + " ".join(f"Q{x + 60},1790 {x + 120},1762" for x in range(-300, 720, 120)) + '" fill="none" stroke="#ffffff" stroke-width="4" opacity=".35"/>'
            f'<rect x="-360" y="1776" width="26" height="28" fill="#8a5a38" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="740" y="1776" width="26" height="28" fill="#8a5a38" stroke="{INK}" stroke-width="4"/>')
    # pillow at the left end, a crumpled hoodie-coloured throw behind where he sits
    out += (f'<path d="M-380,1556 Q-390,1488 -310,1480 L-90,1480 Q-20,1488 -30,1556 Z" fill="#fff4e8" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-300,1510 Q-170,1498 -70,1512" fill="none" stroke="#ead8c4" stroke-width="6"/>'
            f'<path d="M60,1556 Q90,1520 150,1530 Q200,1512 240,1536 Q260,1556 250,1566 Z" fill="#e8e0f0" stroke="{INK}" stroke-width="5"/>')
    # phone lying face-up on the quilt top, screen glowing (the glow itself comes from fx glow in the story)
    out += (f'<g transform="translate(705,1588) rotate(-8)"><rect x="-46" y="-9" width="92" height="18" rx="6" fill="#1c1a26" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-40" y="-11" width="80" height="6" rx="3" fill="#cfe4ff"/></g>'
            f'<ellipse cx="705" cy="1584" rx="80" ry="16" fill="#cfe4ff" opacity=".35"/>')
    # nightstand + lamp + clock
    out += (f'<rect x="850" y="1540" width="230" height="246" rx="10" fill="#b07a4a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="868" y="1600" width="194" height="66" rx="6" fill="#c48a58" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="965" cy="1633" r="8" fill="#f2d08a" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="868" y="1690" width="194" height="66" rx="6" fill="#c48a58" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="965" cy="1723" r="8" fill="#f2d08a" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="972" y="1452" width="26" height="90" fill="#e8d8b8" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="985" cy="1540" rx="46" ry="11" fill="#d8c8a8" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M920,1460 L950,1362 L1020,1362 L1050,1460 Z" fill="#ffe08a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M935,1452 L957,1374 L1013,1374 L1035,1452 Z" fill="#fff4c0" opacity=".7"/>'
            f'<ellipse cx="985" cy="1490" rx="160" ry="44" fill="#ffd98a" opacity=".25"/>'
            + _light(985, 1420, 200, "#ffd98a")
            + _clock_face("2:04", 905, 1512, .27))
    return out


def room(p):
    return [("far", .5, _view(p)), ("mid", .75, _wall(p)), ("near", 1.0, _bed_floor(p))]


# ------------------------------------------------------------------ phone inserts (top-down)
def _phone(cx, cy, w, h, rot, screen, dark):
    """A phone lying face-up, seen from above; `screen` is markup in screen coordinates (0,0 = screen top-left, w-40 x h-60)."""
    sw, sh = w - 40, h - 60
    bg = "#121624" if dark else "#f4f6fb"
    return (f'<g transform="translate({cx},{cy}) rotate({rot})">'
            f'<rect x="{-w / 2 + 14}" y="{-h / 2 + 22}" width="{w}" height="{h}" rx="{w * .12:.0f}" fill="#1a1020" opacity=".28"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{w * .12:.0f}" fill="#22202c" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{-w / 2 + 6}" y="{-h / 2 + 6}" width="{w - 12}" height="{h - 12}" rx="{w * .11:.0f}" fill="none" stroke="#4a4658" stroke-width="4"/>'
            f'<g transform="translate({-sw / 2},{-sh / 2})"><rect width="{sw}" height="{sh}" rx="{w * .07:.0f}" fill="{bg}"/>{screen}</g>'
            f'<rect x="{-w * .16:.0f}" y="{-h / 2 + 18}" width="{w * .32:.0f}" height="26" rx="13" fill="#0c0a12"/>'
            f'<path d="M{-w / 2 + 40},{-h / 2 + 60} L{-w / 2 + 120},{-h / 2 + 60} L{-w / 2 + 40},{-h / 2 + 200} Z" fill="#ffffff" opacity=".06"/>'
            '</g>')


def _status(sw, time, dark):
    c = "#e8ecf8" if dark else "#1e2230"
    return (f'<text x="48" y="58" font-family="{FONT}" font-weight="800" font-size="30" fill="{c}">{time}</text>'
            f'<rect x="{sw - 110}" y="36" width="52" height="24" rx="6" fill="none" stroke="{c}" stroke-width="3"/>'
            f'<rect x="{sw - 106}" y="40" width="{30 if dark else 40}" height="16" rx="3" fill="{c}"/>'
            + "".join(f'<rect x="{sw - 190 + i * 14}" y="{56 - 8 - i * 5}" width="9" height="{8 + i * 5}" rx="2" fill="{c}"/>' for i in range(4)))


def _app_icon(x, y, s):
    """A generic app icon (rounded square, warm gradient, white play shape) - no real brand."""
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .24:.0f}" fill="#ff7a6a"/>'
            f'<path d="M{x},{y + s * .55:.0f} Q{x + s * .5:.0f},{y + s * .35:.0f} {x + s},{y + s * .6:.0f} L{x + s},{y + s * .76:.0f} Q{x + s},{y + s} {x + s * .76:.0f},{y + s} '
            f'L{x + s * .24:.0f},{y + s} Q{x},{y + s} {x},{y + s * .76:.0f} Z" fill="#e8508a"/>'
            f'<path d="M{x + s * .4:.0f},{y + s * .3:.0f} L{x + s * .72:.0f},{y + s * .5:.0f} L{x + s * .4:.0f},{y + s * .7:.0f} Z" fill="#ffffff"/>')


def phone_sun(p):
    """SUNDAY: phone on a light-oak nightstand top in daylight."""
    far = (f'<rect x="-700" y="-700" width="2480" height="3400" fill="#e2b47c"/>'
           + "".join(f'<rect x="-700" y="{y}" width="2480" height="150" fill="{c}"/>'
                     for y, c in zip(range(-700, 2700, 150), ("#e6ba84", "#deb078", "#e9c08c", "#dcad74") * 8))
           + "".join(f'<path d="M-700,{y} L1780,{y}" stroke="#c8965e" stroke-width="4" opacity=".7"/>' for y in range(-700, 2700, 150))
           + "".join(f'<path d="M{x},{y} q120,-14 240,0 t240,0" fill="none" stroke="#cf9f68" stroke-width="3" opacity=".6"/>'
                     for x, y in ((-80, 250), (620, 520), (140, 1430), (700, 1680), (-200, 2050), (560, 330)))
           # morning sun patch from a window
           + f'<defs>{_radial(p, "sun", "#fff6d8", .55, .5)}</defs><ellipse cx="300" cy="600" rx="900" ry="700" fill="url(#{p}-sun)"/>')
    sw, sh = 520, 1080
    scr = (_status(sw, "9:41", False)
           + f'<text x="{sw / 2}" y="190" font-family="{FONT}" font-weight="600" font-size="30" fill="#8a90a0" text-anchor="middle">Sunday</text>'
           # app deleted card
           + f'<rect x="36" y="250" width="{sw - 72}" height="230" rx="30" fill="#ffffff" stroke="#d8dce8" stroke-width="3"/>'
           + _app_icon(70, 300, 120).replace('fill="#ff7a6a"', 'fill="#c8ccd8"').replace('fill="#e8508a"', 'fill="#b4b8c6"')
           + f'<path d="M78,308 L182,412" stroke="#e85a5a" stroke-width="12" stroke-linecap="round"/>'
           + f'<text x="220" y="360" font-family="{FONT}" font-weight="800" font-size="38" fill="#1e2230">App deleted</text>'
           + f'<circle cx="244" cy="418" r="22" fill="#43c46b"/><path d="M233,418 L241,427 L257,409" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
           + f'<text x="278" y="428" font-family="{FONT}" font-weight="600" font-size="28" fill="#43a05b">Done</text>'
           # a text from Sam
           + f'<text x="60" y="570" font-family="{FONT}" font-weight="700" font-size="28" fill="#8a90a0">Sam</text>'
           + f'<rect x="36" y="590" width="400" height="150" rx="34" fill="#e6e9f2"/>'
           + f'<text x="70" y="652" font-family="{FONT}" font-weight="700" font-size="34" fill="#1e2230">Proud of you.</text>'
           + f'<text x="70" y="704" font-family="{FONT}" font-weight="700" font-size="34" fill="#1e2230">I\'ll check in.</text>'
           + f'<rect x="{sw - 330}" y="780" width="294" height="96" rx="34" fill="#3f8cf0"/>'
           + f'<text x="{sw - 183}" y="842" font-family="{FONT}" font-weight="700" font-size="34" fill="#ffffff" text-anchor="middle">Thanks man</text>')
    mid = ('<g transform="translate(540,1040) scale(.88) translate(-540,-1000)">' + _phone(540, 1000, 560, 1140, -5, scr, False) + '</g>'
           # corner of the lamp base and a mug
           + f'<circle cx="1060" cy="300" r="150" fill="#d8c8a8" stroke="{INK}" stroke-width="7"/><circle cx="1060" cy="300" r="40" fill="#e8d8b8" stroke="{INK}" stroke-width="5"/>'
           + f'<circle cx="60" cy="1760" r="110" fill="#f4f0ea" stroke="{INK}" stroke-width="7"/><circle cx="60" cy="1760" r="84" fill="#8a5a3a"/>'
             f'<path d="M-50,1700 Q-120,1760 -50,1830" fill="none" stroke="#f4f0ea" stroke-width="22"/>')
    return [("far", .6, far), ("mid", 1.0, mid)]


def phone_dl(p):
    """Tonight: phone on the blue quilt, dark screen, Installing... with an empty track (fill = timeline callout)."""
    far = (f'<rect x="-700" y="-700" width="2480" height="3400" fill="{QUILT}"/>'
           + "".join(f'<path d="M-700,{y} Q-300,{y + 40} 100,{y} T900,{y} T1700,{y}" fill="none" stroke="{QUILT_SH}" stroke-width="10" opacity=".6"/>'
                     for y in range(-600, 2700, 260))
           + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{QUILT_TOP}" opacity=".8"/>' for x in range(-600, 1700, 130) for y in range(-520, 2700, 260))
           # the screen's cold glow on the quilt
           + f'<defs>{_radial(p, "sg", "#cfe4ff", .6, .4)}</defs><ellipse cx="540" cy="960" rx="760" ry="1000" fill="url(#{p}-sg)"/>')
    sw, sh = 520, 1080
    tx, ty = 330 - (540 - sw / 2), 1090 - (960 - sh / 2)   # track in screen coords (phone centred at 540, 960, no rotation)
    scr = (_status(sw, "1:48", True)
           + _app_icon(sw / 2 - 90, 250, 180)
           + f'<text x="{sw / 2}" y="520" font-family="{FONT}" font-weight="800" font-size="40" fill="#e8ecf8" text-anchor="middle">Installing...</text>'
           + f'<rect x="{sw / 2 - 110}" y="820" width="220" height="70" rx="35" fill="none" stroke="#5a6078" stroke-width="4"/>'
           + f'<text x="{sw / 2}" y="866" font-family="{FONT}" font-weight="700" font-size="30" fill="#8a90a8" text-anchor="middle">Cancel</text>')
    mid = _phone(540, 960, 560, 1140, 0, scr, True)
    return [("far", .6, far), ("mid", 1.0, mid)]


# ------------------------------------------------------------------ the bedside clock close-up
def clock(p, text):
    far = (f'<defs><radialGradient id="{p}-gw" cx="900" cy="700" r="1100" gradientUnits="userSpaceOnUse">'
           f'<stop offset="0" stop-color="#ffc890" stop-opacity=".75"/><stop offset=".6" stop-color="#ffc890" stop-opacity=".2"/>'
           f'<stop offset="1" stop-color="#ffc890" stop-opacity="0"/></radialGradient>{_radial(p, "bk", "#ffe0a8", .5)}{_radial(p, "bm", "#cfe0ff", .45)}</defs>'
           f'<rect x="-700" y="-700" width="2480" height="3400" fill="{WALL}"/>'
           f'<rect x="-700" y="-700" width="2480" height="3400" fill="url(#{p}-gw)"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-{k})"/>' for x, y, r, k in
                     ((880, 560, 260, "bk"), (120, 420, 180, "bm"), (420, 760, 120, "bk"), (980, 1100, 150, "bk"), (-40, 980, 140, "bm"))))
    mid = (# lamp base and stem on the right, out of focus-ish
           f'<rect x="900" y="300" width="70" height="1000" fill="#e8d8b8" stroke="{INK}" stroke-width="7"/>'
           f'<ellipse cx="935" cy="1300" rx="170" ry="40" fill="#d8c8a8" stroke="{INK}" stroke-width="7"/>'
           f'<ellipse cx="935" cy="1290" rx="320" ry="80" fill="#ffd98a" opacity=".22"/>')
    near = (f'<rect x="-700" y="1300" width="2480" height="1400" fill="#b07a4a"/>'
            f'<path d="M-700,1300 L1780,1300" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="-700" y="1300" width="2480" height="26" fill="#c48a58"/>'
            + "".join(f'<path d="M{x},{y} q140,-12 280,0 t280,0" fill="none" stroke="#9a6a3e" stroke-width="5" opacity=".7"/>' for x, y in ((-120, 1460), (520, 1560), (40, 1700), (640, 1820)))
            + f'<ellipse cx="540" cy="1340" rx="420" ry="40" fill="#ff9a4a" opacity=".12"/>'
            + _clock_face(text, 470, 1190, 2.0, glow=False))
    return [("far", .35, far), ("mid", .7, mid), ("near", 1.0, near)]


# ------------------------------------------------------------------ verse card
def card(p):
    far = (f'<defs>{_grad(p, "gs", [(0, "#1a2a80"), (.5, "#3c56b4"), (1, "#8a9ce0")], -400, 1700)}{_radial(p, "gm", "#fff6d8", .55, .35)}</defs>'
           f'<rect x="-700" y="-700" width="2480" height="3400" fill="url(#{p}-gs)"/>'
           + _stars(21, 150, (-400, -300, 1500, 1350))
           + f'<circle cx="780" cy="330" r="330" fill="url(#{p}-gm)"/><circle cx="780" cy="330" r="80" fill="#fff8dc"/>'
             f'<circle cx="812" cy="310" r="70" fill="#22368e" opacity="0"/>'
           + "".join(f'<g opacity=".55"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .3:.0f}" fill="#c8d4ff"/>'
                     f'<ellipse cx="{x - r * .3:.0f}" cy="{y - r * .15:.0f}" rx="{r * .45:.0f}" ry="{r * .26:.0f}" fill="#d8e0ff"/></g>'
                     for x, y, r in ((160, 520, 200), (960, 760, 180), (420, 1180, 150))))
    mid = ('<path d="M-700,1560 Q-200,1470 250,1530 Q640,1590 1000,1510 Q1400,1450 1780,1540 L1780,2700 L-700,2700 Z" fill="#2a3a86"/>'
           + "".join(f'<g transform="translate({x},{y})"><rect x="-50" y="-70" width="100" height="70" fill="#2a3a86"/><path d="M-62,-70 L0,-116 L62,-70 Z" fill="#2a3a86"/>'
                     f'<rect x="-16" y="-52" width="26" height="26" fill="#ffd98a"/></g>' for x, y in ((120, 1536), (560, 1568), (930, 1520)))
           + '<path d="M-700,1700 Q0,1640 600,1700 Q1100,1750 1780,1680 L1780,2700 L-700,2700 Z" fill="#1e2c6c"/>')
    return [("far", .3, far), ("mid", .6, mid)]


def register():
    import palette
    import scenes
    scenes.SCENES.setdefault("x46_room", room)
    scenes.SCENES.setdefault("x46_phone_sun", phone_sun)
    scenes.SCENES.setdefault("x46_phone_dl", phone_dl)
    scenes.SCENES.setdefault("x46_clock_159", lambda p: clock(p, "1:59"))
    scenes.SCENES.setdefault("x46_clock_200", lambda p: clock(p, "2:00"))
    scenes.SCENES.setdefault("x46_card", card)
    palette.MOODS.setdefault("x46_night", dict(top="#142472", bot="#5a72c8", haze="#4a58a0", rim="#ffd9a0", tint="#1f2656",
                                               ink="#2a1d2e", grade="#6a74c4", g=0.06))
    palette.MOODS.setdefault("x46_day", dict(top="#8fc4f0", bot="#fff0d0", haze="#fff0d8", rim="#fff0c0", tint="#7a5a6a",
                                             ink="#3e2416", grade="#fff2dc", g=0.03))
    palette.MOODS.setdefault("x46_card", dict(top="#1a2a80", bot="#8a9ce0", haze="#6a7cc8", rim="#fff0c8", tint="#1f2656",
                                              ink="#2a1d2e", grade="#8a94d8", g=0.04))
