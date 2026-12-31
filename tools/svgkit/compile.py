#!/usr/bin/env python3
"""svgkit compiler: one short YAML story file -> a HyperFrames project (SVG puppets, captions, audio).

  python3 compile.py story.yaml            build the project next to the YAML (out: build/)

Cues: a number of seconds, start / end (of the shot), @word (first time the word is said at or
after the shot start), @word#2 (second time), @word.e (when it ends), each with an optional +0.3/-0.2.
Actions are one line each:  "<who> <kind> <from> <to> key=value ..."  (see engine.js ACT).
"""
import json, math, pathlib, re, subprocess, sys, html
import yaml

KIT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))
from chars import character, PRESETS, set_mood  # noqa: E402
import scenes as _scenes                         # noqa: E402
from scenes import SCENES                        # noqa: E402
from props import PROPS                          # noqa: E402
import puppets as _pp                             # noqa: E402  (cut-out puppets from locked artwork)
import explainer as _xp                           # noqa: E402  (teaching videos: callouts, icons, counters, map lines)
_xp.register()
from palette import mood as get_mood             # noqa: E402
from chars import shade as _shade_c               # noqa: E402


def _shade(c):
    return _shade_c(c, .85)

ROOT = KIT.parent.parent                        # bible-explainer/
SFX = ROOT / "library/sfx"
VERSE = ROOT / "tools/verse.py"
import os
TOON = pathlib.Path(os.environ.get("TOON_PREFIX", "~/.cache/toon")).expanduser()   # npm prefix holding @anime-studio/cli (tools/setup.sh installs it)
PY = "/root/.cache/video-studio/venv/bin/python"
GRAIN = ROOT / "library/texture/paper_grain.png"
SCENE_MOOD = {"valley": "midday", "valley_gold": "golden", "glory": "glory", "bedroom_night": "night", "tent": "lamp",
              "brook": "midday", "hill_dusk": "dusk", "village": "grey", "meadow": "midday", "storm_sea": "storm", "calm_sea": "dawn",
              "mountain": "midday", "bethlehem_night": "night", "stable": "lamp", "fields_night": "night", "angel_sky": "glory",
              "desert": "golden", "desert_night": "night", "palace": "lamp", "house_star": "night", "house_inside": "lamp",
              "jerusalem": "midday", "temple": "glory", "living_xmas": "lamp", "home_newyear": "night", "city_dusk": "dusk", "city_gold": "golden", "apartment_night": "night", "apartment_warm": "lamp", "bus_stop_rain": "grey", "bus_stop_sun": "golden", "bedroom_mirror": "night", "bedroom_morning": "dawn"}
DARK_MOODS = ("night", "lamp", "storm", "dusk")   # `lights: auto` lights the scene's own lamps in these moods
# five rotating series slots: each has its own colour accent (badge, end card) and opening sting
SERIES = {"story_time": ("STORY TIME", "#3fa7f0"), "brave": ("BRAVE IN THE BIBLE", "#ef4b3c"),
          "verse_song": ("MEMORY VERSE SONG", "#43c46b"), "who_am_i": ("WHO AM I?", "#9b6fd0"),
          "big_question": ("BIG QUESTION", "#f5a623")}


# motion_preset: cinematic (research/motion_upgrade, after the @buzzirat study): every key below is a default the story
# can override key by key (e.g. `camera: {handheld: 0}` keeps the preset but locks the camera). Stories without
# `motion_preset` are untouched.
PRESETS_MOTION = {
    "cinematic": {
        "camera": {"ease": "carry", "live": 3, "handheld": 0.8, "min_move": 0.10, "min_rate": 0.02},
        "dof": {"focus": 1.0, "strength": 1.0},
        "motion_blur": {"samples": 5, "shutter": 0.5, "adaptive": True, "threshold": 4, "step": 4},
        "secondary": {"breath": 1.35, "blink": True, "sway": 1.0, "nod": 1.0},
        "whip_blur": True,
    },
}
# reel look (research/fb_reel_visual_tips.md, Dec 29): switched on together with `motion_preset: cinematic` for new
# projects; `reel: false` in a story keeps the Dec 22 cinematic look exactly. Each key can also be set on its own.
#   look: {contrast, saturation, warm, vignette, brightness}   grade v2, applied in the delivery encode (both engines)
#   lights: auto       scenes' own lamps/windows glow in night, lamp, storm and dusk moods (shot `lights: false|true`)
#   type_cursor: true  `fx: type` callouts get a real blinking caret that stays until the line leaves
PRESETS_REEL = {
    "cinematic": {
        "look": {"contrast": 1.06, "saturation": 1.12, "warm": 0.04, "vignette": 0.18, "brightness": 0.012},
        "lights": "auto",
        "type_cursor": True,
    },
}


def apply_preset(S):
    """Merge a motion preset under the story's own keys (dicts merge one level deep; the story wins)."""
    name = S.get("motion_preset")
    if not name:
        return S
    if name not in PRESETS_MOTION:
        raise SystemExit(f"unknown motion_preset: {name} (have: {', '.join(PRESETS_MOTION)})")
    for k, v in PRESETS_MOTION[name].items():
        if isinstance(v, dict):
            mine = S.get(k)
            if mine is False or mine is None and k in S:
                continue                                  # `dof: false` switches one part of the preset off
            S[k] = {**v, **(mine or {})}
        else:
            S.setdefault(k, v)
    if S.get("reel", True) is not False:
        for k, v in PRESETS_REEL.get(name, {}).items():
            if isinstance(v, dict):
                mine = S.get(k)
                if mine is False or mine is None and k in S:
                    continue                              # `look: false` switches the grade off
                S[k] = {**v, **(mine or {})}
            else:
                S.setdefault(k, v)
    return S


def look_vf(S):
    """Grade v2 (story `look:`) as one ffmpeg filter chain, or "" when the story has none. Brighter and punchier, never
    darker: contrast and saturation (eq), a small brightness lift, cool shadows with warm highlights (colorbalance) and
    a gentle vignette (strength 0..1 is about the corner darkening; 0.18 is ~ -8% in the corners)."""
    L = S.get("look")
    if not L:
        return ""
    c, sat, b = float(L.get("contrast", 1)), float(L.get("saturation", 1)), float(L.get("brightness", 0))
    w, v = float(L.get("warm", 0)), float(L.get("vignette", 0))
    parts = []
    if c != 1 or sat != 1 or b:
        parts.append(f"eq=contrast={c:g}:saturation={sat:g}:brightness={b:g}")
    if w:
        parts.append(f"colorbalance=rs={-w:g}:bs={w:g}:rh={w:g}:bh={-w:g}")
    if v > 0:
        parts.append(f"vignette=angle={min(1.2, .9 * v):.3f}:eval=init")
    return ",".join(parts)


