#!/usr/bin/env python3
"""Write svg/jonah.yaml for x25 v2 (narrated, ~1:40) from work/lines.json (real timings), or estimates with no audio yet.

usage: python3 make_yaml.py [--estimate]
Every shot, callout and music cue is anchored to a line's start (s) or end (e). Line numbers follow work/plan.json (16 lines):
 0 J 4:3 hook | 1-2 N Nineveh repents, God spares, Jonah angry | 3 J 4:2 | 4 G 4:4 | 5-6 N booth, gourd
 [5.6 s wordless night] | 7-8 N worm, east wind | 9 J 4:8 | 10 G 4:9a | 11 J 4:9b | 12-13 G 4:10-11
 [4.8 s silent verse card 4:11] | 14-15 N ending + "what's your gourd?" | comment card
v1 (30 s, no narrator) is kept in work/v1/.
"""
import json, pathlib, sys

W = pathlib.Path(__file__).resolve().parent
P = W.parent
est = "--estimate" in sys.argv or not (W / "lines.json").exists()
plan = json.load(open(W / "plan.json"))
if est:   # ~14 chars/s, plan pauses
    texts = {r: open(W / f"script_{r}.txt").read().split() for r in ("narrator", "jonah", "god")}
    t, L = plan["lead"], []
    for ln in plan["lines"]:
        t += ln["pause"]
        txt = " ".join(texts[ln["who"]][ln["w"][0]:ln["w"][1] + 1])
        d = max(.8, len(txt) / 14)
        L.append({"who": ln["who"], "s": round(t, 2), "e": round(t + d, 2), "text": txt}); t += d + .1
    dur = t + plan["tail"]
else:
    L = json.load(open(W / "lines.json"))
    dur = json.load(open(W / "vo_tx.json"))["duration"]
assert len(L) == 16, len(L)
s = lambda k, d=0.0: round(L[k]["s"] + d, 2)
e = lambda k, d=0.0: round(L[k]["e"] + d, 2)
mid = lambda k: round((L[k]["s"] + L[k]["e"]) / 2, 2)
TAIL = 5.6
END = None
at = lambda k, f: round(L[k]["s"] + (L[k]["e"] - L[k]["s"]) * f, 2)

END = round(dur + TAIL - .1, 2)
CU = "cam: {z: [2.0, 2.08], y: [1160, 1150]}"
TWO = "cam: {z: [1.3, 1.36], y: [1330, 1320]}"
WIDE = "cam: {z: [1.0, 1.06], y: [1250, 1230]}"
J_CU = "jonah: [540, 2080, 1.85]"
J_BOOTH = "jonah: [560, 1880, 0.95]"

shots = []


def shot(id, t, scene, mood, cam, chars="", do=(), fx=(), sfx=(), cut=False):   # soft 0.25 s dissolves everywhere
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


def talk(k, a=None, b=None, who="jonah"):
    return f"{who} talk {a if a is not None else s(k)} {b if b is not None else e(k)}"


# 0 hook: Jonah outside the colourful city, already furious (JONAH 4:3)
shot("hook", 0, "nineveh_day", "midday", "cam: {z: [2.0, 2.1], y: [1160, 1145]}", J_CU,
     [talk(0, .05), f"jonah look 0 {e(0, .2)} y=-6", f"jonah shake_head {e(0, .05)} {e(0, .5)}"],
     ["motes 0 {} x=880 y=300 n=8 color=#fff3b0".format(e(0, .5))], sfx=["syn_toll 0 -12", "syn_taiko 0.05 -16"])
# 1 a day earlier: Jonah preached, the city bowed in sackcloth (JONAH 3:5)
shot("preached", s(1, -.3), "nineveh_day", "midday", "cam: {z: [1.0, 1.1], y: [1300, 1260]}", "jonah: [170, 1890, 0.8]",
     ["jonah point {} {}".format(s(1, -.3), mid(1)), "jonah talk {} {}".format(s(1, -.1), at(1, .45))],
     [f"motes {s(1, -.3)} {e(1, .2)} x=540 y=900 n=10 color=#fff3b0"], [f"syn_whoosh {s(1, -.3)} -13"])
# 2 God spared them; Jonah was very angry (JONAH 3:10, 4:1)
shot("spared", s(2, -.3), "nineveh_day", "glory", "cam: {z: [1.25, 1.12], y: [1250, 1250]}",
     fx=[f"motes {s(2, -.3)} {at(2, .6)} x=540 y=800 n=18 color=#fff3b0"], sfx=[f"syn_sparkle {s(2)} -11"])
