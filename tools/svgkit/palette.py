"""Colour script: one mood per shot. Every mood sets the sky, the atmospheric haze for far layers,
the rim light and shadow tint used on characters, the outline ink, and a soft colour grade.
Shadows are coloured (cool, more saturated), never grey; lines are a warm dark, never black.

Use in a story:  shots: - scene: valley   mood: golden
"""

MOODS = {
    #           sky top    sky bottom  haze       rim        shadow tint  ink        grade colour  grade opacity
    "midday": dict(top="#5fb8f0", bot="#ffe7b0", haze="#cfe8f5", rim="#fff7dc", tint="#4b3f8f", ink="#4a2c1a", grade="#ffffff", g=0.0),
    "dawn":   dict(top="#8fa8e8", bot="#ffc9b0", haze="#f3d3d8", rim="#ffd0d8", tint="#5b3f8f", ink="#4a2a2e", grade="#ffb8a8", g=0.16),
    "golden": dict(top="#f6b26b", bot="#ffe7b0", haze="#f8d8a8", rim="#ffd27a", tint="#7a3f6e", ink="#4e2816", grade="#ffb35c", g=0.20),
    "dusk":   dict(top="#f3a25a", bot="#ffe2b0", haze="#e8c0a0", rim="#ffc08a", tint="#6a3a7a", ink="#4a2618", grade="#f39a5a", g=0.18),
    "night":  dict(top="#1e2550", bot="#3b3f7a", haze="#3a4078", rim="#a8c8ff", tint="#1a1f4a", ink="#231d3e", grade="#3b4a9a", g=0.30),
    "lamp":   dict(top="#7a3b2a", bot="#c9553d", haze="#c97a55", rim="#ffcf7a", tint="#5a2a4a", ink="#3e2012", grade="#ff9f4a", g=0.16),
    "grey":   dict(top="#8d95a8", bot="#cfc9bd", haze="#b8b8bc", rim="#e8e4dc", tint="#3e3f66", ink="#3e3236", grade="#7a7f99", g=0.22),
    "storm":  dict(top="#28304e", bot="#4f5d82", haze="#4a5678", rim="#b8d0f0", tint="#1c2140", ink="#202238", grade="#36467a", g=0.26),
    "glory":  dict(top="#ffb85c", bot="#fff2c6", haze="#ffe4b0", rim="#fff3c0", tint="#8a4a6a", ink="#4e2c16", grade="#ffd27a", g=0.12),
}
DEFAULT = "midday"


def mood(name):
    return MOODS.get(name or DEFAULT, MOODS[DEFAULT])


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    """Blend colour a toward b by t (0..1)."""
    x, y = _hex(a), _hex(b)
    return "#" + "".join(f"{int(round(p + (q - p) * t)):02x}" for p, q in zip(x, y))


def cool_shadow(c, tint="#4b3f8f", depth=0.30):
    """A coloured shadow: darker, shifted toward the mood's tint (more saturated than plain darkening)."""
    return mix(c, tint, depth)
