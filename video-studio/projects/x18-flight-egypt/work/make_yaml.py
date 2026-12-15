#!/usr/bin/env python3
"""Write svg/flight.yaml for x18 from work/lines.json (real timings), or from estimates when there is no audio yet.

usage: python3 make_yaml.py [--estimate]
Every shot, callout and music cue is anchored to a line's start (s) or end (e), so a new voice take only needs
dialogue.py + this script again. Line numbers follow work/plan.json (22 lines).
"""
import json, pathlib, sys

W = pathlib.Path(__file__).resolve().parent
P = W.parent
est = "--estimate" in sys.argv or not (W / "lines.json").exists()
if est:   # ~13 chars/s after tempo, plan pauses
    plan = json.load(open(W / "plan.json"))
    texts = {}
    for r in ("narrator", "angel", "herod", "joseph", "mary"):
        texts[r] = json.load(open(W / f"kie/vo_{r}.json"))["dialogue_turns"][0]["text"].split()
    t, L = plan["lead"], []
    for ln in plan["lines"]:
        t += ln["pause"]
        txt = " ".join(texts[ln["who"]][ln["w"][0]:ln["w"][1] + 1])
        d = max(.8, len(txt) / 13)
        L.append({"who": ln["who"], "s": round(t, 2), "e": round(t + d, 2), "text": txt}); t += d + .1
    dur = t + plan["tail"]
else:
    L = json.load(open(W / "lines.json"))
    dur = json.load(open(W / "vo_tx.json"))["duration"]
assert len(L) == 22, len(L)
s = lambda k, d=0.0: round(L[k]["s"] + d, 2)
e = lambda k, d=0.0: round(L[k]["e"] + d, 2)
mid = lambda k: round((L[k]["s"] + L[k]["e"]) / 2, 2)

CU = "cam: {z: [2.0, 2.08], y: [1160, 1150]}"          # head-and-shoulders: puppet 1.85 at y 2080 -> head in the lower-middle, text fits above
TWO = "cam: {z: [1.15, 1.2], y: [1300, 1290]}"
WIDE = "cam: {z: [1.0, 1.06], y: [1250, 1230]}"


def cu(who, x=540, flip=False):
    return f"{who}: [{x}, 2080, 1.85{', -1' if flip else ''}]"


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


def talk(who, k, a=None, b=None):
    return f"{who} talk {a if a is not None else s(k)} {b if b is not None else e(k)}"


# 0 hook: the family slipping away under the moon
shot("hook", 0, "desert_moon", "night", "cam: {z: [1.2, 1.05], y: [1300, 1300]}",
     "donkey: [160, 1880, 0.95], joseph: [330, 1870, 0.95], mary: [470, 1870, 0.95]",
     ["donkey walk start end", "donkey move start end x=520 e=lin", "joseph walk start end", "joseph move start end x=690 e=lin",
      "mary walk start end", "mary move start end x=830 e=lin"], ["motes start end x=780 y=380 n=8 color=#dfe8ff"],
     ["syn_wind 0 -16"], cut=False)
# 1 Herod's false request
shot("herod", s(1, -.2), "palace_night", "lamp", CU, cu("herod"),
     [talk("herod", 1), f"herod look {s(1, -.2)} {e(2, 0)} x=4 y=1"], sfx=[f"syn_toll {s(1, -.1)} -12"])
# 2 he lied / Joseph sleeps
shot("lie", s(2, -.15), "palace_night", "lamp", "cam: {z: [1.5, 1.62], y: [1250, 1230]}", cu("herod"),
     [f"herod look {s(2, -.15)} {mid(2)} x=-6 y=3"], sfx=[f"syn_impact {s(2, .05)} -10"])
shot("dream", mid(2), "house_inside", "night", WIDE, "joseph: [540, 1880, 1.1]",
     [f"joseph look {mid(2)} {e(2, .3)} y=8"], ["motes {} {} x=540 y=900 n=8 color=#cfe0ff".format(mid(2), e(2, .3))])
# 3 the angel's warning (MATTHEW 2:13), split close-up / wide
shot("angel1", s(3, -.3), "angel_sky", "night", "cam: {z: [2.0, 2.05], y: [1085, 1080]}", cu("angel"),
     [talk("angel", 3, s(3), mid(3)), f"angel look {s(3, -.3)} {mid(3)} y=2"],
     [f"rays {s(3, -.3)} {mid(3)} x=540 y=700", f"motes {s(3, -.3)} {mid(3)} x=540 y=900 n=14 color=#fff3b0"], [f"syn_sparkle {s(3, -.2)} -10"])
