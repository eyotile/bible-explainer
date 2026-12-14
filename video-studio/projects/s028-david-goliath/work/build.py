#!/usr/bin/env python3
"""Build the HyperFrames film for s028 David and Goliath from the word timings.

Writes film/index.html, film/compositions/story.html, film/assets/img/*.jpg and
film/assets/audio/mix.wav. Every time comes from work/vo_tx.json, so a new voice take
only needs a re-run. Times after the verse are shifted by HOLD so the verse card
stays on screen while the narration pauses.
"""
import json, pathlib, subprocess, html

P = pathlib.Path(__file__).resolve().parent.parent
F = P / "film"
W = json.load(open(P / "work/vo_tx.json"))["words"]
HOLD = 2.5                     # extra seconds of verse card after "LORD of hosts."
SPLIT = W[127]["e"] + 0.45     # cut point in the narration (after "hosts.")
W_ = [dict(w, s=w["s"] + (HOLD if w["s"] > SPLIT else 0), e=w["e"] + (HOLD if w["s"] > SPLIT else 0)) for w in W]


def t(i, end=False):
    return round(W_[i]["e" if end else "s"], 3)


def find(word, after=0):
    word = word.lower().strip(".,?!:;'\"")
    for i in range(after, len(W_)):
        if W_[i]["w"].lower().strip(".,?!:;'\"") == word:
            return i
    raise SystemExit(f"word '{word}' not found after {after}")


END = round(t(len(W_) - 1, True) + 3.2, 2)

# ---------- shots ----------
# (id, image, start, end, motion, extra-css-filter-class)
i_gol = find("goliath")
i_every = find("every")
i_for = find("for", i_every)
i_then = find("then", i_for)
i_but = find("but", i_then)
i_so = find("so", i_but)
i_laughs = find("laughs")
i_then2 = find("then", i_laughs)
i_runs = find("runs") - 1
i_the = find("the", i_runs + 4)
i_rem = find("remember")
i_your = find("your", i_rem)
i_tonight = find("tonight")
cuts = [0, t(i_gol), t(i_every), t(i_for), t(i_then), t(i_but), t(i_so), t(i_laughs), t(i_then2),
        t(i_runs), t(i_the), t(i_rem), t(i_your), t(i_tonight), END]
shots = [
    ("sh01", "s01_hook", "push-up"),
    ("sh02", "s02_giant", "tilt-up"),
    ("sh03", "s03_soldiers", "push"),
    ("sh04", "s02_giant", "punch"),
    ("sh05", "s04_saul", "pan-right"),
    ("sh06", "s05_flashback", "drift-right"),
    ("sh07", "s06_stones", "push"),
    ("sh08", "s07_laugh", "shake"),
    ("sh09", "s08_david", "slow-push"),
    ("sh10", "s09_run", "fast-push"),
    ("sh11", "s03_soldiers", "fall"),
    ("sh12", "s08_david", "pull-out"),
    ("sh13", "s11_bedtime", "push"),
    ("sh14", "s11_bedtime", "endcard"),
]
XF = 0.3  # crossfade
GW = 0

# ---------- overlays: (id, start, end, kind, text, style) ----------
ov = []


def sticker(id_, word_i, end, text, x, y, rot=-3, tone="cream", size=66):
    # keep the whole sticker inside x 110..930 (platform-safe band)
    def width(sz):
        return len(text) * sz * 0.64 + sz * 1.1 + 14
    while width(size) > 800 and size > 36:
        size -= 2
    half = width(size) / 2
    x = int(min(max(x, 110 + half), 930 - half))
    ov.append(dict(id=id_, s=t(word_i), e=end, kind="sticker", text=text, x=x, y=y, rot=rot, tone=tone, size=size))


i_nine = find("nine")
sticker("st-9ft", i_nine, t(i_every) - 0.05, "9 FT+", 540, 1120, -4, "red", 96)
i_hoop = find("hoop.")
sticker("st-hoop", find("taller"), t(i_every) - 0.05, "TALLER THAN A HOOP!", 540, 1260, 3, "cream", 54)
i_mis = find("mistake.")
sticker("st-mistake", i_mis - 1, t(i_for) - 0.05, "ONE BIG MISTAKE…", 540, 1140, -3, "gold", 72)
i_days = find("days")
sticker("st-day1", i_for, t(i_days) - 0.02, "DAY 1", 540, 1140, -3, "cream", 84)
sticker("st-day40", i_days, t(i_then) - 0.05, "DAY 40", 540, 1140, 3, "red", 96)
i_ill = find("i'll")
sticker("st-illgo", i_ill, t(find("king")) - 0.05, "“I’LL GO!”", 330, 1140, -4, "cream", 72)
i_boy = find("boy.", i_ill)
sticker("st-boy", find("only"), t(i_but) + 0.6, "“YOU’RE ONLY A BOY”", 640, 1260, 3, "cream", 56)
i_lion = find("lion")
i_bear = find("bear.")
sticker("st-lion", i_lion, t(i_so) - 0.05, "LION ✔", 330, 1160, -5, "cream", 70)
sticker("st-bear", i_bear, t(i_so) - 0.05, "BEAR ✔", 740, 1220, 4, "cream", 70)
i_five = find("five")
i_click = find("click,")
i_clack = find("clack,")
i_bag = find("bag.")
i_with = find("sticks.") if any(w["w"].lower().startswith("sticks") for w in W_) else find("with", i_laughs)
sticker("st-sticks", i_with, t(i_then2) - 0.05, "WITH STICKS?!", 540, 1200, -3, "cream", 72)
i_whirr = find("were,") if any(w["w"].lower() == "were," for w in W_) else find("one", i_runs) + 2
i_thud = find("thud.")
sticker("st-whirr", i_whirr, t(i_thud) - 0.02, "WHIRRR", 340, 1140, -8, "cream", 90)
sticker("st-thud", i_thud, t(i_the) - 0.05, "THUD!", 700, 1200, 6, "red", 120)
i_boy2 = find("boy.", i_rem)
i_god = find("god.", i_rem)
sticker("st-themistake", i_rem, t(i_your) - 0.05, "THE BIG MISTAKE?", 540, 1060, -3, "gold", 74)
sticker("st-fightgod", i_god - 3, t(i_your) + 0.5, "HE WAS FIGHTING GOD", 540, 1180, 2, "red", 46)
i_test = find("test,")
i_bully = find("bully,")
i_dark = find("dark.")
i_yourgod = find("your", i_dark)
sticker("st-test", i_test, t(i_yourgod) - 0.05, "A HARD TEST", 330, 1060, -5, "cream", 60)
sticker("st-bully", i_bully, t(i_yourgod) - 0.05, "A BULLY", 750, 1150, 4, "cream", 60)
sticker("st-dark", i_dark, t(i_yourgod) - 0.05, "THE DARK", 420, 1260, -3, "cream", 60)
sticker("st-godis", i_yourgod, t(i_tonight) - 0.05, "YOUR GOD IS BIG!", 540, 1160, -3, "gold", 84)