shot("angry", at(2, .62), "nineveh_day", "midday", CU, J_CU, ["jonah shake_head {} {}".format(at(2, .62), e(2, .3)), f"jonah look {at(2, .62)} {e(2, .3)} x=-5"],
     sfx=[f"syn_impact {at(2, .7)} -10"])
# 3 Jonah: I knew that thou art a gracious God (JONAH 4:2)
shot("knew", s(3, -.25), "nineveh_day", "midday", "cam: {z: [1.9, 1.98], y: [1170, 1160]}", "jonah: [560, 2080, 1.85]",
     [talk(3), f"jonah look {s(3, -.25)} {e(3, .2)} y=-5"], sfx=[f"syn_swish {s(3, -.25)} -16"])
# 4 God: Doest thou well to be angry? (JONAH 4:4)
shot("god_q", s(4, -.4), "heaven_light", "glory", "cam: {z: [1.0, 1.08], y: [1250, 1230]}", "jonah: [540, 1840, 0.5]",
     [f"jonah look {s(4, -.4)} {e(4, .6)} y=-8"],
     [f"rays {s(4, -.4)} {e(4, .6)} x=540 y=700", f"motes {s(4, -.4)} {e(4, .6)} x=540 y=900 n=14 color=#fff3b0"], [f"syn_bell {s(4, -.2)} -11"])
# 5 Jonah didn't answer: the booth east of the city (JONAH 4:5)
shot("booth", s(5, -.3), "jonah_hill", "midday", "cam: {z: [1.0, 1.06], y: [1250, 1235]}", "jonah: [180, 1880, 0.95]",
     ["jonah walk {} {}".format(s(5, -.3), at(5, .7)), "jonah move {} {} x=560 e=lin".format(s(5, -.3), at(5, .7)),
      f"jonah look {at(5, .7)} {e(5, .3)} x=-6 y=2"], sfx=[f"syn_whoosh {s(5, -.3)} -14"])
# 6 the LORD God prepared a gourd; Jonah exceeding glad (JONAH 4:6)
shot("gourd", s(6, -.3), "gourd_green", "midday", "cam: {z: [1.0, 1.08], y: [1250, 1220]}",
     fx=[f"motes {s(6, -.3)} {mid(6)} x=560 y=1300 n=12 color=#e8ffb0", f"sparkle {s(6, .3)} x=560 y=1330", f"sparkle {s(6, .9)} x=760 y=1180"], sfx=[f"syn_sparkle {s(6)} -12"])
shot("glad", mid(6), "jonah_hill", "midday", TWO, J_BOOTH, [f"jonah happy {mid(6)} {e(6, .6)}", f"jonah look {mid(6)} {e(6, .6)} y=-6"])
# wordless: night under the gourd, then sunrise
shot("night", e(6, .7), "jonah_hill_night", "midday", "cam: {z: [1.0, 1.1], y: [1250, 1240]}", J_BOOTH,
     [f"jonah look {e(6, .7)} {s(7, -2.6)} y=8"], [f"motes {e(6, .7)} {s(7, -2.6)} x=820 y=420 n=10 color=#eafcff"],
     [f"syn_wind {e(6, .7)} -18"])
shot("sunrise", s(7, -2.5), "jonah_hill_dawn", "midday", "cam: {z: [1.08, 1.0], y: [1250, 1260]}", J_BOOTH,
     [f"jonah look {s(7, -2.5)} {s(7)} y=4"], [f"motes {s(7, -2.5)} {s(7)} x=240 y=1150 n=8 color=#fff0c0"])
# 7 God prepared a worm; the gourd withered (JONAH 4:7)
shot("worm", s(7, -.1), "gourd_dawn", "midday", "cam: {z: [1.25, 1.4], y: [1250, 1290]}", "worm: [150, 1450, 3.0]",
     [f"worm move {s(7, -.1)} {at(7, .6)} x=480 y=1268 e=lin"], sfx=[f"syn_impact {at(7, .2)} -12"])
shot("wither", at(7, .62), "gourd_dry", "midday", "cam: {z: [1.3, 1.15], y: [1270, 1250]}", sfx=[f"syn_toll {at(7, .65)} -14"])
# 8 a vehement east wind, the sun on Jonah's head (JONAH 4:8)
shot("wind", s(8, -.25), "jonah_hill_bare", "midday", "cam: {z: [1.05, 1.15], y: [1250, 1240]}", J_BOOTH,
     [f"jonah sad {s(8, -.25)} {e(8, .3)}", f"jonah look {s(8, -.25)} {e(8, .3)} x=-4 y=6"],
     [f"shake {s(8)} {at(8, .5)}", f"motes {s(8)} {e(8, .3)} x=900 y=1500 n=16 color=#ffd890", f"dust {s(8, .2)} x=760 y=1880 spread=160"], [f"syn_wind {s(8, -.25)} -10"])
