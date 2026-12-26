#!/usr/bin/env python3
"""x32 sound effects, synthesized (0 credits), written to library/sfx/x32_*.wav:
  x32_market  12 s street bustle bed (soft crowd babble, distant footsteps, a few birds), loops cleanly
  x32_murmur  3 s disapproving crowd murmur (low voiced babble swelling and falling)
  x32_coins   1.2 s a handful of coins sliding and clinking on wood
  x32_clink   0.6 s one coin landing
  x32_rustle  1.4 s leaves and branches rustling (the climb, the drop)
Run: python3 video-studio/projects/x32-zacchaeus/work/make_sfx.py
"""
import pathlib, subprocess
import numpy as np

SR = 48000
OUT = pathlib.Path(__file__).resolve().parents[4] / "library/sfx"
R = np.random.default_rng(32)


def save(name, x, peak=.8):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", str(OUT / f"{name}.wav")],
                   input=x.astype(np.float32).tobytes(), check=True)


def bandpass(x, lo, hi):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    f[(fr < lo) | (fr > hi)] = 0
    return np.fft.irfft(f, len(x))


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t * d)


def babble(dur, voices=14, lo=180, hi=2600, seed=0):
    """Unintelligible crowd talk: many formant-filtered buzzes with random syllable envelopes."""
    r = np.random.default_rng(seed); n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for v in range(voices):
        f0 = r.uniform(95, 210) * (1 + .04 * np.sin(2 * np.pi * r.uniform(.2, .6) * t + r.uniform(0, 6)))
        ph = np.cumsum(f0) / SR
        buzz = (ph % 1.0) * 2 - 1
        syl = np.zeros(n); i = int(r.uniform(0, .5) * SR)
        while i < n:
            L = int(r.uniform(.08, .22) * SR); g = int(r.uniform(.03, .25) * SR)
            if r.random() < .8:
                syl[i:i + L] += np.hanning(L)[: len(syl[i:i + L])]
            i += L + g
            if r.random() < .12:
                i += int(r.uniform(.4, 1.2) * SR)   # pauses between phrases
        f1, f2 = r.uniform(400, 800), r.uniform(1000, 2200)
        vo = bandpass(buzz * syl, f1 * .6, f1 * 1.5) + .6 * bandpass(buzz * syl, f2 * .8, f2 * 1.2)
        out += vo * r.uniform(.4, 1.0)
    return bandpass(out, lo, hi)


def market():
    dur = 12.0; n = int(dur * SR)
    x = babble(dur, 18, 200, 2400, 1) * .9
    x += bandpass(R.normal(0, 1, n), 150, 1200) * .06        # air / distant street
    t = np.arange(n) / SR
    for k in range(10):                                        # distant sandals on stone
        at = int(R.uniform(0, dur - .2) * SR); L = int(.06 * SR)
        x[at:at + L] += bandpass(R.normal(0, 1, L), 300, 2500) * np.exp(-np.arange(L) / SR * 60) * .25
    for k in range(4):                                         # a bird or two
        at = R.uniform(.5, dur - 1); L = int(.18 * SR); tt = np.arange(L) / SR
        chirp = np.sin(2 * np.pi * (3200 + 1800 * tt / .18) * tt) * np.hanning(L) * .12
        i = int(at * SR); x[i:i + L] += chirp
    fade = int(.5 * SR)                                        # loop-friendly crossfade
    x[:fade] = x[:fade] * np.linspace(0, 1, fade) + x[-fade:] * np.linspace(1, 0, fade)
    return x[:-fade]


def murmur():
    dur = 3.0; n = int(dur * SR); t = np.arange(n) / SR
    x = babble(dur, 12, 120, 1400, 7)
    shape = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** .7
    return x * shape


def coin_ring(k=1.0, seed=0):
    r = np.random.default_rng(seed); L = int(.45 * SR); t = np.arange(L) / SR
    tone = sum(np.sin(2 * np.pi * f * k * t + r.uniform(0, 6)) * np.exp(-t * d) * a
               for f, d, a in ((3150, 9, .6), (5480, 14, .45), (7920, 20, .3), (2240, 7, .25)))
    hit = r.normal(0, 1, L) * np.exp(-t * 300) * .6
    return tone + bandpass(hit, 2000, 12000)


def coins():
    dur = 1.2; n = int(dur * SR); x = np.zeros(n)
    slide = bandpass(R.normal(0, 1, int(.5 * SR)), 1500, 7000) * np.hanning(int(.5 * SR)) * .25
    x[: len(slide)] += slide
    for i, at in enumerate((.12, .2, .26, .35, .41, .5, .62, .74)):
        c = coin_ring(R.uniform(.92, 1.1), i) * R.uniform(.35, .8); j = int(at * SR)
        x[j:j + len(c)] += c[: n - j]
    return x


def clink():
    x = np.zeros(int(.6 * SR)); c = coin_ring(1.0, 3); x[: len(c)] += c
    c2 = coin_ring(1.03, 4) * .35; j = int(.09 * SR); x[j:j + len(c2)] += c2[: len(x) - j]
    return x


def rustle():
    dur = 1.4; n = int(dur * SR); t = np.arange(n) / SR
    x = bandpass(R.normal(0, 1, n), 1200, 9000)
    am = np.zeros(n)
    for k in range(26):
        at = int(R.uniform(0, dur - .1) * SR); L = int(R.uniform(.03, .12) * SR)
        am[at:at + L] += np.hanning(L) * R.uniform(.4, 1)
    am = np.convolve(am, np.ones(200) / 200, "same")
    snap = np.zeros(n); j = int(.55 * SR); L = int(.05 * SR)
    snap[j:j + L] = bandpass(R.normal(0, 1, L), 200, 3000) * np.exp(-np.arange(L) / SR * 80)
    return x * am * np.sin(np.pi * t / dur) ** .5 + snap * .6


if __name__ == "__main__":
    save("x32_market", market(), .6)
    save("x32_murmur", murmur(), .8)
    save("x32_coins", coins(), .8)
    save("x32_clink", clink(), .8)
    save("x32_rustle", rustle(), .8)
    print("ok", sorted(p.name for p in OUT.glob("x32_*")))
