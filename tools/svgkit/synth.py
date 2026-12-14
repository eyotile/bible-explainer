"""Royalty-free music and sound effects synthesized with numpy (no samples, nothing to license).

The instrument, mood and effect functions below (put .. shake_salt) are taken from the
cartoon-shorts skill by Matteoikarieth96, https://github.com/Matteoikarieth96/cartoon-shorts-skill
(engine/audio.py), MIT License, Copyright (c) 2026 Matteoikarieth96. See the LICENSE text at the end.
Our additions: score(), write_wav() and the command line at the bottom.

  python3 synth.py score out.wav <total_s> "0:rise" "24:tense:0.8" "70:triumph" "86:warm"
  python3 synth.py sfx out.wav <name>        (whoosh impact hit swish bounce sparkle bell crowd ...)
"""
import sys, wave
import numpy as np

SR = 44100
music = None
rng = np.random.default_rng(7)   # fixed seed: the same score every build
def put(buf, at, x, g=1.0):
    i = int(round(at * SR))
    if i >= len(buf) or i + len(x) <= 0:
        return
    if i < 0:
        x, i = x[-i:], 0
    x = x[:len(buf) - i]
    buf[i:i + len(x)] += x * g


def band(x, lo=None, hi=None, soft=.5):
    """Band-pass in the frequency domain; edges roll off over `soft` octaves."""
    n = len(x)
    if n < 8:
        return x
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR) + 1e-9
    g = np.ones_like(f)
    if lo:
        g *= np.clip((np.log2(f / lo) / soft) + 1, 0, 1)
    if hi:
        g *= np.clip(1 - (np.log2(f / hi) / soft), 0, 1)
    return np.fft.irfft(X * g, n)


def reverb(x, sec=2.4, wet=.3, hi=5000, pre=.02):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-tt * 6.9 / sec)
    ir = band(ir, 200, hi)
    ir[:int(pre * SR)] = 0
    ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
    L = len(x) + n
    size = 1 << (L - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[:len(x)]
    return x * (1 - wet) + y * wet * 3.2


def env(n, a=.01, d=None, r=.05, sustain=True):
    tt = np.arange(n) / SR
    e = np.minimum(1, tt / max(a, 1e-4))
    if d:
        e = e * np.exp(-tt / d)
    if r and sustain:
        e = e * np.clip((n / SR - tt) / r, 0, 1)
    return e


mid = lambda m: 440 * 2 ** ((m - 69) / 12)


def osc(f, sec, harm=(1,), detune=0.0, phase=None):
    tt = np.arange(int(sec * SR)) / SR
    x = np.zeros_like(tt)
    for k, h in enumerate(harm):
        if h:
            x += h * np.sin(2 * np.pi * f * (k + 1) * (1 + detune) * tt + (phase or 0) * (k + 1))
    return x


def saw(f, sec, n=10, detune=0.0):
    return osc(f, sec, harm=[1 / k for k in range(1, n + 1)], detune=detune)


def piano(m, sec=2.2, vel=1.0):
    f = mid(m)
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = np.zeros(n)
    for k, h in enumerate((1, .55, .3, .18, .1, .06, .04)):
        fk = f * (k + 1) * (1 + .0004 * k * k)
        x += h * np.sin(2 * np.pi * fk * tt) * np.exp(-tt * (1.2 + k * .9) * (f / 440) ** .3)
    x *= np.minimum(1, tt / .004) * np.clip((sec - tt) / .08, 0, 1)
    return x * vel


def pad(ms, sec, bright=1.0, a=.6):
    x = np.zeros(int(sec * SR))
    for m in ms:
        for dt in (-.004, 0, .005):
            x += saw(mid(m), sec, n=8, detune=dt) * .33
    x *= env(len(x), a=a, r=.5)
    return band(x, 80, 900 + 2600 * bright, soft=1.2)


def strings_note(m, sec, a=.05, bright=1.0):
    x = sum(saw(mid(m), sec, n=9, detune=d) for d in (-.003, .0035)) * .5
    x *= env(len(x), a=a, r=.12)
    tt = np.arange(len(x)) / SR
    x *= 1 + .08 * np.sin(2 * np.pi * 5.2 * tt)
    return band(x, 120, 2500 * bright, soft=1)


def brass(ms, sec, a=.05):
    x = np.zeros(int(sec * SR))
    for m in ms:
        x += saw(mid(m), sec, n=14) * .3
    tt = np.arange(len(x)) / SR
    x *= np.minimum(1, tt / a) * (.55 + .45 * np.exp(-tt / .35)) * np.clip((sec - tt) / .25, 0, 1)
    return band(x, 90, 2200, soft=1)


def kick(g=1.0, f0=120, f1=42, dec=.32):
    n = int(.5 * SR)
    tt = np.arange(n) / SR
    fr = f1 + (f0 - f1) * np.exp(-tt / .035)
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt / dec)
    x[:int(.004 * SR)] += rng.uniform(-1, 1, int(.004 * SR)) * .6
    return x * g


def snare(g=1.0, dec=.16):
    n = int(.35 * SR)
    tt = np.arange(n) / SR
    noise = band(rng.uniform(-1, 1, n), 900, 9000) * np.exp(-tt / dec)
    body = np.sin(2 * np.pi * 190 * tt) * np.exp(-tt / .05) * .6
    return (noise * 1.4 + body) * g


def clap(g=1.0):
    n = int(.3 * SR)
    x = np.zeros(n)
    for k, off in enumerate((0, .011, .023, .032)):
        seg = band(rng.uniform(-1, 1, n), 1000, 6000) * np.exp(-np.arange(n) / SR / (.012 if k < 3 else .12))
        put(x, off, seg[:n - int(off * SR)], 1)
    return x * g * .9


