"""x28 v2: project SFX written into library/sfx (rooster crow, fire crackle loop, soft footsteps). python3 sfx_make.py"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools/svgkit"))
import numpy as np
import synth as S
from synth import SR, band, reverb, fire
src = open(pathlib.Path(__file__).with_name("soundtrack.py")).read()
crow_src = src[src.index("def crow():"):src.index("put(fx, CROW")]
exec(crow_src)
out = ROOT / "library/sfx"
def norm(x): return x / np.max(np.abs(x)) * .9
S.write_wav(str(out / "syn_rooster.wav"), norm(crow()))
c = fire(6.0, 1.0); n = int(.3 * SR); c[:n] *= np.linspace(0, 1, n); c[-n:] *= np.linspace(1, 0, n)
S.write_wav(str(out / "syn_crackle.wav"), norm(c))
st = np.zeros(int(2.4 * SR))
for k in range(5):
    t = int((.1 + k * .45) * SR); m = int(.09 * SR)
    e = np.exp(-np.linspace(0, 6, m))
    st[t:t + m] += band(S.rng.uniform(-1, 1, m), 120, 900) * e * (.7 + .3 * (k % 2))
S.write_wav(str(out / "syn_steps.wav"), norm(reverb(st, .6, .15)))
print("ok")
