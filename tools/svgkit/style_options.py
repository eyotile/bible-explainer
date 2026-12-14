"""Character style options sheet: the same two locked characters (Jesus, Leah) drawn in six looks, to choose a brand style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from chars import character, PRESETS  # noqa: E402

PW, PH = 540, 600


def person(who, x, g, h, st, over=None):
    """Grown-up proportions (~6 heads tall). st: dict(outline, sw, mode, face, filt)."""
    J = who == "jesus"
    r = h / 12.5
    hy = g - h + r                        # head centre
    sh = hy + r * 1.55                    # shoulders
    hip = sh + h * .36
    mode = st["mode"]
    col = {  # colour by part
        "skin": "#dfb08a" if J else "#e2a882", "hair": "#5a3a22" if J else "#2a1a14",
        "top": "#f6efe0" if J else "#6f8fb8", "low": "#f6efe0" if J else "#3b3f5a", "sash": "#c0563a", "shoe": "#6e4a2e" if J else "#2a2430"}
    col.update(over or {})
    if mode == "silhouette":
        col = {k: "#1b1220" for k in col}
    if mode == "line":
        col = {k: ("#c0563a" if k == "sash" else "#fffdf8") for k in col}
    if mode == "flat":
        col["top"] = "#efe4cf" if J else "#7d9cc4"
    o = st["outline"]; sw = st["sw"]
    S = f'stroke="{o}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if o else ""
    p = []
    # back hair
    if J:
        p.append(f'<path d="M{x - r * 1.15},{hy - r * .2} Q{x - r * 1.3},{sh + r * .9} {x - r * .7},{sh + r * .7} L{x + r * .7},{sh + r * .7} Q{x + r * 1.3},{sh + r * .9} {x + r * 1.15},{hy - r * .2} Q{x},{hy - r * 1.6} {x - r * 1.15},{hy - r * .2}Z" fill="{col["hair"]}" {S}/>')
    else:
        p.append(f'<path d="M{x - r * 1.1},{hy} Q{x - r * 1.45},{sh + r * 2.2} {x - r * .9},{sh + r * 2.4} L{x + r * .9},{sh + r * 2.4} Q{x + r * 1.45},{sh + r * 2.2} {x + r * 1.1},{hy} Q{x},{hy - r * 1.7} {x - r * 1.1},{hy}Z" fill="{col["hair"]}" {S}/>')
    # legs / robe
    if J:
        p.append(f'<path d="M{x - r * 1.5},{sh} L{x + r * 1.5},{sh} L{x + r * 2.1},{g - r * .25} L{x - r * 2.1},{g - r * .25}Z" fill="{col["top"]}" {S}/>')
        p.append(f'<path d="M{x - r * 1.3},{sh + r * .1} L{x + r * 1.0},{hip}" stroke="{col["sash"]}" stroke-width="{r * .55}" stroke-linecap="round"/>')
        p.append(f'<path d="M{x - r * 1.75},{hip - r * .3} L{x + r * 1.75},{hip - r * .3}" stroke="{col["sash"]}" stroke-width="{r * .35}"/>')
        p += [f'<ellipse cx="{x + d * r * .8}" cy="{g - r * .2}" rx="{r * .6}" ry="{r * .25}" fill="{col["shoe"]}" {S}/>' for d in (-1, 1)]
    else:
        for d in (-1, 1):
            p.append(f'<path d="M{x + d * r * .55},{hip} L{x + d * r * .6},{g - r * .4}" stroke="{col["low"]}" stroke-width="{r * .95}" stroke-linecap="round"/>')
            if o:
                p.append(f'<path d="M{x + d * r * .55 - d * r * .48},{hip} L{x + d * r * .6 - d * r * .48},{g - r * .4}" stroke="{o}" stroke-width="{sw * .8}"/>')
            p.append(f'<ellipse cx="{x + d * r * .75}" cy="{g - r * .25}" rx="{r * .6}" ry="{r * .27}" fill="{col["shoe"]}" {S}/>')
        p.append(f'<path d="M{x - r * 1.35},{sh} L{x + r * 1.35},{sh} L{x + r * 1.5},{hip + r * .3} L{x - r * 1.5},{hip + r * .3}Z" fill="{col["top"]}" {S}/>')
    # arms
    for d in (-1, 1):
        ax = x + d * r * (1.55 if J else 1.4)
        p.append(f'<path d="M{ax},{sh + r * .3} Q{ax + d * r * .5},{sh + h * .2} {ax + d * r * .15},{hip + r * .4}" fill="none" stroke="{col["top"]}" stroke-width="{r * .75}" stroke-linecap="round"/>')
        if o:
            p.append(f'<path d="M{ax + d * r * .38},{sh + r * .4} Q{ax + d * r * .88},{sh + h * .2} {ax + d * r * .5},{hip + r * .35}" fill="none" stroke="{o}" stroke-width="{sw * .8}"/>')
        p.append(f'<circle cx="{ax + d * r * .15}" cy="{hip + r * .55}" r="{r * .36}" fill="{col["skin"]}" {S}/>')
    # neck + head
    p.append(f'<rect x="{x - r * .3}" y="{hy + r * .7}" width="{r * .6}" height="{r * .9}" fill="{col["skin"]}"/>')
    p.append(f'<ellipse cx="{x}" cy="{hy}" rx="{r * .92}" ry="{r * 1.05}" fill="{col["skin"]}" {S}/>')
    if J:
        p.append(f'<path d="M{x - r * .9},{hy + r * .2} Q{x - r * .8},{hy + r * 1.4} {x},{hy + r * 1.5} Q{x + r * .8},{hy + r * 1.4} {x + r * .9},{hy + r * .2} Q{x + r * .55},{hy + r * .62} {x + r * .3},{hy + r * .52} Q{x},{hy + r * .45} {x - r * .3},{hy + r * .52} Q{x - r * .55},{hy + r * .62} {x - r * .9},{hy + r * .2}Z" fill="{col["hair"]}" {S}/>')
        # middle part, hair sweeping down both sides of the face (as in the classic paintings)
        p += [f'<path d="M{x},{hy - r * 1.15} Q{x + d * r * .55},{hy - r * .95} {x + d * r * .8},{hy - r * .2} Q{x + d * r * .88},{hy + r * .4} {x + d * r * .95},{hy + r * .9} '
              f'Q{x + d * r * 1.3},{hy + r * .2} {x + d * r * 1.1},{hy - r * .6} Q{x + d * r * .7},{hy - r * 1.35} {x},{hy - r * 1.32}Z" fill="{col["hair"]}"/>' for d in (-1, 1)]
        p += [f'<path d="M{x + d * r * .3},{hy - r * 1.0} Q{x + d * r * .75},{hy - r * .5} {x + d * r * .85},{hy + r * .3}" fill="none" stroke="{col.get("hair_hi", "#8a5a34")}" stroke-width="2.5" opacity=".7"/>' for d in (-1, 1)]
    else:
        p.append(f'<path d="M{x - r * .98},{hy + r * .2} Q{x - r * .7},{hy - r * .8} {x + r * .4},{hy - r * .55} Q{x + r * .9},{hy - r * .3} {x + r * .98},{hy + r * .2} Q{x + r * 1.1},{hy - r * 1.4} {x},{hy - r * 1.25} Q{x - r * 1.2},{hy - r * 1.3} {x - r * .98},{hy + r * .2}Z" fill="{col["hair"]}"/>')
    f = st["face"]
    if f:
        ink = "#2a1a10" if mode != "line" else "#2a1a10"
        if f == "dots":
            p += [f'<circle cx="{x + d * r * .35}" cy="{hy + r * .05}" r="{r * .1}" fill="{ink}"/>' for d in (-1, 1)]
        elif f == "eyes":
            p += [f'<ellipse cx="{x + d * r * .36}" cy="{hy}" rx="{r * .2}" ry="{r * .25}" fill="#fff" stroke="{ink}" stroke-width="2"/>'
                  f'<circle cx="{x + d * r * .36 + r * .05}" cy="{hy + r * .03}" r="{r * .11}" fill="{ink}"/>' for d in (-1, 1)]
            p += [f'<path d="M{x + d * r * .18},{hy - r * .38} L{x + d * r * .55},{hy - r * .42}" stroke="{ink}" stroke-width="3"/>' for d in (-1, 1)]
        if f in ("dots", "eyes"):
            p.append(f'<path d="M{x - r * .07},{hy + r * .15} Q{x + r * .05},{hy + r * .32} {x - r * .04},{hy + r * .38}" fill="none" stroke="{ink}" stroke-width="2"/>')
            if True:
                p.append(f'<path d="M{x - r * .2},{hy + r * .58} Q{x},{hy + r * .68} {x + r * .2},{hy + r * .58}" fill="none" stroke="{"#f2d8c8" if J else ink}" stroke-width="3"/>')
        if st.get("blush"):
            p += [f'<circle cx="{x + d * r * .55}" cy="{hy + r * .4}" r="{r * .14}" fill="#f08a7a" opacity=".45"/>' for d in (-1, 1)]
    flt = f' filter="url(#{st["filt"]})"' if st.get("filt") else ""
    return f'<g{flt}>{"".join(p)}</g>'


def panel(i, title, sub, bg, body):
    x0, y0 = (i % 2) * PW, 160 + (i // 2) * PH
    return (f'<g transform="translate({x0},{y0})"><clipPath id="cp{i}"><rect x="12" y="12" width="{PW - 24}" height="{PH - 24}" rx="28"/></clipPath>'
            f'<g clip-path="url(#cp{i})">{bg}{body}</g><rect x="12" y="12" width="{PW - 24}" height="{PH - 24}" rx="28" fill="none" stroke="#2a1a10" stroke-width="3"/>'
            f'<rect x="28" y="28" width="58" height="58" rx="16" fill="#2a1a10"/><text x="57" y="70" text-anchor="middle" font:="" font-family="Nunito,sans-serif" font-weight="900" font-size="38" fill="#ffd23f">{"ABCDEF"[i]}</text>'
            f'<text x="100" y="62" font-family="Nunito,sans-serif" font-weight="900" font-size="34" fill="{"#fff" if i == 3 else "#2a1a10"}">{title}</text>'
            f'<text x="{PW / 2}" y="{PH - 34}" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="700" font-size="24" fill="{"#fff" if i == 3 else "#4a3a2e"}">{sub}</text></g>')


def page():
    P = []
    # A: current chibi
    a = (f'<g transform="translate(170,470) scale(.62)">{character("a1", dict(PRESETS["jesus"], hose=False))}</g>'
         f'<g transform="translate(370,470) scale(.62)">{character("a2", dict(PRESETS["leah"], hose=False))}</g>')
    P.append(panel(0, "Chibi (now)", "big heads, big eyes: best for kids", '<rect width="540" height="600" fill="#fde9c4"/>', a))
    # B: storybook grown-up
    sb = dict(outline="#3a2418", sw=4, mode="color", face="dots", blush=True)
    P.append(panel(1, "Storybook", "grown-up, warm: emotional stories", '<rect width="540" height="600" fill="#f2c9b8"/><rect y="470" width="540" height="130" fill="#d9a08a"/>',
                   person("jesus", 180, 520, 400, sb) + person("leah", 370, 520, 360, sb)))
    # C: flat minimal
    fl = dict(outline=None, sw=0, mode="flat", face="dots")
    P.append(panel(2, "Flat minimal", "no outlines, calm: devotionals", '<rect width="540" height="600" fill="#cfe3dc"/><circle cx="420" cy="170" r="70" fill="#f7d99a"/><rect y="480" width="540" height="120" fill="#a9cbbf"/>',
                   person("jesus", 180, 520, 400, fl) + person("leah", 370, 520, 360, fl)))
    # D: silhouette and light
    si = dict(outline="#ffb36b", sw=3, mode="silhouette", face=None)
    P.append(panel(3, "Silhouette", "cinematic, faceless: big emotion", '<defs><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1a4a"/><stop offset=".55" stop-color="#d9566b"/><stop offset=".8" stop-color="#ffb36b"/></linearGradient>'
                   '<radialGradient id="halo"><stop offset="0" stop-color="#fff4c8" stop-opacity=".9"/><stop offset="1" stop-color="#fff4c8" stop-opacity="0"/></radialGradient></defs>'
                   '<rect width="540" height="600" fill="url(#sun)"/><circle cx="180" cy="150" r="150" fill="url(#halo)"/><rect y="510" width="540" height="90" fill="#1b1220"/>',
                   person("jesus", 180, 520, 400, si) + person("leah", 370, 520, 360, si)))
    # E: paper cut-out
    pc = dict(outline="#fffdf6", sw=6, mode="color", face="dots", blush=True, filt="paper")
    P.append(panel(4, "Paper cut-out", "handmade, textured: kids + store", '<rect width="540" height="600" fill="#bfe0f2"/><path d="M0,470 Q140,420 270,470 T540,460 V600 H0Z" fill="#8fcf8a" filter="url(#paper)"/>',
                   person("jesus", 180, 520, 400, pc) + person("leah", 370, 520, 360, pc)))
    # F: line art doodle
    ln = dict(outline="#2a1a10", sw=4, mode="line", face="eyes")
    P.append(panel(5, "Line doodle", "sketchbook, one accent colour", '<rect width="540" height="600" fill="#fffdf8"/><path d="M40,522 L500,518" stroke="#2a1a10" stroke-width="3"/>',
                   person("jesus", 180, 520, 400, ln) + person("leah", 370, 520, 360, ln)))
    return ('<html><body style="margin:0;background:#f7efe2"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1980" viewBox="0 0 1080 1980">'
            '<defs><filter id="paper" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="5" dy="7" stdDeviation="3" flood-color="#000" flood-opacity=".3"/></filter></defs>'
            '<text x="540" y="80" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="900" font-size="56" fill="#2a1a10">Pick a character style</text>'
            '<text x="540" y="128" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="700" font-size="28" fill="#7a5a44">same Jesus + Leah, six looks, all drawn in code</text>'
            + "".join(P) + "</svg></body></html>")




def jesus_page():
    tones = [("Current", "#c98f68"), ("Warm light", "#dfb08a"), ("Light", "#ecc3a0")]
    hair = {"hair": "#5a3a22", "hair_hi": "#a0703f"}
    sb = dict(outline="#3a2418", sw=4, mode="color", face="dots", blush=True)
    cells = []
    for i, (name, skin) in enumerate(tones):
        x0 = i * 360
        ch = dict(PRESETS["jesus"], hose=False, skin=skin, hair_color="#5a3a22", beard_color="#5a3a22")
        cells.append(f'<g transform="translate({x0},0)"><rect x="10" y="150" width="340" height="1700" rx="28" fill="#fdf6ea" stroke="#2a1a10" stroke-width="3"/>'
                     f'<text x="180" y="215" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="900" font-size="40" fill="#2a1a10">{"123"[i]}. {name}</text>'
                     f'<circle cx="180" cy="262" r="22" fill="{skin}" stroke="#2a1a10" stroke-width="3"/>'
                     f'<g transform="translate(180,760) scale(.8)">{character(f"j{i}", ch)}</g>'
                     f'<text x="180" y="820" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="26" fill="#7a5a44">kids style</text>'
                     + person("jesus", 180, 1520, 620, sb, {"skin": skin, **hair})
                     + f'<text x="180" y="1580" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="800" font-size="26" fill="#7a5a44">storybook style</text>'
                     + '</g>')
    return ('<html><body style="margin:0;background:#f7efe2"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1900" viewBox="0 0 1080 1900">'
            '<text x="540" y="80" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="900" font-size="54" fill="#2a1a10">Jesus: pick a skin tone</text>'
            '<text x="540" y="126" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="700" font-size="26" fill="#7a5a44">classic look: middle-parted wavy brown hair, full beard, white robe, red sash</text>'
            + "".join(cells) + "</svg></body></html>")


if __name__ == "__main__":
    pathlib.Path(sys.argv[1]).write_text(jesus_page() if "--jesus" in sys.argv else page())
