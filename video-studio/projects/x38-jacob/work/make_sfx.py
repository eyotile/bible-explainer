#!/usr/bin/env python3
"""x38-jacob sound effects, synthesized with numpy (nothing to license). Writes new names only into library/sfx:
  x38_night    24 s night river bed: crickets in pulsed trains, soft water lapping, a faint breeze
  x38_scuffle  2.4 s two men grappling on a gravel bank: foot scuffs, cloth rubs, two body thumps
  x38_grip     0.9 s one heavy grapple: a low body thud with a gravel skid
  x38_limp     3.2 s an uneven walk on gravel: step ... drag-step (the limp), 3 cycles
usage: python3 work/make_sfx.py [--force]"""
import pathlib, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools/svgkit"))
from synth import SR, band, write_wav, reverb, put  # noqa: E402

OUT = ROOT / "library/sfx"
R = np.random.default_rng(38)
force = "--force" in sys.argv


def noise(sec):
    return R.standard_normal(int(sec * SR))


def t_(sec):
    return np.arange(int(sec * SR)) / SR


def fade(x, a=.4, r=.8):
    n = len(x); e = np.ones(n)
    ia, ir = int(a * SR), int(r * SR)
    if ia: e[:ia] = np.linspace(0, 1, ia)
    if ir: e[-ir:] = np.minimum(e[-ir:], np.linspace(1, 0, ir))
    return x * e


def burst(sec, lo, hi, a=.004, d=.05):
    tt = t_(sec)
    return band(noise(sec), lo, hi) * np.minimum(1, tt / a) * np.exp(-tt / d)


def thump(g=1.0, f0=95, f1=48, dec=.18):
    tt = t_(.5)
    f = f1 + (f0 - f1) * np.exp(-tt / .05)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / dec)
    return (body + .35 * burst(.5, 200, 1200, d=.03)) * g


def step(g=1.0, drag=False):
    x = burst(.18, 900, 5000, a=.002, d=.035) * .9 + thump(.35, 110, 60, .06)[:int(.18 * SR)]
    if drag:   # the dragged foot: a longer gravel scrape
        s = .55
        tt = t_(s)
        scrape = band(noise(s), 700, 4200) * np.sin(np.pi * np.clip(tt / s, 0, 1)) ** 1.5 * .55
        y = np.zeros(int(s * SR)); y[:len(x)] += x * .6; y += scrape
        return y * g
    return x * g


def night():
    sec = 24.0
    tt = t_(sec)
    y = np.zeros(len(tt))
    # crickets: trains of 3-4 chirps (~4.6 kHz carrier, 30 Hz pulses), a few insects at different pitch and pan-free level
    for k, (f, lvl, per) in enumerate(((4600, .22, 1.1), (5200, .14, 1.45), (4100, .1, .9))):
        t0 = R.uniform(0, per)
        while t0 < sec - .5:
            n = R.integers(3, 5)
            for j in range(n):
                c = .045
                ct = t_(c)
                put(y, t0 + j * .07, np.sin(2 * np.pi * f * ct) * np.sin(np.pi * ct / c) ** 2 * lvl)
            t0 += per * R.uniform(.8, 1.25)
    # water: low lapping (slow amplitude waves) + a brighter trickle
    lap = band(noise(sec), 120, 900) * (.55 + .45 * np.sin(2 * np.pi * .23 * tt + 1.0)) * (.7 + .3 * np.sin(2 * np.pi * .61 * tt)) * .35
    trickle = band(noise(sec), 1500, 5000) * (.5 + .5 * np.sin(2 * np.pi * 1.7 * tt) ** 8) * .05
    breeze = band(noise(sec), 200, 1400) * (.5 + .5 * np.sin(2 * np.pi * .07 * tt)) * .1
    return fade(reverb(y, 1.6, .25) + lap + trickle + breeze, 1.0, 1.5)


def scuffle():
    sec = 2.4
    y = np.zeros(int(sec * SR))
    for at in (0.05, .32, .5, .78, 1.1, 1.36, 1.6, 1.9, 2.1):
        put(y, at + R.uniform(-.03, .03), burst(.25, 700, 5200, a=.003, d=R.uniform(.03, .07)) * R.uniform(.5, .9))
    for at in (.2, .95, 1.7):   # cloth rubs
        put(y, at, band(noise(.35), 1500, 7000) * np.sin(np.pi * np.clip(t_(.35) / .35, 0, 1)) * .25)
    put(y, .6, thump(1.0))
    put(y, 1.5, thump(.8, 85, 44))
    return reverb(y, .9, .18)


def grip():
    y = np.zeros(int(.9 * SR))
    put(y, .0, thump(1.0, 100, 46, .22))
    put(y, .05, band(noise(.6), 600, 4000) * np.exp(-t_(.6) / .18) * .5)
    return reverb(y, .8, .2)


def limp():
    sec = 3.2
    y = np.zeros(int(sec * SR))
    for k in range(3):
        put(y, .05 + k * 1.0, step(.9))
        put(y, .45 + k * 1.0, step(.8, drag=True))
    return reverb(y, .7, .15)


for name, fn in (("x38_night", night), ("x38_scuffle", scuffle), ("x38_grip", grip), ("x38_limp", limp)):
    p = OUT / f"{name}.wav"
    if p.exists() and not force:
        print("keep", p.name); continue
    write_wav(str(p), fn())
    print("wrote", p.name)
