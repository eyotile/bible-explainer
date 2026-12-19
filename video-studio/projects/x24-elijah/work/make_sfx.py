"""x24-elijah: synthesize the storm SFX into library/sfx (new names, x24_ prefix). No samples, no paid calls."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "tools/svgkit"))
import numpy as np, synth as S
from synth import SR, band, reverb, put, rng
OUT = pathlib.Path(__file__).resolve().parents[4] / "library/sfx"

def gale(sec=3.0):
    """A great and strong wind: a howling gust that builds, with rock cracks."""
    n = int(sec * SR); tt = np.arange(n) / SR
    howl = band(rng.standard_normal(n), 250, 2400, soft=1) * (.5 + .5 * np.sin(2 * np.pi * .9 * tt) ** 2)
    low = band(rng.standard_normal(n), 60, 300, soft=1) * .8
    x = (howl + low) * np.minimum(1, tt / .5) ** 1.5 * np.clip((sec - tt) / .4, 0, 1)
    for c in (0.9, 1.5, 2.1, 2.4):   # rocks breaking
        put(x, c, S.impact(.5)[:int(.8 * SR)], .5)
    return reverb(np.tanh(x * 1.2), 2.0, .25)

def quake(sec=2.6):
    """An earthquake: a deep shuddering rumble with grinding debris."""
    n = int(sec * SR); tt = np.arange(n) / SR
    rum = band(rng.standard_normal(n), 25, 140, soft=1) * 2.4 * (.6 + .4 * np.sin(2 * np.pi * 7 * tt))
    grind = band(rng.standard_normal(n), 300, 2000) * .25 * S.slowrand(n, int(.07 * SR), .2, 1)
    x = (rum + grind) * np.minimum(1, tt / .15) * np.clip((sec - tt) / .6, 0, 1)
    put(x, 0.0, S.impact(1.0), .9)
    return np.tanh(x * 1.3)

def blaze(sec=2.6):
    """A fire: a whoosh of ignition then a roaring blaze."""
    x = S.fire(sec, 1.4)
    put(x, 0.0, S.whoosh(.6, True, 1.0), 1.0)
    n = len(x); tt = np.arange(n) / SR
    x += band(rng.standard_normal(n), 40, 200, soft=1) * .6 * np.minimum(1, tt / .2) * np.clip((sec - tt) / .5, 0, 1)
    return reverb(np.tanh(x * 1.2), 1.6, .2)

def hush(sec=2.8):
    """The still small voice: a soft airy breath with a faint high shimmer."""
    n = int(sec * SR); tt = np.arange(n) / SR
    air = band(rng.standard_normal(n), 900, 5000, soft=1) * .25 * np.sin(np.pi * tt / sec) ** 2
    shim = sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((1318.5, .05), (1975.5, .03), (2637, .02))) * np.sin(np.pi * tt / sec) ** 3
    return reverb(air + shim, 3.0, .4)

for name, fn in (("x24_gale", gale), ("x24_quake", quake), ("x24_blaze", blaze), ("x24_hush", hush)):
    S.write_wav(str(OUT / f"{name}.wav"), fn()); print("wrote", name)