def hat(g=1.0, dec=.035):
    n = int(.15 * SR)
    return band(rng.uniform(-1, 1, n), 6500, None) * np.exp(-np.arange(n) / SR / dec) * g


def taiko(g=1.0, f=62):
    n = int(1.2 * SR)
    tt = np.arange(n) / SR
    fr = f + 40 * np.exp(-tt / .03)
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt / .45)
    x += band(rng.uniform(-1, 1, n), 60, 900) * np.exp(-tt / .06) * .8
    return x * g


def sub808(m, sec, g=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    f = mid(m)
    fr = f * (1 + .6 * np.exp(-tt / .03))
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt / max(.3, sec * .6))
    x = np.tanh(x * 1.6) * np.clip((sec - tt) / .05, 0, 1)
    return x * g


def cymbal(g=1.0, dec=1.6):
    n = int(dec * 2.2 * SR)
    tt = np.arange(n) / SR
    return band(rng.uniform(-1, 1, n), 4000, 15000) * np.exp(-tt / dec) * g


def heartbeat(g=1.0):
    n = int(.6 * SR)
    tt = np.arange(n) / SR
    beat = lambda: np.sin(2 * np.pi * (48 + 30 * np.exp(-tt / .02)) * tt) * np.exp(-tt / .07)
    x = beat()
    put(x, .26, beat()[:n - int(.26 * SR)] * .75)
    return band(x, 25, 300) * g


def riser(sec, g=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    k = tt / sec
    noise = rng.uniform(-1, 1, n)
    lo = band(noise, 300, 1500) * (1 - k)
    hiB = band(noise, 2500, 9000) * k
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * k ** 2) / SR) * .25
    return (lo * .5 + hiB * .8 + tone) * k ** 2 * g


# ---------------------------------------------------------------- the score
CH = {  # chords as MIDI notes (root first)
    'Dm': [50, 53, 57], 'Bb': [46, 50, 53], 'F': [41, 45, 48], 'C': [48, 52, 55], 'Gm': [43, 46, 50], 'A': [45, 49, 52],
    'D': [50, 54, 57], 'Bm': [47, 50, 54], 'G': [43, 47, 50], 'Am': [45, 48, 52], 'Eb': [51, 55, 58], 'Em': [40, 43, 47],
}


MOODS = ['tense', 'sad', 'warm', 'home', 'tears', 'promise', 'rise', 'groove', 'drop', 'epic', 'slowmo', 'triumph', 'end', 'waltz', 'silence',
         'hook', 'hook_lite', 'hook_big', 'hook_minor', 'silent_night', 'silent_night_full',
         'dread', 'prophecy', 'war', 'void', 'dream', 'glory', 'tender']   # last seven: one per emotional beat (see beat_section)


# ---- Silent Night (Franz Gruber, 1818: public domain) as a music box; "full" adds warm strings and a soft piano bass ----
SN = [(67, 1.5), (69, .5), (67, 1), (64, 3), (67, 1.5), (69, .5), (67, 1), (64, 3), (74, 2), (74, 1), (71, 3), (72, 2), (72, 1), (67, 3),
      (69, 2), (69, 1), (72, 1.5), (71, .5), (69, 1), (67, 1.5), (69, .5), (67, 1), (64, 3), (69, 2), (69, 1), (72, 1.5), (71, .5), (69, 1),
      (67, 1.5), (69, .5), (67, 1), (64, 3), (74, 2), (74, 1), (77, 1.5), (74, .5), (71, 1), (72, 3), (76, 3), (72, 1), (67, 1), (64, 1),
      (67, 1.5), (65, .5), (62, 1), (60, 6)]
SN_CH = [[48, 55, 64], [48, 55, 64], [43, 55, 62], [48, 55, 64], [41, 53, 60], [48, 55, 64], [41, 53, 60], [48, 55, 64], [43, 55, 62],
         [48, 55, 64], [48, 55, 64], [48, 55, 64]]     # one chord per 3-beat bar (12 bars)


def silent_night(x, sec, full=False):
    q = .62                                    # one beat (3 per bar): a slow lullaby
    bar = 3 * q
    t, loop = 0.0, 0.0
    while loop < sec:
        tt = loop
        for m, d in SN:
            if tt >= sec:
                break
            put(x, tt, bell(.55, mid(m + 12), 1.8) + bell(.2, mid(m), 1.8))
            tt += d * q
        for i, ch in enumerate(SN_CH):
            t0 = loop + i * bar
            if t0 >= sec:
                break
            for j, m in enumerate([ch[0], ch[1], ch[2], ch[1]]):          # soft broken chord under the tune
                put(x, t0 + j * q * .75, piano(m + 12, 1.4, .22))
            if full:
                put(x, t0, pad([m + 12 for m in ch], min(bar + .3, sec - t0 + .3), bright=.6, a=.5) * .16)
                put(x, t0, piano(ch[0] - 12, bar, .35))
        loop += len(SN_CH) * bar


# ---- our addition: one catchy kids' theme (an earworm) that comes back in four arrangements ----
def marimba(m, sec=.6, vel=1.0):
    f = mid(m)
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 7) + .35 * np.sin(2 * np.pi * f * 4 * tt) * np.exp(-tt * 22)
         + .12 * np.sin(2 * np.pi * f * 10 * tt) * np.exp(-tt * 40))
    return x * np.minimum(1, tt / .002) * vel


