"""x45 SFX (synthesized, free): running tap water, soft laptop keys, cutlery clinks. Writes library/sfx/x45_*.wav (48 kHz mono)."""
import sys, pathlib, wave
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools/svgkit"))
import synth
R = synth.SR
OUT = ROOT / "library/sfx"
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * .8
    if R != 48000:
        x = np.interp(np.arange(int(len(x) * 48000 / R)) * R / 48000, np.arange(len(x)), x)
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((x * 32767).astype(np.int16).tobytes())
# tap: 2.2 s of running water (band noise with a slow wobble and small splashes), soft in/out
tap = synth.pour(1.0, 2.2)
for k in range(9):
    synth.put(tap, .15 + k * .22 + synth.rng.uniform(0, .08), synth.splash(.25, .2))
save("x45_tap", tap)
# keys: soft laptop typing, two bursts
keys = np.zeros(int(R * 2.0))
synth.put(keys, 0.0, synth.typewriter(8, 12, 1.0)); synth.put(keys, 1.0, synth.typewriter(6, 10, .9))
save("x45_keys", np.convolve(keys, np.ones(4) / 4, "same"))
# cutlery: three light clinks (metal on plate)
t = lambda s: np.arange(int(R * s)) / R
cl = np.zeros(int(R * 1.2))
for at, f in ((0.0, 3100), (.38, 3600), (.7, 2800)):
    c = t(.25); synth.put(cl, at, (np.sin(2*np.pi*f*c) + .5*np.sin(2*np.pi*f*2.7*c)) * np.exp(-c*22), 1.0)
save("x45_clink", cl)
print("sfx ok")
