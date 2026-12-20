#!/usr/bin/env python3
"""Nature sound effects synthesized with numpy (royalty-free, nothing to license). Writes into library/sfx if missing.

  python3 tools/svgkit/nature_sfx.py          # makes the files below once
  amb_storm      30 s rain + gusting wind bed (use as a long sfx cue under a storm)
  amb_storm12 / amb_calm12   12 s versions (a cue can't be trimmed, so pick the length that fits the scene)
  amb_calm       30 s soft lapping water and a light breeze (shore, calm sea)
  syn_thunder    a crack and a long rolling rumble
  syn_wave       a wave crashing over a hull
  syn_lap        one small wave lapping (gentle)
"""
import pathlib, sys
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from synth import SR, band, write_wav, reverb  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parents[2] / "library/sfx"
R = np.random.default_rng(21)


def noise(sec):
    return R.standard_normal(int(sec * SR))


def lfo(sec, f, ph=0.0):
    t = np.arange(int(sec * SR)) / SR
    return np.sin(2 * np.pi * f * t + ph)


def smooth_env(sec, pts):
    """piecewise-linear envelope from [(t, v)]"""
    t = np.arange(int(sec * SR)) / SR
    xs, ys = zip(*pts)
    return np.interp(t, xs, ys)


def fade(x, a=.5, r=.8):
    n = len(x); e = np.ones(n)
    ia, ir = int(a * SR), int(r * SR)
    e[:ia] = np.linspace(0, 1, ia); e[n - ir:] = np.linspace(1, 0, ir)
    return x * e


def amb_storm(sec=30.0):
    rain = band(noise(sec), 1800, 9000, soft=.8) * .35
    hiss = band(noise(sec), 400, 2500, soft=.8) * .25
    gust = (.55 + .45 * np.clip(lfo(sec, .11) * .6 + lfo(sec, .037, 1.3) * .5, -1, 1))
    wind = band(noise(sec), 150, 700, soft=1.2) * gust * .9
    whistle = band(noise(sec), 900, 1300, soft=2) * np.clip(lfo(sec, .07, .4), 0, 1) ** 2 * .3
    surf = band(noise(sec), 60, 300, soft=1) * (.6 + .4 * lfo(sec, .18)) * .8
    return fade(rain + hiss + wind + whistle + surf, 1.5, 2.0)


def amb_calm(sec=30.0):
    laps = np.zeros(int(sec * SR))
    t = .4
    while t < sec - 2:
        laps[int(t * SR):int(t * SR) + int(1.6 * SR)] += lap(1.6)[:len(laps[int(t * SR):int(t * SR) + int(1.6 * SR)])] * R.uniform(.5, 1.0)
        t += R.uniform(1.4, 2.6)
    breeze = band(noise(sec), 200, 900, soft=1.5) * (.5 + .5 * lfo(sec, .06)) * .12
    return fade(laps + breeze, 1.5, 2.0)


def lap(sec=1.6):
    e = smooth_env(sec, [(0, 0), (.35, 1), (.7, .5), (sec, 0)])
    return band(noise(sec), 300, 2400, soft=1.2) * e * .5


def thunder(sec=5.5):
    crack = band(noise(.35), 1200, 7000) * smooth_env(.35, [(0, 1), (.03, .8), (.35, 0)]) * .9
    rum = band(noise(sec), 30, 220, soft=1.5) * smooth_env(sec, [(0, 0), (.12, 1), (1.2, .7), (2.4, .85), (sec, 0)])
    rum *= .7 + .3 * lfo(sec, 3.1)
    x = np.zeros(int(sec * SR)); x[:len(crack)] += crack; x += rum * 1.2
    return reverb(x, 2.5, .35, hi=3000)


def wave_crash(sec=2.4):
    e = smooth_env(sec, [(0, 0), (.08, 1), (.4, .75), (1.2, .35), (sec, 0)])
    x = band(noise(sec), 120, 5000, soft=1) * e
    return reverb(x, 1.4, .25)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = {"amb_storm": amb_storm, "amb_calm": amb_calm, "syn_thunder": thunder, "syn_wave": wave_crash, "syn_lap": lap,
            "amb_storm12": lambda: amb_storm(12.0), "amb_calm12": lambda: amb_calm(12.0)}   # short beds for short scenes
    for name, fn in jobs.items():
        p = OUT / f"{name}.wav"
        if p.exists() and "--force" not in sys.argv:
            continue
        write_wav(str(p), fn())
        print("wrote", p)


if __name__ == "__main__":
    main()
