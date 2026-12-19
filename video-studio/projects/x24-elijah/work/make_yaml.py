#!/usr/bin/env python3
"""x24-elijah: write svg/elijah.yaml from work/lines.json (4 lines: hook, question, pushback, whisper).

Every shot time is anchored to the spoken lines, so new audio only needs `python3 work/make_yaml.py` and a build.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else 0
hook, ask, push, wh = L
r = lambda x: round(x, 2)

# ---- timeline anchors
cut1 = 1.8                                   # first cut (playbook: ~1.8 s)
t_face = r(max(cut1 + 1.0, hook["e"] - 1.4))  # close on his face for the end of the hook
t_ask = r(ask["s"] - .45)                    # hard cut to the cave at night
t_push = r(push["s"] - .3)
t_grip = r(push["s"] + (push["e"] - push["s"]) * .55)   # cut to his hands on the mantle mid-line
w0 = r(push["e"] + .75)                      # wordless stretch: wind, earthquake, fire, then quiet
t_quake = r(w0 + 2.0)
t_fire = r(w0 + 4.0)
t_quiet = r(w0 + 6.0)                        # sudden quiet
t_wrap = r(wh["s"] - .8)                     # he wraps his face in his mantle as the whisper comes
assert t_wrap - t_quiet >= 1.3, f"whisper too early: quiet {t_quiet}, wrap {t_wrap}; put wh.s >= push.e + 8.85"
t_dawn = r(wh["e"] + .55)                    # he steps to the cave mouth into the dawn
t_verse = r(t_dawn + 2.6)
end = r(t_verse + 4.1)

Y = []
w = Y.append
w('title: "It is enough (Elijah and the still small voice)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(wh['e'] + .3)}}}")
w("caption_style: story")
w("caption_words: 14")
w('emph: ["enough", "life", "here", "only", "return"]')
w("music:")
w("  volume: 0.45")
w("  cap: 0.45")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w(f'  synth: ["0 sad 0.9", "{t_ask} prophecy 0.8", "{t_push} dread 0.8", "{w0} war 1.0", "{t_quiet} void 0.6", "{t_wrap} tender 0.8", "{t_dawn} glory 0.8", "{t_verse} end 0.8"]')
w(f"tail: {r(end - wh['e'] - .3)}")
w('meta: {outcome: "Elijah wanted to die; God was not in the storm but in a still small voice, and sent him back on his way", '
  'setting: "Noon in the wilderness under a juniper tree; the cave on Horeb at night; wind, earthquake and fire; dawn at the cave mouth", '
  'hook: "It is enough; now, O LORD, take away my life"}')
w("log:")
w('  scripture: "1 Kings 19:4-15 (KJV). Spoken word for word: 19:4 (Elijah, trimmed to a clean clause), 19:9b (the LORD), 19:10 (Elijah, trimmed: I, even I only, am left; and they seek my life), 19:15 (the LORD: Go, return on thy way). Shown without words: 19:11-12 wind, earthquake, fire, still small voice; 19:13 he wrapped his face in his mantle and stood in the entering in of the cave. Verse card 19:12. God is voice and light only."')
w('  format: "playbook v2, format 1 (defiant dialogue). No narrator. Hook at 0.0 s, first cut 1.8 s, 0.6-1.2 s gaps, ~8 s wordless storm then quiet, shortest-line whispered payoff, 4 s verse card."')
w("cast:")
w("  elijah: {puppet: elijah}")
w("  elijahm: {puppet: elijah_mantle}")
w("  staff: {prop: staff}")
w("  gusts: {prop: gusts}")
w("  light: {prop: godlight}")
w("  lightbig: {prop: godlight, r: 560}")
w("  rocks: {prop: rocks}")
w("  rocks2: {prop: rocks}")
w("  crack: {prop: crack}")
w("  flames: {prop: flames}")
w("  fire: {prop: firepit}")
w("  quiet: {prop: quiet}")
w("callouts:")
lab = lambda text, a, b: w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: 150, size: 36, color: gold}}')
lab("1 KINGS 19:4", hook["s"] + .1, hook["e"] + .4)
lab("1 KINGS 19:9", ask["s"] - .1, ask["e"] + .4)
lab("1 KINGS 19:10", push["s"] - .1, push["e"] + .4)
lab("1 KINGS 19:15", wh["s"] - .1, wh["e"] + .5)
w(f'  - {{fx: fade, text: "a still small voice", from: {r(t_quiet + .5)}, to: {r(t_dawn - .2)}, y: 560, size: 70, color: cream}}')
w(f'  - {{fx: fade, text: "And after the earthquake a fire; but the LORD was not in the fire: and after the fire a still small voice.", '
  f'label: "1 KINGS 19:12 · KJV", label_color: gold, wrap: true, from: {r(t_verse + .1)}, to: {r(end)}, y: 700, size: 62, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


# 1. HOOK, wide: harsh noon, the lone juniper, Elijah collapsed in its thin shade
shot(id="wide", scene="juniper_noon", mood="noon", cut="hard",
     cam="{z: [1.08, 1.14], y: [1120, 1130]}",
     chars="{elijah: [150, 1720, 1.15]}",
     do=f"[elijah fall start start dir=1, elijah talk {r(hook['s'])} {r(cut1)}, elijah sad start end, elijah look start end y=-6]",
     fx="[motes start end x=820 y=420 n=10 color=#fff4d0]",
     sfx="[syn_wind 0.0 -14, syn_toll 0.05 -10]")
# 2. detail: the hand lets go of the staff in the sand
shot(id="staff", scene="juniper_noon", mood="noon", cut="hard", **{"from": cut1},
     cam="{z: [2.3, 2.4], y: [1680, 1675], x: [330, 330]}",
     chars="{staff: [360, 1760, 0.7], elijah: [-120, 1700, 1.5]}",
     do=f"[elijah fall start start dir=1, elijah talk {cut1} {t_face}, elijah sad start end, staff move {r(cut1 + .05)} {r(cut1 + .3)} y=1790]",
     sfx=f"[thud {r(cut1 + .15)} -10]")
# 3. his face: "take away my life"
shot(id="face", scene="juniper_noon", mood="noon", cut="hard", **{"from": t_face},
     cam="{z: [1.9, 1.98], y: [1540, 1535], x: [560, 560]}",
     chars="{elijah: [-320, 1700, 1.5]}",
     do=f"[elijah fall start start dir=1, elijah talk {t_face} {r(hook['e'])}, elijah sad start end, elijah look start end y=-8]")
# 4. TURN: hard cut to the cave at night; the word of the LORD as light from the cave mouth
shot(id="cave", scene="cave_night", mood="cave_night", cut="hard", **{"from": t_ask},
     cam="{z: [1.12, 1.2], y: [1100, 1090]}",
     chars="{fire: [330, 1700, 0.7], light: [560, 1460, 1.0], elijah: [700, 1740, 0.88, -1]}",
     do=f"[elijah look start end x=-4 y=-10, elijah shiver {r(ask['s'])} {r(ask['s'] + .6)}, light float start end amp=6 roll=0]",
     fx="[motes start end x=540 y=900 n=12 color=#fff0c8]",
     sfx=f"[syn_bell_low {r(ask['s'] - .15)} -6, syn_riser {r(t_ask)} -16]")
# 5. PUSHBACK: Elijah close in the firelight
shot(id="push", scene="cave_night", mood="cave_night", cut="hard", **{"from": t_push},
     cam="{z: [1.9, 1.96], y: [1160, 1150]}",
     chars="{fire: [180, 2120, 1.2], elijah: [560, 2080, 1.85]}",
     do=f"[elijah talk {r(push['s'])} {r(t_grip)}, elijah sad {r(push['s'] + .6)} end, elijah shake_head {r(push['s'])} {r(push['s'] + .8)}, elijah look start end x=4 y=-4]")
# 6. detail: hands gripping the mantle
shot(id="grip", scene="cave_night", mood="cave_night", cut="hard", **{"from": t_grip},
     cam="{z: [1.3, 1.34], y: [1080, 1070]}",
     chars="{fire: [540, 1700, 1.6]}",
     fx="[motes start end x=540 y=1300 n=14 color=#ffb060]",
     sfx=f"[syn_swish {r(t_grip + .1)} -16]")
# 7. WORDLESS 1: a great and strong wind rends the mountain and breaks the rocks
shot(id="wind", scene="mount_storm", mood="storm_mount", cut="hard", **{"from": w0},
     cam="{z: [1.05, 1.16], y: [1000, 980]}",
     chars="{gusts: [-200, 1500, 1.0], rocks: [300, 1480, 1.2], rocks2: [820, 1420, 1.4]}",
     do=f"[gusts move {r(w0)} {r(w0 + 2.0)} x=1700 e=lin, rocks move {r(w0 + .5)} {r(w0 + 1.6)} x=-500 y=600, rocks2 move {r(w0 + 1.0)} {r(w0 + 2.1)} x=1500 y=500]",
     fx=f"[shake {r(w0 + .5)} a=10 d=0.8, shake {r(w0 + 1.0)} a=12 d=0.8, motes start end x=540 y=1100 n=16 color=#c8e8f0]",
     sfx=f"[x24_gale {r(w0)} -3, syn_whoosh {r(w0 + .4)} -8]")
# 8. WORDLESS 2: an earthquake
shot(id="quake", scene="mount_storm", mood="storm_mount", cut="hard", **{"from": t_quake},
     cam="{z: [1.1, 1.14], y: [1080, 1070]}",
     chars="{crack: [540, 3000, 1.0], rocks: [700, 700, 0.9]}",
     do=f"[crack move {r(t_quake + .05)} {r(t_quake + .25)} y=1560 e=lin, rocks move {r(t_quake + .3)} {r(t_quake + 1.3)} y=1600]",
     fx=f"[shake {r(t_quake + .05)} a=26 d=1.6, shake {r(t_quake + 1.2)} a=18 d=0.9]",
     sfx=f"[x24_quake {r(t_quake)} -2]")
# 9. WORDLESS 3: a fire
shot(id="blaze", scene="mount_storm", mood="storm_mount", cut="hard", **{"from": t_fire},
     cam="{z: [1.1, 1.18], y: [1060, 1040]}",
     chars="{flames: [540, 2600, 1.0]}",
     do=f"[flames move {r(t_fire + .05)} {r(t_fire + .5)} y=1700]",
     fx=f"[shake {r(t_fire + .1)} a=12 d=0.7, motes {r(t_fire + .3)} end x=540 y=1100 n=16 color=#ffb060]",
     sfx=f"[x24_blaze {r(t_fire)} -2]")
# 10. QUIET: sudden stillness in the cave, embers drifting, a soft light at the mouth
shot(id="quiet", scene="cave_night", mood="cave_night", cut="hard", **{"from": t_quiet},
     cam="{z: [1.12, 1.18], y: [1100, 1090]}",
     chars="{quiet: [560, 1400, 1.0], fire: [330, 1700, 0.7], elijah: [700, 1740, 0.88, -1]}",
     do="[elijah look start end x=-6 y=-8]",
     fx="[motes start end x=540 y=1000 n=10 color=#ffd8a0]",
     sfx=f"[x24_hush {r(t_quiet + .3)} -6]")
# 11. PAYOFF: he wraps his face in his mantle; the whisper
shot(id="wrap", scene="cave_night", mood="cave_night", cut="hard", **{"from": t_wrap},
     cam="{z: [1.8, 1.9], y: [1160, 1150]}",
     chars="{quiet: [560, 1900, 1.4], elijahm: [560, 2080, 1.85]}",
     do="[elijahm look start end x=-2 y=-6]",
     fx="[motes start end x=540 y=900 n=10 color=#fff0c8]",
     sfx=f"[syn_bell {r(wh['e'] + .05)} -14]")
# 12. DAWN: he steps out to the entering in of the cave; the warmest, brightest shot
shot(id="dawn", scene="cave_dawn", mood="dawn_gold", **{"from": t_dawn},
     cam="{z: [1.12, 1.04], y: [1080, 1060]}",
     chars="{lightbig: [560, 1500, 1.0], elijahm: [760, 1780, 0.85]}",
     do=f"[elijahm move {r(t_dawn + .1)} {r(t_dawn + 2.2)} x=540, elijahm look start end y=-6]",
     fx="[motes start end x=560 y=1000 n=14 color=#fff4d0, rays start end x=560 y=1060]",
     sfx=f"[syn_sparkle {r(t_dawn + .4)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/elijah.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/elijah.yaml: end {end} s; wordless {w0}-{r(wh['s'])} ({r(wh['s'] - push['e'])} s without speech)")