def whistle(m, sec, vel=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    f = mid(m) * (1 + .006 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt / .25))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .08 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return x * env(n, a=.03, r=.06) * vel


def uke(chord, sec=.5, vel=1.0):
    x = np.zeros(int((sec + .1) * SR))
    for k, m in enumerate([chord[0] + 12, chord[1] + 12, chord[2] + 12, chord[0] + 24]):
        put(x, k * .012, marimba(m, sec, .5) * .6 + piano(m, sec, .35) * .4)
    return x * vel


# melody in eighths: (beat, midi, beats) over 4 bars of C - Am - F - G; the call comes back every phrase
HOOK = [(0, 67, .5), (.5, 67, .5), (1, 64, .5), (1.5, 67, .5), (2, 69, .5), (2.5, 67, .5), (3, 64, 1),
        (4, 72, .5), (4.5, 71, .5), (5, 69, .5), (5.5, 67, .5), (6, 64, .5), (6.5, 62, .5), (7, 60, 1),
        (8, 67, .5), (8.5, 67, .5), (9, 64, .5), (9.5, 67, .5), (10, 69, .5), (10.5, 67, .5), (11, 64, 1),
        (12, 72, .5), (12.5, 74, .5), (13, 72, .5), (13.5, 71, .5), (14, 72, 1.5)]


def hook_section(x, sec, mood, energy):
    minor = mood == 'hook_minor'
    bpm = 112
    B = 60 / bpm
    bar = 4 * B
    prog = ['Am', 'F', 'G', 'Em'] if minor else ['C', 'Am', 'F', 'G']
    nb = int(sec / bar) + 1
    full = mood in ('hook', 'hook_big', 'hook_minor')
    for b in range(nb):
        c = CH[prog[b % 4]]
        t = b * bar
        put(x, t, sub808(c[0] - 12, B * 1.6), .38)
        put(x, t + 2.5 * B, sub808(c[0] - 12, B * 1.2), .3)
        for k in (0, 2) if mood != 'hook_lite' else (0,):
            put(x, t + k * B, kick(.8))
        for k in (1, 3):
            put(x, t + k * B, clap(.42 if mood != 'hook_lite' else .25))
        for k in range(8):
            put(x, t + k * B / 2 + (.025 if k % 2 else 0), hat(.18 if k % 2 else .24, .02))
        for k in (0, 1.5, 2.5, 3) if full else (0, 2):
            put(x, t + k * B, uke(c, B * .9), .16)
    # the melody: every phrase in full arrangements, every other phrase in the lite one
    ph = 16 * B
    for rep in range(int(sec / ph) + 1):
        if mood == 'hook_lite' and rep % 2:
            continue
        for (o, m, d) in HOOK:
            at = rep * ph + o * B
            if at >= sec:
                continue
            m2 = m - 12 if minor else m                                 # minor version: same tune, an octave down, over A-minor chords
            put(x, at, marimba(m2 + 12, d * B + .5, .9), .22 if mood != 'hook_lite' else .14)
            if mood == 'hook_big':
                put(x, at, whistle(m2 + 12, d * B * .95, .8), .09)
    if mood == 'hook_big':
        put(x, max(0, sec - 2.0), riser(2.0, .3))


