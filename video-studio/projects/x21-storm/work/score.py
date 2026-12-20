#!/usr/bin/env python3
"""x21-storm: one continuous score that follows the story (written for this video, synthesized, royalty-free).

Key of D throughout so nothing jumps: D minor for the dread and the storm, D major for the shore, the calm and the promise.
Sections overlap by ~1 s (pads and strings swell in and out), so there are no hard music changes except the one we want:
the music stops dead for "Peace, be still." and the calm swells in after it.
usage: python3 work/score.py  ->  assets/score.wav  (length = lines end + 3.9 s, matching the video)
"""
import json, pathlib, sys
import numpy as np

P = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(P.parents[2] / "tools/svgkit"))
import synth as Z  # noqa: E402
from synth import SR, pad, strings_note, piano, taiko, kick, cymbal, riser, reverb, band, osc, env, brass  # noqa: E402

L = json.load(open(P / "work/lines.json"))
S = [l["s"] for l in L]; E = [l["e"] for l in L]
TOTAL = E[-1] + .3 + 3.6 + .05
buf = np.zeros(int((TOTAL + 4) * SR))


def put(t, x, g=1.0):
    i = int(max(0, t) * SR); n = min(len(x), len(buf) - i)
    if n > 0:
        buf[i:i + n] += x[:n] * g


def shaped(x, a=1.0, r=1.0):
    n = len(x); e = np.ones(n); ia, ir = min(n, int(a * SR)), min(n, int(r * SR))
    e[:ia] = np.linspace(0, 1, ia) ** 1.5; e[n - ir:] *= np.linspace(1, 0, ir) ** 1.5
    return x * e


def padsec(t0, t1, chord, g=.10, bright=.6, a=1.2, r=1.4):
    put(t0 - a * .5, shaped(pad(chord, t1 - t0 + a * .5 + r, bright=bright, a=.05), a, r), g)


def strings(t0, t1, notes, g=.07, a=1.0, r=1.2):
    for m in notes:
        put(t0 - a * .5, shaped(strings_note(m, t1 - t0 + a * .5 + r, a=.05), a, r), g)


def drone(t0, t1, m=38, g=.10):
    sec = t1 - t0 + 2
    x = Z.band(Z.osc(Z.mid(m), sec, harm=(1, .5, .25, .12)), 20, 300) * .8
    put(t0 - 1, shaped(x, 1.5, 1.5), g)


BPM = 96; B = 60 / BPM
Dm, Bb, C, A = [50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 49, 52]
D, G, Bm, Am = [50, 54, 57], [43, 47, 50], [47, 50, 54], [45, 49, 52]

# ---- 0. hook: a taiko hit on the first frame, low drone, dark pad
put(0, taiko(1.0), .9); put(0, cymbal(.5), .25)
drone(0, 12.4, 38, .12)
padsec(0, 4.6, Dm, .09, .4, a=.3)
# ---- 1. "the one man who could save them... was asleep": soft low ostinato, questioning
t = 4.4
while t < 11.6:
    put(t, strings_note(38 if int((t - 4.4) / B) % 4 != 3 else 41, B * .9, a=.02), .05); t += B