# verse words (w[100..127]) -> KJV tokens
KJV = ("Thou comest to me with a sword, and with a spear, and with a shield: but I come to thee "
       "in the name of the LORD of hosts.").split()
i_thou = find("thou")
assert len(KJV) == 28 and W_[i_thou + 27]["w"].lower().startswith("hosts"), "verse tokens out of sync"
RED = {"sword,", "spear,", "shield:", "LORD"}

# ---------- images ----------
imgdir = F / "assets/img"
imgdir.mkdir(parents=True, exist_ok=True)
for _, img, _ in shots:
    src = P / f"assets/gen/{img}.png"
    out = imgdir / f"{img}.jpg"
    if not src.exists():
        src = P / "assets/gen/s01_hook.png"  # placeholder until the still exists
        out = imgdir / f"{img}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf",
                    "scale=1260:2240:force_original_aspect_ratio=increase,crop=1260:2240", "-q:v", "3", str(out)], check=True)

GW = int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width','-of','csv=p=0',str(imgdir / 'goliath_cut.png')],capture_output=True,text=True).stdout.strip())

# ---------- audio mix ----------
A = F / "assets/audio"
A.mkdir(parents=True, exist_ok=True)
sfx = P / "assets/sfx"
music = next((P / "assets/music").glob("*our-story-begins*"))
cues = []  # (file, time, gain_db)
for o in ov:
    cues.append(("pop.wav", o["s"], -6))
for c in (cuts[1], cuts[9]):
    cues.append(("whoosh.wav", c - 0.25, -8))
cues += [("click.wav", t(i_click), -2), ("click.wav", t(i_clack), -2), ("click.wav", t(i_bag), -4),
         ("whoosh2.wav", t(i_whirr) - 0.1, -4), ("thud.wav", t(i_thud), 0), ("thud.wav", t(find("face.")) - 0.1, -6)]
S_MS = int((SPLIT + HOLD) * 1000)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "assets/vo.wav"), "-filter_complex",
                f"[0]aresample=48000,asplit=2[v1][v2];[v1]atrim=0:{SPLIT:.3f},asetpts=PTS-STARTPTS[va];"
                f"[v2]atrim={SPLIT:.3f},asetpts=PTS-STARTPTS,adelay={S_MS}|{S_MS}[vb];"
                f"[va][vb]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={END},atrim=0:{END}[o]",
                "-map", "[o]", "-ar", "48000", "-ac", "2", str(A / "vo_track.wav")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(music), "-i", str(music), "-filter_complex",
                f"[0]aresample=48000[a];[1]aresample=48000,atrim=start=8,asetpts=PTS-STARTPTS[b];"
                f"[a][b]acrossfade=d=4,atrim=0:{END},afade=t=in:d=1.5,afade=t=out:st={END - 3}:d=3,volume=0.16[o]",
                "-map", "[o]", "-ar", "48000", "-ac", "2", str(A / "bed.wav")], check=True)
inputs = ["-i", str(A / "vo_track.wav"), "-i", str(A / "bed.wav")]
fc = []
for k, (f, at, g) in enumerate(cues):
    inputs += ["-i", str(sfx / f)]
    fc.append(f"[{k + 2}]aresample=48000,volume={g}dB,adelay={int(at * 1000)}|{int(at * 1000)}[x{k}]")
mixin = "[0][1]" + "".join(f"[x{k}]" for k in range(len(cues)))
fc.append(f"{mixin}amix=inputs={len(cues) + 2}:normalize=0:duration=longest,atrim=0:{END},loudnorm=I=-14:TP=-1.5:LRA=11[out]")
open(P / "work/mix_filter.txt", "w").write(";\n".join(fc))
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]",
                "-ar", "48000", "-ac", "2", str(A / "mix.wav")], check=True)

# ---------- HTML ----------
CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#20140a;font-family:'Nunito',sans-serif}
.shot{position:absolute;inset:0;overflow:hidden}
.shot .pic{position:absolute;left:-90px;top:-160px;width:1260px;height:2240px;transform-origin:50% 50%}
.shot .pic img{width:100%;height:100%;display:block}
.tint{position:absolute;inset:0;mix-blend-mode:soft-light}
.vign{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(30,15,5,.45) 100%)}
.sticker{position:absolute;transform-origin:50% 50%}
.sticker span{display:inline-block;white-space:nowrap;padding:.12em .55em .16em;border:7px solid #3b2614;border-radius:26px;
  font-weight:900;letter-spacing:.01em;box-shadow:0 10px 0 rgba(59,38,20,.9),0 18px 30px rgba(0,0,0,.35)}
