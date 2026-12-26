#!/usr/bin/env python3
"""x38-jacob "I Will Not Let Thee Go" (Gen 32). Writes svg/jacob.yaml from work/lines.json; every time is anchored to the
spoken lines, so new audio only needs `python3 work/make_yaml.py` and a build.
   0 narr  hook: running all his life          9 jacob 32:27b  Jacob.
   1 narr  heel-grabber, stole the blessing   10 narr  heel-grabber reflection
   2 narr  20 years, Esau + 400 men           11 angel 32:28a  no more Jacob, but Israel
   3 jacob 32:11 the prayer                   12 jacob 32:29a  tell me thy name
   4 narr  the Jabbok, alone, a man wrestled  13 angel 32:29b  wherefore...
   (wordless wrestling + the touch)          14 narr  32:29c  and he blessed him there
   5 narr  could barely stand, held on        15 jacob 32:30b  face to face
   6 angel 32:26a let me go                   16 narr  the sun rose, limping (+ wordless limp)
   7 jacob 32:26b I will not let thee go      17 narr  viewer turn
   8 angel 32:27a what is thy name            card: Genesis 32:28
usage: python3 work/make_yaml.py [--gain DB] [--nopair]   (--nopair: stage the wrestle with the two single puppets)"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
assert len(L) == 18, f"expected 18 lines, got {len(L)}"
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -3
PAIR = "--nopair" not in sys.argv and (P.parents[1] / "brand/puppets/wrestle/rig.json").exists()
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]
mid = lambda k, f=.5: r(S[k] + (E[k] - S[k]) * f)

# wordless stretches (the pauses after lines 4 and 16 are planned in plan.json)
t_wr = r(E[4] + .5)                 # wrestling starts
t_wr2 = r(t_wr + 3.3)               # whip to the medium
t_touch = r(S[5] - 2.4)             # the touch to the hip
t_limp = r(E[16] + .2)              # wordless limp
t_verse = r(E[17] + 1.1)
end = r(t_verse + 4.4)
last_e = E[17]

Y = []
w = Y.append
w('title: "I Will Not Let Thee Go (Jacob wrestles at the Jabbok)"')
w("out: build")
w("motion_preset: cinematic")
w("grain: false")
w("twos: false")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(last_e + .3)}}}")   # vo.wav is padded to the end (bed never goes silent)
w("caption_style: story")
w("caption_words: 8")
w('emph: ["running", "stopped", "heel-grabber", "blessing", "four", "hundred", "fear", "alone", "wrestled", "held", "go", "bless", "name", "Jacob", "Israel", "blessed", "face", "limping", "let", "begins"]')
w("music:")
w("  file: ../assets/gen/music_a.mp3" if (P / "assets/gen/music_a.mp3").exists() else "  synth: [\"0 warm 0.8\"]")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.6}")
w("motion: {leaks: 0.3}")
w(f"tail: {r(end - last_e - .3)}")
w('meta: {outcome: "Jacob, who spent his life running and grabbing, wrestles a man until dawn, is lamed, holds on, confesses his name and is renamed Israel; he limps away blessed", '
  'setting: "The ford of the Jabbok at night (blue-violet, moon, lamp-lit camp across the river), first light, then a warm bright sunrise", '
  'hook: "Jacob spent his life running. One night, someone stopped him."}')
w("log:")
w('  scripture: "Genesis 32 (KJV). Jacob speaks 32:11a, 32:26b, 32:27b, 32:29a, 32:30b word for word; the man (the angel puppet, Hos 12:4) speaks 32:26a, 32:27a, '
  '32:28a and 32:29b word for word. Narrator: plain modern bridges (25:26, 27:35-36, 31:41, 32:6, 32:22-24, 32:31) and quotes 32:29c. Verse card 32:28 in full."')
w('  format: "narrator + lip-synced characters (user standard Dec 19), cinematic motion preset, bright night palette, warm dawn payoff, verse card end, no comment outro."')
w("gold_speakers: [angel]")
w("cast:")
JAC = "jacob" if (P.parents[1] / "brand/puppets/jacob/rig.json").exists() else "gideon"   # stand-in only for layout tests
if JAC != "jacob":
    print("WARNING: jacob puppet missing, using gideon as a layout stand-in")
w(f"  jacob: {{puppet: {JAC}}}")
w("  angel: {puppet: angel}")
if PAIR:
    w("  pair: {puppet: wrestle}")
w("  glow: {prop: jab_glow}")
w("  glowsm: {prop: jab_glow, r: 320}")
w("  glowd: {prop: jab_glow, r: 700, c: '#ffe0a0'}")
w("  reeds: {prop: jab_reeds}")
w("  reedsd: {prop: jab_reeds, dawn: true}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


w("callouts:")
w(f'  - {{fx: grow, text: "I WILL NOT", from: {r(E[0] + .05)}, to: {r(S[1] + 1.2)}, y: 470, size: 92, color: gold}}')
w(f'  - {{fx: grow, text: "LET THEE GO", from: {r(E[0] + .3)}, to: {r(S[1] + 1.2)}, y: 580, size: 92, color: gold}}')
w(f'  - {{fx: rise, text: "HEEL-GRABBER", from: "@heelgrabber", to: {mid(1, .62)}, y: 520, size: 76, color: cream}}')
w(f'  - {{fx: map, from: {mid(1, .64)}, to: {r(E[1] + .5)}, a: "BEERSHEBA", b: "HARAN", ax: 760, ay: 640, bx: 280, by: 380}}')
w(f'  - {{fx: rise, text: "20 YEARS LATER", from: {r(S[2])}, to: {mid(2, .45)}, y: 470, size: 60, color: cream}}')
w(f'  - {{fx: slam, text: "400 MEN", from: "@four", to: {r(E[2] + .4)}, y: 520, size: 66, color: red}}')
label("GENESIS 32:11", S[3] + .1, E[3] + .3)
w(f'  - {{fx: rise, text: "THE RIVER JABBOK", from: {r(S[4])}, to: {mid(4, .45)}, y: 470, size: 56, color: cream}}')
label("GENESIS 32:26", S[6], E[7] + .3)
label("GENESIS 32:27", S[8], E[9] + .3)
w(f'  - {{fx: grey, from: {r(S[10])}, to: {mid(10, .55)}}}')
w(f'  - {{fx: rise, text: "HEEL-GRABBER", from: {r(S[10])}, to: {mid(10, .55)}, y: 520, size: 76, color: cream}}')
label("GENESIS 32:28", S[11], E[11] + .3)
w(f'  - {{fx: stamp, text: "ISRAEL", from: "@Israel", to: {r(E[11] + 1.2)}, y: 520, size: 100, color: gold}}')
label("GENESIS 32:29", S[12], E[14] + .3)
label("GENESIS 32:30", S[15], E[15] + .3)
w(f'  - {{fx: rise, text: "PENIEL", from: {mid(15, .3)}, to: {r(E[15] - .1)}, y: 480, size: 80, color: gold}}')
w(f'  - {{fx: rise, text: "\\"THE FACE OF GOD\\"", from: {mid(15, .4)}, to: {r(E[15] - .1)}, y: 580, size: 46, color: cream}}')
w(f'  - {{fx: grow, text: "DON\'T LET GO", from: {mid(17, .3)}, to: {r(E[17] + .5)}, y: 520, size: 84, color: gold}}')
w(f'  - {{fx: fade, text: "Thy name shall be called no more Jacob, but Israel: for as a prince hast thou power with God and with men, and hast prevailed.", '
  f'label: "GENESIS 32:28 · KJV", label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 620, size: 56, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


CU = "{z: [2.0, 2.15], y: [1170, 1150]}"       # waist-up close-up of a puppet at (x, 2080, 1.85)
CUR = "{z: [2.1, 1.98], y: [1150, 1170]}"      # the reverse drift for the other speaker

# ---- 0-1: the hook. Jacob hurries along a moonlit road (walk paired with move), the camera follows, then tilts up to the
# stars where the map of his flight draws (one shot: no dissolve on the same set)
shot(id="run", scene="moon_road", mood="x38_night", cut="hard",
     cam=f"{{z: [1.4, 1.0], x: [220, 760], y: [1420, 820]}}",
     chars="{glowsm: [540, 1500, 1.0], jacob: [150, 1640, 0.8], reeds: [1060, 1760, 1.0]}",
     do=f"[jacob move 0.0 {mid(1, .55)} x=980 e=lin, jacob walk 0.0 {mid(1, .55)} speed=2.2, jacob fear 0.0 {r(S[0] - .05)}, jacob look start end x=6]",
     fx="[motes start end x=540 y=1100 n=40 color=#ffe6c0, wind start end s=1.6 n=30]",
     sfx=f"[x38_night 0.0 -16, syn_steps 0.1 -14, syn_impact {r(E[0])} -8, syn_whoosh {r(E[0] + .2)} -14, syn_swish {mid(1, .62)} -16]")

# ---- 2-3: the far hills (Esau's dust), down to Jacob kneeling in prayer by the river: one shot, camera tilts and pushes in
shot(id="fear", cut="dip", xf=0.5, scene="jabbok_night", mood="x38_night", **{"from": r(S[2] - .4)},
     cam=f"{{z: [1.4, 2.0], x: [700, 500], y: [980, 1170]}}",
     chars="{glow: [540, 1200, 1.0], jacob: [540, 2080, 1.85], reeds: [980, 2140, 1.3]}",
     do=f"[jacob talk {r(S[3])} {r(E[3])}, jacob fear {r(S[2])} {r(S[3] - .1)}, jacob lean {r(S[2])} end deg=6, jacob look start {r(S[3])} x=8 y=-6, jacob look {r(S[3])} end y=-12]",
     fx=f"[dust {mid(2, .55)} x=860 y=1140 spread=160, motes start end x=540 y=1000 n=40 color=#fff0d0, wind start end s=1.0 n=22]",
     sfx=f"[syn_taiko {mid(2, .6)} -8, syn_drone {r(S[2])} -18, x38_night {r(S[2])} -18]")

# ---- 4: the ford at night: the camp's lamps across the water, Jacob alone; the man steps out of the dark (move + walk)
shot(id="alone", cut="dip", xf=0.35, scene="jabbok_night", mood="x38_night", **{"from": r(S[4] - .3)},
     cam=f"{{z: [1.0, 1.4], x: [400, 700], y: [1080, 1380]}}",
     chars="{glowsm: [520, 1560, 1.0], jacob: [520, 1660, 0.82], angel: [-260, 1660, 0.82, -1], reeds: [1040, 1780, 1.1]}",
     do=f"[jacob look start {mid(4, .6)} x=-6 y=-4, angel move {mid(4, .55)} {r(E[4] + .4)} x=250, angel walk {mid(4, .55)} {r(E[4] + .4)}, jacob fear {mid(4, .7)} end, jacob look {mid(4, .7)} end x=-8]",
     fx="[motes start end x=540 y=1300 n=40 color=#fff0c8, wind start end s=1.2 n=26]",
     sfx=f"[x38_night {r(S[4] - .3)} -14, syn_lap {mid(4, .3)} -16, syn_riser {mid(4, .6)} -14, syn_steps {mid(4, .6)} -14]")

# ---- wordless: the wrestle (wide, then a whip to the medium; the camera never stops)
if PAIR:
    WR_W = "{pair: [560, 1700, 0.95], reeds: [1060, 1800, 1.1]}"
    WR_DO = f"[pair float start end amp=6 roll=3, pair shiver start end]"
    WR_M = "{glowsm: [560, 1400, 1.0], pair: [560, 2000, 1.45], reeds: [-40, 2140, 1.4]}"
else:   # fallback: the two single puppets locked face to face, leaning in
    WR_W = "{jacob: [470, 1700, 0.9], angel: [660, 1700, 0.9, -1], reeds: [1060, 1800, 1.1]}"
    WR_DO = "[jacob lean start end deg=16, angel lean start end deg=14, jacob shiver start end, angel shiver start end, jacob float start end amp=5 roll=2, angel float start end amp=5 roll=2]"
    WR_M = "{glowsm: [560, 1400, 1.0], jacob: [450, 2040, 1.55], angel: [700, 2040, 1.55, -1], reeds: [-40, 2140, 1.4]}"
shot(id="wrestle", cut="whip", xf=0.3, scene="jabbok_night", mood="x38_night", **{"from": t_wr},
     cam="{z: [1.05, 1.3], x: [380, 700], y: [1300, 1380]}",
     chars=WR_W, do=WR_DO,
     fx=f"[dust {r(t_wr + .4)} x=520 y=1720 spread=140, spray {r(t_wr + 1.4)} x=640 y=1700, dust {r(t_wr + 2.4)} x=600 y=1720, shake {r(t_wr + .6)} a=8 d=.4, shake {r(t_wr + 2.2)} a=10 d=.4]",
     sfx=f"[x38_scuffle {r(t_wr + .1)} -8, x38_grip {r(t_wr + .6)} -8, syn_splash {r(t_wr + 1.4)} -12, x38_grip {r(t_wr + 2.2)} -8]")
shot(id="wrestle2", cut="whip", xf=0.3, scene="jabbok_night", mood="x38_night", **{"from": t_wr2},
     cam="{z: [1.25, 1.4], x: [560, 545], y: [1440, 1420]}",
     chars=WR_M, do=WR_DO,
     fx=f"[dust {r(t_wr2 + .3)} x=560 y=2000 spread=160, shake {r(t_wr2 + .5)} a=9 d=.4, motes start end x=560 y=1500 n=30 color=#fff0c8]",
     sfx=f"[syn_whoosh {r(t_wr2 - .2)} -10, x38_scuffle {r(t_wr2 + .1)} -9, x38_grip {r(t_wr2 + 1.1)} -8]")

# ---- wordless: the touch to the hip. A burst of light at the hip, a hard shake, an impact; Jacob buckles (line 5 over it)
HX, HY = (478, 1837) if PAIR else (430, 1840)      # the hip (Gen 32:25)
touch_chars = ("{glowsm: [560, 1400, 1.0], pair: [560, 2000, 1.45]}" if PAIR else
               "{glowsm: [560, 1400, 1.0], jacob: [450, 2040, 1.55], angel: [700, 2040, 1.55, -1]}")
touch_do = (f"[pair float start end amp=4 roll=2, pair shiver {r(t_touch + .25)} {r(t_touch + .9)}]" if PAIR else
            f"[jacob lean start {r(t_touch + .3)} deg=16, angel lean start end deg=10, jacob lean {r(t_touch + .3)} end deg=-10, "
            f"jacob shiver {r(t_touch + .25)} {r(t_touch + .9)}]")
shot(id="touch", cut="flash", xf=0, scene="jabbok_night", mood="x38_night", **{"from": r(t_touch - .2)},
     cam="{z: [1.5, 1.65], x: [520, 500], y: [1520, 1560]}",
     chars=touch_chars, do=touch_do,
     fx=f"[bloom {r(t_touch + .2)} {r(t_touch + 1.2)} x={HX} y={HY} r=360, burst {r(t_touch + .22)} x={HX} y={HY}, shake {r(t_touch + .25)} a=16 d=.5, sparkle {r(t_touch + .5)} x={HX + 60} y={HY - 80}]",
     sfx=f"[syn_impact {r(t_touch + .2)} -4, syn_taiko {r(t_touch + .25)} -6, x24_shimmer {r(t_touch + .3)} -14]")

# ---- 5: Jacob buckled, still holding on (two-shot, night); the man faces him
shot(id="holdon", cut="flash", xf=0, scene="jabbok_night", mood="x38_night", **{"from": r(S[5] - .35)},
     cam="{z: [1.35, 1.5], x: [560, 560], y: [1420, 1400]}",
     chars="{glowsm: [560, 1450, 1.0], jacob: [450, 1760, 1.05], angel: [690, 1760, 1.05, -1], reeds: [-80, 1900, 1.2]}",
     do=f"[jacob lean start end deg=14, jacob move start {mid(5, .3)} y=1790, jacob fear start end, angel lean start end deg=6, jacob shiver start end]",
     fx="[motes start end x=560 y=1300 n=30 color=#fff0c8]",
     sfx=f"[x38_grip {r(S[5] - .2)} -10, syn_heartbeat {r(S[5])} -14]")

# ---- 6-9: first light. Close-ups, speaker to speaker on hard cuts (no ghosting)
shot(id="letgo", cut="flash", xf=0, scene="jabbok_first", mood="x38_first", **{"from": r(S[6] - .45)},
     cam=CUR, chars="{glow: [760, 1200, 1.1], angel: [560, 2080, 1.85, -1]}",
     do=f"[angel talk {r(S[6])} {r(E[6])}, angel look start end x=-6]",
     fx=f"[motes start end x=760 y=1100 n=30 color=#ffe0d0, sweep {r(S[6])}]",
     sfx=f"[syn_riser {r(S[6] - .6)} -14, x24_birds {r(S[6])} -22]")
shot(id="hold", cut="hard", scene="jabbok_first", mood="x38_first", **{"from": r(S[7] - .25)},
     fx="[motes start end x=300 y=1100 n=30 color=#ffe0d0]",
     cam=CU, chars="{glow: [300, 1200, 1.1], jacob: [520, 2080, 1.85]}",
     do=f"[jacob talk {r(S[7])} {r(E[7])}, jacob yell {r(S[7])} {r(E[7])}, jacob lean start end deg=-5, jacob look start end x=8]",
     sfx=f"[x38_grip {r(S[7] - .2)} -12]")
shot(id="askname", cut="hard", scene="jabbok_first", mood="x38_first", **{"from": r(S[8] - .3)},
     fx="[motes start end x=760 y=1100 n=30 color=#ffe0d0]",
     cam="{z: [2.2, 2.3], y: [1150, 1140]}", chars="{glow: [760, 1200, 1.1], angel: [560, 2080, 1.85, -1]}",
     do=f"[angel talk {r(S[8])} {r(E[8])}, angel look start end x=-6]")
shot(id="myname", cut="hard", scene="jabbok_first", mood="x38_first", **{"from": r(S[9] - .3)},
     cam="{z: [2.05, 2.6], y: [1160, 1120]}", chars="{glow: [300, 1200, 1.1], jacob: [520, 2080, 1.85]}",
     do=f"[jacob talk {r(S[9])} {r(E[9])}, jacob look start end x=8 y=-4, jacob sad {r(E[9] + .2)} end]",
     fx=f"[motes {r(S[10])} end x=300 y=1100 n=30 color=#ffe0d0]",
     sfx=f"[syn_bell_low {r(S[9] + .1)} -12, syn_toll {r(S[10])} -16]")

# ---- 11: sunrise. "no more Jacob, but Israel" (two-shot, warm, rays, sparkle)
shot(id="israel", cut="flash", xf=0, scene="jabbok_dawn", mood="x38_dawn", **{"from": r(S[11] - .5)},
     cam="{z: [1.5, 1.32], x: [560, 560], y: [1380, 1340]}",
     chars="{glowd: [380, 1060, 1.0], jacob: [440, 1760, 1.05], angel: [690, 1760, 1.05, -1], reedsd: [1120, 1900, 1.2]}",
     do=f"[angel talk {r(S[11])} {r(E[11])}, jacob look start end x=8 y=-6, jacob lean start end deg=6]",
     fx=f"[rays start end, motes start end x=380 y=1100 n=30 color=#fff3d0, sparkle @Israel x=690 y=1150]",
     sfx=f"[syn_cymbal {r(S[11] - .9)} -12, syn_bell {mid(11, .75)} -10, x24_birds {r(S[11])} -20]")
# ---- 12-14: "tell me thy name" / "wherefore..." / he blessed him there (the man goes into the light)
shot(id="tellme", cut="hard", scene="jabbok_dawn", mood="x38_dawn", **{"from": r(S[12] - .3)},
     fx="[motes start end x=300 y=1100 n=30 color=#ffe0d0]",
     cam=CU, chars="{glow: [300, 1150, 1.1], jacob: [520, 2080, 1.85]}",
     do=f"[jacob talk {r(S[12])} {r(E[12])}, jacob look start end x=8 y=-4]")
shot(id="wherefore", cut="hard", scene="jabbok_dawn", mood="x38_dawn", **{"from": r(S[13] - .3)},
     cam=CUR, chars="{glow: [600, 1250, 1.2], angel: [560, 2080, 1.85, -1]}",
     do=f"[angel talk {r(S[13])} {r(E[13])}, angel look start end x=-6]",
     fx=f"[bloom {mid(13, .7)} {r(E[13] + .4)} x=560 y=1300 r=900, motes start end x=560 y=1200 n=30 color=#fff3d0]",
     sfx=f"[x24_shimmer {mid(13, .7)} -12]")
shot(id="blessed", cut="flash", xf=0, scene="jabbok_dawn", mood="x38_dawn", **{"from": r(S[14] - .35)},
     cam="{z: [1.45, 1.62], x: [520, 520], y: [1380, 1340]}",
     chars="{glowd: [690, 1450, 0.8], jacob: [440, 1760, 1.05], reedsd: [1120, 1900, 1.2]}",
     do="[jacob look start end x=10 y=-8, jacob lean start end deg=4]",
     fx="[rays start end, motes start end x=690 y=1300 n=30 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(S[14])} -12]")
# ---- 15: "face to face" (warm close-up)
shot(id="face", cut="whip", xf=0.3, scene="jabbok_dawn", mood="x38_dawn", **{"from": r(S[15] - .35)},
     cam="{z: [2.0, 2.35], y: [1170, 1140]}", chars="{glow: [300, 1100, 1.3], jacob: [520, 2080, 1.85]}",
     do=f"[jacob talk {r(S[15])} {r(E[15])}, jacob look start end x=-4 y=-10, jacob happy {r(E[15] + .2)} end]",
     fx="[rays start end, motes start end x=300 y=1000 n=30 color=#fff3d0]",
     sfx=f"[syn_bell_low {r(S[15])} -14]")
# ---- 16-17: the limp in the sunrise (move + walk style=tired, a lean), the camera follows, then lifts to the sun
shot(id="limp", cut="whip", xf=0.3, scene="jabbok_dawn", mood="x38_dawn", **{"from": r(S[16] - .4)},
     cam=f"{{z: [1.55, 1.0], x: [180, 780], y: [1500, 1000]}}",
     chars="{jacob: [120, 1680, 0.85], reedsd: [1080, 1800, 1.2]}",
     do=f"[jacob move {r(S[16])} {r(E[17] - .5)} x=980 e=lin, jacob walk {r(S[16])} {r(E[17] - .5)} style=tired speed=1.4, jacob lean start end deg=7, jacob look start end x=6 y=-4]",
     fx="[rays start end, motes start end x=380 y=1100 n=40 color=#fff3d0, wind start end s=1.6 n=36]",
     sfx=f"[x38_limp {r(S[16] + .1)} -12, x38_limp {r(S[16] + 3.3)} -14, x24_birds {r(S[16])} -16, syn_lap {r(E[16])} -18]")
# ---- the verse card (no characters, so a dissolve is fine)
shot(id="verse", cut="dissolve", xf=0.8, scene="jabbok_dawn", mood="x38_dawn", **{"from": t_verse},
     cam="{z: [1.45, 1.0], x: [640, 500], y: [1100, 900]}",
     fx="[rays start end, motes start end x=380 y=900 n=40 color=#fff3d0]",
     sfx=f"[syn_bell_low {r(t_verse + .1)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/jacob.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/jacob.yaml: end {end} s, pair={PAIR}")
