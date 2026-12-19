"""x28 "The Look": the whole soundtrack (no voice). Piano + strings bed in D minor, a fire crackle under everything,
one synthesized rooster crow as the only hard hit, a swell on the look. Uses tools/svgkit/synth.py instruments.
  python3 soundtrack.py ../assets/soundtrack.wav
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "tools/svgkit"))
import numpy as np
import synth as S
from synth import SR, put, band, piano, strings_note, pad, reverb, fire

DUR = 18.0
CROW = 4.15           # rooster hit (end of the denial)
LOOK = 7.0            # Jesus looks: swell lands here
EXIT = 12.2
FADE = 14.9
N = int((DUR + 3) * SR)
mus = np.zeros(N)

# chords (midi): Dm, Bb, F, C, Gm, A
CH = {"Dm": [50, 57, 62, 65], "Bb": [46, 58, 62, 65], "F": [41, 57, 60, 65], "C": [48, 55, 60, 64],
      "Gm": [43, 58, 62, 67], "A": [45, 57, 61, 64], "Dm2": [38, 57, 62, 69]}

def arp(t0, chord, beats=4, step=.42, vel=.42, top=False):
    ns = CH[chord]
    seq = [ns[0] + 12, ns[1] + 12, ns[2] + 12, ns[3] + 12, ns[2] + 12, ns[1] + 12][:beats * 1 + 2]
    for k, m in enumerate(seq):
        put(mus, t0 + k * step, piano(m, 2.6, vel * (1 if k else 1.2)))
    put(mus, t0, piano(ns[0], 3.4, vel * .9))

def strings(t0, t1, chord, g=.10, a=.6, up=0):
    for m in CH[chord][1:]:
        x = strings_note(m + up, t1 - t0, a=a)
        put(mus, t0, x, g)

# 1. the fire: quiet piano arpeggios (Dm, Bb), a low pad
arp(0.05, "Dm"); arp(2.1, "Bb", vel=.38)
put(mus, 0.0, pad([38, 45, 50], 4.4, bright=.35, a=1.2), .05)
# 2. the crow: the bed thins to one held low note (never silent)
put(mus, CROW + .2, piano(38, 4.0, .35))
put(mus, CROW + .3, pad([38, 50], 2.6, bright=.25, a=.8), .045)
# 3. the look: strings swell Bb -> F -> C, landing on the look
strings(5.0, 7.4, "Bb", g=.075, a=1.6)
strings(6.9, 9.6, "F", g=.11, a=.5)
for k, m in enumerate((65, 69, 72)):
    put(mus, 6.95 + k * .36, piano(m, 3.0, .45))
put(mus, 6.95, piano(41, 4.0, .6))
# 4. the tear: high single notes over C -> Dm
strings(9.4, 12.4, "C", g=.09, a=.4)
for t, m in ((9.5, 76), (10.4, 74), (11.2, 72), (11.7, 69)):
    put(mus, t, piano(m, 2.8, .42))
put(mus, 9.45, piano(48, 3.4, .45))
# 5. outside: cool Gm -> Dm, wide and quiet, slow fade
strings(12.2, 15.2, "Gm", g=.085, a=.5)
arp(12.25, "Gm", vel=.34, step=.5)
strings(14.8, 18.2, "Dm2", g=.08, a=.9)
put(mus, 14.8, piano(38, 4.0, .45)); put(mus, 15.0, piano(62, 3.2, .3)); put(mus, 15.9, piano(65, 3.0, .26)); put(mus, 16.8, piano(69, 3.0, .24))
mus = reverb(mus, 3.0, .32)

# fire crackle under everything: close in the courtyard, distant outside
fx = np.zeros(N)
fc = fire(DUR + .5, 1.0)
tt = np.arange(len(fc)) / SR
lvl = np.where(tt < EXIT, .30, .30 * 10 ** (-12 / 20))
lvl = np.convolve(lvl, np.ones(int(.4 * SR)) / int(.4 * SR), mode="same")
put(fx, 0, fc * lvl)

# the rooster: four syllables "cock-a-doodle-doo", harmonic voice with a gliding pitch and nasal formants
def crow():
    segs = [(.13, 560, 700, .7), (.10, 640, 600, .6), (.16, 700, 820, .8), (.62, 880, 640, 1.0)]
    out, t = [], 0
    for d, f0, f1, a in segs:
        n = int(d * SR); u = np.linspace(0, 1, n)
        f = f0 + (f1 - f0) * (u if d < .3 else np.sin(u * np.pi / 2) ** .6)
        f = f * (1 + .02 * np.sin(2 * np.pi * 26 * u * d))          # rasp
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(h * np.sin(k * ph) for k, h in enumerate((1, .8, .65, .5, .38, .3, .2, .14, .1), 1))
        x += .25 * band(S.rng.uniform(-1, 1, n), 1200, 4200)          # breath
        e = np.minimum(1, u * d / .015) * np.clip((1 - u) * d / (.04 if d < .3 else .22), 0, 1)
        out += [x * e * a, np.zeros(int(.018 * SR))]
    x = np.concatenate(out)
    x = band(x, 450, 4500, soft=.6)
    return reverb(x / np.max(np.abs(x)), 1.6, .25)

put(fx, CROW, crow(), .55)

# the ending: the last chord rings and dies away under the verse card (music from 14.8 s, crackle from 15.6 s)
tt = np.arange(N) / SR
mus *= np.where(tt < FADE, 1, np.exp(-(tt - FADE) / 1.1))
fx *= np.where(tt < 15.6, 1, np.exp(-(tt - 15.6) / 1.3))
mix = mus / (np.max(np.abs(mus)) or 1) * .55 + fx
mix = mix[:int(DUR * SR)]
fo = int(.6 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
S.write_wav(sys.argv[1], mix)
print("wrote", sys.argv[1])

# the engine needs a "voice" track to measure the mix against: the soundtrack carries 0-16 s as the narration file,
# and the last 2 s (the held ending under the verse card) ride as the music bed, so mix.gap reads music-over-tail.
SPLIT = 16.0
tail = np.zeros_like(mix); i = int(SPLIT * SR)
tail[i:] = mix[i:] / (np.max(np.abs(mix)) or 1) * .89          # same scale as soundtrack.wav (write_wav peak-normalizes)
import wave
with wave.open(str(pathlib.Path(sys.argv[1]).with_name("tail.wav")), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((tail * 32767).astype(np.int16).tobytes())
