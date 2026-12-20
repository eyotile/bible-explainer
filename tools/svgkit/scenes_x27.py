"""x27 "I Will Not Believe" (Thomas, John 20): the painted upper room (our own GPT Image 2 art) graded three ways,
plus the hands insert and the verse-card backdrop. Loads automatically via explainer.register().

Colour script (v2, user: bright and colourful): warm lamps against a light blue-teal evening at the start (room_night), a warm-white glow for Jesus
(room_glow, room_glow_jesus), and a visibly warmer, brighter room for the payoff (room_warm).
Grades are baked into JPGs once with PIL (cheap to render); the scene copies them into <build>/assets/x27/.
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROJ = ROOT / "video-studio/projects/x27-thomas"
SRC = PROJ / "assets/gen"
GRADED = PROJ / "assets/graded"
BUILD = PROJ / "svg/build/assets/x27"

# placement of the 1024x1536 painting on the 1080x1920 stage (2:3, a little larger than the frame so the camera can move)
IX, IY, IW, IH = -260, -140, 1600, 2400


def _grade():
    """Make the graded variants once (and again if the source art changes)."""
    from PIL import Image, ImageEnhance, ImageFilter, ImageChops
    GRADED.mkdir(parents=True, exist_ok=True)
    room = SRC / "room.png"
    marks = {n: GRADED / f"{n}.jpg" for n in ("room_night", "room_glow", "room_warm", "room_card", "hands")}
    if all(m.exists() and m.stat().st_mtime >= room.stat().st_mtime for m in marks.values()):
        return
    im = Image.open(room).convert("RGB")
    W, H = im.size

    def radial(cx, cy, r, color, strength):
        """A soft additive light (screen) at (cx, cy) in image pixels."""
        g = Image.new("L", (W, H), 0)
        from PIL import ImageDraw
        d = ImageDraw.Draw(g)
        for k in range(40, 0, -1):
            rr = r * k / 40
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=int(255 * strength * (1 - k / 40) ** 1.6))
        g = g.filter(ImageFilter.GaussianBlur(r / 6))
        layer = Image.new("RGB", (W, H), color)
        return lambda base: ImageChops.screen(base, Image.composite(layer, Image.new("RGB", (W, H), 0), g))

    def tint(base, color, a):
        return Image.blend(base, Image.new("RGB", base.size, color), a)

    def bloom(base, a=.28, r=18):
        return ImageChops.screen(base, ImageEnhance.Brightness(base.filter(ImageFilter.GaussianBlur(r))).enhance(a))

    # night (v2, bright + colourful): a light, saturated blue-teal evening with warm lamp accents, never dim navy/purple
    night = ImageEnhance.Color(im).enhance(1.25)
    night = ImageEnhance.Brightness(night).enhance(1.05)
    night = tint(night, (40, 160, 200), .30)
    for cx, cy in ((95, 590), (225, 590), (930, 520)):       # the oil lamps glow warm
        night = radial(cx, cy, 190, (255, 186, 92), .8)(night)
    night = radial(190, 290, 180, (140, 230, 255), .45)(night)   # bright evening window
    night = bloom(night, .18)
    night.save(marks["room_night"], quality=92)

    # glow: the same night room with a warm-white light standing in the middle of the floor
    glow = radial(520, 860, 700, (255, 205, 130), .42)(night)
    glow = radial(520, 860, 300, (255, 240, 200), .25)(glow)
    glow = bloom(glow, .22)
    glow.save(marks["room_glow"], quality=92)

    # warm: the payoff, visibly warmer and brighter than the opening
    warm = ImageEnhance.Brightness(im).enhance(1.12)
    warm = ImageEnhance.Color(warm).enhance(1.22)
    warm = tint(warm, (255, 196, 120), .08)
    warm = radial(520, 800, 600, (255, 230, 170), .7)(warm)
    warm = bloom(warm, .32)
    warm.save(marks["room_warm"], quality=92)

    # verse card: the warm room, softened and darkened a little so white text reads
    card = ImageEnhance.Brightness(warm.filter(ImageFilter.GaussianBlur(10))).enhance(.62)
    card.save(marks["room_card"], quality=90)

    hands = Image.open(SRC / "hands.png").convert("RGB")
    bloom(hands, .25).save(marks["hands"], quality=92)


def _href(name):
    _grade()
    BUILD.mkdir(parents=True, exist_ok=True)
    src, dst = GRADED / f"{name}.jpg", BUILD / f"{name}.jpg"
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        shutil.copy2(src, dst)
    return f"assets/x27/{name}.jpg"


def _img(p, name, glow=None):
    """The painting as one layer; optional warm-white glow (behind the characters) for Jesus."""
    out = f'<image href="{_href(name)}" x="{IX}" y="{IY}" width="{IW}" height="{IH}" preserveAspectRatio="none"/>'
    if glow:
        x, y, r = glow
        out = (f'<defs><radialGradient id="{p}-jg"><stop offset="0" stop-color="#fffaf0" stop-opacity=".95"/>'
               f'<stop offset=".35" stop-color="#ffe9b8" stop-opacity=".55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient></defs>'
               + out + f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.35:.0f}" fill="url(#{p}-jg)"/>')
    return [("room", 1.0, out)]


def _rays(p):
    import math
    return (f'<g id="{p}-rays" opacity="0">' + "".join(
        f'<path d="M0,0 L{1700 * math.cos(math.radians(a)):.0f},{1700 * math.sin(math.radians(a)):.0f} '
        f'L{1700 * math.cos(math.radians(a + 6)):.0f},{1700 * math.sin(math.radians(a + 6)):.0f} Z" fill="#fff6dc" opacity=".14"/>'
        for a in range(0, 360, 18)) + '</g>')


def register():
    import scenes
    import palette
    # soft grades: the paintings carry the colour, so the multiply grade stays light
    palette.MOODS.setdefault("x27_night", dict(top="#2a8fb0", bot="#7fd0d8", haze="#9fe0e6", rim="#ffe0a0", tint="#2a7a96", ink="#1d3a46", grade="#bfeaf0", g=0.04))
    palette.MOODS.setdefault("x27_glow", dict(top="#4aa8c0", bot="#ffd890", haze="#ffe0a8", rim="#fff0c8", tint="#4a8aa0", ink="#3e2012", grade="#ffe2b0", g=0.06))
    palette.MOODS.setdefault("x27_warm", dict(top="#ffb85c", bot="#fff2c6", haze="#ffe4b0", rim="#fff3c0", tint="#8a4a6a", ink="#4e2c16", grade="#fff0d8", g=0.0))
    S = scenes.SCENES
    S.setdefault("x27_room_night", lambda p: _img(p, "room_night"))
    S.setdefault("x27_room_glow", lambda p: _img(p, "room_glow"))
    S.setdefault("x27_room_jesus", lambda p: [("room", 1.0, _img(p, "room_glow", (540, 1250, 420))[0][2] + _rays(p))])
    S.setdefault("x27_room_warm", lambda p: [("room", 1.0, _img(p, "room_warm", (560, 1250, 460))[0][2] + _rays(p))])
    S.setdefault("x27_hands", lambda p: [("room", 1.0, f'<image href="{_href("hands")}" x="-180" y="-120" width="1440" height="2160" preserveAspectRatio="none"/>')])
    S.setdefault("x27_card", lambda p: _img(p, "room_card"))