def section(t0, t1, mood, energy=1.0):
    """Render one mood between t0 and t1 into its own buffer, with a short tail."""
    sec = t1 - t0
    tail = 1.2
    x = np.zeros(int((sec + tail) * SR) + 1)
    if mood == 'tense':
        bpm = 120
        B = 60 / bpm
        put(x, 0, band(osc(mid(26), sec + .6, harm=(1, .6, .3, .2, .1)) * env(int((sec + .6) * SR), a=.6, r=.6), 20, 400) * .35)
        tr = (strings_note(69, sec, a=.8) + strings_note(70, sec, a=.8) * .7)
        tt = np.arange(len(tr)) / SR
        put(x, 0, tr * (.5 + .5 * np.sin(2 * np.pi * 11 * tt)) * .1)
        k = 0
        while k * B < sec:
            put(x, k * B, hat(.25, .012))                      # the game clock ticking
            k += 1
        hb = 0
        while hb < sec - .3:
            put(x, hb, heartbeat(.9))
            hb += .86
        put(x, max(0, sec - 2.2), riser(2.2, .35))
    elif mood in ('sad', 'warm', 'home', 'tears', 'promise'):
        prog = {'sad': ['Dm', 'Bb', 'F', 'C'], 'warm': ['F', 'C', 'Dm', 'Bb'], 'home': ['Bb', 'F', 'C', 'Dm'],
                'tears': ['D', 'Bm', 'G', 'A'], 'promise': ['G', 'D', 'Bm', 'A']}[mood]
        bpm = {'sad': 76, 'warm': 82, 'home': 80, 'tears': 72, 'promise': 76}[mood]
        B = 60 / bpm
        bar = 4 * B
        nb = int(sec / bar) + 1
        for b in range(nb):
            c = CH[prog[b % 4]]
            t = b * bar
            put(x, t, pad([n + 12 for n in c], bar + .6, bright=.5 if mood == 'sad' else .8, a=.5), .07 if mood != 'tears' else .1)
            put(x, t, piano(c[0] - 12, bar + .5, .5), .5)        # low root
            arp = [c[0] + 12, c[1] + 12, c[2] + 12, c[1] + 24, c[2] + 12, c[1] + 12, c[0] + 24, c[2] + 12]
            for k, m in enumerate(arp):
                put(x, t + k * B / 2, piano(m, 1.6, .55 if k % 2 == 0 else .4), .16)
            if mood in ('tears', 'promise', 'home'):
                put(x, t, strings_note(c[0] + 24, bar + .3, a=.6, bright=.7), .06 * energy)
        if mood in ('tears', 'promise'):
            # a simple melody on top (D major), one phrase per four bars
            mel = [(0, 78, 1.5), (1.5, 76, .5), (2, 74, 2), (4, 74, 1), (5, 76, 1), (6, 78, 2), (8, 79, 1.5), (9.5, 78, .5), (10, 74, 2),
                   (12, 73, 1), (13, 74, 1), (14, 76, 2)]
            for rep in range(int(sec / (16 * B)) + 1):
                for (o, m, d) in mel:
                    at = rep * 16 * B + o * B
                    if at < sec:
                        put(x, at, piano(m, d * B + 1.2, .8), .22)
    elif mood in ('rise', 'groove'):
        bpm = 92 if mood == 'rise' else 104
        B = 60 / bpm
        bar = 4 * B
        prog = ['Dm', 'Bb', 'F', 'C'] if mood == 'rise' else ['F', 'Am', 'Bb', 'C']
        nb = int(sec / bar) + 1
        for b in range(nb):
            c = CH[prog[b % 4]]
            t = b * bar
            put(x, t, pad([n + 12 for n in c], bar + .3, bright=1, a=.08), .06)
            put(x, t, sub808(c[0] - 12, bar * .9), .45)
            for k in (0, 1.5, 2.5) if mood == 'rise' else (0, 1, 2, 3):
                put(x, t + k * B, kick(.9))
            for k in (1, 3):
                put(x, t + k * B, clap(.5))
            for k in range(8):
                put(x, t + k * B / 2 + (.03 if k % 2 else 0), hat(.22 if k % 2 else .3))
            for k in (0, 1.5, 3) if mood == 'rise' else (0, .5, 1.5, 2, 3):
                for m in c:
                    put(x, t + k * B, piano(m + 24, .5, .5), .1)
    elif mood == 'drop':
        put(x, 0, kick(1.2, 90, 30, .9))
        put(x, 0, brass([38, 50, 53, 57], min(sec, 3.0) + .4, a=.02), .32)
        if sec > 2.2:
            put(x, 2.2, brass([34, 46, 50, 53], sec - 2.2 + .5, a=.4), .3)
        roll = band(rng.uniform(-1, 1, int(sec * SR)), 40, 300)
        tt = np.arange(len(roll)) / SR
        put(x, 0, roll * (.3 + .7 * tt / max(sec, .1)) * (.6 + .4 * np.sin(2 * np.pi * 14 * tt)), .35)
    elif mood == 'epic':
        bpm = 100
        B = 60 / bpm
        bar = 4 * B
        prog = ['Dm', 'Bb', 'Gm', 'A']
        nb = int(sec / bar) + 1
        for b in range(nb):
            c = CH[prog[b % 4]]
            t = b * bar
            grow = min(1, .55 + .45 * t / max(sec, 1))
            put(x, t, brass([c[0]] + [n + 12 for n in c], bar * .55, a=.03), .22 * grow)
            put(x, t, pad([n + 12 for n in c], bar + .2, bright=.9, a=.2), .06)
            ost = [c[0] + 12, c[0] + 12, c[1] + 12, c[0] + 12, c[2] + 12, c[0] + 12, c[1] + 12, c[0] + 12] * 2
            for k, m in enumerate(ost):
                put(x, t + k * B / 4, strings_note(m, B / 4 * .9, a=.005, bright=1.2), .12 * grow)
            for k in (0, 1.5, 2, 3, 3.5):
                put(x, t + k * B, taiko(.9 * grow))
            put(x, t + 1 * B, snare(.4 * grow, .1))
            put(x, t + 3 * B, snare(.4 * grow, .1))
        put(x, max(0, sec - 2.5), riser(2.5, .5))
    elif mood == 'slowmo':
        put(x, 0, band(osc(mid(26), sec + .6, harm=(1, .5, .25)) * env(int((sec + .6) * SR), a=.3, r=.5), 20, 300) * .45)
        hb = 0
        while hb < sec - .2:
            put(x, hb, heartbeat(1.3))
            hb += 1.0
        rv = riser(sec, .55)
        put(x, 0, rv)
    elif mood == 'triumph':
        bpm = 100
        B = 60 / bpm
        bar = 4 * B
        prog = ['D', 'A', 'Bm', 'G']
        nb = int(sec / bar) + 1
        put(x, 0, cymbal(.6, 2.2))
        for b in range(nb):
            c = CH[prog[b % 4]]
            t = b * bar
            put(x, t, brass([c[0]] + [n + 12 for n in c] + [c[0] + 24], bar * .9, a=.02), .26)
            put(x, t, pad([n + 12 for n in c] + [c[0] + 24], bar + .3, bright=1.2, a=.05), .09)
            put(x, t, sub808(c[0] - 12, bar * .9), .35)
            for k in range(4):
                put(x, t + k * B, kick(.9))
                put(x, t + k * B + B / 2, hat(.3))
            for k in (1, 3):
                put(x, t + k * B, snare(.6))
            for k in range(8):
                put(x, t + k * B / 2, strings_note(c[k % 3] + 24, B / 2 * .9, a=.01), .07)
    elif mood == 'end':
        c = CH['D']
        put(x, 0, kick(1.1, 100, 35, .7))
        put(x, 0, cymbal(.5, 2.5))
        put(x, 0, brass([c[0]] + [n + 12 for n in c] + [c[0] + 24], sec + .5, a=.02), .26)
        put(x, 0, pad([n + 12 for n in c] + [c[0] + 24], sec + .8, bright=1, a=.1), .1)
    elif mood == 'waltz':
        # kitchen waltz in 3/4: piano oom-pah-pah, a mandolin-like tremolo melody, soft strings (energy scales the strings)
        bpm = 138
        B = 60 / bpm
        bar = 3 * B
        prog = ['F', 'Dm', 'Bb', 'C']
        mel = [(0, 72, 1.5), (1.5, 74, .5), (2, 72, 1), (3, 69, 2), (5, 65, 1), (6, 70, 1.5), (7.5, 72, .5), (8, 74, 1), (9, 72, 3),
               (12, 77, 1.5), (13.5, 76, .5), (14, 74, 1), (15, 72, 1), (16, 69, 1), (17, 74, 1), (18, 70, 1), (19, 74, 1), (20, 72, 1),
               (21, 67, 1), (22, 72, 2)]
        nb = int(sec / bar) + 1
        for b in range(nb):
            c = CH[prog[b % 4]]
            t = b * bar
            put(x, t, piano(c[0] - 12, bar, .7), .42)
            for k in (1, 2):
                for m in c:
                    put(x, t + k * B, piano(m + 12, B * .9, .45), .09)
            put(x, t, strings_note(c[0] + 24, bar + .2, a=.25, bright=.8), .035 * energy)
            put(x, t, strings_note(c[2] + 12, bar + .2, a=.25, bright=.8), .03 * energy)
        for rep in range(int(sec / (24 * B)) + 1):
            for (o, m, d) in mel:
                at = rep * 24 * B + o * B
                if at >= sec:
                    continue
                if d >= 1:      # long notes as a mandolin tremolo
                    q = 0
                    while q < d * B - .02:
                        put(x, at + q, piano(m + 12, .16, .5 if q == 0 else .32), .11)
                        q += 1 / 11
                else:
                    put(x, at, piano(m + 12, .3, .55), .12)
    elif mood in ('dread', 'prophecy', 'war', 'void', 'dream', 'glory', 'tender'):
        beat_section(x, sec, mood, energy)
    elif mood == 'silence':
        pass
    elif mood.startswith('hook'):
        hook_section(x, sec, mood, energy)
    elif mood.startswith('silent_night'):
        silent_night(x, sec, full=mood.endswith('full'))
    else:
        raise ValueError(f'unknown mood {mood!r}: use one of {MOODS}')
    # fade the tail out quickly so sections butt-join without clicks
    n1 = int(sec * SR)
    fo = int(.18 * SR)
    x[n1:n1 + fo] *= np.linspace(1, 0, len(x[n1:n1 + fo]))
    x[n1 + fo:] = 0
    x[:int(.01 * SR)] *= np.linspace(0, 1, int(.01 * SR))
    put(music, t0, x * energy)