shot("angel2", mid(3), "house_inside", "night", TWO, "joseph: [360, 1880, 1.2], angel: [720, 1880, 1.2, -1]",
     [talk("angel", 3, mid(3), e(3)), f"joseph look {mid(3)} {e(3, .3)} x=6 y=-3"],
     [f"rays {mid(3)} {e(3, .3)} x=720 y=900", f"motes {mid(3)} {e(3, .3)} x=720 y=1100 n=10 color=#fff3b0"])
# 4-6 waking Mary
shot("wake", s(4, -.25), "house_inside", "lamp", CU, cu("joseph"), [talk("joseph", 4), f"joseph look {s(4, -.25)} {e(4, .2)} x=-5"],
     sfx=[f"syn_heartbeat {s(4, -.25)} -12"])
shot("mary_tonight", s(5, -.15), "house_inside", "lamp", CU, cu("mary", flip=True), [talk("mary", 5), "mary sad {} {}".format(s(5, -.15), e(5, .15))])
shot("leave_now", s(6, -.15), "house_inside", "lamp", TWO, "joseph: [380, 1880, 1.2], mary: [700, 1880, 1.2, -1]",
     [talk("joseph", 6), f"mary sad {s(6, -.15)} {e(6, .3)}", f"joseph look {s(6, -.15)} {e(6, .3)} x=6"])
# 7 by night into Egypt (MATTHEW 2:14)
shot("flight", s(7, -.3), "desert_moon", "night", "cam: {z: [1.1, 1.0], y: [1300, 1300]}",
     "donkey: [140, 1880, 0.95], joseph: [310, 1870, 0.95], mary: [450, 1870, 0.95]",
     ["donkey walk start end", "donkey move start end x=430 e=lin", "joseph walk start end", "joseph move start end x=600 e=lin",
      "mary walk start end", "mary move start end x=740 e=lin"], sfx=[f"syn_whoosh {s(7, -.3)} -12"])
shot("mary_road", s(8, -.2), "desert_moon", "night", CU, cu("mary", flip=True), [talk("mary", 8), f"mary sad {s(8, -.2)} {e(8, .2)}", f"mary look {s(8, -.2)} {e(8, .2)} x=-4"])
shot("joseph_road", s(9, -.15), "desert_moon", "night", CU, cu("joseph"), [talk("joseph", 9), f"joseph look {s(9, -.15)} {e(9, .3)} x=-5 y=-2"],
     [f"motes {s(9, -.15)} {e(9, .3)} x=540 y=700 n=8 color=#dfe8ff"])
# 10 Bethlehem's grief: no people, no violence
shot("rama", s(10, -.4), "bethlehem_mourning", "night", "cam: {z: [1.0, 1.1], y: [1150, 1180]}", sfx=[f"syn_toll {s(10, -.2)} -14"])
# 11-12 the reveal: silence, then Egypt's dawn (MATTHEW 2:15)
shot("noaccident", s(11, -.3), "egypt_dawn", "dawn", "cam: {z: [1.2, 1.1], y: [1300, 1300]}",
     "donkey: [180, 1880, 0.9], joseph: [360, 1870, 0.9], mary: [500, 1870, 0.9]",
     ["donkey walk start end", "donkey move start end x=330 e=lin", "joseph walk start end", "joseph move start end x=510 e=lin",
      "mary walk start end", "mary move start end x=650 e=lin"])
shot("outofegypt", s(12, -.6), "egypt_dawn", "glory", "cam: {z: [1.0, 1.12], y: [1250, 1200]}",
     "joseph: [400, 1880, 1.05], mary: [660, 1880, 1.05, -1]",
     [f"joseph look {s(12, -.6)} {e(12, .6)} x=-4 y=-6", f"mary look {s(12, -.6)} {e(12, .6)} x=4 y=-6"],
     [f"rays {s(12, -.6)} {e(12, .6)} x=300 y=1060", f"motes {s(12, -.6)} {e(12, .6)} x=540 y=1000 n=16 color=#fff3b0"], [f"syn_bell {s(12)} -10"])
# 13-15 the little room in Egypt
shot("asleep", s(13, -.3), "egypt_room", "dawn", TWO, "manger: [300, 1900, 0.9], mary: [700, 1880, 1.2, -1]",
     [talk("mary", 13), f"mary happy {s(13, -.3)} {e(13, .2)}", f"mary look {s(13, -.3)} {e(13, .2)} x=-7 y=5"],
     [f"motes {s(13, -.3)} {e(13, .2)} x=300 y=1500 n=8 color=#fff3b0"])
