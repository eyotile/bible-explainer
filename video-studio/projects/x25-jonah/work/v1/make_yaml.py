#!/usr/bin/env python3
"""Write svg/jonah.yaml for x25 from work/lines.json (real timings), or from estimates when there is no audio yet.

usage: python3 make_yaml.py [--estimate]
Lines (plan.json): 0 Jonah hook (4:3), 1 God "Doest thou well to be angry?" (4:4), [wordless 7 s],
2 Jonah "I do well to be angry, even unto death." (4:9), 3 God "And should not I spare Nineveh, that great city?" (4:11).
Every shot, callout and music cue is anchored to a line's start (s) or end (e).
"""
import json, pathlib, sys

W = pathlib.Path(__file__).resolve().parent
P = W.parent
est = "--estimate" in sys.argv or not (W / "lines.json").exists()
if est:
    plan = json.load(open(W / "plan.json"))
    texts = {"jonah": open(W / "script_jonah.txt").read().split(), "god": open(W / "script_god.txt").read().split()}
    t, L = plan["lead"], []
    for ln in plan["lines"]:
        t += ln["pause"]
        txt = " ".join(texts[ln["who"]][ln["w"][0]:ln["w"][1] + 1])
        d = max(.8, len(txt) / 15)
        L.append({"who": ln["who"], "s": round(t, 2), "e": round(t + d, 2), "text": txt}); t += d + .1
    dur = t + plan["tail"]
else:
    L = json.load(open(W / "lines.json"))
    dur = json.load(open(W / "vo_tx.json"))["duration"]
assert len(L) == 4, len(L)
s = lambda k, d=0.0: round(L[k]["s"] + d, 2)
e = lambda k, d=0.0: round(L[k]["e"] + d, 2)

CU = "cam: {z: [2.0, 2.08], y: [1160, 1150]}"
WIDE = "cam: {z: [1.0, 1.07], y: [1250, 1235]}"
shots = []


def shot(id, t, scene, mood, cam, chars="", do=(), fx=(), sfx=(), cut=True):
    y = [f"  - id: {id}", f"    scene: {scene}"] + ([f"    mood: {mood}"] if mood else []) + [f"    from: {t}"]
    if cut:
        y.append("    cut: hard")
    y.append("    " + cam)
    if chars:
        y.append(f"    chars: {{{chars}}}")
    for k, v in (("do", do), ("fx", fx), ("sfx", sfx)):
        if v:
            y.append(f"    {k}: [{', '.join(v)}]")
    shots.append("\n".join(y))


J_CU = "jonah: [540, 2080, 1.85]"
# 1. hook, wide: Jonah under the gourd booth, Nineveh small on the plain, white-hot sun (conflict in one picture)
shot("wide", 0, "jonah_hill", "midday", WIDE, "jonah: [560, 1880, 0.95]",
     [f"jonah talk {s(0)} 1.8", "jonah look 0 1.8 y=-4"], ["motes 0 1.8 x=820 y=420 n=8 color=#fff3c4"], ["syn_toll 0 -12"], cut=False)
# 2. hook, close-up: crying out at the sky
shot("hook_cu", 1.8, "jonah_hill", "midday", CU, J_CU,
     [f"jonah talk 1.8 {e(0)}", f"jonah look 1.8 {e(0, .5)} y=-7", f"jonah shake_head {s(0, 3.2)} {s(0, 4.4)}"])
# 3. God: light only, no figure
shot("god_q", e(0, .5), "heaven_light", "glory", "cam: {z: [1.0, 1.08], y: [960, 940]}", "jonah: [540, 1840, 0.5]",
     [f"jonah look {e(0, .5)} {e(1, .35)} y=-8"], [f"rays {e(0, .5)} {e(1, .35)} x=540 y=120", f"motes {e(0, .5)} {e(1, .35)} x=540 y=700 n=14 color=#fff6d8"], [f"syn_sparkle {s(1, -.1)} -14"])
# 4-8. WORDLESS: Jonah looks up, the worm, the withering, the sun beats down, Jonah fumes
shot("look_up", e(1, .35), "jonah_hill", "midday", CU, J_CU, [f"jonah look {e(1, .35)} {e(1, 1.4)} y=-8 x=3", f"jonah nod {e(1, .7)} {e(1, 1.2)}"])
shot("worm", e(1, 1.4), "gourd_green", "midday", "cam: {z: [1.2, 1.38], y: [1300, 1290]}", "worm: [150, 1450, 3.0]",
     [f"worm move {e(1, 1.4)} {e(1, 3.3)} x=480 y=1268 e=lin", f"worm walk {e(1, 1.4)} {e(1, 3.3)}"], [], [f"syn_hit {e(1, 3.2)} -10"])
shot("wither", e(1, 3.4), "gourd_dry", "midday", "cam: {z: [1.25, 1.12], y: [1250, 1260]}", "",
     [], [f"motes {e(1, 3.4)} {e(1, 4.8)} x=600 y=900 n=10 color=#ffd08a"], [f"syn_swish {e(1, 3.45)} -14"])