# 9 Jonah: It is better for me to die than to live (JONAH 4:8)
shot("die", s(9, -.25), "jonah_hill_bare", "midday", CU, J_CU, [talk(9), f"jonah look {s(9, -.25)} {e(9, .3)} y=6", f"jonah sad {e(9, .05)} {s(10, -.36)}"], sfx=[f"syn_heartbeat {s(9, -.2)} -14"])
# 10 God: Doest thou well to be angry for the gourd? (JONAH 4:9)
shot("god_q2", s(10, -.35), "heaven_light", "glory", "cam: {z: [1.08, 1.0], y: [1240, 1250]}", "jonah: [540, 1840, 0.5]",
     [f"jonah look {s(10, -.35)} {e(10, .4)} y=-8"],
     [f"rays {s(10, -.35)} {e(10, .4)} x=540 y=700", f"motes {s(10, -.35)} {e(10, .4)} x=540 y=900 n=14 color=#fff3b0"], [f"syn_bell {s(10, -.2)} -12"])
# 11 Jonah: I do well to be angry, even unto death (JONAH 4:9)
shot("push", s(11, -.2), "jonah_hill_bare", "midday", "cam: {z: [2.0, 2.12], y: [1160, 1140]}", J_CU,
     [talk(11), f"jonah shake_head {e(11, .05)} {e(11, .45)}"], sfx=[f"syn_impact {s(11, .1)} -10"])
# 12 God: Thou hast had pity on the gourd (JONAH 4:10)
shot("pity", s(12, -.35), "heaven_light", "glory", "cam: {z: [1.0, 1.08], y: [1250, 1230]}", "jonah: [540, 1840, 0.5]",
     [f"jonah look {s(12, -.35)} {e(12, .3)} y=-8"],
     [f"rays {s(12, -.35)} {e(12, .3)} x=540 y=700", f"motes {s(12, -.35)} {e(12, .3)} x=540 y=900 n=12 color=#fff3b0"])
# 13 payoff: And should not I spare Nineveh, that great city? (JONAH 4:11)
shot("reveal", s(13, -.3), "nineveh_dusk", "midday", "cam: {z: [1.25, 1.0], y: [1250, 1260]}", "jonah: [880, 1880, 0.7, -1]",
     [f"jonah look {s(13, -.3)} {e(13, 1)} x=-6 y=-2"], [f"motes {s(13, -.3)} {s(14, -.2)} x=540 y=1000 n=18 color=#ffe7a0"], [f"syn_riser {s(13, -1.6)} -16", f"syn_bell {s(13, .1)} -10"])
# the ending, then the verse card last
shot("ends", s(14, -.3), "nineveh_dusk", "midday", "cam: {z: [1.0, 1.12], y: [1250, 1300]}", "jonah: [880, 1880, 0.7, -1]",
     [f"jonah look {s(14, -.3)} {e(14, .3)} x=-6 y=-2"], sfx=[f"syn_whoosh {s(14, -.3)} -14"])
shot("yours", s(15, -.25), "gourd_dry", "midday", "cam: {z: [1.15, 1.3], y: [1250, 1270]}",
     fx=[f"motes {s(15, -.25)} {e(15, .4)} x=540 y=1100 n=10 color=#fff3b0"], sfx=[f"syn_sparkle {s(15)} -12"])
shot("card", e(15, .45), "nineveh_close", "midday", "cam: {z: [1.0, 1.05], y: [1250, 1238]}",
     fx=[f"motes {e(15, .45)} {END} x=540 y=1250 n=14 color=#ffe7a0"], sfx=[f"syn_bell_low {e(15, .5)} -14"])

V411 = ("And should not I spare Nineveh, that great city, wherein are more than sixscore thousand persons "
        "that cannot discern between their right hand and their left hand; and also much cattle?")
