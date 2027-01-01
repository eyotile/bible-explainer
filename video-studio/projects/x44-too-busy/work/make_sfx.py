"""x44 SFX (synthesized, free): front door slam, street traffic bed, phone alarm, fast clock ticking, notification pops.
Writes library/sfx/x44_*.wav (48 kHz mono)."""
import numpy as np, wave, pathlib
R = 48000
OUT = pathlib.Path(__file__).resolve().parents[4] / "library/sfx"
rng = np.random.default_rng(44)
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * .8
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x * 32767).astype(np.int16).tobytes())
t = lambda s: np.arange(int(R * s)) / R
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
# door: latch click, then a low wooden slam with a short room tail
d = np.zeros(int(R * 1.0)); c = t(.02); d[:len(c)] += .5 * rng.standard_normal(len(c)) * np.exp(-c * 300)
s = t(.6); slam = (np.sin(2 * np.pi * 70 * s) + .6 * np.sin(2 * np.pi * 110 * s)) * np.exp(-s * 14) + .6 * lp(rng.standard_normal(len(s)), 20) * np.exp(-s * 25)
d[int(R * .05):int(R * .05) + len(s)] += slam
save("x44_door", d)
# traffic: low city rumble + two soft car passes (filtered noise swelling and fading), 6 s
n = t(6.0); rum = lp(rng.standard_normal(len(n)), 160) * 3
for c0, w in ((1.4, .9), (4.2, 1.1)):
    rum += lp(rng.standard_normal(len(n)), 40) * 2.2 * np.exp(-((n - c0) / w) ** 2)
save("x44_traffic", rum * np.minimum(1, np.minimum(n / .3, (6 - n) / .3)))
# alarm: phone alarm, three pairs of bright beeps
a = np.zeros(int(R * 1.6))
for i in range(3):
    for j in range(2):
        b = t(.09); st = int(R * (i * .5 + j * .14))
        a[st:st + len(b)] += (np.sin(2 * np.pi * 1760 * b) + .3 * np.sin(2 * np.pi * 3520 * b)) * np.minimum(1, np.minimum(b / .005, (.09 - b) / .01))
save("x44_alarm", a)
# ticking: a clock ticking faster and faster (1.4 ticks/s -> 6 ticks/s) over 6 s
k = np.zeros(int(R * 6.2)); tt = 0.0
while tt < 6.0:
    c = t(.03); st = int(R * tt)
    k[st:st + len(c)] += (np.sin(2 * np.pi * 2600 * c) * np.exp(-c * 260) + .4 * rng.standard_normal(len(c)) * np.exp(-c * 400)) * (.5 + .5 * tt / 6)
    tt += 1 / (1.4 + 4.6 * (tt / 6) ** 1.3)
save("x44_ticking", k)
# pop: a short notification pop (soft marimba-like)
p = t(.35); pop = (np.sin(2 * np.pi * 988 * p) + .4 * np.sin(2 * np.pi * 1976 * p)) * np.exp(-p * 16)
save("x44_pop", pop)
print("sfx ok")
