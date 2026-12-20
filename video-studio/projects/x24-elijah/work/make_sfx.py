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

if "--new" not in sys.argv:
  for name, fn in (("x24_gale", gale), ("x24_quake", quake), ("x24_blaze", blaze), ("x24_hush", hush)):
      S.write_wav(str(OUT / f"{name}.wav"), fn()); print("wrote", name)

def steps(sec=4.0, rate=1.9):
    """Footsteps on sand and gravel: soft crunches, slightly uneven."""
    n = int(sec * SR); x = np.zeros(n)
    t = .1
    while t < sec - .2:
        m = int(.14 * SR); tt = np.arange(m) / SR
        c = band(rng.standard_normal(m), 400, 4500, soft=1) * np.exp(-tt * 38) * (.7 + .3 * rng.random())
        c += band(rng.standard_normal(m), 60, 300, soft=1) * np.exp(-tt * 30) * .5
        put(x, t, c, .6)
        t += 1 / rate * (.92 + .16 * rng.random())
    return reverb(x, .6, .08)

def crackle(sec=8.0):
    """A small campfire: soft roar with random pops and crackles."""
    x = S.fire(sec, .55)
    for _ in range(int(sec * 9)):
        m = int(.03 * SR); tt = np.arange(m) / SR
        put(x, rng.random() * (sec - .1), band(rng.standard_normal(m), 1500, 7000) * np.exp(-tt * 160), .5 * rng.random())
    n = len(x); tt = np.arange(n) / SR
    return x * np.minimum(1, tt / .8) * np.clip((sec - tt) / .8, 0, 1)

def desert(sec=10.0):
    """Hot desert air: a low steady breeze with slow swells."""
    n = int(sec * SR); tt = np.arange(n) / SR
    x = band(rng.standard_normal(n), 150, 1400, soft=1) * .35 * (.6 + .4 * np.sin(2 * np.pi * .13 * tt + 1) ** 2)
    return x * np.minimum(1, tt / 1.2) * np.clip((sec - tt) / 1.2, 0, 1)

def birds(sec=6.0):
    """Dawn birds: a few gentle chirps and trills, far away."""
    n = int(sec * SR); x = np.zeros(n)
    for k in range(14):
        m = int(.12 * SR); tt = np.arange(m) / SR
        f0 = 2600 + rng.random() * 1800
        ch = np.sin(2 * np.pi * (f0 * tt + 3000 * tt ** 2 * (1 if k % 2 else -1))) * np.sin(np.pi * tt / tt[-1]) ** 2
        put(x, .3 + rng.random() * (sec - .8), ch, .12 + .1 * rng.random())
    return reverb(x, 1.8, .3)

def shimmer(sec=3.0):
    """Angel / glory shimmer: soft bell partials swelling then fading."""
    n = int(sec * SR); tt = np.arange(n) / SR
    e = np.sin(np.pi * tt / sec) ** 2
    x = sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((659.3, .09), (987.8, .07), (1318.5, .05), (1975.5, .03))) * e
    x += band(rng.standard_normal(n), 3000, 9000, soft=1) * .05 * e
    return reverb(x, 2.5, .35)

for name, fn in (("x24_steps", steps), ("x24_crackle", crackle), ("x24_desert", desert), ("x24_birds", birds), ("x24_shimmer", shimmer)):
    S.write_wav(str(OUT / f"{name}.wav"), fn()); print("wrote", name)