# ---- our addition: one mood per emotional beat, for story videos that change feeling every few seconds ----
def _chords(x, sec, prog, bar, fn):
    b = 0
    while b * bar < sec:
        fn(x, b * bar, CH[prog[b % len(prog)]], min(bar, sec - b * bar))
        b += 1


def beat_section(x, sec, mood, energy=1.0):
    """dread: low drone, a heartbeat that speeds up, taiko blows, a riser into the next beat.
    prophecy: an airy choir-like pad (Dm Bb F C) with high bells, slowly swelling.
    war: taiko and brass stabs on every bar, low strings ostinato (empires marching).
    void: wind and a thin drone, one low piano note now and then (centuries of silence).
    dream: shimmering string tremolo and celesta arpeggios in D, rising (an angel at night).
    glory: cymbal swell, full strings and brass (G D Em C), taiko on the bar (the big reveal).
    tender: solo piano, slow and close, a soft pad under it (the personal ending)."""
    n = len(x)
    if mood == 'dread':
        put(x, 0, drone(sec + .5, .55))
        put(x, 0, band(osc(mid(26), sec + .5, harm=(1, .5, .3)) * env(int((sec + .5) * SR), a=1.0, r=.5), 20, 300) * .3)
        t, gap = 0.0, 1.0
        while t < sec - .3:
            put(x, t, heartbeat(.95)); t += gap; gap = max(.55, gap * .93)
        k = 0
        while k * 2.0 < sec - .5:
            put(x, k * 2.0 + .1, taiko(.5 + .1 * k)); k += 1
        put(x, max(0, sec - 1.8), riser(1.8, .4))
    elif mood == 'prophecy':
        bar = 3.2
        def ch(x, t, c, d):
            put(x, t, pad([m + 24 for m in c] + [c[0] + 36], d + 1.2, bright=1.0, a=1.2) * .2)
            put(x, t, pad([c[0], c[0] + 12], d + 1.2, bright=.4, a=.8) * .12)
        _chords(x, sec, ['Dm', 'Bb', 'F', 'C'], bar, ch)
        pent = [74, 76, 79, 81, 84, 86]
        t = .4
        while t < sec:
            put(x, t, bell(.12, mid(pent[int(rng.integers(len(pent)))] + 12), 2.4)); t += float(rng.uniform(.6, 1.3))
        sw = np.linspace(.6, 1.0, n) ** 1.5
        x *= sw
    elif mood == 'war':
        B = 60 / 100
        bar = 4 * B
        def ch(x, t, c, d):
            put(x, t, taiko(1.0)); put(x, t + 2 * B, taiko(.6, 55))
            put(x, t, brass([c[0], c[1], c[2]], min(.5, d), a=.02) * .5)
            for k in range(8):
                if t + k * B / 2 < sec:
                    put(x, t + k * B / 2, strings_note(c[0] - 12 + (0, 0, 7, 0, 3, 0, 7, 5)[k], B / 2 * .9, a=.01, bright=.6), .25)
        _chords(x, sec, ['Dm', 'Bb', 'Gm', 'A'], bar, ch)
    elif mood == 'void':
        put(x, 0, wind(sec + .5, .6))
        put(x, 0, drone(sec + .5, .25))
        t = .8
        while t < sec - .5:
            put(x, t, piano(38, 3.0, .35)); t += 3.2
    elif mood == 'dream':
        bar = 2.6
        def ch(x, t, c, d):
            for m in (c[0] + 24, c[2] + 24, c[1] + 36):
                tr = strings_note(m, d + .4, a=.6, bright=.9)
                tt = np.arange(len(tr)) / SR
                put(x, t, tr * (.55 + .45 * np.sin(2 * np.pi * 9 * tt)) * .15)
            arp = [c[0] + 36, c[1] + 36, c[2] + 36, c[1] + 48]
            for k in range(8):
                if t + k * d / 8 < sec:
                    put(x, t + k * d / 8, bell(.22, mid(arp[k % 4]), 1.6))
        _chords(x, sec, ['D', 'G', 'Bm', 'A'], bar, ch)
        x *= np.linspace(.55, 1.0, n)
        put(x, max(0, sec - 1.6), riser(1.6, .25))
    elif mood == 'glory':
        put(x, 0, cymbal(.8, 2.4))
        bar = 2.8
        def ch(x, t, c, d):
            put(x, t, pad([m + 12 for m in c] + [m + 24 for m in c], d + .8, bright=1.0, a=.3) * .22)
            put(x, t, brass([c[0], c[1], c[2]], d * .9, a=.25) * .35)
            put(x, t, strings_note(c[0] - 12, d + .5, a=.2, bright=.7), .25)
            put(x, t, taiko(.8))
        _chords(x, sec, ['G', 'D', 'Em', 'C'], bar, ch)
    elif mood == 'tender':
        B = 60 / 66
        bar = 4 * B
        def ch(x, t, c, d):
            put(x, t, pad([m + 12 for m in c], d + .6, bright=.5, a=.8) * .06)
            put(x, t, piano(c[0] - 12, d + .5, .45), .5)
            for k, m in enumerate([c[0] + 12, c[2] + 12, c[1] + 24, c[2] + 12]):
                if t + k * B < sec:
                    put(x, t + k * B, piano(m, 2.2, .5), .18)
        _chords(x, sec, ['F', 'C', 'Dm', 'Bb'], bar, ch)


