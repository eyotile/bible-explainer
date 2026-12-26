#!/usr/bin/env python3
"""x39-hagar "Thou God Seest Me": writes svg/hagar.yaml from work/lines.json (15 lines, order below).
Every shot time is anchored to the spoken lines, so new audio only needs `python3 work/make_yaml.py` and a build.

  0 narr  hook: thrown out with a bottle and a child   8 narr  filled the empty bottle (21:19)
  1 narr  Hagar, Abraham, Ishmael, Beersheba (21:14)   9 narr  thrown out by people, never out of God's sight
  2 narr  burning sun, water gone (21:15)             10 narr  years before... a spring (16:7)
  3 narr  boy under a bush, a bowshot away (21:15-16) 11 angel Hagar, Sarai's maid... (16:8)
  4 hagar Let me not see the death of the child       12 hagar I flee from the face of my mistress Sarai (16:8)
    (wordless: she weeps)                             13 narr  that day, she gave God a name
  5 angel What aileth thee, Hagar? ... (21:17)        14 hagar Thou God seest me (16:13)
  6 angel Arise, lift up the lad ... (21:18)          card: Genesis 16:13
  7 narr  Then God opened her eyes ... a well (21:19)
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
assert len(L) == 15, f"expected 15 lines, got {len(L)}"
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -3
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]
mid = lambda k, f=.5: r(S[k] + (E[k] - S[k]) * f)

t_weep = r(E[4] + .4)                 # wordless: she lifts up her voice and weeps
t_verse = r(E[14] + 1.3)
end = r(t_verse + 4.4)

Y = []
w = Y.append
w('title: "Thou God seest me (Hagar in the wilderness)"')
w("motion_preset: cinematic")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[14] + .3)}}}")
w("caption_style: story")
w("caption_words: 8")
w("grain: false")
w("twos: false")
w('emph: ["thrown", "child", "Hagar", "gone", "death", "aileth", "heard", "nation", "eyes", "well", "sight", "name", "seest"]')
w("music:")
w("  file: ../assets/gen/music_a.mp3")      # Suno V6 instrumental score (see work/kie/music.json for the arc)
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.6, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 1.25, handheld_cu: 1.0}")
w("secondary: {breath: 1.6, sway: 1.5, nod: 1.3}")
w("motion: {leaks: 0.3}")
w(f"tail: {r(end - E[14] - .3)}")
w('meta: {outcome: "Hagar, cast out with an empty bottle and a dying son, is heard by God, sees a well, and remembers the name she gave Him: Thou God seest me", '
  'setting: "The wilderness of Beersheba at noon and in golden light; a heavenly sky; the well; a spring on the way to Shur (flashback)", '
  'hook: "She was thrown out with a bottle of water and a child."}')
w("log:")
w('  scripture: "Genesis 21:14-19 and 16:7-13 (KJV). Hagar speaks 21:16b, 16:8b and 16:13 (Thou God seest me) word for word; the angel speaks '
  '21:17b-18 and 16:8a word for word. Narrator paraphrases 21:10/14-16 and 21:19 and 16:7; it says \'a spring\', not Beersheba, for 16:7. Verse card 16:13a."')
w('  format: "User standard (Dec 19): narrator voice-over plus lip-synced characters, bright colourful scenes, wordless weeping beat, verse card end. Cinematic motion preset."')
w("cast:")
w("  hagar: {puppet: hagar}")
w("  hsit: {puppet: hagar_sit}")
w("  ish: {puppet: ishmael}")
w("  angel: {puppet: angel}")
w("  skin: {prop: waterskin}")
w("  skinfull: {prop: waterskin, full: 1}")
w("  bush: {prop: shrub}")
w("  glow: {prop: glint, r: 520}")
w("  glowsm: {prop: glint, r: 300}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


w("callouts:")
w(f'  - {{fx: grow, text: "THOU GOD SEEST ME", from: {r(E[0] + .25)}, to: {r(S[1] + 2.0)}, y: 520, size: 72, color: gold}}')
label("GENESIS 21:14", S[1] + 2.2, E[1] + .3)
label("GENESIS 21:16", S[4], E[4] + .4)
w(f'  - {{fx: stamp, text: "A BOWSHOT AWAY", from: {mid(3, .55)}, to: {r(E[3] + .3)}, y: 420, size: 64, color: cream}}')
label("GENESIS 21:17-18", S[5], E[6] + .3)
w(f'  - {{fx: rise, text: "GOD HEARD", from: {r(S[5] + 1.6)}, to: {r(S[5] + 4.2)}, y: 440, size: 84, color: gold}}')
label("GENESIS 21:19", S[7], E[8] + .3)
w(f'  - {{fx: slam, text: "NEVER OUT OF SIGHT", from: {mid(9, .45)}, to: {r(E[9] + .4)}, y: 430, size: 60, color: gold}}')
w(f'  - {{fx: type, text: "YEARS BEFORE...", from: {r(S[10] - .2)}, to: {r(S[10] + 2.6)}, y: 300, size: 54, color: cream}}')
label("GENESIS 16:7-8", S[11], E[12] + .3)
label("GENESIS 16:13", S[14] - .1, E[14] + .5)
w(f'  - {{fx: fade, text: "And she called the name of the LORD that spake unto her, Thou God seest me", label: "GENESIS 16:13 · KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


FACE = "{z: [2.0, 2.12], y: [1170, 1150]}"          # waist-up close-up of a standing puppet at (540, 2080, 1.85)

# ---- 0: hook. The empty bottle on the sand in the wind; pull back to the two small figures walking away.
w_x0, w_x1 = 860, 340
shot(id="hook", scene="beer_noon", mood="hagar_noon", cut="hard",
     cam="{z: [2.3, 1.05], x: [560, 560], y: [1640, 1250]}",
     chars=f"{{skin: [560, 1720, 1.3], hagar: [{w_x0}, 1540, 0.5, -1], ish: [{w_x0 + 110}, 1550, 0.42, -1]}}",
     do=f"[hagar walk start end style=tired, hagar move start end x={w_x1} e=lin, ish walk start end style=tired, ish move start end x={w_x1 + 110} e=lin]",
     dof="{rack: [1.0, 1.0]}",
     fx="[dust start x=560 y=1730]",
     sfx="[syn_wind 0.0 -10, syn_impact 0.05 -10]")
# ---- 1: the name; a walking two-shot (dissolve: new framing, no shared close subject)
shot(id="walk", cut="dip", xf=0.5, scene="beer_noon", mood="hagar_noon", **{"from": r(S[1] - .5)},
     cam="{z: [1.05, 1.25], x: [520, 600], y: [1250, 1300]}",
     chars="{hagar: [800, 1690, 0.95, -1], ish: [950, 1700, 0.8, -1], skinfull: [750, 1540, 0.5]}",
     do=f"[hagar walk start end style=tired, hagar move start end x=330 e=lin, ish walk start end style=tired, ish move start end x=480 e=lin, "
        f"skinfull move start end x=280 e=lin]",
     fx="[motes start end x=-220 y=1000 n=8 color=#fff6c8, motes start end x=1300 y=1000 n=8 color=#fff6c8]",
     sfx=f"[x24_steps {r(S[1] - .3)} -16, syn_swish {r(S[1] - .6)} -16]")
# ---- 2: burning sun; tilt down to the empty bottle by her feet as she stops
shot(id="sun", cut="dip", xf=0.5, scene="beer_noon", mood="hagar_noon", **{"from": r(S[2] - .4)},
     cam="{z: [1.1, 1.7], x: [620, 520], y: [1150, 1540]}",
     chars="{hagar: [420, 1720, 1.0], skin: [580, 1760, 0.85]}",
     do="[hagar look start end y=6, hagar shiver start end]",
     fx=f"[rays start end x=820 y=330, dust {mid(2, .7)} x=600 y=1770]",
     sfx=f"[syn_drone {r(S[2] - .3)} -18]")
# ---- 3: she lays the boy under the bush, then walks away (the boy lies under the shrub; she exits right)
shot(id="bush", cut="dip", xf=0.5, scene="beer_gold", mood="hagar_gold", **{"from": r(S[3] - .4)},
     cam="{z: [1.3, 1.15], x: [440, 560], y: [1620, 1540]}",
     chars="{bush: [260, 1700, 0.9], ish: [190, 1745, 0.8], hagar: [720, 1720, 0.95, -1]}",
     do=f"[ish fall {r(S[3] - 1.0)} {r(S[3] - .99)} dir=1, hagar look start {mid(3, .4)} x=-6 y=6, "
        f"hagar walk {mid(3, .45)} end style=tired, hagar move {mid(3, .45)} end x=1100 e=lin]",
     fx="[motes start end x=-220 y=1100 n=8 color=#ffe0b0]",
     sfx=f"[syn_swish {r(S[3] - .6)} -16, x24_steps {mid(3, .5)} -16]")
# ---- 4 + wordless: a bowshot away she sits and weeps (one shot, slow push-in, no cuts on her face)
shot(id="weep", cut="dip", xf=0.5, scene="beer_gold", mood="hagar_gold", **{"from": r(S[4] - .6)},
     cam=f"{{z: [1.35, 2.1], x: [600, 560], y: [1440, 1300]}}",
     chars="{glowsm: [420, 1500, 0.8], hsit: [560, 1760, 1.25]}",
     do=f"[hsit talk {r(S[4])} {r(E[4])}, hsit look start end y=6, hsit sad {r(E[4] + .1)} end, hsit shiver {t_weep} end]",
     fx=f"[dust {t_weep} x=560 y=1780]",
     sfx=f"[syn_wind {r(S[4] - .5)} -14, syn_drone {t_weep} -16]")
# ---- 5-6: the angel calls out of heaven
shot(id="heaven", cut="flash", xf=0, scene="heaven_sky", mood="hagar_glory", **{"from": r(S[5] - .5)},
     cam="{z: [1.3, 1.5], x: [540, 540], y: [1520, 1440]}",
     chars="{glow: [540, 1300, 1.2], angel: [540, 1880, 1.15]}",
     do=f"[angel float start end amp=14 roll=2, angel talk {r(S[5])} {r(E[5])}, angel welcome {mid(5, .6)} {r(E[5] + .2)}]",
     fx="[rays start end x=540 y=700, motes start end x=-220 y=900 n=10 color=#fff3d0, motes start end x=1300 y=900 n=10 color=#fff3d0]",
     sfx=f"[syn_cymbal {r(S[5] - .9)} -14, syn_bell {r(S[5] - .2)} -10, syn_sparkle {mid(5, .4)} -16]")
shot(id="lift", cut="flash", xf=0, scene="heaven_sky", mood="hagar_glory", **{"from": r(S[6] - .3)},
     cam="{z: [1.6, 1.85], x: [540, 540], y: [1430, 1360]}",
     chars="{glow: [540, 1300, 1.2], angel: [540, 1880, 1.15]}",
     do=f"[angel float start end amp=14 roll=2, angel talk {r(S[6])} {r(E[6])}, angel raise {mid(6, .7)} end]",
     fx="[rays start end x=540 y=700]",
     sfx=f"[syn_riser {mid(6, .6)} -14]")
# ---- 7: God opened her eyes: rack focus from Hagar (stage) to the well (mid layer)
shot(id="eyes", cut="flash", xf=0, scene="beer_well", mood="hagar_gold", **{"from": r(S[7] - .8)},
     cam="{z: [1.45, 1.2], x: [500, 640], y: [1500, 1380]}",
     chars="{hsit: [420, 1800, 1.05, -1]}",
     do="[hsit look start end x=8 y=-8]",
     dof=f'{{rack: [1.0, 0.65], at: ["@eyes", "@well"], strength: 2.4}}',
     fx=f"[sparkle @well x=780 y=1180, sparkle {mid(7, .85)} x=700 y=1120, sparkle {r(E[7] + .3)} x=860 y=1230, rays @well end x=780 y=900, motes @well end x=1300 y=1100 n=10 color=#fff3d0]",
     sfx=f"[syn_riser {r(S[7] - .3)} -14, x24_shimmer {r(S[7] + .9)} -10, syn_sparkle {mid(7, .8)} -10]")
# ---- 8-9: the bottle filled; the boy drinks; warm payoff light
shot(id="fill", cut="dip", xf=0.5, scene="beer_glory", mood="hagar_glory", **{"from": r(S[8] - .3)},
     cam="{z: [1.25, 1.1], x: [640, 600], y: [1360, 1320]}",
     chars="{hagar: [520, 1640, 0.85], skinfull: [600, 1640, 0.5], ish: [360, 1660, 0.8]}",
     do="[hagar look start end x=-6, ish look start end x=6 y=-4, ish happy start end, hagar happy start end]",
     fx="[rays start end x=540 y=760, motes start end x=-220 y=1000 n=10 color=#fff3d0]",
     sfx=f"[syn_wave {r(S[8])} -16, syn_sparkle {mid(8, .6)} -14]")
shot(id="sight", cut="dip", xf=0.5, scene="beer_glory", mood="hagar_glory", **{"from": r(S[9] - .3)},
     cam="{z: [1.0, 0.95], x: [540, 540], y: [1200, 1000]}",
     chars="{hagar: [470, 1640, 0.7], ish: [330, 1650, 0.62], skinfull: [520, 1645, 0.4]}",
     do="[ish happy start end, hagar happy start end]",
     fx="[rays start end x=540 y=760, motes start end x=-220 y=900 n=10 color=#fff3d0, motes start end x=1300 y=900 n=10 color=#fff3d0]",
     sfx=f"[syn_bell_low {mid(9, .5)} -12]")
# ---- 10-12: flashback to the spring on the way to Shur (whip in, memory light)
shot(id="memory", cut="whip", xf=0.45, scene="shur_spring", mood="hagar_memory", **{"from": r(S[10] - .5)},
     cam="{z: [1.0, 1.2], x: [540, 600], y: [1200, 1300]}",
     chars="{hagar: [-200, 1660, 0.9]}",
     do=f"[hagar walk start {mid(10, .7)}, hagar move start {mid(10, .7)} x=420 e=out, hagar look {mid(10, .7)} end x=6]",
     fx="[motes start end x=-220 y=1000 n=8 color=#ffe8d0]",
     sfx=f"[syn_whoosh {r(S[10] - .55)} -10, x24_steps {r(S[10])} -18, syn_lap {r(S[10])} -18]")
shot(id="shur", cut="dip", xf=0.5, scene="shur_spring", mood="hagar_memory", **{"from": r(S[11] - .3)},
     cam="{z: [1.35, 1.6], x: [600, 640], y: [1360, 1300]}",
     chars="{glow: [820, 1500, 1.0], angel: [820, 1700, 0.9, -1], hagar: [420, 1700, 0.95]}",
     do=f"[angel talk {r(S[11])} {r(E[11])}, angel welcome {mid(11, .5)} {r(E[11] + .2)}, hagar look start end x=8, hagar talk {r(S[12])} {r(E[12])}, hagar fear {r(S[12])} {r(E[12])}]",
     fx="[motes start end x=1300 y=1100 n=8 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(S[11] - .2)} -14]")
# ---- 13-14: back at the well, golden; she names Him. Close-up, looking up into warm light.
shot(id="name", cut="whip", xf=0.45, scene="beer_glory", mood="hagar_glory", **{"from": r(S[13] - .5)},
     cam="{z: [1.3, 2.05], x: [540, 540], y: [1400, 1160]}",
     chars="{glow: [380, 1000, 1.2], hagar: [540, 2080, 1.85]}",
     do=f"[hagar look start end x=-4 y=-10, hagar talk {r(S[14])} {r(E[14])}, hagar happy {r(E[14] + .15)} end]",
     fx="[rays start end x=380 y=760, motes start end x=-220 y=900 n=10 color=#fff3d0]",
     sfx=f"[syn_whoosh {r(S[13] - .55)} -12, syn_riser {r(S[14] - 1.2)} -14, syn_bell {r(S[14] + .1)} -10]")
# ---- card: the well in glory, slow drift up
shot(id="verse", cut="dip", xf=0.5, scene="beer_glory", mood="hagar_glory", **{"from": t_verse},
     cam="{z: [1.05, 1.15], x: [600, 640], y: [1150, 1100]}",
     chars="{hagar: [470, 1640, 0.62], ish: [340, 1650, 0.56]}",
     fx="[rays start end x=540 y=760, motes start end x=-220 y=900 n=10 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/hagar.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/hagar.yaml: end {end} s")
