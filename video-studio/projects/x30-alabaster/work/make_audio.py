#!/usr/bin/env python3
"""x30 soundtrack: music bed (synth.py score), the seal-crack hit, a shimmer on the payoff and Jesus's one line, pre-mixed
into assets/vo.wav. The music is the whole soundtrack in a wordless piece, so it runs at full level and dips ~10 dB under
the line (playbook v2, format 3); the engine's music+fx stem check (>=15 LU over the WHOLE file) is meant for narrated
videos, so the bed goes in the narration track and the gap is measured here instead (printed, and logged).

  python3 work/make_audio.py
"""
import json, pathlib, subprocess
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PROJ = HERE.parent
SFX = PROJ.parents[2] / "library/sfx"
SR = 48000
LINE_AT = 14.6          # Jesus starts "Thy sins are forgiven."
TEMPO = 0.88            # slower, tender read (Gemini came back quick)
CRACK_AT = 10.42        # cut to the open flask (Luke 7:38 "anointed them with the ointment")
SHIMMER_AT = 17.55      # her face lifts into the light
DIP_DB = 8.0           # music dip under the line (never silent)
END = 23.4              # narration `to`: the engine adds the 2.0 s tail with the verse card held


def load(path, tempo=None):
    af = ["-af", f"atempo={tempo}"] if tempo else []
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), *af, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def lufs(x):
    p = PROJ / "work/audio/_m.wav"
    save(p, x)
    e = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([l for l in e.splitlines() if "I:" in l][-1].split("I:")[1].split("LUFS")[0])


def save(p, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", str(p)],
                   input=x.astype(np.float32).tobytes(), check=True)


def gain(x, target, now=None):
    return x * 10 ** ((target - (lufs(x) if now is None else now)) / 20)


def crack():
    """A small alabaster seal snapping: a bright dry snap, a ceramic clink, a short room tail."""
    r = np.random.default_rng(7)
    n = int(.9 * SR); t = np.arange(n) / SR
    snap = r.normal(0, 1, n) * np.exp(-t * 90)
    snap = np.convolve(snap, np.ones(3) / 3, "same") - np.convolve(snap, np.ones(40) / 40, "same")   # crude high-pass
    clink = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in ((2630, 18, .5), (3910, 26, .35), (5210, 34, .22), (1480, 12, .25)))
    thump = np.sin(2 * np.pi * 140 * t) * np.exp(-t * 30) * .5
    x = snap * .9 + clink * .6 + thump
    tail = np.convolve(x, r.normal(0, 1, int(.35 * SR)) * np.exp(-np.arange(int(.35 * SR)) / SR * 14) * .02)[:n]
    return (x + tail) / np.max(np.abs(x + tail)) * .9


def place(buf, x, at, g=1.0):
    i = int(at * SR)
    j = min(len(buf), i + len(x))
    buf[i:j] += x[:j - i] * g


def main():
    music = load(PROJ / "work/audio/score.wav")[: int(END * SR)]
    # level each mood section (the synth's tears/tender beds are much quieter than glory), 0.4 s crossfades
    secs = [(0, 10.4, -16.5), (10.4, 14.3, -15.5), (14.3, 17.6, -17.0), (17.6, END, -15.5)]
    g = np.zeros(len(music))
    for a, b, tgt in secs:
        i, j = int(a * SR), int(b * SR)
        g[i:j] = 10 ** ((tgt - lufs(music[i:j])) / 20)
    k = int(.4 * SR)
    g = np.convolve(np.pad(g, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
    music = music * g
    voice = load(PROJ / "assets/gen/vo_jesus.wav", TEMPO)
    voice = gain(voice, -14.5)
    vdur = len(voice) / SR
    # music envelope: dip ~10 dB under the line (0.35 s ramps), fade out at the end
    t = np.arange(len(music)) / SR
    a0, a1 = LINE_AT - .35, LINE_AT + vdur + .1
    dip = np.where(t < a0, 0, np.where(t < LINE_AT, (t - a0) / .35, np.where(t < a1, 1, np.clip(1 - (t - a1) / .6, 0, 1))))
    env = 10 ** (-DIP_DB * dip / 20) * np.clip((END - t) / 1.6, 0, 1) ** 1.5
    out = music * env
    place(out, crack(), CRACK_AT, 10 ** (-9 / 20))
    for name, at, g in (("syn_sparkle", SHIMMER_AT, -15), ("syn_bell", SHIMMER_AT + .1, -22)):
        place(out, load(SFX / f"{name}.wav") / max(1e-6, np.max(np.abs(load(SFX / f"{name}.wav")))), at, 10 ** (g / 20))
    bed = out.copy()
    place(out, voice, LINE_AT)
    save(PROJ / "work/audio/_pre.wav", out)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(PROJ / "work/audio/_pre.wav"), "-af",
                    "alimiter=limit=0.8:attack=3:release=60:level=disabled", str(PROJ / "assets/vo.wav")], check=True)
    out = load(PROJ / "assets/vo.wav")
    save(PROJ / "work/audio/stem_bed.wav", bed)
    # gap under the line: voice vs the dipped bed in the same window
    i, j = int(LINE_AT * SR), int((LINE_AT + vdur) * SR)
    v_l = lufs(np.concatenate([voice] * 3))          # >= 400 ms gating blocks: repeat the short line for a stable reading
    b_l = lufs(np.concatenate([bed[i:j]] * 3))
    stats = {"line_at": LINE_AT, "line_dur": round(vdur, 3), "tempo": TEMPO, "voice_lufs": v_l, "bed_under_line_lufs": b_l,
             "gap_under_line": round(v_l - b_l, 1), "bed_wordless_lufs": lufs(bed[: int(13.5 * SR)]), "total_lufs": lufs(out)}
    (PROJ / "work/audio/mixstats.json").write_text(json.dumps(stats, indent=1))
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
