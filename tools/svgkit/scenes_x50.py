"""x50 "Everyone Else": a bright park on a hill path with a bench, and a sunrise hilltop. Code-drawn (no paid art).
House style: blue sky, white clouds, green hills, warm light, flowers (via scatter). Reuses x52's lawn, hedge and bench.
Scenes:
  x50_park        wide park: sky (sun high on the LEFT, away from heads), clouds, hills, hedge, lawn with a pale path
  x50_park_cu     close-up backdrop, sun on the left: soft sky and hills, blurred hedge (nothing busy behind heads)
  x50_park_cur    the same close-up backdrop with the sun on the RIGHT (for the reverse angle)
  x50_park_soft   the wide park a little cooler, the sun behind a cloud (the quiet confession beat)
  x50_park_gold   the wide park in warm late light (grace)
  x50_hill        wide sunrise hilltop: warm sky, low sun on the horizon at the left, layered hills, a path up the hill
  x50_hill_cu     close-up backdrop on the hilltop: golden sky, blurred hills, the sun low on the left
  x50_hill_gold   the hilltop at golden hour, sun a little higher (narrator wide + verse card)
Props: x52_bench (from scenes_x52).
Loads automatically via explainer.register()."""
from scenes_x43 import _clouds, _hills, _sky
from scenes_x52 import _hedge, _lawn

INK = "#3e2416"


def park(p, cu=False, sun=(170, 300), tone="day"):
    sky = {"day": ("#2f8fe6", "#7cc4f2", "#d8f0fa", "#fff0c8"),
           "soft": ("#5b93cf", "#98bfe0", "#dfe8f0", "#f2ecdc"),
           "gold": ("#3a8fe0", "#86c2f0", "#ffe4b8", "#ffc98a")}[tone]
    far = _sky(p, sky, sun=sun)
    if tone == "soft":   # the sun slips behind a big cloud
        far += _clouds([(sun[0] + 20, sun[1] + 30, 330)], c="#f4f6fa")
    far += _clouds([(760, 190, 230), (1120, 420, 170), (420, 560, 150), (-160, 520, 190)]) + _hills(1180)
    if cu:
        mid = _hedge(1500, "#56ad56", blur=14, p=p)
        return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, _lawn(p, 1520, path=False))]
    mid = _hedge(1400, "#52a854")
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, _lawn(p, 1400))]


def _hill_sky(p, sun, gold=False):
    sky = ("#4a8fe0", "#9cc8f0", "#ffd9a8", "#ffb870") if not gold else ("#3d88de", "#8fc4f0", "#ffe2b0", "#ffc27a")
    return _sky(p, sky, sun=sun)