def whoosh(sec=.45, up=True, g=1.0):
    n = int(sec * SR)
    k = np.arange(n) / n
    noise = rng.uniform(-1, 1, n)
    lo, hi_ = band(noise, 200, 1200), band(noise, 1500, 7000)
    shape = np.sin(np.pi * k) ** 1.5 if up else np.exp(-k * 4)
    return (lo * (1 - k) + hi_ * k) * shape * g


def impact(g=1.0):
    n = int(2.6 * SR)
    tt = np.arange(n) / SR
    fr = 30 + 70 * np.exp(-tt / .12)
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt / .9) * 1.2
    x += band(rng.uniform(-1, 1, n), 80, 5000) * np.exp(-tt / .12) * .9
    x += band(rng.uniform(-1, 1, n), 3000, 12000) * np.exp(-tt / .5) * .25
    return reverb(np.tanh(x * 1.4), 2.8, .35) * g


def hit(g=1.0):
    n = int(.6 * SR)
    tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(60 + 110 * np.exp(-tt / .03)) / SR) * np.exp(-tt / .2)
    x += band(rng.uniform(-1, 1, n), 500, 6000) * np.exp(-tt / .04) * .7
    return np.tanh(x * 1.3) * g


def swish(g=1.0):
    n = int(.5 * SR)
    tt = np.arange(n) / SR
    x = band(rng.uniform(-1, 1, n), 2500, 9000) * np.minimum(1, tt / .05) * np.exp(-tt / .12)
    x += band(rng.uniform(-1, 1, n), 600, 2500) * np.exp(-tt / .05) * .3
    return x * g


def bounce(g=1.0):
    n = int(.25 * SR)
    tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(90 + 140 * np.exp(-tt / .01)) / SR) * np.exp(-tt / .06)
    x += band(rng.uniform(-1, 1, n), 400, 3000) * np.exp(-tt / .008) * .5
    return x * g


def squeak(g=1.0):
    n = int(.14 * SR)
    tt = np.arange(n) / SR
    f = 2200 + 500 * np.sin(2 * np.pi * 28 * tt) + 900 * tt / .14
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / .14) * .5 * g


def buzzer(g=1.0, sec=1.1):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * 220 * tt)) * .5 + np.sign(np.sin(2 * np.pi * 277 * tt)) * .4
    return band(x, 150, 3500) * np.minimum(1, tt / .01) * np.clip((sec - tt) / .05, 0, 1) * .5 * g


