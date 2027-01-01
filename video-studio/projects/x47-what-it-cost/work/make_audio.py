"""x47 "What It Cost": the whole soundtrack (no voice). Suno piano/strings score (music_b: swell lands at 8 s) plus a few
quiet SFX at the story moments, pre-mixed into one file that rides as the "narration" (x28 wordless recipe).

  python3 make_audio.py     -> ../assets/soundtrack.wav (0..DUR), ../assets/tail.wav (silence, then the last TAIL s)

The engine's mix check compares the "voice" stem with the music stem; with no voice that check is not meaningful, so the
tail (the last 2 s, already fading out) rides as music.file 10 dB down, as in x28."""
import pathlib, subprocess
import numpy as np
from scipy.io import wavfile

HERE = pathlib.Path(__file__).resolve().parent
A = HERE.parent / "assets"
SFX = HERE.parents[3] / "library/sfx"
SR = 48000
DUR, TAIL = 21.0, 2.0
REVEAL, CU, CARD = 8.0, 12.0, 16.0


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def db(x):
    return 10 ** (x / 20)


N = int(DUR * SR)
mix = np.zeros((N, 2))
mus = load(A / "gen/music_b.mp3")[:N]
env = np.ones(len(mus))
t = np.arange(len(mus)) / SR
env *= np.clip(t / .6, 0, 1)                                   # soft start
env *= np.clip((DUR - t) / 3.0, 0, 1) ** 1.5                   # fade over the last 3 s
mix[:len(mus)] += mus * env[:, None]


def put(name, at, gain_db, fade_out=None):
    x = load(SFX / f"{name}.wav")
    i = int(at * SR)
    x = x[: max(0, N - i)]
    if fade_out:
        n = len(x); e = np.ones(n); k = min(n, int(fade_out * SR)); e[-k:] = np.linspace(1, 0, k); x = x * e[:, None]
    pk = np.abs(x).max() or 1
    mix[i:i + len(x)] += x / pk * db(gain_db)                  # levelled by peak, then set under the score


mpk = np.abs(mix).max()
# ambience under the hill (wide + reveal), very quiet
put("syn_wind", 0.0, -30, fade_out=2.0)
put("x24_birds", 0.3, -32, fade_out=2.0)
put("syn_wind", 6.0, -31, fade_out=2.0)
# into the reveal: a soft riser landing on 8.0, a shimmer as the cross appears
put("syn_riser", REVEAL - 1.6, -24)
put("x24_shimmer", REVEAL + .1, -22)
# into the close-up: a whisper of air on the wipe, one low bell while the tear holds
put("syn_swish", CU - .15, -30)
put("syn_bell_low", CU + 1.6, -24)
# the verse card: a small sparkle
put("syn_sparkle", CARD + .2, -28)

mix *= .89 / np.abs(mix).max()
wavfile.write(A / "soundtrack.wav", SR, mix.astype(np.float32))
tail = np.zeros_like(mix)
k = int((DUR - TAIL) * SR)
tail[k:] = mix[k:] * db(-10)
wavfile.write(A / "tail.wav", SR, tail.astype(np.float32))
print("soundtrack", DUR, "s; tail from", DUR - TAIL)