C = [  # faces sit low in close-ups: keep text at y <= 520
    f'{{fx: slam, text: "ANGRY AT MERCY?", from: 0.4, to: {at(0, .55)}, y: 430, size: 70, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:3", from: 0.05, to: {e(0, .2)}, y: 120, size: 40, color: gold}}',
    f'{{fx: fade, text: "A DAY EARLIER", label: "Jonah 3:5", from: {s(1, -.1)}, to: {at(1, .5)}, y: 330, size: 64, color: cream}}',
    f'{{fx: fade, text: "JONAH 3:10", from: {s(2)}, to: {at(2, .6)}, y: 120, size: 40, color: gold}}',
    f'{{fx: stamp, text: "VERY ANGRY", from: {at(2, .72)}, to: {e(2, .3)}, y: 420, size: 80, color: red}}',
    f'{{fx: fade, text: "JONAH 4:2", from: {s(3)}, to: {e(3, .2)}, y: 120, size: 40, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:4", from: {s(4, -.2)}, to: {e(4, .4)}, y: 230, size: 40, color: gold}}',
    f'{{fx: words, text: "{L[4]["text"]}", from: {s(4)}, to: {e(4, .5)}, y: 400, color: "#ffffff"}}',
    f'{{fx: fade, text: "JONAH 4:5", from: {s(5)}, to: {e(5, .2)}, y: 120, size: 40, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:6", from: {s(6)}, to: {e(6, .3)}, y: 120, size: 40, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:7", from: {s(7)}, to: {e(7, .2)}, y: 120, size: 40, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:8", from: {s(8)}, to: {e(9, .2)}, y: 120, size: 40, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:9", from: {s(10, -.2)}, to: {e(11, .3)}, y: 120, size: 40, color: gold}}',
    f'{{fx: words, text: "{L[10]["text"]}", from: {s(10)}, to: {e(10, .3)}, y: 400, color: "#ffffff"}}',
    f'{{fx: fade, text: "JONAH 4:10", from: {s(12, -.2)}, to: {e(12, .2)}, y: 230, size: 40, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:11", from: {s(13, -.2)}, to: {e(13, .3)}, y: 120, size: 40, color: gold}}',
    f'{{fx: slam, text: "WHAT\'S YOUR GOURD?", from: {s(15, .1)}, to: {e(15, .3)}, y: 420, size: 66, color: gold}}',
    f'{{fx: fade, text: "JONAH 4:11", from: {e(15, .55)}, to: {END}, y: 230, size: 64, color: gold}}',
    f'{{fx: words, text: "{V411}", from: {e(15, .6)}, to: {END}, y: 640, color: "#ffffff"}}',
]
music = [f"0 hook_minor 0.8", f"{s(1, -.3)} prophecy 0.8", f"{s(2, -.3)} glory 0.85", f"{at(2, .62)} tense 0.85",
         f"{s(4, -.4)} prophecy 0.85", f"{s(5, -.3)} tense 0.8", f"{s(6, -.3)} warm 0.85", f"{e(6, .7)} dream 0.8",
         f"{s(7, -2.5)} rise 0.7", f"{s(7, -.1)} dread 0.85", f"{s(8, -.25)} war 0.8", f"{s(9, -.25)} tears 0.85",
         f"{s(10, -.35)} prophecy 0.85", f"{s(11, -.2)} tense 0.9", f"{s(12, -.35)} tender 0.85", f"{s(13, -.3)} glory 0.95",
         f"{s(14, -.3)} promise 0.8", f"{s(15, -.25)} tender 0.9", f"{e(15, .45)} glory 0.85"]
yaml = f'''title: "Doest Thou Well To Be Angry (Jonah 4)"
out: build
narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {round(dur, 2)}}}
caption_style: story
emph: [die, angry, believed, spared, gourd, glad, worm, withered, death, pity, spare, Nineveh, question, answer, people]
music:
  volume: 0.45
  cap: 0.45
  duck_ratio: 4
  gain_db: 2
  synth: [{", ".join(json.dumps(m) for m in music)}]
tail: {TAIL}
meta: {{outcome: "Jonah grieves a gourd that grew in a night; God asks about a city full of people", setting: "colourful Nineveh by day, a sunny hill east of the city under a gourd booth, a moonlit night, a hot east wind, Nineveh at dusk", hook: "O LORD, take, I beseech thee, my life from me"}}
log:
  scripture: "Jonah 4:3 (opening 'Therefore now' dropped), 4:2 (Jonah's quote from 'I knew'), 4:4, 4:8 (Jonah's words), 4:9, 4:10-11 (God's words to 'that great city'; card to 'much cattle'), KJV word for word; narrator paraphrases 3:5, 3:10, 4:1, 4:5-8 using KJV phrases"
  angle: "the gourd against the city: we grieve small comforts while God grieves for people"
  edits: "v2 at the user's request: narrator + lip-synced Jonah and God (voice and light), bright palette, 5.6 s wordless night, 4 s+ verse card 4:11 last, soft dissolves, no comment card"
  cta: "none on video; what's-your-gourd question and share line in the caption (no links, no brand)"
cast:
  jonah: {{puppet: jonah}}
  worm: {{prop: worm}}
callouts:
''' + "".join(f"  - {c}\n" for c in C) + "shots:\n" + "\n".join(shots) + "\n"
open(P / "svg/jonah.yaml", "w").write(yaml)
print(("ESTIMATED" if est else "real"), "timings; duration", round(dur, 1), "s;", len(shots), "shots")