def rewind(sec=1.6, g=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    k = tt / sec
    f = 300 + 2600 * k ** 1.5 + 140 * np.sin(2 * np.pi * 9 * tt)
    warble = np.sin(2 * np.pi * np.cumsum(f) / SR) * .35 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * .2
    hiss = band(rng.uniform(-1, 1, n), 2000, 9000) * .35
    clicks = np.zeros(n)
    for c in rng.uniform(0, sec, 24):
        put(clicks, c, np.array([.9, -.6, .3]))
    x = (warble + hiss) * np.minimum(1, tt / .05) * np.clip((sec - tt) / .06, 0, 1) + clicks * .4
    return x * g


def tapestop(sec=.7, g=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    f = 220 * (1 - tt / sec) ** 2 + 20
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - tt / sec) * .7 * g


def flash(g=1.0):
    n = int(.9 * SR)
    tt = np.arange(n) / SR
    pop = band(rng.uniform(-1, 1, n), 1500, 10000) * np.exp(-tt / .015)
    whine = np.sin(2 * np.pi * np.cumsum(3000 + 4000 * tt) / SR) * np.exp(-tt / .35) * .08
    return (pop + whine) * g


def typewriter(count=12, rate=11, g=1.0):
    x = np.zeros(int((count / rate + .5) * SR))
    for k in range(count):
        n = int(.05 * SR)
        tt = np.arange(n) / SR
        c = band(rng.uniform(-1, 1, n), 1500, 7000) * np.exp(-tt / .006) + np.sin(2 * np.pi * 180 * tt) * np.exp(-tt / .01) * .5
        put(x, k / rate + rng.uniform(0, .02), c, .8 + rng.uniform(0, .3))
    return x * g


def bell(g=1.0, f=880, sec=2.5):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / (d)) for r, a, d in ((1, 1, 1.2), (2.76, .5, .6), (5.4, .3, .3), (8.9, .15, .15)))
    return x * np.minimum(1, tt / .002) * .4 * g


def schoolbell(g=1.0, sec=1.6):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    strike = (np.sin(2 * np.pi * 24 * tt) > 0).astype(float)
    x = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((1200, 1), (2650, .5), (4100, .25)))
    return x * (.55 + .45 * strike) * np.minimum(1, tt / .01) * np.clip((sec - tt) / .1, 0, 1) * .25 * g


def sparkle(g=1.0):
    x = np.zeros(int(1.4 * SR))
    for k, m in enumerate((88, 91, 95, 100, 103)):
        put(x, k * .06, bell(1, mid(m), 1.0), .35)
    return x * g


def fire(sec=3.0, g=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    roar = band(rng.uniform(-1, 1, n), 60, 700) * (.6 + .4 * np.sin(2 * np.pi * .7 * tt + 1))
    crack = np.zeros(n)
    for c in rng.uniform(0, sec, int(sec * 22)):
        put(crack, c, band(rng.uniform(-1, 1, 300), 1500, 8000) * np.exp(-np.arange(300) / 40), rng.uniform(.3, 1))
    return (roar * .7 + crack * .6) * np.minimum(1, tt / .3) * np.clip((sec - tt) / .5, 0, 1) * g


def crowd(sec, level=1.0, excite=0.0):
    """Arena crowd: a murmur, or a roar when excite is high (claps and whistles on top)."""
    n = int(sec * SR)
    tt = np.arange(n) / SR
    noise = rng.standard_normal(n)
    body = band(noise, 250 - 80 * excite, 1400 + 3000 * excite, soft=1)
    mod = 1 + .25 * np.sin(2 * np.pi * .31 * tt + 1) + .2 * np.sin(2 * np.pi * .73 * tt) + .12 * np.sin(2 * np.pi * 1.9 * tt + 2)
    x = body * mod * (.5 + 1.2 * excite)
    if excite > .3:
        for c in rng.uniform(0, sec, int(sec * 60 * excite)):
            put(x, c, band(rng.uniform(-1, 1, 400), 1200, 6000) * np.exp(-np.arange(400) / 60), .25 * rng.uniform(.3, 1))
        for c in rng.uniform(0, sec, int(sec * 1.5 * excite)):
            d = rng.uniform(.3, .9)
            m = int(d * SR)
            ft = 2200 + rng.uniform(0, 900) + 600 * np.sin(np.linspace(0, np.pi, m))
            put(x, c, np.sin(2 * np.pi * np.cumsum(ft) / SR) * np.sin(np.linspace(0, np.pi, m)), .05)
    fade = int(min(.4, sec / 3) * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * level * .5


def rain(sec, g=1.0):
    n = int(sec * SR)
    x = band(rng.standard_normal(n), 800, 9000) * .3
    for c in rng.uniform(0, sec, int(sec * 40)):
        put(x, c, band(rng.uniform(-1, 1, 200), 2000, 9000) * np.exp(-np.arange(200) / 30), .2)
    fade = int(min(.5, sec / 3) * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * g


def trumpet_call(g=1.0):
    """A bugle-style charge on one trumpet: short, short, short, long (the Filadelfia trumpet)."""
    notes = [(67, .13), (72, .13), (76, .13), (79, .34), (76, .13), (79, .9)]
    x = np.zeros(int((sum(d for _, d in notes) + .6) * SR))
    t = 0.0
    for m, d in notes:
        n = int(d * SR)
        tt = np.arange(n) / SR
        f0 = mid(m) * (1 + .004 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt / .2))
        ph = 2 * np.pi * np.cumsum(f0) / SR
        tone = sum(np.sin(ph * k) / k ** .9 for k in range(1, 12))
        e = np.minimum(1, tt / .015) * np.clip((d - tt) / .03, 0, 1) * (.8 + .2 * np.exp(-tt / .08))
        put(x, t, band(tone * e, 200, 5000, soft=1) * .18)
        t += d
    return reverb(x, 1.8, .35) * g


def toll(g=1.0, f=146.8, sec=6.0):
    """A deep church bell, one stroke, long decay."""
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / d) for r, a, d in ((.5, .6, 4.0), (1, 1, 3.2), (1.19, .45, 2.2), (1.5, .35, 1.8), (2, .5, 1.5), (2.52, .2, .9), (3.01, .15, .6)))
    return x * np.minimum(1, tt / .003) * .35 * g