shot("scorch", e(1, 4.8), "jonah_hill_bare", "golden", "cam: {z: [1.0, 1.1], y: [1250, 1230]}", "jonah: [560, 1880, 0.95]",
     [f"jonah sad {e(1, 4.8)} {e(1, 6.4)}", f"jonah look {e(1, 4.8)} {e(1, 6.4)} y=-6"],
     [f"motes {e(1, 4.8)} {e(1, 6.4)} x=820 y=400 n=12 color=#fff0b0"], [f"syn_wind {e(1, 4.8)} -16"])
shot("fume", e(1, 6.4), "jonah_hill_bare", "golden", CU, J_CU,
     [f"jonah shake_head {e(1, 6.5)} {s(2, -.2)}", f"jonah talk {s(2)} {e(2)}", f"jonah look {s(2)} {e(2)} y=-8"])
# 9. PAYOFF: wide reveal of Nineveh at dusk, warm windows and families; God's tender question
shot("city", e(2, .55), "nineveh_dusk", "dusk", "cam: {z: [1.0, 1.1], y: [1200, 1180]}", "jonah: [880, 1880, 0.7]",
     [f"jonah look {e(2, .55)} {e(3)} x=-8"], [f"motes {e(2, .55)} {e(3, .6)} x=540 y=1100 n=16 color=#ffd890"], [f"syn_bell {s(3, -.15)} -12"])
# 10. Jonah's face softens
shot("soften", e(3, .6), "nineveh_dusk", "dusk", CU, J_CU, [f"jonah sad {e(3, .6)} {e(3, 1.3)}", f"jonah happy {e(3, 1.2)} {e(3, 2.3)}", f"jonah look {e(3, .6)} {e(3, 2.2)} x=-6 y=2"])
# 11. verse card over the held city
shot("card", e(3, 2.2), "nineveh_close", "dusk", "cam: {z: [1.0, 1.04], y: [1100, 1090]}", "", [],
     [f"motes {e(3, 2.2)} {e(3, 6.4)} x=540 y=1150 n=12 color=#ffd890"])

callouts = [
    f'  - {{fx: fade, text: "JONAH 4:3", from: {s(0)}, to: {e(0)}, y: 120, size: 40, color: gold}}',
    f'  - {{fx: fade, text: "JONAH 4:4", from: {s(1)}, to: {e(1)}, y: 120, size: 40, color: gold}}',
    f'  - {{fx: fade, text: "JONAH 4:9", from: {s(2)}, to: {e(2)}, y: 120, size: 40, color: gold}}',
    f'  - {{fx: fade, text: "JONAH 4:11", from: {s(3)}, to: {e(3)}, y: 120, size: 40, color: gold}}',
    f'  - {{fx: fade, text: "JONAH 4:11", from: {e(3, 2.3)}, to: {e(3, 6.3)}, y: 230, size: 64, color: gold}}',
    f'  - {{fx: words, text: "And should not I spare Nineveh, that great city, wherein are more than sixscore thousand persons that cannot discern between their right hand and their left hand…", from: {e(3, 2.35)}, to: {e(3, 6.3)}, y: 640, color: "#ffffff"}}',
]
music = [f"0 hook_minor 0.8", f"{e(0, .5)} prophecy 0.8", f"{e(1, .35)} dread 0.8", f"{e(1, 4.8)} tense 0.85",
         f"{e(2, .55)} tender 0.9", f"{e(3, .6)} promise 0.85"]
tail = round(e(3, 6.4) - dur, 2)
yaml = f'''title: "Doest Thou Well To Be Angry (Jonah 4)"
out: build
narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {dur}}}
caption_style: story
emph: [die, angry, death, spare, Nineveh]
music:
  volume: 0.45
  cap: 0.45
  duck_ratio: 4
  gain_db: 1
  synth: {json.dumps(music)}
tail: {tail}
meta: {{outcome: "Jonah grieves a gourd that grew in a night; God asks about a city full of families", setting: "a hot hill east of Nineveh under a gourd booth; Nineveh at dusk", hook: "O LORD, take, I beseech thee, my life from me"}}
log:
  scripture: "Jonah 4:3 (trimmed: 'Therefore now,' dropped), 4:4, 4:9 (Jonah's answer only), 4:11 (spoken to 'that great city'; card to 'their left hand'), KJV word for word"
  angle: "the gourd against the city: we grieve small comforts while God grieves for people"
  edits: "batch-4 playbook v2: defiant dialogue, hook at 0.0 s, no narrator, 7 s wordless worm-and-wither stretch, God as light only, 4 s verse card, no comment card"
  cta: "none on video; caption carries a specific share line"
cast:
  jonah: {{puppet: jonah}}
  worm: {{prop: worm}}
callouts:
{chr(10).join(callouts)}
shots:
{chr(10).join(shots)}
'''
(P / "svg").mkdir(exist_ok=True)
open(P / "svg/jonah.yaml", "w").write(yaml)
print(("ESTIMATE " if est else "") + f"dur {dur}  end {e(3, 6.4)}  tail {tail}")
for k, l in enumerate(L):
    print(k, l["who"], l["s"], l["e"], l["text"])
