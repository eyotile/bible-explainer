#!/usr/bin/env python3
"""x24-elijah v2: write svg/elijah.yaml from work/lines.json (17 lines: narrator + Elijah, angel, God).

Every shot is anchored to the spoken lines and words, so new audio needs only this script and a build.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
WD = json.load(open(P / "work/vo_tx.json"))["words"]
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else 2
r = lambda x: round(x, 2)
S = lambda k: L[k]["s"]
E = lambda k: L[k]["e"]


def word(k, w):
    """Start time of the first word in line k that starts with w."""
    for x in WD:
        if S(k) - .05 <= x["s"] <= E(k) and x["w"].strip(",.?!;:'\"").lower().startswith(w.lower()):
            return x["s"]
    raise KeyError((k, w))


# ---- timeline anchors
cut1 = 1.8
t_face = cut1
t_carmel = r(S(1) - .3)
t_run = r(word(1, "Today") - .1)
t_col = r(S(2) - .3)
t_angel = r(S(3) - .35)
t_wake = r(S(4) - .3)
t_bread = r(S(5) - .3)
t_walk = r(word(5, "Then") - .1)
t_cave = r(S(6) - .5)
t_push = r(S(7) - .3)
t_cmd = r(S(8) - .3)
t_wind = r(S(9) - .3)
t_wind2 = r(word(9, "brake") - .1)
t_quake = r(S(10) - .5)
t_fire = r(S(11) - .5)
t_quiet = r(E(11) + .6)
t_wrap = r(S(12) - .1)
t_dawn = r(S(13) - .5)
t_seven = r(S(14) - .25)
t_out = r(S(15) - .4)
t_soft = r(word(15, "God") - .1)
t_last = r(S(16) - .3)
t_verse = r(E(16) + .45)
end = r(t_verse + 4.2)

Y = []
w = Y.append
w('title: "It is enough (Elijah and the still small voice)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E(16) + .3)}}}")
w("caption_style: story")
w("grain: false")
w("twos: false")
w('emph: [enough, life, fire, Jezebel, runs, sleeps, Arise, forty, here, only, wind, earthquake, still, small, voice, seven, thousand, alone, whispered, whisper]')
w("music:")
w("  volume: 0.4")
w("  cap: 0.45")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w(f'  synth: ["0 sad 0.8", "{t_carmel} tense 0.7", "{t_angel} tender 0.7", "{t_cave} prophecy 0.7", "{t_push} dread 0.7", '
  f'"{t_wind} war 1.0", "{t_quiet} void 0.6", "{t_wrap} tender 0.8", "{t_dawn} glory 0.8", "{t_out} promise 0.7", "{t_verse} end 0.8"]')
w(f"tail: {r(end - E(16) - .3)}")
w('meta: {outcome: "Elijah wanted to die; God fed him, let him rest, and spoke in a still small voice, not the storm", '
  'setting: "Noon in the wilderness under a juniper tree; the cave on Horeb; wind, earthquake and fire; dawn at the cave mouth", '
  'hook: "It is enough; now, O LORD, take away my life"}')
w("log:")
w('  scripture: "1 Kings 19 (KJV). Spoken word for word: 19:4 (Elijah), 19:7 (angel, clean trim), 19:9 and 19:11a (the LORD), 19:10 (Elijah, clean trim), '
  '19:11-12 (narrator, the wind, earthquake, fire and still small voice), 19:15a and 19:18a (the LORD). Dramatised: Elijah \'Arise? I can barely lift my head.\' and \'Seven thousand?\'. God is voice and light only."')
w('  format: "user direction Dec 19: about 1:50, narrator voice-over plus lip-synced characters, bright colourful palette; hook at 0.2 s, storm with a wordless hush, verse card 19:12, no comment card (root update)."')
w("  voices: \"ElevenLabs text-to-speech-v4 on kie.ai (Gemini TTS outage): narrator Eric, Elijah Bill, angel River, God Daniel\"")
w("cast:")
w("  elijah: {puppet: elijah}")
w("  elijahm: {puppet: elijah_mantle}")
w("  angel: {puppet: angel}")
w("  bread: {prop: bread_jar}")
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
lab("1 KINGS 19:4", S(0), E(0) + .4)
lab("1 KINGS 19:7", S(3) - .1, E(3) + .3)
lab("1 KINGS 19:9", S(6) - .1, E(6) + .3)
lab("1 KINGS 19:10", S(7) - .1, E(7) + .3)
lab("1 KINGS 19:11", S(8) - .1, E(10) + .3)
lab("1 KINGS 19:12", S(11) - .1, E(12) + .4)
lab("1 KINGS 19:15, 18", S(13) - .1, E(13) + .3)
w(f'  - {{fx: slam, text: "FIRE FROM HEAVEN", from: {r(word(1, "fire"))}, to: {r(t_run)}, y: 520, size: 72, color: gold}}')
w(f'  - {{fx: stamp, text: "ONE THREAT", from: {r(word(1, "threat") - .1)}, to: {r(E(1) + .3)}, y: 520, size: 90, color: red}}')
w(f'  - {{fx: map, from: {r(t_walk + .1)}, to: {r(t_cave - .1)}, a: "BEERSHEBA", b: "HOREB", ax: 260, ay: 700, bx: 800, by: 420}}')
w(f'  - {{fx: stamp, text: "40 DAYS", from: {r(word(5, "forty") - .1)}, to: {r(E(5) + .3)}, y: 900, size: 100, color: gold}}')
w(f'  - {{fx: grow, text: "a still small voice", from: {r(word(12, "still") - .05)}, to: {r(t_dawn - .1)}, y: 560, size: 72, color: cream}}')
w(f'  - {{fx: grow, text: "7,000", from: {r(word(13, "seven") - .05)}, to: {r(E(14) + .3)}, y: 520, size: 140, color: gold}}')
w(f'  - {{fx: fade, text: "JUST THE WHISPER", from: {r(word(16, "just") - .05)}, to: {r(t_verse - .05)}, y: 520, size: 80, color: gold}}')
w(f'  - {{fx: fade, text: "And after the earthquake a fire; but the LORD was not in the fire: and after the fire a still small voice.", '
  f'label: "1 KINGS 19:12 · KJV", label_color: gold, wrap: true, from: {r(t_verse + .1)}, to: {r(end)}, y: 900, size: 62, color: cream}}')
w("shots:")


PREV = [None, False]


def shot(**k):
    """Same place as the previous shot -> a clean cut (a dissolve there ghosts two copies of the set);
    a new place -> a soft dissolve."""
    has = any(n in k.get("chars", "") for n in ("elijah", "angel"))
    if PREV[0] is not None:
        if k.pop("match", False):            # characters lined up on both sides: a clean match dissolve
            k["cut"] = "soft"
        elif k["scene"] == PREV[0] or (has and PREV[1]):
            k["cut"] = "hard"                  # a dissolve here would ghost two copies of the set or the character
        else:
            k["cut"] = "soft"
    PREV[0], PREV[1] = k["scene"], has
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


F = lambda t: {"from": r(t)}
# 1. HOOK wide: noon desert, Elijah collapsed under the juniper
shot(id="wide", scene="juniper_noon", mood="noon", cut="hard",
     cam="{z: [1.15, 1.3], y: [1250, 1300], x: [520, 500]}",
     chars="{elijah: [500, 1780, 1.05]}",
     do=f"[elijah lean start end deg=-7, elijah talk {r(S(0))} {cut1}, elijah sad start end, elijah look start end x=-3 y=8]",
     fx="[motes start end x=820 y=420 n=10 color=#fff4d0, rays start end x=820 y=380]",
     sfx="[x24_desert 0.0 -12, syn_toll 0.05 -12]")
# 2. his face in the sand: "take away my life"
shot(id="face", scene="juniper_noon", mood="noon", cut="soft", **F(t_face),
     cam="{z: [1.95, 2.08], y: [1170, 1150], x: [560, 560]}",
     chars="{elijah: [560, 2080, 1.85]}",
     do=f"[elijah lean start end deg=-5, elijah talk {t_face} {r(E(0))}, elijah sad start end, elijah look start end x=-2 y=6]",
     fx="[motes start end x=800 y=500 n=8 color=#fff4d0]")
# 3. Carmel: fire from heaven, Elijah triumphant
shot(id="carmel", scene="mount_storm", mood="storm_mount", cut="soft", **F(t_carmel),
     cam="{z: [1.05, 1.12], y: [1080, 1060]}",
     chars="{light: [400, 1500, 1.0], flames: [400, 2400, 0.5], elijah: [860, 1780, 0.85, -1]}",
     do=f"[flames move {r(word(1, 'fire'))} {r(word(1, 'fire') + .5)} y=1700, flames float {r(word(1, 'fire') + .5)} end amp=8 roll=0, elijah look start end x=-8 y=-10, elijah happy start end]",
     fx=f"[shake {r(word(1, 'fire') + .1)} a=10 d=0.6, rays start end x=540 y=300]",
     sfx=f"[x24_blaze {r(word(1, 'fire'))} -6]")
# 4. one threat, and he runs
shot(id="run", scene="juniper_noon", mood="noon", cut="soft", **F(t_run),
     cam="{z: [1.0, 1.06], y: [1100, 1090]}",
     chars="{elijah: [1150, 1760, 0.85, -1]}",
     do=f"[elijah move {r(t_run + .1)} {r(word(2, 'drops') - .15)} x=420 e=lin, elijah walk {r(t_run + .1)} {r(word(2, 'drops') - .15)} style=tired, elijah sad start end, "
        f"elijah fall {r(word(2, 'drops'))} {r(word(2, 'drops') + .6)} dir=1]",
     sfx=f"[x24_steps {r(t_run + .1)} -14, syn_whoosh {r(word(1, 'runs') - .1)} -10, x24_desert {r(t_col)} -16, thud {r(word(2, 'drops') + .5)} -10]")
# 6. the angel touches him: "Arise and eat"
shot(id="angel", scene="juniper_noon", mood="noon", cut="soft", **F(t_angel),
     cam="{z: [1.22, 1.38], y: [1300, 1480], x: [520, 480]}",
     chars="{light: [800, 1560, 0.8], elijah: [80, 1740, 1.1], angel: [820, 1740, 1.0, -1]}",
     do=f"[elijah fall start start dir=1, angel talk {r(S(3))} {r(E(3))}, elijah talk {r(S(4))} {r(E(4))}, elijah sad start end, angel look start end x=-6 y=4, light float start end amp=6 roll=0]",
     fx="[motes start end x=800 y=1000 n=14 color=#fff4d0]",
     sfx=f"[x24_shimmer {r(S(3) - .2)} -14, syn_sparkle {r(t_angel + .1)} -12]")
# 8. bread and water (detail)
shot(id="bread", scene="juniper_noon", mood="noon", cut="soft", **F(t_bread),
     cam="{z: [1.9, 2.0], y: [1660, 1650], x: [540, 540]}",
     chars="{bread: [520, 1760, 1.3]}",
     fx="[motes start end x=520 y=1500 n=10 color=#ffd8a0]",
     sfx=f"[x24_crackle {r(t_bread)} -18, syn_swish {r(t_bread + .2)} -16]")
# 9. forty days walking to the mountain
shot(id="walk", scene="mount_storm", mood="storm_mount", cut="soft", **F(t_walk),
     cam="{z: [1.08, 1.12], y: [1100, 1095]}",
     chars="{elijah: [-100, 1745, 0.82]}",
     do=f"[elijah move {r(t_walk + .1)} {r(t_cave - .3)} x=690 e=lin, elijah walk {r(t_walk + .1)} {r(t_cave)} style=tired]",
     sfx=f"[x24_steps {r(t_walk + .1)} -16]")
# 10. the cave: "What doest thou here, Elijah?"
shot(id="cave", scene="cave_night", mood="cave_night", cut="soft", **F(t_cave),
     match=True,
     cam="{z: [1.12, 1.2], y: [1100, 1090]}",
     chars="{fire: [330, 1700, 0.7], light: [560, 1460, 1.0], elijah: [700, 1740, 0.9, -1]}",
     do=f"[elijah look start end x=-4 y=-10, elijah shiver {r(S(6))} {r(S(6) + .6)}, light float start end amp=6 roll=0]",
     fx=f"[fire start end x=330 y=1690, motes start end x=540 y=900 n=12 color=#fff0c8]",
     sfx=f"[x24_crackle {r(t_cave)} -18, x24_shimmer {r(S(6) - .2)} -16, syn_bell_low {r(S(6) - .15)} -6]")
# 11. pushback close-up in the firelight
shot(id="push", scene="cave_night", mood="cave_night", cut="soft", **F(t_push),
     cam="{z: [2.0, 2.06], y: [1160, 1150]}",
     chars="{fire: [180, 2120, 1.2], elijah: [560, 2080, 1.85]}",
     do=f"[elijah talk {r(S(7))} {r(E(7))}, elijah sad {r(S(7) + .6)} end, elijah shake_head {r(S(7))} {r(S(7) + .8)}, elijah look start end x=4 y=-4]",
     fx=f"[fire start end x=180 y=2095]",
     sfx=f"[x24_crackle {r(t_push)} -20]")
# 12. "Go forth, and stand upon the mount"
shot(id="command", scene="cave_night", mood="cave_night", cut="soft", **F(t_cmd),
     cam="{z: [1.1, 1.0], y: [1100, 1080]}",
     chars="{lightbig: [560, 1460, 1.0], fire: [330, 1700, 0.7], elijah: [700, 1740, 0.9, -1]}",
     do=f"[elijah look start end x=-4 y=-12, elijah move {r(S(8) + .5)} {r(E(8) + .4)} x=600, lightbig float start end amp=8 roll=0]",
     fx=f"[fire start end x=330 y=1690, rays start end x=560 y=700, motes start end x=540 y=900 n=12 color=#fff0c8]",
     sfx=f"[x24_shimmer {r(S(8) - .2)} -16, syn_riser {r(S(8))} -14]")
# 13. the wind rends the mountains
shot(id="wind", scene="mount_storm", mood="storm_mount", cut="soft", **F(t_wind),
     cam="{z: [1.05, 1.14], y: [1000, 980]}",
     chars="{gusts: [-200, 1500, 1.0], elijahm: [760, 1760, 0.7, -1]}",
     do=f"[gusts move {r(t_wind)} {r(t_wind2)} x=1700 e=lin, elijahm shiver {r(t_wind + .3)} {r(t_wind2)}]",
     fx=f"[shake {r(t_wind + .6)} a=8 d=1.0, motes start end x=540 y=1100 n=16 color=#e8f6ff]",
     sfx=f"[x24_gale {r(t_wind)} -4]")
# 14. ...and brake in pieces the rocks
shot(id="rocks", scene="mount_storm", mood="storm_mount", cut="soft", **F(t_wind2),
     cam="{z: [1.12, 1.2], y: [1040, 1020]}",
     chars="{gusts: [-300, 1300, 1.2], rocks: [300, 1480, 1.2], rocks2: [820, 1420, 1.4]}",
     do=f"[gusts move {r(t_wind2)} {r(t_quake)} x=1700 e=lin, rocks move {r(t_wind2 + .3)} {r(t_wind2 + 1.5)} x=-500 y=600, rocks2 move {r(t_wind2 + .8)} {r(t_wind2 + 2.0)} x=1500 y=500]",
     fx=f"[shake {r(t_wind2 + .3)} a=12 d=0.8, shake {r(t_wind2 + .9)} a=12 d=0.8]",
     sfx=f"[syn_whoosh {r(t_wind2 + .2)} -6, thud {r(t_wind2 + .5)} -6]")
# 15. the earthquake
shot(id="quake", scene="mount_storm", mood="storm_mount", cut="soft", **F(t_quake),
     cam="{z: [1.1, 1.14], y: [1080, 1070]}",
     chars="{crack: [540, 3000, 1.0]}",
     do=f"[crack move {r(t_quake + .05)} {r(t_quake + .35)} y=1560]",
     fx=f"[shake {r(t_quake + .05)} a=22 d=1.6, shake {r(t_quake + 2.4)} a=14 d=0.9, motes {r(t_quake + .2)} end x=540 y=1500 n=18 color=#e8eef8]",
     sfx=f"[x24_quake {r(t_quake)} -3]")
# 16. the fire
shot(id="blaze", scene="mount_storm", mood="storm_mount", cut="soft", **F(t_fire),
     cam="{z: [1.1, 1.18], y: [1060, 1040]}",
     chars="{flames: [540, 2600, 1.0]}",
     do=f"[flames float {r(t_fire + .5)} end amp=10 roll=0, flames move {r(t_fire + .05)} {r(t_fire + .5)} y=1700]",
     fx=f"[shake {r(t_fire + .1)} a=12 d=0.7, motes {r(t_fire + .3)} end x=540 y=1100 n=16 color=#ffb060]",
     sfx=f"[x24_blaze {r(t_fire)} -3]")
# 17. sudden quiet (wordless hush)
shot(id="quiet", scene="cave_night", mood="cave_night", cut="soft", **F(t_quiet),
     cam="{z: [1.12, 1.18], y: [1100, 1090]}",
     chars="{quiet: [560, 1400, 1.0], fire: [330, 1700, 0.7], elijah: [700, 1740, 0.9, -1]}",
     do="[elijah look start end x=-6 y=-8]",
     fx=f"[fire start end x=330 y=1690, motes start end x=540 y=1000 n=10 color=#ffd8a0]",
     sfx=f"[x24_crackle {r(t_quiet)} -22, x24_hush {r(t_quiet + .2)} -6]")
# 18. a still small voice: he wraps his face in his mantle
shot(id="wrap", scene="cave_night", mood="cave_night", cut="soft", **F(t_wrap),
     cam="{z: [1.9, 2.0], y: [1160, 1150]}",
     chars="{quiet: [560, 1900, 1.4], elijahm: [560, 2080, 1.85]}",
     do="[elijahm look start end x=-2 y=-6]",
     fx="[motes start end x=540 y=900 n=10 color=#fff0c8]",
     sfx=f"[syn_bell {r(E(12) + .1)} -14]")
# 19. dawn at the cave mouth: "Go, return on thy way... seven thousand"
shot(id="dawn", scene="cave_dawn", mood="dawn_gold", cut="soft", **F(t_dawn),
     cam="{z: [1.12, 1.06], y: [1080, 1070]}",
     chars="{lightbig: [560, 1500, 1.0], elijahm: [700, 1780, 0.9]}",
     do=f"[elijahm move {r(t_dawn + .1)} {r(t_seven)} x=560, elijahm look start end y=-8, lightbig float start end amp=6 roll=0]",
     fx="[motes start end x=560 y=1000 n=14 color=#fff4d0, rays start end x=560 y=1060]",
     sfx=f"[x24_birds {r(t_dawn + .2)} -16, x24_shimmer {r(S(13) - .2)} -16, syn_sparkle {r(t_dawn + .3)} -14]")
# 20. "Seven thousand?" close-up
shot(id="seven", scene="cave_dawn", mood="dawn_gold", cut="soft", **F(t_seven),
     cam="{z: [1.95, 2.0], y: [1160, 1150]}",
     chars="{elijahm: [560, 2080, 1.85]}",
     do=f"[elijahm talk {r(S(14))} {r(E(14))}, elijahm look start end x=-3 y=-10]")
# 21. he lowers the mantle and walks out into the morning
shot(id="out", scene="cave_dawn", mood="dawn_gold", cut="soft", **F(t_out),
     cam="{z: [1.0, 1.08], y: [1080, 1070]}",
     chars="{lightbig: [560, 1500, 1.0], elijah: [560, 1780, 0.9]}",
     do=f"[elijah look start end y=-6, elijah move {r(t_out + 1.5)} {r(t_soft)} y=1700, elijah walk {r(t_out + 1.5)} {r(t_soft)} style=tired]",
     fx="[motes start end x=560 y=1000 n=14 color=#fff4d0, rays start end x=560 y=1060]",
     sfx=f"[x24_birds {r(t_out)} -18, x24_steps {r(t_out + 1.5)} -18]")
# 21b. close on his face: "God didn't shout. He fed him, let him rest, and whispered."
shot(id="soft", scene="cave_dawn", mood="dawn_gold", cut="soft", **F(t_soft),
     cam="{z: [1.95, 2.02], y: [1160, 1150]}",
     chars="{elijah: [560, 2080, 1.85]}",
     do="[elijah look start end x=-3 y=-10, elijah nod start end]",
     fx="[motes start end x=560 y=900 n=10 color=#fff4d0]")
# 22. last line, then the verse card over the dawn
shot(id="end", scene="cave_dawn", mood="dawn_gold", cut="soft", **F(t_last),
     cam="{z: [1.08, 1.0], y: [1080, 1060]}",
     chars="{lightbig: [560, 1500, 1.0], elijah: [560, 1660, 0.75]}",
     do=f"[elijah move {r(t_last)} {r(end)} y=1560]",
     fx="[motes start end x=560 y=1000 n=16 color=#fff4d0, rays start end x=560 y=1060]",
     sfx=f"[x24_birds {r(t_last)} -20, syn_bell {r(t_verse)} -16]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/elijah.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/elijah.yaml: end {end} s (+ outro); hush {r(E(11))}-{r(S(12))}")