def wind(sec, g=1.0):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = band(rng.standard_normal(n), 180, 1100, soft=1) * (.6 + .4 * np.sin(2 * np.pi * .17 * tt + 1) * np.sin(2 * np.pi * .41 * tt))
    fade = int(min(.8, sec / 3) * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * .5 * g


def drone(sec, g=1.0):
    """Three piston engines heard from the ground: a low beating hum."""
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = sum(np.sign(np.sin(2 * np.pi * f * tt)) * a for f, a in ((62, .5), (65.5, .4), (93, .25)))
    x = band(x, 40, 500, soft=1) * (.75 + .25 * np.sin(2 * np.pi * 3.5 * tt))
    fade = int(min(1.0, sec / 3) * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * .35 * g


# ---------------------------------------------------------------- kitchen sounds
def slowrand(n, step, lo=.5, hi=1.0):
    k = max(2, int(n / step) + 2)
    v = rng.uniform(lo, hi, k)
    return np.interp(np.arange(n), np.arange(k) * step, v)


def sizzle(sec, g=1.0):
    """Guanciale frying: a hiss that breathes plus tiny fat crackles."""
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = band(rng.standard_normal(n), 2200, 9500, soft=1) * slowrand(n, int(.18 * SR), .45, 1.0) * .5
    for c in rng.uniform(0, sec, int(sec * 45)):
        m = int(rng.uniform(.004, .012) * SR)
        put(x, c, band(rng.uniform(-1, 1, m + 200), 2500, 11000)[:m] * np.exp(-np.arange(m) / (m / 4)), rng.uniform(.2, .9))
    fade = int(min(.3, sec / 3) * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * g


def boil(sec, g=1.0):
    """A pot at a rolling boil: low rumble plus bubbles that rise in pitch."""
    n = int(sec * SR)
    x = band(rng.standard_normal(n), 70, 400, soft=1) * .35
    for c in rng.uniform(0, sec, int(sec * 16)):
        d = rng.uniform(.02, .05)
        m = int(d * SR)
        f = np.linspace(rng.uniform(250, 450), rng.uniform(600, 1100), m)
        put(x, c, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, m)), rng.uniform(.08, .25))
    fade = int(min(.4, sec / 3) * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * g


def chop(g=1.0):
    n = int(.12 * SR)
    tt = np.arange(n) / SR
    return (band(rng.uniform(-1, 1, n), 120, 900) * np.exp(-tt / .015) + band(rng.uniform(-1, 1, n), 2500, 7000) * np.exp(-tt / .004) * .6) * g


def chops(g=1.0, count=6, rate=5.5):
    x = np.zeros(int((count / rate + .3) * SR))
    for k in range(count):
        put(x, k / rate + rng.uniform(0, .02), chop(rng.uniform(.7, 1)))
    return x * g


def splash(g=1.0, sec=.7):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    return band(rng.uniform(-1, 1, n), 300, 5000) * np.exp(-tt / .18) * np.minimum(1, tt / .01) * g


def pour(g=1.0, sec=1.1):
    n = int(sec * SR)
    tt = np.arange(n) / SR
    x = band(rng.uniform(-1, 1, n), 700, 3500) * (.7 + .3 * np.sin(2 * np.pi * 9 * tt)) * np.minimum(1, tt / .08) * np.clip((sec - tt) / .2, 0, 1)
    return x * .6 * g


def plop(g=1.0):
    n = int(.18 * SR)
    f = np.linspace(520, 160, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.arange(n) / (.05 * SR)) * g


def shake_salt(g=1.0):
    x = np.zeros(int(.8 * SR))
    for k in range(3):
        n = int(.12 * SR)
        put(x, k * .2, band(rng.uniform(-1, 1, n), 3000, 10000) * np.sin(np.linspace(0, np.pi, n)), .5)
    return x * g




def score(total, items):
    """items: [(t0, mood, energy)] -> one score buffer with reverb and a fade-out."""
    global music
    music = np.zeros(int((total + 2) * SR))
    for k, (t0, mood, energy) in enumerate(items):
        t1 = items[k + 1][0] if k + 1 < len(items) else total
        section(t0, t1, mood, energy)
    m = reverb(music, 2.2, .22)
    fo = int(1.2 * SR)
    m[int(total * SR) - fo:int(total * SR)] *= np.linspace(1, 0, fo)
    return m[:int(total * SR)]


def write_wav(path, x):
    x = np.asarray(x, dtype=np.float64)
    peak = np.max(np.abs(x)) or 1.0
    x = (x / peak * .89 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())


if __name__ == "__main__":
    if sys.argv[1] == "score":
        out, total = sys.argv[2], float(sys.argv[3])
        items = []
        for it in sys.argv[4:]:
            p = it.split(":")
            items.append((float(p[0]), p[1], float(p[2]) if len(p) > 2 else 1.0))
        write_wav(out, score(total, items))
    elif sys.argv[1] == "sfx":
        write_wav(sys.argv[2], globals()[sys.argv[3]]())
    print("wrote", sys.argv[2])

# ---------------------------------------------------------------- licence of the borrowed code
# MIT License
# 
# Copyright (c) 2026 Matteoikarieth96
# 
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
# 
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
# 
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