.tone-cream span{background:#fff6e5;color:#3b2614}
.tone-red span{background:#d8432f;color:#fff6e5}
.tone-gold span{background:#f2b33d;color:#3b2614}
#bug{position:absolute;left:96px;top:300px}
#bug span{display:inline-block;background:rgba(255,246,229,.94);color:#3b2614;border:5px solid #3b2614;border-radius:22px;
  padding:10px 22px;font-weight:900;font-size:34px;letter-spacing:.04em}
#bug b{color:#d8432f}
.peb{position:absolute;width:74px;height:58px;border-radius:50%;border:6px solid #3b2614;background:#fff6e5}
.peb i{position:absolute;inset:4px;border-radius:50%;background:#8c8f93}
#card{position:absolute;left:80px;right:210px;top:760px;background:#fff6e5;border:8px solid #3b2614;border-radius:34px;
  padding:56px 54px 44px;box-shadow:0 14px 0 rgba(59,38,20,.9),0 26px 46px rgba(0,0,0,.4)}
#card .ref{position:absolute;top:-34px;left:44px;background:#d8432f;color:#fff6e5;border:6px solid #3b2614;border-radius:16px;
  padding:6px 20px;font:900 34px 'Nunito',sans-serif;letter-spacing:.06em}
#card p{font-family:'EB Garamond',serif;font-size:52px;line-height:1.22;color:#3b2614;margin:0}
#card p .w{display:inline-block;margin-right:.22em}
#card p .r{color:#d8432f;font-weight:700}
#flash{position:absolute;inset:0;background:#fff}
#endbg{position:absolute;inset:0;background:rgba(32,20,10,.55)}
#end1{position:absolute;left:150px;right:150px;top:560px;text-align:center}
#end1 .ask{font:900 92px/1.02 'Nunito',sans-serif;color:#fff6e5;text-shadow:0 8px 0 #3b2614}
#end1 .sub{margin-top:26px;font:800 46px 'Nunito',sans-serif;color:#f2b33d}
#end2{position:absolute;left:130px;right:170px;top:960px;text-align:center}
#end2 span{display:inline-block;background:#f2b33d;color:#3b2614;border:8px solid #3b2614;border-radius:30px;
  padding:20px 28px;font:900 46px/1.15 'Nunito',sans-serif;box-shadow:0 12px 0 rgba(59,38,20,.9)}
#arrow{position:absolute;left:440px;top:1180px;width:140px;height:170px}
#end3{position:absolute;left:120px;right:170px;top:1390px;text-align:center;font:800 36px 'Nunito',sans-serif;color:#fff6e5;opacity:.9}
"""

body, js = [], []
# ---------- character life ----------
# Per-character layers cut from each still (work/life_layers.json) sit on an inpainted plate,
# so a character can move without leaving a ghost. Idle breathing runs on the wrapper (-I-),
# actions on the image (-L-), so the two never fight over a property.
LIFE = json.load(open(P / "work/life_layers.json"))
RIGS = json.load(open(P / "work/rigs.json"))  # limbs that rotate at a joint (work/rig.py)


def limb(sel, at, kind, span=0.0):
    out = []
    def to(props, dur, when, ease="sine.inOut"):
        out.append(f'tl.to("{sel}",{{{props},duration:{dur:.3f},ease:"{ease}"}},{when:.3f});')
    if kind.startswith("raise"):          # raise:<deg> and hold for span
        deg = float(kind.split(":")[1])
        to(f"rotation:{deg}", 0.45, at, "back.out(1.8)")
        to("rotation:0", 0.5, at + max(0.6, span))
    elif kind == "whirl":                 # fast circling of the sling
        n = max(2, int(span / 0.2))
        for j in range(n):
            to(f"rotation:{10 if j % 2 == 0 else -6}", 0.1, at + j * 0.2, "sine.inOut")
            to("rotation:2", 0.1, at + j * 0.2 + 0.1, "sine.inOut")
        to("rotation:-18", 0.12, at + n * 0.2, "power3.out")   # release
        to("rotation:0", 0.4, at + n * 0.2 + 0.3)
    elif kind == "wag":                   # finger wag
        n = max(2, int(span / 0.24))
        for j in range(n):
            to(f"rotation:{5 if j % 2 == 0 else -4}", 0.12, at + j * 0.24)
        to("rotation:0", 0.2, at + n * 0.24)
    return out


def act(sel, at, kind, span=0.0):
    """Tweens for one action on a character layer, starting at time `at`."""
    out = []
    def to(props, dur, when, ease="sine.inOut"):
        out.append(f'tl.to("{sel}",{{{props},duration:{dur:.3f},ease:"{ease}"}},{when:.3f});')
    if kind == "walk":            # steady walking bob for `span` seconds
        n = max(2, int(span / 0.36))
        for j in range(n):
            to(f"y:{-9 if j % 2 == 0 else 0},rotation:{1.2 if j % 2 == 0 else -1.2}", 0.18, at + j * 0.36, "sine.out")
            to("y:0", 0.18, at + j * 0.36 + 0.18, "sine.in")
        to("rotation:0", 0.2, at + n * 0.36)
    elif kind == "run":           # fast bob and forward lean
        n = max(2, int(span / 0.26))
        to("rotation:-3", 0.2, at)
        for j in range(n):
            to("y:-16", 0.13, at + 0.2 + j * 0.26, "power1.out")
            to("y:0", 0.13, at + 0.33 + j * 0.26, "power1.in")
    elif kind == "shout":         # three angry pulses
        for j in range(3):
            to("scale:1.035,x:6", 0.09, at + j * 0.22, "power2.out")
            to("scale:1,x:0", 0.13, at + j * 0.22 + 0.09)
    elif kind == "laugh":         # belly laugh
        for j in range(6):
            to("scaleY:1.03,rotation:-1.5", 0.08, at + j * 0.17, "power1.out")
            to("scaleY:1,rotation:0", 0.09, at + j * 0.17 + 0.08)
    elif kind == "hop":           # anticipation, jump, land
        to("scaleY:.95,scaleX:1.03", 0.12, at, "power2.out")
        to("scaleY:1.05,scaleX:.97,y:-46", 0.18, at + 0.12, "power2.out")
        to("scaleY:.97,scaleX:1.02,y:0", 0.16, at + 0.30, "power2.in")
        to("scaleY:1,scaleX:1", 0.14, at + 0.46)
    elif kind == "headshake":     # doubtful rocking
        for j in range(4):
            to(f"rotation:{1.8 if j % 2 == 0 else -1.8}", 0.16, at + j * 0.16)
        to("rotation:0", 0.2, at + 0.64)
    elif kind == "lean":          # lean in and hold, then back
        to("rotation:2.5,x:-10", 0.45, at, "power2.out")
        to("rotation:0,x:0", 0.6, at + max(0.6, span))
    elif kind == "leanin":        # lean toward the other character
        to("rotation:-2.5,x:-14", 0.5, at, "power2.out")
        to("rotation:0,x:0", 0.6, at + max(0.6, span))
    elif kind == "jolt":          # stand tall / react
        to("scaleY:1.04,y:-8", 0.14, at, "back.out(3)")
        to("scaleY:1,y:0", 0.3, at + 0.3)
    elif kind == "dip":           # hand dips into the brook
        to("y:22,rotation:1.2", 0.16, at, "power2.out")
        to("y:0,rotation:0", 0.24, at + 0.18)
    elif kind == "shiver":        # nervous trembling
        n = max(4, int(span / 0.09))
        for j in range(n):
            to(f"x:{(-1) ** j * 4},rotation:{(-1) ** j * 0.4}", 0.045, at + j * 0.09, "none")
            to("x:0,rotation:0", 0.045, at + j * 0.09 + 0.045, "none")
    elif kind == "nod":
        for j in range(2):
            to("rotation:2", 0.15, at + j * 0.32)
            to("rotation:0", 0.17, at + j * 0.32 + 0.15)
    return out


ACTIONS = [  # (shot, layer, time, kind, span)
    ("sh01", "david", 0.2, "walk", cuts[1] - 0.4),
    ("sh01", "goliath", t(find("shouting,")) - 0.05, "shout", 0),
    ("sh02", "main", t(find("tall,")) - 0.1, "lean", 1.2),
    ("sh03", "main", cuts[2] + 0.2, "shiver", 1.6),
    ("sh03", "main", t(i_mis - 1), "shiver", 1.2),
    ("sh04", "main", t(find("shouts,")) - 0.05, "shout", 0),
    ("sh04", "main", t(find("morning,")) - 0.05, "shout", 0),
    ("sh04", "main", t(find("evening.")) - 0.05, "shout", 0),
    ("sh05", "david", t(i_ill) - 0.12, "hop", 0),
    ("sh05", "saul", t(find("only")) - 0.05, "headshake", 0),
    ("sh06", "main", t(i_lion) - 0.05, "jolt", 0),
    ("sh06", "main", t(i_bear) - 0.05, "jolt", 0),
    ("sh07", "main", t(i_click) - 0.1, "dip", 0),
    ("sh07", "main", t(i_clack) - 0.1, "dip", 0),
    ("sh07", "main", t(i_bag) - 0.1, "dip", 0),
    ("sh08", "goliath", t(i_laughs) - 0.05, "laugh", 0),
    ("sh08", "goliath", t(i_with) - 0.05, "laugh", 0),
    ("sh08", "david", t(i_then2) - 1.2, "jolt", 0),
    ("sh09", "main", t(find("lord", i_thou)) - 0.1, "jolt", 0),
    ("sh10", "main", cuts[9] - 0.1, "run", cuts[10] - cuts[9]),
    ("sh12", "main", t(i_god) - 0.1, "jolt", 0),
    ("sh13", "parent", t(i_your) + 0.2, "leanin", 4.5),
    ("sh13", "kid", t(i_dark) - 0.05, "nod", 0),
    ("sh13", "kid", t(find("is.", i_dark)) - 0.1, "hop", 0),
]


# ---------- action effects (code only) ----------
# Positions are plate pixels (1260x2240) so effects ride the camera moves with the picture.
FXCSS = """
.fx{position:absolute;pointer-events:none}
.fxtxt{font:900 92px/1 'Nunito',sans-serif;color:#fff6e5;-webkit-text-stroke:7px #3b2614;paint-order:stroke fill;
  text-shadow:0 8px 0 rgba(59,38,20,.85)}
.puff{border-radius:50%;background:radial-gradient(ellipse,rgba(240,214,160,.95),rgba(240,214,160,0) 70%)}
.rays{border-radius:50%;background:repeating-conic-gradient(from 0deg,rgba(255,246,210,.9) 0deg 8deg,rgba(255,244,200,0) 7deg 20deg);
  -webkit-mask:radial-gradient(circle,#000 8%,rgba(0,0,0,.6) 35%,transparent 70%);mask:radial-gradient(circle,#000 8%,rgba(0,0,0,.6) 35%,transparent 70%);mix-blend-mode:screen}
.speed{height:10px;border-radius:6px;background:rgba(255,250,235,.75)}
"""
STAR = '<svg viewBox="-50 -50 100 100" width="100%" height="100%"><path d="M0-48C6-10 10-6 48 0C10 6 6 10 0 48C-6 10-10 6-48 0C-10-6-6-10 0-48Z" fill="#fff8d6" stroke="#3b2614" stroke-width="5"/></svg>'
HEART = '<svg viewBox="-50 -46 100 92" width="100%" height="100%"><path d="M0 40C-40 12-48-6-40-24C-32-42-8-40 0-22C8-40 32-42 40-24C48-6 40 12 0 40Z" fill="#e8504a" stroke="#3b2614" stroke-width="6"/></svg>'
BURST = '<svg viewBox="-100 -100 200 200" width="100%" height="100%"><path d="M0-96L18-38 72-66 44-16 96 0 44 16 72 66 18 38 0 96-18 38-72 66-44 16-96 0-44-16-72-66-18-38Z" fill="#fff6e5" stroke="#3b2614" stroke-width="7"/></svg>'


def shout_lines(id_, x, y):
    import math
    segs = [(60 * math.cos(a), 60 * math.sin(a), 120 * math.cos(a), 120 * math.sin(a)) for a in [-2.6, -2.0, -1.4, -0.8, -0.2, 0.4]]
    def g(color, w):
        return "".join(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
                       for x1, y1, x2, y2 in segs)
    return (f'<div id="{id_}" class="fx" style="left:{x - 140}px;top:{y - 140}px;width:280px;height:280px;opacity:0">'
            f'<svg viewBox="-140 -140 280 280" width="100%" height="100%">{g("#3b2614", 20)}{g("#fff6e5", 12)}</svg></div>')


def FX(sid, s0, e):
    """Return (under, over, frame, js) for one shot."""
    U, O, F, J = [], [], [], []
    def pop(id_, at, hold=0.9, scale=1.0, rot=0):
        hold = min(hold, e - at - .25)
        J.append(f'tl.fromTo("#{id_}",{{opacity:0,scale:.2,rotation:{rot - 15}}},{{opacity:1,scale:{scale},rotation:{rot},duration:.25,ease:"back.out(3)"}},{at:.3f});')
        J.append(f'tl.to("#{id_}",{{opacity:0,scale:{scale * .8},duration:.2}},{at + hold:.3f});')
    def burst_lines(prefix, x, y, times):
        for j, at in enumerate(times):
            O.append(shout_lines(f"{prefix}{j}", x, y))
            J.append(f'tl.fromTo("#{prefix}{j}",{{opacity:0,scale:.5}},{{opacity:1,scale:1.15,duration:.12,ease:"power2.out"}},{at:.3f});')
            J.append(f'tl.to("#{prefix}{j}",{{opacity:0,scale:1.4,duration:.25}},{at + .3:.3f});')
    def cam_shake(at, n=5, amp=12):
        for j in range(n):
            J.append(f'tl.to("#{sid}-pic",{{x:{(-1) ** j * amp},duration:.045,ease:"none"}},{at + j * .045:.3f});')
        J.append(f'tl.to("#{sid}-pic",{{x:0,duration:.08}},{at + n * .045:.3f});')
    def text(id_, x, y, txt, size=92):
        O.append(f'<div id="{id_}" class="fx fxtxt" style="left:{x}px;top:{y}px;font-size:{size}px;opacity:0;transform-origin:50% 50%">{txt}</div>')
    def rays(id_, x, y, at, size=2000):
        U.append(f'<div id="{id_}" class="fx rays" style="left:{x - size // 2}px;top:{y - size // 2}px;width:{size}px;height:{size}px;opacity:0"></div>')
        J.append(f'tl.fromTo("#{id_}",{{opacity:0,rotation:0}},{{opacity:1,rotation:40,duration:{e - at:.3f},ease:"none"}},{at:.3f});')

    if sid == "sh01":
        at = t(find("shouting,")) - .05
        burst_lines("sh01-sh", 837, 700, [at, at + .22, at + .44]); cam_shake(at, 6, 10)
    if sid == "sh04":
        for at in (t(find("shouts,")), t(find("morning,")), t(find("evening."))):
            burst_lines(f"sh04-sh{int(at * 10)}-", 608, 572, [at - .05, at + .17]); cam_shake(at - .05, 4, 12)
    if sid == "sh03":
        text("sh03-q", 470, 760, "?!", 120); pop("sh03-q", t(i_every) + .3, 2.0, 1.0, -6)
    if sid == "sh05":
        text("sh05-ex", 960, 560, "!", 130); pop("sh05-ex", t(find("only")) - .1, 1.3, 1.0, 8)
    if sid == "sh07":
        for j, (at, x, y) in enumerate([(t(i_click), 300, 1400), (t(i_clack), 830, 740), (t(i_bag), 1080, 1250)]):
            O.append(f'<div id="sh07-sp{j}" class="fx" style="left:{x}px;top:{y}px;width:120px;height:120px;opacity:0">{STAR}</div>')
            J.append(f'tl.fromTo("#sh07-sp{j}",{{opacity:0,scale:0,rotation:0}},{{opacity:1,scale:1,rotation:90,duration:.25,ease:"back.out(3)"}},{at - .05:.3f});')
            J.append(f'tl.to("#sh07-sp{j}",{{opacity:0,scale:.3,rotation:180,duration:.35}},{at + .45:.3f});')
    if sid == "sh08":
        for j, at in enumerate([t(i_laughs), t(i_laughs) + .35, t(i_laughs) + .7, t(i_with), t(i_with) + .35]):
            if at + .96 > e:
                continue
            x = 760 + (j % 3) * 60
            text(f"sh08-ha{j}", x, 720, "HA!", 88 - (j % 2) * 14)
            J.append(f'tl.fromTo("#sh08-ha{j}",{{opacity:0,y:0,scale:.4,rotation:{-10 + j * 6}}},{{opacity:1,y:-60,scale:1,duration:.3,ease:"back.out(2)"}},{at:.3f});')
            J.append(f'tl.to("#sh08-ha{j}",{{opacity:0,y:-170,duration:.5,ease:"power1.in"}},{at + .45:.3f});')
    if sid == "sh09":
        rays("sh09-rays", 612, 594, t(find("name", i_thou)) - .4)
    if sid == "sh12":
        rays("sh12-rays", 612, 594, t(i_god - 1) - .3)
    if sid == "sh10":
        run0, run1 = cuts[9], cuts[10]
        n = int((run1 - run0 - .8) / .26)
        for j in range(n):
            x, y = (400, 1440) if j % 2 == 0 else (490, 1550)
            O.append(f'<div id="sh10-pf{j}" class="fx puff" style="left:{x - 110}px;top:{y - 60}px;width:220px;height:120px;opacity:0"></div>')
            at = run0 + .2 + j * .26
            J.append(f'tl.fromTo("#sh10-pf{j}",{{opacity:.9,scale:.3,x:0}},{{opacity:0,scale:1.6,x:-90,duration:.55,ease:"power1.out",immediateRender:false}},{at:.3f});')
        for j in range(7):
            yy = 320 + j * 230
            for r in range(int((run1 - run0) / .7)):
                at = run0 + .15 + r * .7 + (j * .11) % .5
                if at + .36 > run1:
                    continue
                F.append(f'<div id="sh10-sl{j}-{r}" class="fx speed" style="left:0;top:{yy}px;width:{260 + (j * 97) % 220}px;opacity:0"></div>')
                J.append(f'tl.fromTo("#sh10-sl{j}-{r}",{{x:1200,opacity:.8}},{{x:-500,opacity:.8,duration:.35,ease:"none",immediateRender:false}},{at:.3f});')
                J.append(f'tl.set("#sh10-sl{j}-{r}",{{opacity:0}},{at + .36:.3f});')
        rel = t(i_whirr) + .2
        O.append('<div id="sh10-stone" class="fx" style="left:980px;top:372px;width:56px;height:48px;border-radius:50%;background:#9a9ca0;border:6px solid #3b2614;opacity:0"></div>')
        J.append(f'tl.fromTo("#sh10-stone",{{opacity:1,x:0,y:0,scale:1}},{{opacity:1,x:520,y:-520,scale:.6,duration:.35,ease:"power2.in",immediateRender:false}},{rel:.3f});')
        J.append(f'tl.set("#sh10-stone",{{opacity:0}},{rel + .36:.3f});')
        F.append(f'<div id="sh10-burst" class="fx" style="left:330px;top:620px;width:420px;height:420px;opacity:0">{BURST}</div>')
        J.append(f'tl.fromTo("#sh10-burst",{{opacity:1,scale:.2,rotation:0}},{{opacity:1,scale:1.15,rotation:20,duration:.18,ease:"power3.out",immediateRender:false}},{t(i_thud) - .02:.3f});')
        J.append(f'tl.to("#sh10-burst",{{opacity:0,scale:1.4,duration:.3}},{t(i_thud) + .3:.3f});')
        cam_shake(t(i_thud), 6, 18)
    if sid == "sh13":
        at0 = t(i_yourgod) - .1
        for j in range(4):
            x = 560 + (j * 53) % 140
            O.append(f'<div id="sh13-h{j}" class="fx" style="left:{x}px;top:900px;width:{70 + (j % 3) * 16}px;height:{64 + (j % 3) * 15}px;opacity:0">{HEART}</div>')
            at = at0 + j * .2
            J.append(f'tl.fromTo("#sh13-h{j}",{{opacity:0,y:0,scale:.3}},{{opacity:1,y:-120,scale:1,duration:.35,ease:"back.out(2)"}},{at:.3f});')
            J.append(f'tl.to("#sh13-h{j}",{{opacity:0,y:-300,x:{(-1) ** j * 40},duration:.6}},{at + .4:.3f});')
    return "".join(U), "".join(O), "".join(F), J


WHIP = {"sh02", "sh10", "sh11"}

LIMBS = [  # (shot, layer, time, kind, span)
    ("sh09", "main", t(find("name", i_thou)) - 0.1, "raise:-14", cuts[9] - t(find("name", i_thou)) - 0.8),
    ("sh12", "main", t(i_god - 1) - 0.1, "raise:-10", 1.6),
    ("sh10", "main", t(i_whirr) - 1.0, "whirl", 1.2),
    ("sh08", "goliath", t(i_laughs), "wag", 1.2),
    ("sh08", "goliath", t(i_with), "wag", 0.7),
]

z = 1
for k, (sid, img, motion) in enumerate(shots):
    s, e = cuts[k], cuts[k + 1]
    s0 = max(0, s - (XF if k else 0))
    dur = round(e - s0 + (0 if k == len(shots) - 1 else 0.001), 3)
    extra = ""
    if sid == "sh04":
        extra = f'<div id="{sid}-am" class="tint" style="background:#ff9a3c;opacity:0"></div><div id="{sid}-pm" class="tint" style="background:#3a4aa8;opacity:0"></div>'
    if sid == "sh12":
        extra = f'<div id="{sid}-warm" class="tint" style="background:#ffb347;opacity:.35"></div>'
    if sid == "sh14":
        extra = '<div id="endbg"></div>'
    if sid == "sh11":
        extra = (f'<div id="gol" data-layout-allow-overflow style="position:absolute;left:560px;top:420px;width:{round(GW * 860 / 1240)}px;height:860px">'
                 '<img id="gol-img" src="assets/img/goliath_cut.png" alt="" style="width:100%;height:100%;transform-origin:50% 98%"></div>'
                 + "".join(f'<div id="dust{n}" style="position:absolute;left:{20 + n * 170}px;top:{1180 - (n % 2) * 40}px;width:260px;height:150px;border-radius:50%;background:radial-gradient(ellipse,rgba(235,205,150,.95),rgba(235,205,150,0) 70%);opacity:0"></div>' for n in range(5)))
    blur = ' style="filter:blur(14px)"' if sid == "sh14" else ""
    layers = LIFE.get(img, {}) if sid != "sh14" else {}
    base = f"plate_{img}" if layers else img
    def layer_html(n, L):
        rig = RIGS.get(f"{img}/{n}")
        full = 'position:absolute;left:0;top:0;width:100%;height:100%'
        if rig:   # body + a limb that rotates at its joint
            inner = (f'<img src="assets/img/cut_{img}_{n}_body.png" alt="" style="{full}">'
                     f'<img id="{sid}-A-{n}" src="assets/img/cut_{img}_{n}_arm.png" alt="" '
                     f'style="{full};transform-origin:{rig["px"]}% {rig["py"]}%">')
        else:
            inner = f'<img src="assets/img/cut_{img}_{n}.png" alt="" style="{full}">'
        return (f'<div id="{sid}-I-{n}" style="position:absolute;inset:0;transform-origin:{L["ox"]}% {L["oy"]}%">'
                f'<div id="{sid}-L-{n}" style="{full};transform-origin:{L["ox"]}% {L["oy"]}%">{inner}</div></div>')
    lay_html = "".join(layer_html(n, L) for n, L in layers.items())
    fu, fo, ff, fj = FX(sid, s0, e)
    body.append(f'<div id="{sid}" class="clip shot" data-start="{s0}" data-duration="{dur}" style="z-index:{z}">'
                f'<div id="{sid}-in" style="position:absolute;inset:0"><div id="{sid}-pic" class="pic"{blur}><img src="assets/img/{base}.jpg" alt="">{fu}{lay_html}{fo}</div>'
                f'{extra}{ff}<div class="vign"></div></div></div>')
    js += fj
    # idle life: every character breathes and sways, each on its own rhythm
    for li, n in enumerate(layers):
        per = 1.15 + 0.27 * ((li + k) % 3)
        reps = max(1, int((e - s0) / per) - 1)
        js.append(f'tl.fromTo("#{sid}-I-{n}",{{scaleY:1,rotation:{-0.35 + 0.2 * li}}},{{scaleY:1.014,rotation:{0.35 - 0.15 * li},'
                  f'duration:{per:.2f},ease:"sine.inOut",yoyo:true,repeat:{reps}}},{s0 + 0.07 * li:.3f});')
    for (asid, n, at, kind, span) in ACTIONS:
        if asid == sid and n in layers:
            js += act(f"#{sid}-L-{n}", at, kind, span)
    for (asid, n, at, kind, span) in LIMBS:
        if asid == sid and n in layers and f"{img}/{n}" in RIGS:
            js += limb(f"#{sid}-A-{n}", at, kind, span)
    z += 1
    d = e - s0
    if k and sid in WHIP:   # whip-pan into action shots
        js.append(f'tl.fromTo("#{sid}-in",{{opacity:0,x:380,filter:"blur(22px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:{XF},ease:"power3.out"}},{s0});')
    elif k:
        js.append(f'tl.fromTo("#{sid}-in",{{opacity:0}},{{opacity:1,duration:{XF},ease:"none"}},{s0});')
    m = {
        "push-up": ('{scale:1.0,y:60}', '{scale:1.1,y:-40}'),
        "tilt-up": ('{scale:1.06,y:-110}', '{scale:1.1,y:110}'),
        "push": ('{scale:1.0}', '{scale:1.09}'),
        "punch": ('{scale:1.04,y:80}', '{scale:1.12,y:60}'),
        "pan-right": ('{scale:1.08,x:70}', '{scale:1.08,x:-70}'),
        "drift-right": ('{scale:1.06,x:-50}', '{scale:1.08,x:40}'),
        "shake": ('{scale:1.06}', '{scale:1.1}'),
        "slow-push": ('{scale:1.0}', '{scale:1.07}'),
        "fast-push": ('{scale:1.02}', '{scale:1.16}'),
        "drop": ('{scale:1.12,y:-60}', '{scale:1.06,y:0}'),
        "fall": ('{scale:1.04,x:0}', '{scale:1.1,x:-40}'),
        "pull-out": ('{scale:1.12}', '{scale:1.02}'),
        "endcard": ('{scale:1.12}', '{scale:1.16}'),
    }[motion]
    ease = "power2.out" if motion == "drop" else "sine.inOut"
    js.append(f'tl.fromTo("#{sid}-pic",{m[0]},{{...{m[1]},duration:{d:.3f},ease:"{ease}"}},{s0});')
    if motion == "shake":
        for j in range(6):
            js.append(f'tl.to("#{sid}-pic",{{x:{(-1) ** j * 14},rotation:{(-1) ** j * 0.6},duration:0.07,ease:"none"}},{s + 0.05 + j * 0.07:.3f});')
        js.append(f'tl.to("#{sid}-pic",{{x:0,rotation:0,duration:0.1}},{s + 0.5:.3f});')
    if sid == "sh11":
        i_f, i_face = find("falls", i_runs), find("face.")
        js.append(f'tl.fromTo("#gol-img",{{rotation:0,y:0}},{{rotation:-84,y:40,duration:{t(i_face) - t(i_f):.3f},ease:"power3.in"}},{t(i_f)});')
        for n in range(5):
            js.append(f'tl.fromTo("#dust{n}",{{opacity:0,scale:.3}},{{opacity:.9,scale:1.5,duration:.35,ease:"power2.out"}},{t(i_face) + n * .03:.3f});')
            js.append(f'tl.to("#dust{n}",{{opacity:0,duration:.45}},{t(i_face) + .45:.3f});')
        for j in range(5):
            js.append(f'tl.to("#sh11-pic",{{y:{(-1) ** j * 16},duration:.05,ease:"none"}},{t(i_face) + j * .05:.3f});')
        js.append(f'tl.to("#sh11-pic",{{y:0,duration:.1}},{t(i_face) + .26:.3f});')
    if sid == "sh04":
        i_m, i_e = find("morning,"), find("evening.")
        js.append(f'tl.fromTo("#sh04-am",{{opacity:0}},{{opacity:.55,duration:.35}},{t(i_m)});')
        js.append(f'tl.to("#sh04-am",{{opacity:0,duration:.35}},{t(i_e) - .1});')
        js.append(f'tl.fromTo("#sh04-pm",{{opacity:0}},{{opacity:.6,duration:.35}},{t(i_e) - .1});')

# persistent series bug
body.append(f'<div id="bug" class="clip" data-start="0.4" data-duration="{cuts[-2] - 0.4:.3f}" style="z-index:50"><span id="bug-in">BRAVE IN THE BIBLE <b>#1</b></span></div>')
js.append('tl.fromTo("#bug-in",{opacity:0,x:-30},{opacity:1,x:0,duration:.4,ease:"back.out(2)"},0.4);')

# stickers
for o in ov:
    dur = round(o["e"] - o["s"], 3)
    body.append(f'<div id="{o["id"]}" class="clip sticker tone-{o["tone"]}" data-start="{o["s"]}" data-duration="{dur}" '
                f'style="left:{o["x"]}px;top:{o["y"]}px;z-index:60"><div id="{o["id"]}-in">'
                f'<span style="font-size:{o["size"]}px">{html.escape(o["text"])}</span></div></div>')
    js.append(f'tl.fromTo("#{o["id"]}-in",{{xPercent:-50,yPercent:-50,scale:0,rotation:{o["rot"] - 14}}},'
              f'{{xPercent:-50,yPercent:-50,scale:1,rotation:{o["rot"]},duration:.38,ease:"back.out(2.6)"}},{o["s"]});')
    js.append(f'tl.to("#{o["id"]}-in",{{scale:.0,opacity:0,duration:.16,ease:"power2.in"}},{o["e"] - 0.17:.3f});')
# strike through "THE BIG MISTAKE?" on "boy"
body.append(f'<div id="strike" class="clip" data-start="{t(i_boy2)}" data-duration="{t(i_your) - t(i_boy2) - 0.05:.3f}" '
            f'data-layout-allow-occlusion style="position:absolute;left:250px;top:1056px;width:580px;height:14px;z-index:61"><div id="strike-in" style="width:100%;height:100%;background:#d8432f;border-radius:8px;transform-origin:0 50%"></div></div>')
js.append(f'tl.fromTo("#strike-in",{{scaleX:0,rotation:-4}},{{scaleX:1,rotation:-4,duration:.3,ease:"power2.out"}},{t(i_boy2)});')

# five stones tracker
ps, pe = t(i_five), t(i_laughs) - 0.05
body.append(f'<div id="pebs" class="clip" data-start="{ps}" data-duration="{pe - ps:.3f}" style="position:absolute;left:0;top:1150px;width:1080px;height:120px;z-index:60">'
            + "".join(f'<div class="peb" style="left:{230 + n * 128}px;top:20px"><i id="peb{n}"></i></div>' for n in range(5)) + "</div>")
js.append(f'tl.fromTo("#pebs .peb",{{scale:0}},{{scale:1,duration:.3,stagger:.08,ease:"back.out(2)"}},{ps});')
fills = [t(i_five) + .3, t(i_click), t(i_clack), t(i_bag) - .2, t(i_bag) + .15]
for n, ft in enumerate(fills):
    js.append(f'tl.fromTo("#peb{n}",{{scale:0}},{{scale:1,duration:.2,ease:"back.out(3)"}},{ft:.3f});')

# verse card
vs, ve = t(i_then2), cuts[9] - 0.1
words = "".join(f'<span id="vw{n}" class="w{" r" if tok in RED else ""}">{"“" if n == 0 else ""}{html.escape(tok)}{"”" if n == 27 else ""}</span>' for n, tok in enumerate(KJV))
body.append(f'<div id="card" class="clip" data-start="{vs}" data-duration="{ve - vs:.3f}" style="z-index:70"><div class="ref">1 SAMUEL 17:45 · KJV</div><p>{words}</p></div>')
js.append(f'tl.fromTo("#card",{{y:120,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.6)"}},{vs});')
for n in range(28):
    js.append(f'tl.fromTo("#vw{n}",{{opacity:.12,y:6}},{{opacity:1,y:0,duration:.18}},{t(i_thou + n):.3f});')
js.append(f'tl.to("#card",{{y:80,opacity:0,duration:.3,ease:"power2.in"}},{ve - 0.32:.3f});')

# thud flash
body.append(f'<div id="flash" class="clip" data-start="{t(i_thud)}" data-duration="0.3" style="z-index:80"></div>')
js.append(f'tl.fromTo("#flash",{{opacity:.85}},{{opacity:0,duration:.28,ease:"power2.out"}},{t(i_thud)});')

# end card
es = cuts[-2]
i_whats = find("what's")
i_send = find("send")
body.append(f'<div id="end1" class="clip" data-start="{t(i_whats) - 0.1:.3f}" data-duration="{END - t(i_whats) + 0.1:.3f}" style="z-index:90"><div id="end1-in"><div class="ask">WHAT’S YOUR<br>GIANT?</div><div class="sub">Ask your kids tonight</div></div></div>')
js.append(f'tl.fromTo("#end1-in",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},{t(i_whats) - 0.1:.3f});')
body.append(f'<div id="end2" class="clip" data-start="{t(i_send):.3f}" data-duration="{END - t(i_send):.3f}" style="z-index:90"><span id="end2-in">SEND THIS TO A KID<br>WHO FEELS SMALL</span></div>')
js.append(f'tl.fromTo("#end2-in",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(2)"}},{t(i_send):.3f});')
body.append(f'<div id="arrow" class="clip" data-start="{t(i_send) + .4:.3f}" data-duration="{END - t(i_send) - .4:.3f}" style="z-index:90">'
            '<svg viewBox="0 0 140 170" width="140" height="170"><path id="arrow-p" d="M20 10 C 90 40, 110 90, 70 150" fill="none" stroke="#fff6e5" stroke-width="12" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="220"/>'
            '<path id="arrow-h" d="M45 128 L70 152 L96 126" fill="none" stroke="#fff6e5" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" opacity="0"/></svg></div>')
js.append(f'tl.fromTo("#arrow-p",{{strokeDashoffset:220}},{{strokeDashoffset:0,duration:.5,ease:"power2.out"}},{t(i_send) + .4:.3f});')
js.append(f'tl.fromTo("#arrow-h",{{opacity:0}},{{opacity:1,duration:.15}},{t(i_send) + .85:.3f});')
body.append(f'<div id="end3" class="clip" data-start="{es + .3:.3f}" data-duration="{END - es - .3:.3f}" style="z-index:90">Brave in the Bible · #1 · 1 Samuel 17 (KJV)</div>')

story = f"""<template>
  <style>{CSS}{FXCSS}</style>
  <div id="root" data-composition-id="story" data-width="1080" data-height="1920">
    {chr(10).join(body)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(js)}
    window.__timelines["story"] = tl;
  </script>
</template>
"""
(F / "compositions").mkdir(exist_ok=True)
(F / "compositions/story.html").write_text(story)

index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #20140a; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="story" data-composition-id="story" data-composition-src="compositions/story.html" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{END}" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
(F / "index.html").write_text(index)
print(f"built: {len(shots)} shots, {len(ov)} stickers, {END:.2f}s, verse {vs:.2f}-{ve:.2f}")