def glow_svg(fid, x, y, r=90, color="#ffd77a", refl=None, core=1.0, op=None, rl=1.8):
    """A light source that really glows (reel step 4): a hot near-white core, a 3-stop halo in `color` and, with refl=<y>,
    a stretched streak on the water / wet ground / polished floor below it (step 3). Plain alpha gradients, normal blend:
    the native renderer caches it as one raster. op=None: hidden until engine FX.glow fades it in."""
    r = float(r)
    g = (f'<g id="{fid}" opacity="{0 if op is None else op}" pointer-events="none"><defs>'
         f'<radialGradient id="{fid}-h"><stop offset="0" stop-color="{color}" stop-opacity=".75"/><stop offset=".22" stop-color="{color}" stop-opacity=".42"/>'
         f'<stop offset=".55" stop-color="{color}" stop-opacity=".12"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="{fid}-c"><stop offset="0" stop-color="#fffdf2" stop-opacity="1"/><stop offset=".4" stop-color="#fff8dc" stop-opacity=".8"/>'
         f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
    if refl is not None:
        g += (f'<linearGradient id="{fid}-r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{color}" stop-opacity=".45"/>'
              f'<stop offset=".5" stop-color="{color}" stop-opacity=".16"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>')
    g += f'</defs><circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="url(#{fid}-h)"/>'
    if core:
        g += f'<circle cx="{x:g}" cy="{y:g}" r="{r * .28 * core:.1f}" fill="url(#{fid}-c)"/>'
    if refl is not None:
        ry = r * float(rl)                       # streak length (rl= x the halo radius)
        g += (f'<ellipse cx="{x:g}" cy="{float(refl) + ry * .5:.1f}" rx="{r * .3:.1f}" ry="{ry:.1f}" fill="url(#{fid}-r)"/>'
              f'<ellipse cx="{x:g}" cy="{float(refl) + ry * .35:.1f}" rx="{r * .06:.1f}" ry="{ry * .6:.1f}" fill="url(#{fid}-r)"/>')
    return g + '</g>'


def beam_svg(fid, f):
    """A volumetric light shaft (reel step 5): two overlapping cones (narrow and wide) filled with a gradient along their
    length, so the edge is soft without a live blur. Placed and swayed by engine FX.beam (transform/opacity only)."""
    L, w0, w1, col, a = f["len"], f["w0"], f["w1"], f.get("color", "#fff4cc"), float(f.get("op", .5))
    cone = lambda k0, k1, o: (f'<path d="M{-w0 * k0 / 2:.0f},0 L{w0 * k0 / 2:.0f},0 L{w1 * k1 / 2:.0f},{L:.0f} L{-w1 * k1 / 2:.0f},{L:.0f} Z" '
                              f'fill="url(#{fid}-g)" opacity="{o:.2f}"/>')
    g = (f'<g id="{fid}" opacity="0" pointer-events="none"><defs><linearGradient id="{fid}-g" x1="0" y1="0" x2="0" y2="{L:.0f}" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="{col}" stop-opacity="{a:.2f}"/><stop offset=".55" stop-color="{col}" stop-opacity="{a * .45:.2f}"/>'
         f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>'
         + cone(1.6, 1.0, .55) + cone(.7, .5, 1.0) + '</g>')
    g += "".join(f'<circle id="{fid}m{j}" r="{3 + (j * 5) % 5}" fill="{f.get("mote_color", "#fffbe8")}" opacity="0"/>' for j in range(int(f.get("motes", 0))))
    return g


def load(spec_path):
    spec_path = pathlib.Path(spec_path).resolve()
    S = apply_preset(yaml.safe_load(open(spec_path)))
    base = spec_path.parent
    out = base / S.get("out", "build")
    (out / "compositions").mkdir(parents=True, exist_ok=True)
    (out / "assets").mkdir(exist_ok=True)
    return S, base, out


_PEAKS = {}
_PEAK_FILE = pathlib.Path.home() / ".cache/svgkit_sfx_peaks.json"


def _key(*parts):
    """Hash of the inputs of a slow step; files count by path, size and mtime."""
    import hashlib
    h = hashlib.sha1()
    for x in parts:
        if isinstance(x, (str, pathlib.Path)) and pathlib.Path(str(x)).is_file():
            st = pathlib.Path(str(x)).stat(); h.update(f"{x}:{st.st_size}:{st.st_mtime_ns}".encode())
        else:
            h.update(json.dumps(x, sort_keys=True, default=str).encode())
    return h.hexdigest()


def _fresh(out, name, key):
    f = pathlib.Path(out) / ".cache" / f"{name}.key"
    return f.exists() and f.read_text() == key


def _mark(out, name, key):
    d = pathlib.Path(out) / ".cache"; d.mkdir(exist_ok=True); (d / f"{name}.key").write_text(key)


def sfx_gain(kind, g):
    """Effects are levelled by their peak (files differ by 15 dB), then kept well under the voice: peak -26 dBFS before the
    loudness pass, about 20 dB under the narrator's peaks. The per-cue number can only make a sound quieter, never louder."""
    if not _PEAKS and _PEAK_FILE.exists():
        _PEAKS.update(json.loads(_PEAK_FILE.read_text()))
    f = SFX / f"{kind}.wav"
    key = f"{kind}:{f.stat().st_size}" if f.exists() else kind
    if key in _PEAKS:
        _PEAKS[kind] = _PEAKS[key]
    if kind not in _PEAKS:
        r = subprocess.run(["ffmpeg", "-nostats", "-i", str(SFX / f"{kind}.wav"), "-af", "astats=measure_overall=Peak_level:measure_perchannel=0",
                            "-f", "null", "-"], capture_output=True, text=True)
        m = re.findall(r"Peak level dB:\s+(-?[\d.]+)", r.stderr)
        _PEAKS[kind] = _PEAKS[key] = float(m[-1]) if m else -2.0
        try:
            _PEAK_FILE.write_text(json.dumps({k: v for k, v in _PEAKS.items() if ":" in k}))
        except OSError:
            pass
    return round(-26.0 - _PEAKS[kind] + min(0.0, g + 6.0), 1)


# music styles: choose by the story's emotion, not one theme for everything (moods are in synth.py)
MUSIC_STYLES = {
    "hook":      [(0, "hook", 1.0), (.2, "hook_lite", .9), (.45, "hook_minor", .85), (.7, "hook_big", .9), (.9, "hook_lite", .8)],
    "heartfelt": [(0, "tears", .8), (.3, "sad", .8), (.6, "promise", .9), (.85, "end", .8)],          # adult, emotional: soft piano
    "hopeful":   [(0, "warm", .8), (.35, "promise", .85), (.65, "rise", .9), (.88, "end", .8)],
    "reflect":   [(0, "home", .7), (.4, "tears", .75), (.75, "promise", .8)],                          # quiet, prayerful
    "lullaby":   [(0, "waltz", .8), (.5, "home", .8), (.85, "end", .75)],                              # kids at bedtime
    "adventure": [(0, "groove", .9), (.3, "tense", .85), (.55, "drop", .9), (.75, "triumph", .9), (.92, "end", .8)],
    "epic":      [(0, "slowmo", .8), (.25, "tense", .9), (.5, "epic", 1.0), (.8, "triumph", .9), (.94, "end", .8)],
}


_LOUD = []


def words_and_lips(S, base, out):
    n = S["narration"]
    wav = (base / n["file"]).resolve()
    a, b = n.get("from", 0.0), n.get("to")
    tx = json.load(open((base / n["transcript"]).resolve()))["words"]
    if b is None:
        b = tx[-1]["e"] + 0.3
    W = [{"w": w["w"], "s": round(w["s"] - a, 3), "e": round(w["e"] - a, 3)} for w in tx if a - 0.01 <= w["s"] < b]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(wav), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    import array
    x = array.array("f"); x.frombytes(raw[: len(raw) // 4 * 4])
    hop = 16000 // 30
    env = [math.sqrt(sum(v * v for v in x[i:i + hop]) / hop) for i in range(0, len(x) - hop, hop)]
    top = sorted(env)[int(len(env) * .97)] or 1
    lv = [2 if e / top > .55 else 1 if e / top > .18 else 0 for e in env]
    _LOUD[:] = [min(9, int(round(9 * e / top))) for e in env]   # speech loudness 0-9 per 1/30 s (cinematic nods)
    for i in range(1, len(lv) - 1):
        if lv[i] != lv[i - 1] and lv[i] != lv[i + 1]:
            lv[i] = lv[i - 1]
    if n.get("lipsync", "toon") == "toon":
        seg = out / "assets/vo_seg.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", str(wav), "-ac", "1", "-ar", "16000", str(seg)], check=True)
        text = " ".join(w["w"] for w in W)
        cues = out / "assets/visemes.json"
        r = subprocess.run(["npx", "--prefix", str(TOON), "toon", "lipsync", str(seg), "--text", text, "--engine", "align", "-o", str(cues)],
                           capture_output=True, text=True)
        if cues.exists():
            vmap = {"X": 0, "A": 6, "B": 1, "C": 2, "D": 3, "E": 5, "F": 7, "G": 8, "H": 2}   # A = M/B/P closed, F = pucker, G = F/V
            lv = [0] * int((b - a) * 30 + 1)
            for c in json.load(open(cues))["mouthCues"]:
                for f in range(int(c["start"] * 30), min(len(lv), int(c["end"] * 30) + 1)):
                    lv[f] = vmap.get(c["value"], 0)
        else:
            print("lipsync: toon not available, using loudness", r.stderr[-200:])
    return W, lv, wav, a, b


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


class Cues:
    def __init__(self, W, dur):
        self.W, self.dur = W, dur

    def __call__(self, c, s0=0.0, s1=None):
        if isinstance(c, (int, float)):
            return float(c)
        c = str(c).strip()
        m = re.match(r"^(start|end|@[^+\-#.\s]+(?:#\d+)?(?:\.e)?|-?\d+(?:\.\d+)?)([+-]\d+(?:\.\d+)?)?$", c)
        if not m:
            raise SystemExit(f"bad cue: {c}")
        head, off = m.group(1), float(m.group(2) or 0)
        if head == "start":
            t = s0
        elif head == "end":
            t = s1 if s1 is not None else self.dur
        elif head.startswith("@"):
            word, nth, end = head[1:], 1, False
            if word.endswith(".e"):
                word, end = word[:-2], True
            if "#" in word:
                word, nth = word.split("#")[0], int(word.split("#")[1])
            hits = [w for w in self.W if norm(w["w"]) == norm(word) and w["s"] >= s0 - 0.05]
            if len(hits) < nth:
                raise SystemExit(f"cue {c}: '{word}' not said after {s0:.2f}s")
            t = hits[nth - 1]["e" if end else "s"]
        else:
            t = float(head)
        return round(t + off, 3)


def _rig2_act(act, who, byw, sh, cast):
    """rig v2 acts. reach: `<who> reach a b to=X:Y | to=<char>[.hand|.handA|.handB|.head|.chest] | to=<prop>[.<anchor>]
    [arm=A|B] [elbow=down|up|out|in]` (stage px, or a point of another character / a prop anchor from the cast's
    `anchors: {name: [x, y]}` in the prop's own units). hold: `<who> hold a b what=<prop> [arm=B] [dx= dy=]` moves the
    act to the prop, which then rides <who>'s hand."""
    def target(v):
        if isinstance(v, (int, float)):
            raise SystemExit(f"{who} {act['k']}: to= needs X,Y or a name")
        if re.match(r"^-?[\d.]+[,:/]-?[\d.]+$", v):        # X,Y (X:Y inside a [flow, list], where commas split items)
            return [float(x) for x in re.split("[,:/]", v)]
        name, _, part = v.partition(".")
        if name not in byw:
            raise SystemExit(f"{who} {act['k']}: '{name}' is not in shot {sh.get('id', '')}")
        anc = (cast.get(name) or {}).get("anchors") or {}
        if part in anc or (not part and "prop" in (cast.get(name) or {})):
            return {"c": byw[name]["id"], "at": anc.get(part or "grip", [0, 0])}
        return {"c": byw[name]["id"], "part": part or "hand"}
    if act["k"] == "reach":
        act["to"] = target(act.get("to", ""))
        if "arm" in act:
            act["arm"] = str(act["arm"])
    else:
        what = act.get("what")
        if what not in byw:
            raise SystemExit(f"{who} hold: what={what} is not in shot {sh.get('id', '')}")
        held = {"k": "held", "t0": act["t0"], "t1": act["t1"], "by": byw[who]["id"]}
        for k_ in ("arm", "dx", "dy", "r"):
            if k_ in act:
                held[k_] = act[k_]
        byw[what]["acts"].append(held)


def parse_act(line):
    parts = line.split()
    who, kind, a, b = parts[:4]
    kv = {}
    for p in parts[4:]:
        k, v = p.split("=", 1)
        try:
            v = float(v)
        except ValueError:
            pass
        kv[k] = v
    return who, kind, a, b, kv


CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#000;font-family:'Nunito',sans-serif}
svg{position:absolute;inset:0}
.ov{position:absolute;left:0;top:0;opacity:0;transform-origin:50% 50%;white-space:nowrap}
.stk span{display:inline-block;padding:.12em .55em .16em;border:7px solid #4a2c1a;border-radius:26px;font-weight:900;
  box-shadow:0 10px 0 rgba(74,44,26,.9),0 18px 30px rgba(0,0,0,.3)}
.stk.cream span{background:#fff6e5;color:#4a2c1a}.stk.red span{background:#ef4b3c;color:#fff}
.stk.gold span{background:#ffc93c;color:#4a2c1a}.stk.blue span{background:#3fa7f0;color:#fff}.stk.green span{background:#43c46b;color:#fff}
.label span{display:inline-block;background:#fff;color:#4a2c1a;border:5px solid #4a2c1a;border-radius:18px;padding:8px 22px;
  font-weight:900;font-size:34px;letter-spacing:.05em}
.verse{white-space:normal;width:840px;background:#fffaf0;border:8px solid #4a2c1a;border-radius:34px;padding:54px 48px 40px;
  box-shadow:0 14px 0 rgba(74,44,26,.9),0 24px 40px rgba(0,0,0,.35)}
.verse .ref{position:absolute;top:-34px;left:40px;background:#ef4b3c;color:#fff;border:6px solid #4a2c1a;border-radius:16px;
  padding:6px 20px;font:900 32px 'Nunito',sans-serif;letter-spacing:.05em}
.verse p{margin:0;font-family:'EB Garamond',serif;font-size:52px;line-height:1.22;color:#4a2c1a}
.verse p span{display:inline-block;margin-right:.22em}.verse p .r{color:#e03b2c;font-weight:700}
.end{white-space:normal;width:900px;text-align:center}
.end .big{font:900 100px/1.02 'Nunito',sans-serif;color:#fff;-webkit-text-stroke:8px #4a2c1a;paint-order:stroke fill;text-shadow:0 10px 0 #4a2c1a}
.end .pill{display:inline-block;margin-top:40px;background:#ffc93c;color:#4a2c1a;border:8px solid #4a2c1a;border-radius:30px;padding:18px 30px;
  font:900 46px/1.15 'Nunito',sans-serif;box-shadow:0 12px 0 rgba(74,44,26,.9)}
@font-face{font-family:'Lilita One';src:url('assets/fonts/LilitaOne.woff2') format('woff2');font-weight:400}
#caption{position:absolute;left:110px;right:170px;top:1320px;text-align:center;font:400 68px/1.12 'Lilita One',sans-serif;letter-spacing:.01em;
  text-transform:uppercase;color:#fff;-webkit-text-stroke:10px #1e1230;paint-order:stroke fill;text-shadow:0 7px 0 #1e1230,0 12px 18px rgba(0,0,0,.35);opacity:0}
#caption span{display:inline-block;transform-origin:50% 70%;margin:0 .04em}
#caption .em.c0{color:#ffd23f}#caption .em.c1{color:#ff6fb5}#caption .em.c2{color:#4fd8ff}#caption .em.c3{color:#8dff6a}
.grain{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:.9;pointer-events:none}
.guide svg{position:static;width:100%;height:100%}
.bubble{white-space:normal;width:560px;text-align:center;background:#fff;border:8px solid #4a2c1a;border-radius:44px;padding:26px 30px 22px;
  box-shadow:0 12px 0 rgba(74,44,26,.9)}
.bubble .q{font:900 56px/1.08 'Nunito',sans-serif;color:#4a2c1a}
.bubble .dots{margin-top:14px;font:900 64px/1 'Nunito',sans-serif;letter-spacing:.3em;color:#ffc93c;-webkit-text-stroke:4px #4a2c1a}
.bubble:after{content:'';position:absolute;left:90px;bottom:-31px;width:44px;height:44px;background:#fff;border-right:8px solid #4a2c1a;
  border-bottom:8px solid #4a2c1a;transform:rotate(45deg)}
.series span{display:inline-block;color:#fff;border:6px solid #4a2c1a;border-radius:999px;padding:8px 24px 10px;font:900 34px 'Nunito',sans-serif;
  letter-spacing:.06em;box-shadow:0 8px 0 rgba(74,44,26,.9)}
.hdr{white-space:normal;width:900px;text-align:center;font:900 40px/1.15 'Nunito',sans-serif;color:#fff;-webkit-text-stroke:6px #2a1a10;
  paint-order:stroke fill;letter-spacing:.02em}.hdr i{font-style:normal;color:#ffd23f;border-bottom:6px solid #ffd23f}
.share{width:470px;height:470px;border-radius:50%;background:#fffaf0;border:8px solid #4a2c1a;box-shadow:0 12px 0 rgba(74,44,26,.9);text-align:center}
.share .t{margin-top:58px;font:900 46px 'Nunito',sans-serif;color:#4a2c1a}
.share .g{display:grid;grid-template-columns:1fr 1fr;gap:18px 30px;width:300px;margin:26px auto 0}
.share .g span{display:block;font:800 26px 'Nunito',sans-serif;color:#4a2c1a}
.share .g b{display:block;width:96px;height:96px;margin:0 auto 4px;border-radius:50%;border:6px solid #4a2c1a;color:#fff;font:900 50px/84px 'Nunito',sans-serif}
.sendbox{white-space:normal;width:820px;text-align:center;background:#fffaf0;border:8px solid #4a2c1a;border-radius:30px;padding:18px 26px 22px;
  box-shadow:0 12px 0 rgba(74,44,26,.9)}.sendbox .a{font:900 70px/1 'Nunito',sans-serif;color:#ef4b3c}.sendbox .b{margin-top:8px;font:900 40px/1.15 'Nunito',sans-serif;color:#4a2c1a}
#caption.story{top:1340px;font:800 56px/1.22 'Montserrat',sans-serif;letter-spacing:0;text-transform:none;-webkit-text-stroke:7px rgba(20,12,24,.92);text-shadow:0 2px 3px rgba(0,0,0,.9),0 0 12px rgba(0,0,0,.55)}#caption.story .hot,#caption.story .said,#caption.story .tbd{color:#fff}#caption.story .tbd{opacity:.6}#caption.story .em.hot,#caption.story .em.said{color:#ffcf7a}#caption.story span{margin:0 .02em}#caption.story.gold .hot,#caption.story.gold .said,#caption.story.gold .tbd{color:#ffcf5a}
.outro{white-space:normal;width:860px;text-align:center;background:rgba(20,12,8,.62);border-radius:44px;padding:54px 30px 58px}.outro .logo{font:900 120px/1 'Nunito',sans-serif;color:#fff;letter-spacing:.01em;text-shadow:0 6px 24px rgba(0,0,0,.45)}.outro .logo b{color:#ffd23f}.outro .line{margin-top:26px;font:800 48px/1.2 'Nunito',sans-serif;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6)}.outro.comment .ic{margin-bottom:18px}.outro.comment .q{font:800 54px/1.25 'Montserrat',sans-serif;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6)}.outro.comment .hint{margin-top:30px;display:inline-block;border:4px solid #ffd23f;color:#ffd23f;border-radius:999px;padding:10px 30px;font:800 32px/1 'Montserrat',sans-serif;letter-spacing:.12em}
.outro .cta{display:inline-block;margin-top:34px;background:#ffd23f;color:#2a1a10;border-radius:999px;padding:18px 40px;font:900 44px/1.1 'Nunito',sans-serif}
#caption .tbd{opacity:.0}
"""


def _mg_html(S):
    """Motion-graphics overlays: #xflash (warm bloom used by `flash` transitions) and, with `motion: {leaks: 0.0-1.0}`,
    two soft light leaks that drift across the frame (screen blend, never fully covers the picture)."""
    m = S.get("motion") or {}
    out = ['<div id="xflash" style="position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none;opacity:0;'
           'background:radial-gradient(circle at 50% 45%,#fffaf0 0%,#ffe2b0 35%,rgba(255,200,140,0) 75%)"></div>']
    if m.get("leaks"):
        for k, (c1, c2) in enumerate([("255,190,120", "255,120,150"), ("150,210,255", "255,230,170")]):
            out.append(f'<div id="leak{k}" style="position:absolute;left:0;top:0;width:900px;height:900px;pointer-events:none;opacity:0;mix-blend-mode:screen;'
                       f'background:radial-gradient(circle,rgba({c1},.55) 0%,rgba({c2},.22) 40%,rgba({c2},0) 70%)"></div>')
    return "".join(out)


def compile_story(spec):
    S, base, out = load(spec)
    W, lips, wav, a, b = words_and_lips(S, base, out)
    # "ask & answer" beats: the guide asks, then a real pause (silence) so the child can answer, then the narrator answers.
    pauses = []
    for ask in S.get("ask", []):
        ta = Cues(W, 1e9)(ask["after"])
        pz = float(ask.get("pause", 2.5))
        for w in W:
            if w["s"] >= ta - 0.01:
                w["s"] = round(w["s"] + pz, 3); w["e"] = round(w["e"] + pz, 3)
        fi = int(round(ta * 30))
        lips = lips[:fi] + [0] * int(round(pz * 30)) + lips[fi:]
        _LOUD[:] = _LOUD[:fi] + [0] * int(round(pz * 30)) + _LOUD[fi:]
        pauses.append((ta, pz, ask))
    outro = S.get("outro")
    tail = max(S.get("tail", 1.5), 3.2 if outro else 2.0)
    dur = round(b - a + tail + sum(p[1] for p in pauses), 2)
    cue = Cues(W, dur)
    cast = {}
    for who, c in S["cast"].items():
        c = {"preset": c} if isinstance(c, str) else dict(c)
        if "prop" in c or "puppet" in c:
            cast[who] = c
            continue
        o = dict(PRESETS[c.pop("preset", who)])
        o.update(c)
        cast[who] = o

    # shot timing
    shots = S["shots"]
    starts = []
    for i, sh in enumerate(shots):
        starts.append(0.0 if i == 0 else cue(sh.get("from", 0), starts[-1]))
    svg, shots_js, ovl, ovl_html, sfx_cues, verse_windows = [], [], [], [], [], []
    pup_defs = {}
    _pp.RASTER = S.get("puppet_raster", True)
    sec = S.get("secondary") or {}
    _pp.CINE = bool(sec.get("sway") or sec.get("blink"))
    # rig v2 (tools/svgkit/rig2.py): on with motion_preset: cinematic; `rig2: false` keeps the old puppet rig exactly
    _pp.RIG2 = bool(S["rig2"] if "rig2" in S else S.get("motion_preset") == "cinematic") and _pp.RASTER
    # vector arms (tools/svgkit/arms3.py): cast `arms: vector` on a rig v2 puppet that has a rig3.json
    import arms3 as _a3
    _pp.ARMS3 = {c["puppet"] for c in S.get("cast", {}).values() if isinstance(c, dict) and c.get("arms") == "vector"
                 and "puppet" in c and _a3.has(_pp.ROOT / c["puppet"])} if _pp.RIG2 else set()
    cam_s = S.get("camera") or {}
    auto_fx, wipe_defs, reel_used = [], [], False
    dof_s = S.get("dof") or None
    if _pp.RASTER:
        _pp.ensure_rasters({c["puppet"] for c in S.get("cast", {}).values() if isinstance(c, dict) and "puppet" in c})
    bake_jobs = []
    (out / "assets/bake").mkdir(parents=True, exist_ok=True)
    for i, sh in enumerate(shots):
        t0, t1 = starts[i], (starts[i + 1] if i + 1 < len(shots) else dur)
        sid = sh.get("id", f"sh{i + 1}")
        mname = sh.get("mood") or SCENE_MOOD.get(sh["scene"], "midday")
        M = get_mood(mname)
        set_mood(mname)
        _scenes.SKY.clear()
        if sh.get("mood"):
            _scenes.SKY.update(top=M["top"], bot=M["bot"])
        # reel lights: scenes mark their lamps/windows (scenes.light) only when asked, so old pages are unchanged
        lights_on = sh.get("lights", None)
        if lights_on is None:
            lights_on = S.get("lights") in (True, "auto") and (S.get("lights") is True or any(k in mname for k in DARK_MOODS))
        _scenes.MARK_LIGHTS = bool(lights_on)
        try:
            layers = list(SCENES[sh["scene"]](sid))
        finally:
            _scenes.MARK_LIGHTS = False
        layer_extra = {}             # per-layer fx (glow / beam `layer=`, scene lights): drawn in the layer that holds the lamp
        if lights_on:
            for li, (lname, ldepth, lbody) in enumerate(layers):
                marks = re.findall(r'<g data-light="([^"]+)"/>', lbody)
                if not marks:
                    continue
                lbody = re.sub(r'<g data-light="[^"]+"/>', "", lbody)
                for mk, spec_ in enumerate(marks):
                    v = spec_.split(",")
                    lx, ly, lr, lc = float(v[0]), float(v[1]), float(v[2]), v[3]
                    lrefl = float(v[4]) if len(v) > 4 and v[4] else None
                    flick = len(v) > 5 and v[5] == "1"
                    gid = f"{sid}-lt{li}x{mk}"
                    layer_extra.setdefault(lname, []).append(glow_svg(gid, lx, ly, lr, lc, lrefl, op=None if flick else 1))
                    if flick:   # a steady light is baked into the layer; a flickering one is driven by FX.glow
                        auto_fx.append({"k": "glow", "id": gid, "t0": round(t0 - 1, 3), "flicker": 1, "ph": round((mk * 1.7 + li) % 6.28, 2)})
                layers[li] = (lname, ldepth, lbody)
        for sc_ in sh.get("scatter") or []:
            # seeded instancing (reel step 1): fuller, deeper backgrounds without new art; baked with the layer
            sc_ = dict(sc_)
            lname = sc_.pop("layer", "mid" if any(l[0] == "mid" for l in layers) else layers[-1][0])
            sc_.setdefault("haze", M["haze"])
            for li, (n_, d_, b_) in enumerate(layers):
                if n_ == lname:
                    layers[li] = (n_, d_, b_ + _scenes.scatter(**sc_))
        cam = sh.get("cam", {})
        z, cx, cy = cam.get("z", [1, 1.06]), cam.get("x", [540, 540]), cam.get("y", [960, 960])
        mm = cam.get("min_move", cam_s.get("min_move", 0))
        if mm and not cam.get("lock"):
            # camera grammar (buzzirat rule 1): every shot moves at least x(1+mm) zoom or 120 px, and long shots keep zooming
            # at min_rate per second (log), up to x1.2 in all; smaller moves are stretched in their own direction (z <= 3)
            z = list(z)
            dur_s = max(.1, (starts[i + 1] if i + 1 < len(shots) else dur) - starts[i])
            need = min(1.2, max(1 + mm, math.exp(float(cam_s.get("min_rate", 0)) * dur_s)))
            travel = math.hypot(cx[1] - cx[0], cy[1] - cy[0]) * (z[0] + z[1]) / 2
            if abs(math.log(max(z[1], .01) / max(z[0], .01))) < math.log(need) - 1e-6 and travel < 120:
                if z[1] >= z[0] or z[0] / need < 1.0:
                    z[1] = round(min(3.0, z[0] * need), 4)
                else:
                    z[1] = round(z[0] / need, 4)
        js_chars, stage_extra, fx = [], [], []
        fx += auto_fx; auto_fx.clear()
        for who, place in (sh.get("chars") or {}).items():
            x, y, s = place[:3]
            flip = place[3] if len(place) > 3 else 1
            pid = f"{sid}-{who}"
            cobj = cast[who]
            if "puppet" in cobj:
                art = _pp.instance(pid, cobj)
                if cobj["puppet"] not in pup_defs:
                    pup_defs[cobj["puppet"]] = _pp.defs(cobj["puppet"])
            else:
                art = PROPS[cobj["prop"]](pid, cobj) if "prop" in cobj else character(pid, cobj)
            stage_extra.append(f'<g filter="url(#boil)">{art}</g>' if S.get("boil") else art)
            js_chars.append({"id": pid, "who": who, "x": x, "y": y, "s": s, "flip": flip, "acts": [],
                             **({"pup": _pp.js(cobj)} if "puppet" in cobj else {})})
        byw = {c["who"]: c for c in js_chars}
        for line in sh.get("do", []):
            who, kind, ca, cb, kv = parse_act(line)
            act = {"k": kind, "t0": cue(ca, t0, t1), "t1": cue(cb, t0, t1)}
            # a held pose ("start"/"end") must already be in place on the cut: pre-roll it so it doesn't ease in
            # on screen (eyes popping shut a frame after a cut was the visible glitch). Moves keep exact times.
            if kind not in ("move", "talk"):
                if ca == "start": act["t0"] -= .8
                if cb == "end": act["t1"] += .8
            act.update(kv)
            if _pp.RIG2 and kind in ("reach", "hold"):
                _rig2_act(act, who, byw, sh, cast)
                if kind == "hold":
                    continue
            byw[who]["acts"].append(act)
        shakes = []
        for line in sh.get("fx", []):
            p = line.split()
            kind, kv = p[0], {}
            pos = [x for x in p[1:] if "=" not in x]
            for x in p[1:]:
                if "=" in x:
                    k, v = x.split("=", 1)
                    kv[k] = float(v) if re.match(r"^-?\d+(\.\d+)?$", v) else v
            fid = f"{sid}-fx{len(fx)}"
            if kind == "shake":
                shakes.append({"t": cue(pos[0], t0, t1), "a": kv.get("a", 14), "d": kv.get("d", .35)})
                continue
            f = {"k": kind, "id": fid, "t0": cue(pos[0], t0, t1)}
            if len(pos) > 1:
                f["t1"] = cue(pos[1], t0, t1)
            f.update(kv)
            if kind == "stone":
                stage_extra.append(f'<circle id="{fid}" r="{kv.get("r", 12)}" fill="#aab0b8" stroke="#4a2c1a" stroke-width="5" display="none"/>')   # optional r= (default 12)
            elif kind == "burst":
                stage_extra.append(f'<g id="{fid}" display="none"><path d="M0,-90 L16,-34 66,-60 40,-14 90,0 40,14 66,60 16,34 0,90 -16,34 -66,60 -40,14 -90,0 -40,-14 -66,-60 -16,-34Z" fill="#fff6e5" stroke="#4a2c1a" stroke-width="7"/></g>')
            elif kind == "dust":
                stage_extra += [f'<ellipse id="{fid}{j}" rx="90" ry="40" fill="#f6dca8" opacity="0"/>' for j in range(6)]
                f.setdefault("spread", 90)
            elif kind == "wind":
                n = int(kv.get("n", 14)); f["n"] = n
                stage_extra += [f'<rect id="{fid}w{j}" x="0" y="-3" width="{160 + (j * 61) % 220}" height="{4 + j % 3}" rx="3" fill="#ffffff" opacity="0"/>' for j in range(n)]
            elif kind == "spray":
                f.setdefault("x", 540); f.setdefault("y", 1600)
                stage_extra += [f'<circle id="{fid}s{j}" r="{7 + (j * 5) % 9}" fill="#e8fbff" stroke="#1e3a5a" stroke-width="3" opacity="0"/>' for j in range(12)]
            elif kind == "ripples":
                f.setdefault("x", 540); f.setdefault("y", 1650)
                stage_extra += [f'<ellipse id="{fid}r{j}" rx="260" ry="260" fill="none" stroke="#ffffff" stroke-width="9" opacity="0"/>' for j in range(3)]
            elif kind == "sweep":
                stage_extra.append(f'<g id="{fid}" opacity="0" style="mix-blend-mode:screen"><rect x="-200" y="-800" width="240" height="3600" fill="#fff6d0"/>'
                                   f'<rect x="80" y="-800" width="70" height="3600" fill="#ffffff" opacity=".7"/></g>')
            elif kind == "bloom":
                f.setdefault("x", 540); f.setdefault("y", 900); r0 = float(kv.get("r", 380))
                stage_extra.append(f'<g id="{fid}" opacity="0" style="mix-blend-mode:screen">' + "".join(
                    f'<circle r="{r0 * k:.0f}" fill="{kv.get("color", "#fff1b8")}" opacity="{a}"/>' for k, a in ((1, .12), (.7, .18), (.45, .28), (.22, .5))) + '</g>')
            elif kind == "sparkle":
                stage_extra.append(f'<g id="{fid}" display="none"><path d="M0,-40 C5,-8 8,-5 40,0 C8,5 5,8 0,40 C-5,8 -8,5 -40,0 C-8,-5 -5,-8 0,-40Z" fill="#fff8c8" stroke="#4a2c1a" stroke-width="4"/></g>')
            elif kind == "rays":
                f["id"] = f"{sid}-rays"
            elif kind == "motes":
                n = int(kv.get("n", 14)); f["n"] = n; f.setdefault("x", 540); f.setdefault("y", 1100)
                col = kv.get("color", "#fff3b0")
                stage_extra += [f'<circle id="{fid}m{j}" r="{5 + (j * 7) % 9}" fill="{col}" opacity="0"/>' for j in range(n)]
            elif kind == "rain":
                # one 180x480 tile of the same drop grid, repeated as a pattern (340 separate strokes were ~25 ms a frame)
                tile = "".join(f'<path d="M{x + 200 + dx},{y + 600 + dy} l-14,44" stroke="#cfe8ff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
                               for x in range(-200, -20, 60) for y in range(-600, -120, 160) if (x // 60 + y // 160) % 3
                               for dx in (-180, 0, 180) for dy in (-480, 0, 480))
                stage_extra.append(f'<g id="{fid}" opacity="0"><defs><pattern id="{fid}-pat" patternUnits="userSpaceOnUse" x="-200" y="-600" width="180" height="480">{tile}</pattern></defs>'
                                   f'<rect x="-200" y="-600" width="1600" height="3050" fill="url(#{fid}-pat)"/></g>')
            elif kind == "waves":
                col = kv.get("color", "#2f6fa3")
                crest = " ".join("q60,-24 120,0 q60,24 120,0" for _ in range(12))
                stage_extra += [f'<g id="{fid}w{j}"><path d="M-900,0 {crest} L2100,900 L-900,900 Z" fill="{col if j else _shade(col)}" stroke="#202238" stroke-width="6"/>'
                                f'<path d="M-800,40 q30,-12 60,0 M-500,70 q30,-12 60,0 M-200,40 q30,-12 60,0 M100,70 q30,-12 60,0 M400,40 q30,-12 60,0 M700,70 q30,-12 60,0 M1000,40 q30,-12 60,0 M1300,70 q30,-12 60,0" '
                                f'fill="none" stroke="#cfe8ff" stroke-width="7" stroke-linecap="round" opacity=".8"/></g>' for j in range(2)]
            elif kind == "rainbow":
                r0 = float(kv.get("r", 520))
                arcs = "".join(f'<path d="M{-r0 + k * 22},0 A{r0 - k * 22},{r0 - k * 22} 0 0 1 {r0 - k * 22},0" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" '
                               f'fill="none" stroke="{c}" stroke-width="24" stroke-linecap="round"/>'
                               for k, c in enumerate(("#ff5b5b", "#ff9f40", "#ffd84d", "#5fd068", "#4aa8ff", "#9b6fe8")))
                stage_extra.insert(0, f'<g id="{fid}" opacity="0" transform="translate({kv.get("x", 540)},{kv.get("y", 1200)})">{arcs}</g>')
            elif kind == "twinkle":
                f["target"] = f"{sid}-{kv['target']}-up"
            elif kind == "door" or kind == "build":
                f["target"] = f"{sid}-{kv['target']}" + ("-door" if kind == "door" else "")
            elif kind in ("glow", "beam"):
                # reel look: a lamp/window/halo that glows (opt. refl=<y> streak, flicker=1), or a swaying light shaft
                if pos[0] == "start":
                    f["t0"] = round(f["t0"] - .8, 3)    # already lit on the cut, like a held pose
                f["ph"] = round((len(fx) * 1.37 + i * .61) % 6.28, 2)
                where = str(kv.get("layer", "stage"))
                if kind == "glow":
                    f.setdefault("x", 540); f.setdefault("y", 900)
                    el = glow_svg(fid, float(f["x"]), float(f["y"]), kv.get("r", 90), kv.get("color", "#ffd77a"), kv.get("refl"), float(kv.get("core", 1)), rl=kv.get("rl", 1.8))
                else:
                    f.setdefault("x", 540); f.setdefault("y", -80)
                    f["len"] = float(kv.get("len", 1900)); f["w0"] = float(kv.get("w0", 140)); f["w1"] = float(kv.get("w1", 620))
                    f["motes"] = int(kv.get("motes", 0)); f["angle"] = float(kv.get("angle", 0))
                    el = beam_svg(fid, f)
                if where in ("stage", layers[-1][0]):
                    stage_extra.insert(0, el)          # behind the characters, over the scene art
                elif where == "front":
                    stage_extra.append(el)
                else:
                    layer_extra.setdefault(where, []).append(el)
            elif kind == "fire":
                stage_extra += [f'<path id="{fid}f{j}" d="M0,0 C-60,-10 -70,-90 -20,-150 C-20,-100 10,-110 0,-190 C60,-130 80,-40 50,-10 C40,0 20,4 0,0 Z" '
                                f'fill="{c}" stroke="#4a2c1a" stroke-width="{6 - j * 2}"/>' for j, c in enumerate(("#ff7a2f", "#ffb43c", "#fff0a0"))]
            fx.append(f)
        lay_svg, lay_js, dof_defs = [], [], []
        # depth of field (opt-in `dof: {focus, strength}` story default, per shot `dof: {focus, strength, rack: [d0, d1], at: [cue, cue]}`
        # or `dof: false`): layers blur by their distance from the focus depth (stage = 1.0)
        shot_dof, sdof = None, sh.get("dof")
        if sdof is not False and (dof_s or sdof):
            dd = {**(dof_s or {}), **(sdof or {})}
            f0 = f1 = float(dd.get("focus", 1.0))
            r0 = r1 = t0
            if dd.get("rack"):
                f0, f1 = float(dd["rack"][0]), float(dd["rack"][1])
                at = dd.get("at", ["start+0.3", "start+1.3"])
                r0, r1 = cue(at[0], t0, t1), cue(at[1], t0, t1)
            if float(dd.get("strength", 1.0)) > 0:
                shot_dof = {"k": round(4.5 * float(dd.get("strength", 1.0)), 3), "f0": f0, "f1": f1, "r0": r0, "r1": r1}
        haze = (f'<linearGradient id="{sid}-haze" x1="0" x2="0" y1="600" y2="1500" gradientUnits="userSpaceOnUse">'
                f'<stop offset="0" stop-color="{M["haze"]}" stop-opacity="0"/><stop offset=".55" stop-color="{M["haze"]}" stop-opacity=".85"/>'
                f'<stop offset="1" stop-color="{M["haze"]}" stop-opacity=".4"/></linearGradient>')
        zmin = min(z)
        shake = max([x["a"] for x in shakes], default=0)
        for name, depth, body in layers:
            lid = f"{sid}-L{name}"
            extra = "".join(stage_extra) if name == layers[-1][0] else ""
            if layer_extra.get(name):
                extra = "".join(layer_extra[name]) + extra    # lights/beams of this layer sit under its characters
            mist = (f'<rect x="-600" y="-600" width="2280" height="3120" fill="url(#{sid}-haze)" opacity="{(1 - depth) * .75:.2f}"/>'
                    if depth < 1 else "")      # atmospheric perspective: far layers fade toward the sky (replaces live blur)
            art = body + mist
            if S.get("bake", False) and '-rays"' not in art:
                # visible part of this layer over the whole shot (camera path + zoom + shake), then draw it once as an image
                zz = 1 + (zmin - 1) * depth
                hw, hh = 540 / zz + 30 + shake, 960 / zz + 30 + shake
                xs = [540 * (1 - depth) + c * depth for c in cx]
                ys = [960 * (1 - depth) + c * depth for c in cy]
                bx, by = min(xs) - hw, min(ys) - hh
                bw, bh = max(xs) + hw - bx, max(ys) + hh - by
                opaque = name == "far"
                key = __import__("hashlib").sha1(f"{art}{bx:.0f}{by:.0f}{bw:.0f}{bh:.0f}{haze}".encode()).hexdigest()[:12]
                fn = f"assets/bake/{sid}-{name}-{key}.{'jpg' if opaque else 'png'}"
                defs = "".join(re.findall(r"<defs>.*?</defs>", art, flags=re.S))
                if not (out / fn).exists():
                    bake_jobs.append({"svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx:.0f} {by:.0f} {bw:.0f} {bh:.0f}" width="{bw:.0f}" height="{bh:.0f}">'
                                             f'<defs>{haze}</defs>{art}</svg>', "out": str(out / fn), "w": round(bw), "h": round(bh),
                                      "scale": 1.5 if depth >= 1 else 1.25, "jpeg": opaque})
                art = f'{defs}<image href="{fn}" x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" preserveAspectRatio="none"/>'
            lay_svg.append(f'<g id="{lid}">{art}{extra}</g>')
            lay_js.append({"id": lid, "d": depth})
            if shot_dof:
                dof_defs.append(f'<filter id="{lid}-dof" x="-10%" y="-10%" width="120%" height="120%">'
                                f'<feGaussianBlur id="{lid}-dofb" stdDeviation="0"/></filter>')
        g_op = round(M["g"] * .6, 3) if lights_on and M["g"] > 0 else M["g"]   # reel lights: the lit scene's grade is 40% lighter
        grade = (f'<rect x="0" y="0" width="1080" height="1920" fill="{M["grade"]}" opacity="{g_op}" style="mix-blend-mode:multiply" pointer-events="none"/>'
                 if M["g"] > 0 else "")
        mbd = (f'<filter id="{sid}-mb" x="-15%" y="-5%" width="130%" height="110%"><feGaussianBlur id="{sid}-mbb" stdDeviation="0 0"/></filter>'
               if S.get("whip_blur") and (sh.get("cut") == "whip" or (i + 1 < len(shots) and shots[i + 1].get("cut") == "whip")) else "")
        svg.append(f'<g id="{sid}" display="none"><defs>{haze}{"".join(dof_defs)}{mbd}</defs>{"".join(lay_svg)}{grade}'
                   f'<rect x="0" y="0" width="1080" height="1920" fill="url(#{sid}-vig)" pointer-events="none"/></g>')
        # transitions (one API): per-shot `cut: dissolve | dip | push | flash | whip | hard`, story default `transition: {type, d, ease}`.
        #   length: per-shot `xf` (alias `dissolve`), else transition.d, else the engine default (0.25 s); whip is a fixed 0.32 s push-off;
        #   flash with no length is x21's hard cut under a white bloom, with a length x26's warm-bloom dissolve.
        tr = S.get("transition") or {}
        xt = sh.get("cut") or tr.get("type") or "dissolve"
        if xt not in ("dissolve", "dip", "push", "flash", "whip", "hard", "wipe"):
            xt = "dissolve"                     # older YAMLs say `fade` / `soft`: those always rendered as the default dissolve
        if xt == "wipe" and i == 0:
            xt = "hard"
        shots_js.append({"id": sid, "idx": i, "t0": t0, "t1": t1, "hard": xt == "hard", "tr": xt, "cam": {"z0": z[0], "z1": z[1], "x0": cx[0], "x1": cx[1], "y0": cy[0], "y1": cy[1]},
                         "layers": lay_js, "chars": js_chars, "fx": fx, "shakes": shakes})
        if shot_dof:
            shots_js[-1]["dof"] = shot_dof
        if mbd:
            shots_js[-1]["mb"] = True
        if "handheld" in cam:
            shots_js[-1]["hand"] = float(cam["handheld"])
        xf = sh.get("xf", sh.get("dissolve"))
        if xf is not None:
            shots_js[-1]["xf"] = float(xf)
        elif xt == "flash" and "d" not in tr:
            shots_js[-1]["xf"] = 0.0
        if xt == "dip":
            shots_js[-1]["dip"] = True          # dip through the stage colour instead of a cross-dissolve
        if xt == "wipe":
            # light-seam wipe (reel): the new shot is uncovered behind a glowing vertical line; no frame blends two shots.
            # `xf` seconds (default 0.5) before the shot's start; `wipe_dir: -1` sweeps right to left
            shots_js[-1]["xf"] = float(xf) if xf is not None else .5
            shots_js[-1]["wdir"] = -1 if str(sh.get("wipe_dir", 1)) in ("-1", "rl", "left") else 1
            wipe_defs.append(f'<clipPath id="{sid}-wc"><rect id="{sid}-wcr" x="0" y="0" width="1080" height="1920"/></clipPath>')
        if xt == "wipe" or any(f_["k"] in ("glow", "beam") for f_ in fx):
            reel_used = True
        for kind, at, *rest in [x.split() for x in sh.get("sfx", [])]:
            sfx_cues.append((kind, cue(at, t0, t1), float(rest[0]) if rest else 0.0))
        # overlays
        for st in (sh.get("stickers", []) if S.get("stickers", True) else []):
            m = re.match(r'^"([^"]+)"\s+(\S+)\s+(\S+)(.*)$', st)
            text, ca, cb, rest = m.groups()
            if S.get("keep_stickers") is not None and text not in S["keep_stickers"]:
                continue   # only the few words that carry the story stay on screen
            kv = dict(x.split("=", 1) for x in rest.split())
            oid = f"ov{len(ovl)}"
            ot0, ot1 = cue(ca, t0, t1), cue(cb, t0, t1)
            size = int(kv.get("size", 76))
            ovl.append({"id": oid, "t0": ot0, "t1": ot1, "rot": float(kv.get("rot", -3))})
            ovl_html.append(f'<div id="{oid}" class="ov stk {kv.get("style", "cream")}" style="left:{kv.get("x", 540)}px;top:{kv.get("y", 1150)}px;font-size:{size}px"><span>{html.escape(text)}</span></div>')
            sfx_cues.append(("pop", ot0, -7.0))
        if sh.get("label"):
            oid = f"ov{len(ovl)}"
            ovl.append({"id": oid, "t0": t0 + .2, "t1": t1 - .1, "rot": 0})
            ovl_html.append(f'<div id="{oid}" class="ov label" style="left:540px;top:300px"><span>{html.escape(sh["label"])}</span></div>')
        if sh.get("verse"):
            v = sh["verse"]
            full = json.loads(subprocess.run(["python3", str(VERSE), v["ref"], "--json"], capture_output=True, text=True).stdout)[0]
            text = v.get("text", full["text"])
            assert text in full["text"], f"verse text must be quoted exactly from {v['ref']}"
            toks = text.split()
            vt0, vt1 = cue(v["from"], t0, t1), cue(v.get("to", "end"), t0, t1)
            first = next(k for k, w in enumerate(W) if w["s"] >= vt0 - 0.05 and norm(w["w"]) == norm(toks[0]))
            times = [W[first + k]["s"] for k in range(len(toks))]
            red = set(v.get("red", []))
            oid = f"ov{len(ovl)}"
            ovl.append({"id": oid, "t0": vt0 - 0.4, "t1": vt1, "rot": 0, "words": times})
            spans = "".join(f'<span id="{oid}-w{k}" class="{"r" if norm(tk) in red else ""}">{"“" if k == 0 else ""}{html.escape(tk)}{"”" if k == len(toks) - 1 else ""}</span>'
                            for k, tk in enumerate(toks))
            ovl_html.append(f'<div id="{oid}" class="ov verse" style="left:{v.get("x", 520)}px;top:{v.get("y", 1240)}px">'
                            f'<div class="ref">{html.escape(full["ref"].upper())} · KJV</div><p>{spans}</p></div>')
            verse_windows.append((vt0 - 0.4, vt1))
        if sh.get("end"):
            e = sh["end"]
            oid = f"ov{len(ovl)}"
            ovl.append({"id": oid, "t0": cue(e.get("from", "start"), t0, t1), "t1": dur + 1, "rot": 0})
            verse_windows.append((cue(e.get("from", "start"), t0, t1) - 0.3, dur + 1))   # no captions under the end card
            ovl_html.append(f'<div id="{oid}" class="ov end" style="left:540px;top:{e.get("y", 900)}px"><div class="big">{html.escape(e["big"])}</div>'
                            f'<div class="pill">{html.escape(e["pill"])}</div></div>')

    if _pp.RASTER:
        _pp.copy_rasters(out)
    if bake_jobs:
        jf = out / "assets/bake/jobs.json"
        jf.write_text(json.dumps(bake_jobs))
        r = subprocess.run(["node", str(KIT / "bake.js"), str(jf)], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("bake failed: " + r.stderr[-400:])
    # the guide (Pip): ask & answer beats plus any extra appearances; drawn in its own overlay above every shot
    guide = []
    set_mood("midday")

    def add_guide(g0, g1, x, y, s_, acts, extra_html=""):
        n = len(guide)
        gid = f"guide{n}"
        oid = f"ov{len(ovl)}"
        ovl.append({"id": oid, "t0": g0, "t1": g1, "rot": 0})
        ovl_html.append(f'<div id="{oid}" class="ov guide" style="left:{x}px;top:{y}px;width:{360 * s_:.0f}px;height:{440 * s_:.0f}px">'
                        f'<svg viewBox="-180 -420 360 440" width="360" height="440">{PROPS["pip"](gid, {})}</svg></div>{extra_html}')
        guide.append({"id": gid, "n": n, "x": 0, "y": 0, "s": 1, "flip": 1, "t0": g0, "t1": g1, "acts": acts})
        sfx_cues.append(("pop", g0, -6.0))
    for ta, pz, ask in pauses:
        g0 = cue(ask.get("from", ta - 2.2)) - 0.15
        g1 = round(ta + pz + float(ask.get("hold", 1.4)), 3)
        acts = [{"k": "talk", "t0": g0 + .15, "t1": ta}, {"k": "look", "t0": ta, "t1": ta + pz, "x": 6, "y": -9},
                {"k": "lean", "t0": ta, "t1": ta + pz, "deg": -5}, {"k": "hop", "t0": ta + pz - .25, "t1": ta + pz + .35},
                {"k": "happy", "t0": ta + pz - .25, "t1": g1}, {"k": "point", "t0": ta + pz, "t1": g1, "arm": "B"}]
        boid = f"ov{len(ovl) + 1}"
        dots = [round(ta + pz * (k + 1) / 4, 3) for k in range(3)]
        bubble = (f'<div id="{boid}" class="ov bubble" style="left:{ask.get("bx", 600)}px;top:{ask.get("by", 1010)}px">'
                  f'<div class="q">{html.escape(ask["q"])}</div><div class="dots">' + "".join(f'<span id="{boid}-w{k}">●</span>' for k in range(3)) + '</div></div>')
        add_guide(g0, g1, ask.get("x", 210), ask.get("y", 1330), ask.get("s", 1.0), acts, bubble)
        ovl.append({"id": boid, "t0": g0 + .25, "t1": ta + pz + .2, "rot": -2, "words": dots})
        sfx_cues += [("click", d, -8.0) for d in dots] + [("syn_sparkle", ta + pz - .1, -8.0)]
        verse_windows.append((ta, ta + pz))
    for gd in S.get("guide", []):
        g0, g1 = cue(gd["from"]), cue(gd.get("to", "end"))
        acts = []
        for line in gd.get("do", []):
            _, kind, ca, cb, kv = parse_act("pip " + line)
            acts.append({"k": kind, "t0": cue(ca, g0, g1), "t1": cue(cb, g0, g1), **kv})
        add_guide(g0, g1, gd.get("x", 210), gd.get("y", 1330), gd.get("s", 1.0), acts)

    outro_t0 = dur + 1
    if outro:
        last = max(w["e"] for w in W)
        outro_t0 = round(last + .35, 2)
        oid = f"ov{len(ovl)}"
        ovl.append({"id": oid, "t0": round(last + .35, 2), "t1": dur + 1, "rot": 0})
        if outro.get("comment"):   # trust-first ending: a question for the comments, no logo, no link
            bub = ('<svg viewBox="0 0 120 100" width="110" height="92"><path d="M14,8 H106 Q116,8 116,18 V62 Q116,72 106,72 H50 L28,92 L32,72 H14 '
                   'Q4,72 4,62 V18 Q4,8 14,8 Z" fill="#ffd23f" stroke="#2a1a10" stroke-width="6" stroke-linejoin="round"/>'
                   '<circle cx="36" cy="40" r="7" fill="#2a1a10"/><circle cx="60" cy="40" r="7" fill="#2a1a10"/><circle cx="84" cy="40" r="7" fill="#2a1a10"/></svg>')
            ovl_html.append(f'<div id="{oid}" class="ov outro comment" style="left:540px;top:{outro.get("y", 560)}px"><div class="ic">{bub}</div>'
                            f'<div class="q">{html.escape(outro["comment"])}</div><div class="hint">COMMENT BELOW</div></div>')
        else:
            ovl_html.append(f'<div id="{oid}" class="ov outro" style="left:540px;top:{outro.get("y", 760)}px"><div class="logo">Bibl<b>y</b>n</div>'
                            f'<div class="line">{html.escape(outro.get("line", ""))}</div><div class="cta">{html.escape(outro.get("cta", "biblyn.com"))}</div></div>')
        sfx_cues.append(("syn_sparkle", last + .35, -16.0))
    # Ezra-style header: the episode's question stays small at the top the whole time (the *starred* word is underlined)
    if S.get("header"):
        oid = f"ov{len(ovl)}"
        ovl.append({"id": oid, "t0": 0.15, "t1": dur + 1, "rot": 0})
        h = html.escape(S["header"])
        h = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", h)
        ovl_html.append(f'<div id="{oid}" class="ov hdr" style="left:540px;top:250px">{h}</div>')
    # Ezra-style ending: someone picks up a phone, a "Send to..." bubble pops with contacts, then the send line
    if S.get("share"):
        sh_ = S["share"]
        st0 = cue(sh_["from"])
        oid = f"ov{len(ovl)}"
        people = sh_.get("people", [("G", "Grandma", "#ef4b3c"), ("D", "Dad", "#3fa7f0"), ("S", "Sam", "#43c46b"), ("M", "Mia", "#9b6fd0")])
        pops = [round(st0 + .35 + k * .22, 3) for k in range(len(people))]
        ovl.append({"id": oid, "t0": st0, "t1": outro_t0, "rot": 0, "words": pops})
        ovl_html.append(f'<div id="{oid}" class="ov share" style="left:{sh_.get("x", 540)}px;top:{sh_.get("y", 600)}px"><div class="t">Send to...</div><div class="g">'
                        + "".join(f'<span id="{oid}-w{k}"><b style="background:{c}">{i}</b>{html.escape(n)}</span>' for k, (i, n, c) in enumerate(people))
                        + '</div></div>')
        sfx_cues += [("pop", st0, -6.0)] + [("click", t_, -10.0) for t_ in pops]
        if sh_.get("who"):
            bid = f"ov{len(ovl)}"
            bt0 = cue(sh_.get("box", "@send")) if sh_.get("box", "@send") else st0 + 1
            ovl.append({"id": bid, "t0": bt0, "t1": outro_t0, "rot": -2})
            ovl_html.append(f'<div id="{bid}" class="ov sendbox" style="left:540px;top:{min(sh_.get("box_y", 520), 1000)}px"><div class="a">SEND THIS</div>'
                            f'<div class="b">{html.escape(sh_["who"])}</div></div>')
            sfx_cues.append(("syn_sparkle", bt0, -8.0))

    # series badge + opening sting (each series slot has its own colour)
    ser = S.get("series")
    if ser:
        name, col = SERIES[ser]
        oid = f"ov{len(ovl)}"
        ovl.append({"id": oid, "t0": 0.05, "t1": 3.2, "rot": -3})
        ovl_html.append(f'<div id="{oid}" class="ov series" style="left:540px;top:350px"><span style="background:{col}">{name}</span></div>')
        sfx_cues.append(("syn_sparkle", 0.05, -7.0))

    # a verse revealed word by word on screen replaces the captions for that stretch (no double text)
    for c_ in S.get("callouts", []):
        if c_.get("fx") == "words":
            verse_windows.append((cue(c_["from"]) - .1, cue(c_.get("to", c_["from"])) + .1))
    # captions: short phrases, spoken word highlighted, hidden while the verse card is up
    caps = []
    if S.get("captions", True):
        cur = []
        for k, w in enumerate(W):
            if any(v0 <= w["s"] <= v1 for v0, v1 in verse_windows):
                continue
            cur.append(w)
            gap = W[k + 1]["s"] - w["e"] if k + 1 < len(W) else 9
            mx = S.get("caption_words", 7 if S.get("caption_style") == "story" else 3)   # optional: words per caption phrase
            end = r"[.?!\u1362\u1367]$" if S.get("caption_style") == "story" and len(cur) < 4 else r"[.,?!;:\u1362-\u1367]$"   # + Ethiopic marks
            if len(cur) >= mx or re.search(end, w["w"]) or gap > .35:
                caps.append({"t0": cur[0]["s"] - .05, "emph": True, **({"g": 1} if cur[0].get("who") in S.get("gold_speakers", []) else {}), "t1": min(w["e"] + .35, (W[k + 1]["s"] - .02) if k + 1 < len(W) else w["e"] + .5),
                             "w": [{"w": html.escape(x["w"].strip(",.;:")), "s": x["s"], "e": x["e"]} for x in cur]})
                cur = []

    # key words: the story's own list, strong words, and (kids) the boldest word of most phrases; colours cycle
    STRONG = {"jesus", "god", "lord", "love", "loves", "heaven", "king", "rest", "alone", "never", "always", "heavy", "light", "hope",
              "free", "forgiven", "afraid", "fear", "brave", "joy", "peace", "pray", "prayed", "faith", "home", "everything", "nobody",
              "you", "gift", "star", "baby", "born", "no", "room", "angel", "giant", "rainbow", "ark", "temple"}
    style = S.get("caption_style", "kids")
    mine = {x.lower() for x in S.get("emph", [])}
    ci = 0
    for k, c in enumerate(caps):
        c.pop("emph", None)
        clean = [re.sub(r"[^a-z'\u1200-\u135f\u1380-\u139f]", "", x["w"].lower()) for x in c["w"]]   # Latin + Ethiopic letters
        pick = [i for i, x in enumerate(clean) if x in mine or (style != "story" and x in STRONG) or (style == "story" and x in STRONG - {"you", "no"})]
        if not pick and style != "story" and k % 2 == 0:
            long = max(range(len(clean)), key=lambda i: len(clean[i]))
            pick = [long] if len(clean[long]) >= 5 else []
        for i, x in enumerate(c["w"]):
            x["c"] = -1
        for i in pick[:1 if style == "story" else 2]:
            c["w"][i]["c"] = ci % 4; ci += 1
    story = {"mg": S.get("motion") or {}, "dur": dur, "shots": shots_js, "lips": lips, "caps": caps, "ovl": ovl, "guide": guide,
             "twos": S.get("twos", False), "flashA": S.get("flash_alpha", .85)}
    # opt-in motion upgrades (video-studio/research/cinetic_study.md); absent keys keep the old engine behaviour exactly
    #   transition: {type: dissolve, d: 0.6, ease: smooth}   default cut, dissolve length (default 0.25 s) and curve (lin | smooth | io | step)
    #   camera: {ease: carry, live: 4, log_zoom: true}   camera never parks at a shot's ends and keeps moving
    #                                                    through dissolves; live = px of slow idle drift; zoom in log space
    if S.get("transition"):
        # curve: lin by default; a block that names a `type` (x26 style) defaults to smoothstep, as x26 rendered it
        story["xf"] = {"d": float(S["transition"].get("d", .25)),
                       "ease": S["transition"].get("ease", "step" if "type" in S["transition"] else "lin")}
    if S.get("camera"):
        story["cam"] = {"ease": S["camera"].get("ease", "io"), "live": float(S["camera"].get("live", 0)),
                        "log": bool(S["camera"].get("log_zoom", S["camera"].get("ease") == "carry"))}
        hh = float(S["camera"].get("handheld", 0) or 0)
        if hh > 0 or any("hand" in x for x in shots_js):
            # handheld: std of px / roll (deg) / zoom breath at intensity 1, base frequency (Hz), close-up damping, overscan
            story["cam"]["hand"] = {"a": hh, "px": 28.0, "rot": .25, "zb": .007, "f": .72, "cu": float(S["camera"].get("handheld_cu", .7)),
                                    "cu_z": 1.7, "seed": float(S["camera"].get("seed", 1)), "os": round(1 + .025 * max(hh, .6), 4)}
    #   secondary: {breath, blink, sway, nod}   cinematic character life (breathing, eyelid blinks, hem/beard sway, talk nods)
    sec = S.get("secondary") or {}
    if any(sec.get(k) for k in ("breath", "blink", "sway", "nod")):
        story["cine"] = {"breath": float(sec.get("breath", 1) or 1), "blink": bool(sec.get("blink")), "sway": float(sec.get("sway", 0) or 0),
                         "nod": float(sec.get("nod", 0) or 0)}
        if story["cine"]["nod"]:
            # speech stress for head nods: a 0.27 s centred average of the loudness above its 1 s centred average, smoothed
            # again (0.2 s), so the head moves on stressed words, not on every syllable (0-9 per 1/30 s)
            L = [v / 9 for v in _LOUD[:len(lips)]]

            def box(x, r):
                out, n = [], len(x)
                for i in range(n):
                    a_, b_ = max(0, i - r), min(n, i + r + 1)
                    out.append(sum(x[a_:b_]) / (b_ - a_))
                return out
            st_ = box([max(0.0, f_ - s_) for f_, s_ in zip(box(L, 4), box(L, 15))], 3)
            story["loud"] = [min(9, int(round(v * 18))) for v in st_]
    engine = (KIT / "engine.js").read_text()
    # rig v2 hooks live in engine.js between /*<r2>*/ markers: kept (plus rig2.js) only when rig v2 is on, so the pages
    # of every other story stay byte-identical
    if _pp.RIG2:
        engine += "\n" + (KIT / "rig2.js").read_text()
        # vector arms hooks (rig2.js /*<r3>*/ markers) and arms3.js: only when a cast member uses them
        if _pp.ARMS3:
            engine += "\n" + (KIT / "arms3.js").read_text()
        else:
            engine = re.sub(r"/\*<r3>\*/.*?/\*</r3>\*/\n?", "", engine, flags=re.S)
    else:
        engine = re.sub(r"/\*<r2>\*/.*?/\*</r2>\*/\n?", "", engine, flags=re.S)
    x_html, x_data = _xp.build(S, cue) if S.get("callouts") else ("", [])
    x_js = (f"const XC = {json.dumps(x_data, separators=(',', ':'))};" + _xp.JS) if x_data else "function renderX(t) {}"
    # reel look (glow, beam, wipe; strike/step/typed keyword callouts): extra script only when used, so the pages of
    # stories without them stay byte-identical
    post_calls, reel_svg = [], ""
    if reel_used:
        engine += "\n" + (KIT / "reel.js").read_text()
        post_calls.append("reelPost(t);")
        if wipe_defs:
            reel_svg = ("<defs>" + "".join(wipe_defs) + "</defs>"
                        '<g id="tseam" opacity="0" pointer-events="none"><defs><linearGradient id="tseam-g" x1="-70" x2="70" y1="0" y2="0" gradientUnits="userSpaceOnUse">'
                        '<stop offset="0" stop-color="#fff3d6" stop-opacity="0"/><stop offset=".5" stop-color="#fff8e8" stop-opacity=".7"/>'
                        '<stop offset="1" stop-color="#fff3d6" stop-opacity="0"/></linearGradient></defs>'
                        '<rect x="-70" y="-20" width="140" height="1960" fill="url(#tseam-g)"/><rect x="-3.5" y="-20" width="7" height="1960" fill="#ffffff"/></g>')
    if any(d_.get("fx") in _xp.REEL_FX for d_ in x_data):
        x_js += _xp.REEL_JS
        post_calls.append("renderX2(t);")
    render_all = f"function renderAll(t) {{ _render0(t); renderX(t); {' '.join(post_calls)} }}" if post_calls else "function renderAll(t) { _render0(t); renderX(t); }"
    comp = f"""<template>
  <style>{CSS}{_xp.CSS if x_data else ""}{_xp.REEL_CSS if any(d_.get("fx") in _xp.REEL_FX or d_.get("reel") for d_ in x_data) else ""}</style>
  <div id="root" data-composition-id="story" data-width="1080" data-height="1920">
    <svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><filter id="smear" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter>
      <filter id="boil" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence id="boil-turb" type="fractalNoise" baseFrequency="0.035" numOctaves="1" seed="1"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter></defs>{"<defs>" + "".join(pup_defs.values()) + "</defs>" if pup_defs else ""}{"".join(svg)}<rect id="tflash" x="0" y="0" width="1080" height="1920" fill="#fffdf2" opacity="0" pointer-events="none"/>{reel_svg}</svg>
    {_mg_html(S)}{"".join(ovl_html)}{x_html}
    <div id="caption" class="{S.get('caption_style', 'kids')}" data-k=""></div>
  </div>
  <script>
    const STORY = {json.dumps(story, separators=(",", ":"))};
    {engine}
    {x_js}
    const _render0 = render;
    {render_all}
    const PX = {{ t: 0 }};
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo(PX, {{ t: 0 }}, {{ t: {dur}, duration: {dur}, ease: "none", onUpdate: () => renderAll(PX.t) }}, 0);
    renderAll(0);
    window.__timelines["story"] = tl;
  </script>
</template>
"""
    (out / "compositions/story.html").write_text(comp)

    # audio: narration + music bed + effects, measured to -14 LUFS
    mus = S.get("music")
    if mus and mus.get("style") and not mus.get("synth"):
        # a music style picks its own arc (opening, turn, lift, ending) so stories don't all share one bed
        arc = MUSIC_STYLES[mus["style"]]
        mus["synth"] = [f"{round(dur * f, 2)} {m} {e}" for f, m, e in arc]
    if mus and mus.get("synth"):
        score = out / "assets/score.wav"
        items = []
        for it in mus["synth"]:
            at, mood, *en = it.split()
            items.append(f"{cue(at)}:{mood}:{en[0] if en else 1.0}")
        sk = _key("synth", KIT / "synth.py", dur, items)
        if not (score.exists() and _fresh(out, "score", sk)):     # the score only changes when its cues or length do
            subprocess.run([PY, "-I", str(KIT / "synth.py"), "score", str(score), str(dur), *items], check=True, capture_output=True)
            _mark(out, "score", sk)
        mus = {"file": str(score), "from": 0, "volume": min(mus.get("volume", .10), mus.get("cap", .14)), "duck": mus.get("duck", True),
               "cap": mus.get("cap", .14), "duck_ratio": mus.get("duck_ratio", 20),
               **{k: mus[k] for k in ("duck_threshold", "gain_db") if k in mus}}   # optional: lighter ducking, a louder score
    inp = ["-i", str(wav)]
    if not pauses:
        fc = [f"[0]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[v]"]
    else:   # cut the narration at each ask and put real silence in between
        fc, parts, src, shift = [f"[0]aresample=48000,asplit={len(pauses) + 1}" + "".join(f"[s{k}]" for k in range(len(pauses) + 1))], "", a, 0.0
        for k, (ta, pz, _) in enumerate(pauses):
            cut = a + ta - shift
            fc.append(f"[s{k}]atrim={src}:{cut},asetpts=PTS-STARTPTS[n{k}]")
            fc.append(f"aevalsrc=0|0:s=48000:d={pz},aformat=channel_layouts=stereo[z{k}]")
            parts += f"[n{k}][z{k}]"
            src, shift = cut, shift + pz
        k = len(pauses)
        fc.append(f"[s{k}]atrim={src}:{b},asetpts=PTS-STARTPTS[n{k}]")
        fc = [x if not x.startswith("[s") else x.replace("asetpts=PTS-STARTPTS", "asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo") for x in fc]
        fc.append(f"{parts}[n{k}]concat=n={2 * k + 1}:v=0:a=1[v]")
    mix = "[v]"
    if mus:
        inp += ["-i", str((base / mus["file"]).resolve()) if not str(mus["file"]).startswith("/") else str(mus["file"])]
        fc.append(f"[1]aresample=48000,atrim={mus.get('from', 0)}:{mus.get('from', 0) + dur},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d=1,afade=t=out:st={dur - 2}:d=2,volume={min(mus.get('volume', .10), mus.get('cap', .14))},volume={mus.get('gain_db', 0)}dB" + ("[m0]" if mus.get("duck", True) else "[m]"))
        if mus.get("duck", True):
            # ducking: the music sits up in the gaps and drops ~10 dB whenever the narrator speaks (voice stays clear)
            # pad the key to full length: sidechaincompress stops where its key stops, which silenced the music tail
            fc.append(f"[v]asplit=2[v][vk0]")
            fc.append(f"[vk0]apad=whole_dur={dur}[vk]")
            fc.append(f"[m0][vk]sidechaincompress=threshold={mus.get('duck_threshold', .006)}:ratio={mus.get('duck_ratio', 20)}:attack=8:release=450:knee=3[m]")
        mix += "[m]"
    n0 = len(inp) // 2
    for k, (kind, at, g) in enumerate(sfx_cues):
        inp += ["-i", str(SFX / f"{kind}.wav")]
        fc.append(f"[{n0 + k}]aresample=48000,volume={sfx_gain(kind, g) + S.get('sfx_gain', 0)}dB,adelay={int(max(0, at) * 1000)}|{int(max(0, at) * 1000)}[x{k}]")
        mix += f"[x{k}]"
    bed = mix.replace("[v]", "", 1)
    if bed:
        fc.append("[v]asplit=2[va][vb]")
        fc.append(f"{bed}amix=inputs={bed.count('[')}:normalize=0:duration=longest,apad=whole_dur={dur},atrim=0:{dur},asplit=2[ba][bb]")
        fc.append(f"[va][ba]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={dur},atrim=0:{dur},loudnorm=I=-14:TP=-1.5[out]")
    else:
        fc.append("[v]asplit=2[va][vb]")
        fc.append(f"[va]apad=whole_dur={dur},atrim=0:{dur},loudnorm=I=-14:TP=-1.5[out]")
    maps = ["-map", "[out]", "-ar", "48000", "-ac", "2", str(out / "assets/mix.wav"), "-map", "[vb]", str(out / "assets/stem_voice.wav")]
    if bed:
        maps += ["-map", "[bb]", str(out / "assets/stem_bed.wav")]
    mk = _key("mix", fc, maps, *[x for x in inp if x != "-i"])
    mixfile = out / ".cache/mixstat.json"
    if _fresh(out, "mix", mk) and mixfile.exists() and (out / "assets/mix.wav").exists():
        mixstat = json.loads(mixfile.read_text())     # same voice, music, effects and timing: reuse the mix
        print("mix:", mixstat, "(cached)")
    else:
        mixstat = None
    if mixstat is None:
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), *maps], check=True)
    # mix check: how far the music + effects sit under the voice (stems before the loudness pass)
    for tag in (("voice", "bed") if mixstat is None else ()):
        mixstat = mixstat or {}
        f = out / f"assets/stem_{tag}.wav"
        if f.exists():
            r = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
            v = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
            mixstat[tag] = float(v[-1]) if v else None
            mixstat[tag + "_peak"] = float(pk[-1]) if pk else None
    mixstat = mixstat or {}
    if mixstat.get("bed") is not None and "gap" not in mixstat:
        mixstat["gap"] = round(mixstat["voice"] - mixstat["bed"], 1)
    if not _fresh(out, "mix", mk):
        print("mix:", mixstat)
        (out / ".cache").mkdir(exist_ok=True); mixfile.write_text(json.dumps(mixstat)); _mark(out, "mix", mk)

    (out / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
  <div id="story" data-composition-id="story" data-composition-src="compositions/story.html" data-start="0" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{dur}" data-track-index="2" data-volume="1"></audio>
</div><script>window.__timelines["main"] = gsap.timeline({{ paused: true }});</script></body></html>
""")
    import shutil
    (out / "assets/fonts").mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "library/fonts/LilitaOne.woff2", out / "assets/fonts/LilitaOne.woff2")
    if S.get("grain", False):   # off by default: the paper grain read as scratches on phones
        shutil.copy(GRAIN, out / "assets/paper_grain.png")
    # episode record (for the variation guard) + authoring log (the human decisions behind this episode)
    meta = S.get("meta", {})
    ep = {"id": pathlib.Path(spec).stem, "title": S.get("title", ""), "series": ser, "scenes": sorted({sh["scene"] for sh in shots}),
          "moods": sorted({sh.get("mood") or SCENE_MOOD.get(sh["scene"], "midday") for sh in shots}),
          "verse": next((sh["verse"]["ref"] for sh in shots if sh.get("verse")), None), "outcome": meta.get("outcome"),
          "setting": meta.get("setting"), "hook": meta.get("hook"), "asks": len(pauses), "dur": dur, "shots": len(shots)}
    (out / "episode.json").write_text(json.dumps(ep, indent=1))
    log = S.get("log", {})
    lines = [f"# Authoring log: {ep['title']}", "", f"- Series: {SERIES[ser][0] if ser else '-'}", f"- Scripture: {ep['verse']}",
             f"- Outcome: {ep['outcome']}", f"- Setting: {ep['setting']}", f"- Hook: {ep['hook']}",
             f"- Ask & answer beats: {len(pauses)}", f"- Scenes / moods: {', '.join(ep['scenes'])} / {', '.join(ep['moods'])}", "",
             "## Human decisions", ""] + [f"- **{k}**: {v}" for k, v in log.items()]
    if not log:
        lines.append("- (none recorded: add a `log:` block to the story file before posting)")
    (out / "authoring_log.md").write_text("\n".join(lines) + "\n")
    # layout data for QA (safe zones)
    (out / "qa_layout.json").write_text(json.dumps({"ovl": ovl, "shots": [{"id": x["id"], "t0": x["t0"], "t1": x["t1"]} for x in shots_js],
                                                     "caption_top": 1340 if S.get('caption_style') == 'story' else 1320,
                                                     "caption_style": S.get("caption_style", "kids"), "mix": mixstat,
                                                     "last_word": max(w["e"] for w in W), "outro": bool(outro), "dur": dur}, indent=0))
    for f in ("hyperframes.json", "package.json", "meta.json"):
        if not (out / f).exists():
            (out / f).write_text(json.dumps({"name": out.name}) if f != "package.json" else
                                 json.dumps({"name": out.name, "private": True, "type": "module"}))
    print(json.dumps({"out": str(out), "dur": dur, "shots": len(shots_js), "chars": sum(len(s["chars"]) for s in shots_js),
                      "stickers": len(ovl), "captions": len(caps), "sfx": len(sfx_cues)}))
    return out


if __name__ == "__main__":
    compile_story(sys.argv[1])