padsec(4.6, 12.0, Bb if False else Dm, .07, .35)
strings(8.2, 12.0, [62, 65], .035)
# ---- 2-5. golden evening on the shore and the sunset crossing: D major, piano arpeggios + warm pad
prog = [D, D, Bm, Bm, G, G, A, A]
t0, t1 = 12.2, 30.6
k = 0; t = t0
while t < t1:
    ch = prog[(k // 4) % len(prog)]
    put(t, piano(ch[k % 3] + 12 + (12 if k % 4 == 3 else 0), 1.6, .55), .12)
    t += B / 2; k += 1
for i, ch in enumerate([D, Bm, G, A, D, Bm, G, A]):
    s0 = t0 + i * 8 * B / 2 * 2 / 2
padsec(t0, t1, D, .06, .7)
melody = [(0, 74), (2, 73), (3, 71), (4, 69), (8, 71), (10, 69), (11, 67), (12, 66), (16, 66), (18, 67), (19, 69), (20, 71), (24, 69), (28, 66)]
for beat, m in melody:
    tt = 16.0 + beat * B
    if tt < 30.0:
        put(tt, piano(m, 2.4, .7), .09)
# ---- 6. "the wind can fall on it in minutes": the light drains, minor creeps in
padsec(30.0, 36.3, Dm, .08, .3, a=2.0)
drone(30.6, 36.5, 38, .10)
strings(31.5, 36.3, [57, 58], .04, a=2.0)
put(33.6, taiko(.6), .45)
put(34.2, riser(2.1, .8), .35)
# ---- 7-10. the storm: 96 bpm double-time drums, string ostinato D-Bb-C-A, brass stabs; builds to the cry at S[10]
t0, t1 = 36.3, S[11] - .2
bars = [Dm, Bb, C, A]
k = 0; t = t0
while t < t1:
    bar = int((t - t0) / (4 * B)); ch = bars[bar % 4]; build = min(1.0, .55 + (t - t0) / (t1 - t0) * .6)
    put(t, strings_note(ch[0] - 12 if (k % 2 == 0) else ch[0], B / 2 * .9, a=.01), .07 * build)
    if k % 4 == 0: put(t, taiko(.9), .55 * build)
    if k % 8 == 4: put(t, kick(.8), .5 * build)
    if k % 2 == 1: put(t, Z.hat(.3, .02), .10 * build)
    if k % 16 == 0: put(t, brass(ch, 1.4), .06 * build)
    t += B / 2; k += 1
for i, ch in enumerate(bars * 8):
    s0 = t0 + i * 4 * B
    if s0 < t1: padsec(s0, min(t1, s0 + 4 * B), ch, .05, .5, a=.4, r=.6)
put(S[10] - .15, cymbal(.8), .35); put(S[10] - .15, taiko(1.0), .7)
# ---- 11. "he arose, and rebuked the wind": drums drop out, strings rise on A (the dominant), held breath
strings(S[11] - .3, S[12] - .15, [57, 61, 64, 69], .045, a=1.5, r=.15)
put(S[11] + .6, riser(S[12] - S[11] - .7, .9), .4)
drone(S[11] - .3, S[12] - .2, 33, .12)
# (silence under "Peace, be still." -- the score is cut at S[12] - .1 below)
# ---- 13. the great calm: D major swells in, high piano sparkles, no drums
c0 = E[12] + .25
padsec(c0, S[15] + .5, D, .09, .9, a=2.5)
strings(c0 + 1.0, S[15] + .5, [62, 66, 69, 74], .03, a=2.5)
for i, m in enumerate([86, 81, 78, 81, 86, 90, 86, 81, 78, 74, 78, 81]):
    put(c0 + .8 + i * B * .75, piano(m, 1.8, .5), .05)
# ---- 14-15. the gentle question and "they feared exceedingly": slow chords, D - G - Bm - A
for i, ch in enumerate([D, G, Bm, A]):
    s0 = S[14] - .3 + i * 2.6
    padsec(s0, s0 + 2.6, ch, .07, .7, a=.8, r=.8)
strings(S[15] - .2, S[16] + 1.5, [57, 62, 66], .035, a=1.5)
# ---- 16. the whisper: a single held high note and a soft swell
strings(S[16] - .4, E[16] + .6, [74, 78], .03, a=1.8)
# ---- 17. "he is in the boat with you": the theme returns on piano, full and warm, and resolves on D
t0 = S[17] - .4
padsec(t0, TOTAL, D, .08, .85, a=2.0, r=3.0)
strings(t0, TOTAL, [50, 57, 62, 66], .035, a=2.0, r=3.0)
for beat, m in melody[:12]:
    tt = t0 + .3 + beat * B
    if tt < TOTAL - 2:
        put(tt, piano(m, 2.6, .75), .11)
k = 0; t = t0
while t < TOTAL - 2.5:
    ch = [D, Bm, G, A][(k // 8) % 4]
    put(t, piano(ch[k % 3] + 12, 1.4, .45), .07); t += B / 2; k += 1
put(E[17] + .2, piano(62, 4.0, .8), .1); put(E[17] + .2, piano(66, 4.0, .6), .08); put(E[17] + .2, piano(69, 4.0, .6), .08)

# ---- mix: hard stop for "Peace, be still." (with a short tail), reverb, gentle overall fade at the end
m = reverb(buf, 2.4, .24)
cut0, cut1 = int((S[12] - .1) * SR), int((E[12] + .25) * SR)
tail = int(.35 * SR)
m[cut0:cut0 + tail] *= np.linspace(1, 0, tail)
m[cut0 + tail:cut1] = 0
n = int(TOTAL * SR); m = m[:n]
fo = int(2.5 * SR); m[n - fo:] *= np.linspace(1, 0, fo)
m = band(m, 35, 12000, soft=.6)
Z.write_wav(str(P / "assets/score.wav"), m)
print(f"wrote assets/score.wav ({TOTAL:.2f} s)")
