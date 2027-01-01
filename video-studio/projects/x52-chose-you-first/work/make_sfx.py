"""x52 SFX (synthesized, free): message ping, send swoosh, phone buzz on wood, soft clock tick. Writes library/sfx/x52_*.wav (48 kHz mono)."""
import numpy as np, wave, pathlib
R = 48000
OUT = pathlib.Path(__file__).resolve().parents[4] / "library/sfx"
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * .8
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x * 32767).astype(np.int16).tobytes())
t = lambda s: np.arange(int(R * s)) / R
# ping: two soft sine notes (E6 then B6), bell-like decay
a = t(.5); p1 = np.sin(2*np.pi*1318*a) * np.exp(-a*9); b = t(.6); p2 = np.sin(2*np.pi*1976*b) * np.exp(-b*7) + .3*np.sin(2*np.pi*3952*b)*np.exp(-b*14)
ping = np.zeros(int(R*.75)); ping[:len(p1)] += p1; ping[int(R*.09):int(R*.09)+len(p2)] += p2
save("x52_ping", ping)
# send: short airy swoosh rising (band-passed noise sweep) + a tiny blip
n = t(.35); rng = np.random.default_rng(3); nz = rng.standard_normal(len(n))
sw = np.convolve(nz, np.ones(6)/6, "same") * np.sin(np.pi*n/.35)**2
sw += .5*np.sin(2*np.pi*(900 + 2200*n/.35)*n) * np.exp(-((n-.28)/.05)**2)
save("x52_send", sw)
# buzz: phone vibrating on a wooden bench, two pulses of 160 Hz rattle
v = t(1.0); env = ((v > .05) & (v < .38)) | ((v > .55) & (v < .88))
bz = (np.sign(np.sin(2*np.pi*160*v)) * .5 + np.sin(2*np.pi*320*v) * .3) * env
bz = np.convolve(bz, np.ones(12)/12, "same") * (1 + .3*np.sin(2*np.pi*23*v))
save("x52_buzz", bz)
# tick: soft wall-clock ticks, 1 per second, 3 ticks
k = np.zeros(int(R*3.0))
for i in range(3):
    c = t(.03); k[int(R*i):int(R*i)+len(c)] += np.sin(2*np.pi*2600*c)*np.exp(-c*260) + .4*rng.standard_normal(len(c))*np.exp(-c*400)
save("x52_tick", k)
print("sfx ok")