def hill(p, cu=False, gold=False):
    sun = ((40, 1000) if cu else (300, 980)) if not gold else (320, 760)
    far = (_hill_sky(p, sun, gold) + _clouds([(760, 260, 220), (1130, 520, 150), (-120, 380, 200)], c="#fff6ec")
           # distant ridges in warm haze
           + '<path d="M-700,1130 Q-250,990 150,1080 Q520,960 900,1060 Q1300,970 1780,1050 L1780,1700 L-700,1700 Z" fill="#a9cf8a" opacity=".75"/>'
           + _hills(1180, "#86c66a", "#6db262"))
    if cu:
        mid = _hedge(1520, "#62b25a", blur=16, p=p)
        near = (f'<defs><linearGradient id="{p}-gh" gradientUnits="userSpaceOnUse" x1="0" y1="1520" x2="0" y2="2600">'
                f'<stop offset="0" stop-color="#8fd274"/><stop offset="1" stop-color="#5fb35a"/></linearGradient></defs>'
                f'<rect x="-700" y="1530" width="2480" height="1200" fill="url(#{p}-gh)"/>')
        return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]
    # the hilltop: a broad green crest, a pale path winding up from the bottom of the frame over the crest toward the sun
    mid = '<path d="M-700,1330 Q-150,1200 380,1250 Q820,1290 1200,1230 Q1500,1190 1780,1250 L1780,1900 L-700,1900 Z" fill="#7cc86a"/>'
    near = (f'<defs><linearGradient id="{p}-gn" gradientUnits="userSpaceOnUse" x1="0" y1="1400" x2="0" y2="2600">'
            f'<stop offset="0" stop-color="#7fca68"/><stop offset="1" stop-color="#58ac54"/></linearGradient></defs>'
            f'<rect x="-700" y="1400" width="2480" height="1300" fill="url(#{p}-gn)"/>'
            '<path d="M452,1396 Q410,1500 440,1620 Q520,1800 400,1980 Q300,2160 340,2620 L780,2620 Q720,2160 820,1980 Q940,1770 700,1610 Q540,1500 512,1396 Z" '
            f'fill="#f8e8c6" stroke="{INK}" stroke-width="6"/>'
            '<path d="M478,1470 Q462,1560 540,1660" stroke="#f0d8a8" stroke-width="12" fill="none" stroke-linecap="round" opacity=".8"/>')
    near += (f'<path d="M-700,1412 Q-100,1392 470,1404 Q900,1414 1780,1396 L1780,1380 L-700,1380 Z" fill="#7cc86a"/>'
             '<path d="M-700,1412 Q-100,1392 470,1404 Q900,1414 1780,1396" fill="none" stroke="#62ae58" stroke-width="6" opacity=".7"/>')
    for x, y in ((-200, 1500), (120, 1900), (1000, 1520), (1240, 1980), (900, 2300), (60, 2400)):
        near += f'<path d="M{x},{y} l10,-34 l8,30 l10,-40 l8,40 l10,-28 l6,32" fill="none" stroke="#4a9a48" stroke-width="6" stroke-linecap="round"/>'
    return [("far", .3, far), ("mid", .65, mid), ("near", 1.0, near)]


def register():
    import palette
    import scenes
    scenes.SCENES.setdefault("x50_park", lambda p: park(p))
    scenes.SCENES.setdefault("x50_park_cu", lambda p: park(p, cu=True, sun=(110, 330)))
    scenes.SCENES.setdefault("x50_park_cur", lambda p: park(p, cu=True, sun=(980, 330)))
    scenes.SCENES.setdefault("x50_park_soft", lambda p: park(p, tone="soft", sun=(880, 300)))
    scenes.SCENES.setdefault("x50_park_soft_cu", lambda p: park(p, cu=True, tone="soft", sun=(900, 320)))
    scenes.SCENES.setdefault("x50_park_gold", lambda p: park(p, tone="gold", sun=(200, 380)))
    scenes.SCENES.setdefault("x50_park_gold_cu", lambda p: park(p, cu=True, tone="gold", sun=(120, 380)))
    scenes.SCENES.setdefault("x50_hill", lambda p: hill(p))
    scenes.SCENES.setdefault("x50_hill_cu", lambda p: hill(p, cu=True))
    scenes.SCENES.setdefault("x50_hill_gold", lambda p: hill(p, gold=True))
    palette.MOODS.setdefault("x50_day", dict(top="#2f8fe6", bot="#fff0c8", haze="#e2f2fa", rim="#fff2c8", tint="#4b4f8f",
                                             ink="#3e2416", grade="#ffffff", g=0.0))
    palette.MOODS.setdefault("x50_sunrise", dict(top="#4a8fe0", bot="#ffc98a", haze="#ffe8cc", rim="#fff0c0", tint="#7a5a8a",
                                                 ink="#3e2416", grade="#fff4e4", g=0.03))
    palette.MOODS.setdefault("x50_soft", dict(top="#5b93cf", bot="#f2ecdc", haze="#e6eef6", rim="#f4f0e4", tint="#5a5f8f",
                                              ink="#3e2416", grade="#f8f8ff", g=0.02))
    palette.MOODS.setdefault("x50_glory", dict(top="#4aa0ea", bot="#ffe0a0", haze="#fff0d0", rim="#fff4c0", tint="#8a6a9a",
                                               ink="#3e2416", grade="#ffefd0", g=0.05))