shot("nothing_is", s(14, -.15), "egypt_room", "dawn", CU, cu("joseph"), [talk("joseph", 14), f"joseph happy {s(14, -.15)} {e(14, .2)}"])
shot("home_again", s(15, -.2), "egypt_room", "dawn", CU, cu("mary", flip=True), [talk("mary", 15), f"mary sad {s(15, -.2)} {e(15, .4)}", f"mary look {s(15, -.2)} {e(15, .4)} x=-4 y=-3"])
# 16-17 the second dream (MATTHEW 2:20)
shot("again", s(16, -.3), "egypt_room", "night", WIDE, "joseph: [540, 1880, 1.1]", [f"joseph look {s(16, -.3)} {e(16, .3)} y=8"],
     [f"motes {s(16, -.3)} {e(16, .3)} x=540 y=900 n=10 color=#cfe0ff"], [f"syn_sparkle {s(16)} -11"])
shot("angel3", s(17, -.2), "angel_sky", "glory", CU, cu("angel"), [talk("angel", 17), f"angel happy {s(17, -.2)} {e(17, .3)}"],
     [f"rays {s(17, -.2)} {e(17, .3)} x=540 y=700", f"motes {s(17, -.2)} {e(17, .3)} x=540 y=900 n=14 color=#fff3b0"])
# 18-19 going home
shot("going_home", s(18, -.2), "egypt_room", "dawn", CU, cu("joseph"), [talk("joseph", 18), f"joseph happy {s(18, -.2)} {e(18, .2)}"])
shot("finally", s(19, -.15), "egypt_room", "dawn", CU, cu("mary", flip=True), [talk("mary", 19), f"mary happy {s(19, -.15)} {e(19, .4)}"],
     [f"motes {s(19, -.15)} {e(19, .4)} x=540 y=1000 n=10 color=#fff3b0"])
# 20 Nazareth (MATTHEW 2:23)
shot("nazareth", s(20, -.3), "valley_gold", None, "cam: {z: [1.1, 1.0], y: [1300, 1300]}",
     "donkey: [140, 1870, 0.9], joseph: [310, 1860, 0.9], mary: [450, 1860, 0.9]",
     ["donkey walk start end", "donkey move start end x=420 e=lin", "joseph walk start end", "joseph move start end x=590 e=lin",
      "mary walk start end", "mary move start end x=730 e=lin"], [f"rays {s(20, -.3)} {e(20, .3)} x=540 y=900"], [f"syn_whoosh {s(20, -.3)} -12"])
# 21 viewer turn + end card
shot("foryou", s(21, -.3), "desert_moon", "night", "cam: {z: [1.0, 1.12], y: [1250, 1330]}",
     "donkey: [250, 1880, 1.0], joseph: [470, 1880, 1.05], mary: [700, 1880, 1.05, -1]",
     ["joseph happy start end", "mary happy start end", "joseph look start end x=6", "mary look start end x=-6"],
     ["motes start end x=780 y=380 n=12 color=#fff3b0"], [f"syn_sparkle {s(21, .2)} -11"])

