#!/usr/bin/env python3
"""x40 synthesized SFX (free): x40_crowd (a murmuring street crowd, 12 s loopable bed) and x40_rustle (robes brushing past).
usage: python3 work/make_sfx.py  -> library/sfx/x40_*.wav"""
import numpy as np, pathlib, wave
from scipy.signal import butter, sosfilt
SR = 44100
OUT = pathlib.Path(__file__).resolve().parents[4] / "library/sfx"
rng = np.random.default_rng(40)

def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)

def save(name, x):
    x = x / (np.max(np.abs(x)) + 1e-9) * .7
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

def crowd(dur=12.0, voices=26):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for _ in range(voices):
        f0 = rng.uniform(95, 240)                       # a talker's pitch, with slow intonation drift
        ph = 2 * np.pi * np.cumsum(f0 * (1 + .08 * np.sin(2 * np.pi * rng.uniform(.2, .6) * t + rng.uniform(0, 6)))) / SR
        src = sum(np.sin(k * ph) / k for k in range(1, 9)) + .3 * rng.standard_normal(n)
        f1, f2 = rng.uniform(350, 800), rng.uniform(1000, 2200)
        v = bp(src, f1 * .7, f1 * 1.3) + .6 * bp(src, f2 * .8, f2 * 1.2)
        syl = np.clip(np.sin(2 * np.pi * rng.uniform(3, 5.5) * t + rng.uniform(0, 6)), 0, None) ** 1.5   # syllables
        phrase = (np.sin(2 * np.pi * rng.uniform(.15, .4) * t + rng.uniform(0, 6)) > -.2).astype(float)   # talk / pause
        phrase = np.convolve(phrase, np.ones(2000) / 2000, "same")
        out += v * syl * phrase * rng.uniform(.4, 1.0) / (1 + rng.uniform(0, 3))   # near and far talkers
    out = bp(out, 150, 3800) + .15 * bp(rng.standard_normal(n), 200, 2000)
    fade = int(.5 * SR); out[:fade] *= np.linspace(0, 1, fade); out[-fade:] *= np.linspace(1, 0, fade)
    return out

def rustle(dur=1.4):
    n = int(dur * SR); t = np.arange(n) / SR
    env = np.exp(-((t - .55) / .32) ** 2) * (1 + .5 * np.sin(2 * np.pi * 9 * t))
    return bp(rng.standard_normal(n), 900, 6000) * env

save("x40_crowd", crowd())
save("x40_rustle", rustle())
print("ok")