C = [  # callouts (faces sit low in wides, at y ~1000-1200 in close-ups: keep text at y <= 520)
    f'{{fx: slam, text: "MIDNIGHT ESCAPE", from: {round(L[0]["e"] - 1.1, 2)}, to: {s(1, -.25)}, y: 480, size: 84, color: gold}}',
    f'{{fx: fade, text: "KING HEROD", label: "Matthew 2:8", from: {s(1, -.1)}, to: {e(1, .2)}, y: 330, size: 56, color: cream}}',
    f'{{fx: stamp, text: "HE LIED", from: {s(2, .05)}, to: {round(mid(2) - .1, 2)}, y: 420, size: 96, color: red}}',
    f'{{fx: fade, text: "MATTHEW 2:13", from: {s(3, -.2)}, to: {e(3, .2)}, y: 120, size: 40, color: gold}}',
    f'{{fx: words, text: "{L[3]["text"]}", from: {s(3)}, to: {e(3, .2)}, y: 400, color: "#ffffff"}}',
    f'{{fx: fade, text: "MATTHEW 2:14", from: {s(7, -.1)}, to: {e(7, .2)}, y: 230, size: 40, color: gold}}',
    f'{{fx: words, text: "{L[7]["text"]}", from: {s(7)}, to: {e(7, .2)}, y: 420, color: "#ffffff"}}',
    f'{{fx: fade, text: "MATTHEW 2:18", from: {round(mid(10) - .2, 2)}, to: {e(10, .3)}, y: 300, size: 40, color: gold}}',
    f'{{fx: words, text: "Rachel weeping for her children, and would not be comforted.", from: {round(mid(10) - .2, 2)}, to: {e(10, .3)}, y: 520, color: "#ffffff"}}',
    f'{{fx: fade, text: "MATTHEW 2:15", from: {s(12, -.4)}, to: {e(12, .6)}, y: 300, size: 40, color: gold}}',
    f'{{fx: words, text: "Out of Egypt have I called my son.", from: {s(12)}, to: {e(12, .6)}, y: 470, color: "#ffffff"}}',
    f'{{fx: fade, text: "MATTHEW 2:20", from: {s(17, -.1)}, to: {e(17, .2)}, y: 230, size: 40, color: gold}}',
    f'{{fx: words, text: "{L[17]["text"]}", from: {s(17)}, to: {e(17, .2)}, y: 380, color: "#ffffff"}}',
    f'{{fx: fade, text: "NAZARETH", label: "Matthew 2:23", from: {s(20)}, to: {e(20, .2)}, y: 420, size: 84, color: gold}}',
    f'{{fx: fade, text: "FAR FROM HOME?", from: {s(21)}, to: {e(21, .4)}, y: 420, size: 72, color: cream}}',
]
music = [f"0 hook_minor 0.75", f"{s(1, -.2)} tense 0.8", f"{s(2, .05)} dread 0.85", f"{s(3, -.3)} prophecy 0.9",
         f"{s(4, -.25)} tense 0.9", f"{s(7, -.3)} war 0.85", f"{s(8, -.2)} tense 0.8", f"{s(9, -.15)} promise 0.8",
         f"{s(10, -.4)} tears 0.85", f"{s(11, -.3)} void 0.7", f"{s(12, -.6)} silence 1.0", f"{e(12, .3)} rise 0.9",
         f"{s(13, -.3)} warm 0.8", f"{s(15, -.2)} sad 0.75", f"{s(16, -.3)} prophecy 0.85", f"{s(17, -.2)} glory 0.95",
         f"{s(18, -.2)} rise 0.9", f"{s(20, -.3)} glory 1.0", f"{s(21, -.3)} tender 0.9"]
yaml = f'''title: "The Night They Ran (The Flight to Egypt)"
out: build
narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {round(dur, 2)}}}
caption_style: story
emph: [escape, worship, dream, Egypt, Tonight, night, little, Rachel, accident, son, home, Nazareth, far, too]
music:
  volume: 0.45
  cap: 0.45
  duck_ratio: 4
  gain_db: 1
  synth: [{", ".join(json.dumps(m) for m in music)}]
tail: 3.6
outro: {{comment: "Tag someone who's far from home this Christmas 💬"}}
meta: {{outcome: "Jesus began life as a refugee; he knows the road far from home", setting: "Herod's palace, the Bethlehem house at night, the moonlit desert road, a dark Bethlehem, Egypt at dawn, the road to Nazareth", hook: "The first Christmas didn't end with presents. It ended with a midnight escape."}}
log:
  scripture: "Matthew 2:8 (Herod), 2:13 and 2:20 (the angel), 2:14, 2:15, 2:18 (narrator), KJV word for word where labelled; 2:20 ends at 'Israel'; Joseph's and Mary's short lines are plain dialogue with no label (Matthew records no words from them); 2:16 is told gently with no violence shown"
  angle: "the first Christmas ended with a midnight escape; if you're far from home, he's been there too"
  edits: "batch-3 standard: characters 52% of spoken text, close-up on every speaker, lip sync on every line, silence on 'Out of Egypt have I called my son'"
  cta: "comment-only: tag someone who's far from home this Christmas (no links, no brand)"
cast:
  joseph: {{puppet: joseph}}
  mary: {{puppet: mary}}
  angel: {{puppet: angel}}
  herod: {{puppet: herod}}
  donkey: {{puppet: donkey}}
  manger: {{puppet: manger}}
callouts:
''' + "".join(f"  - {c}\n" for c in C) + "shots:\n" + "\n".join(shots) + "\n"
(P / "svg").mkdir(exist_ok=True)
open(P / "svg/flight.yaml", "w").write(yaml)
print(("ESTIMATED" if est else "real"), "timings; duration", round(dur, 1), "s;", len(shots), "shots")
