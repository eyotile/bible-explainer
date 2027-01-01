#!/usr/bin/env python3
"""x53 "The One" (Luke 15:4-6, Luke 19:10): writes svg/lostsheep.yaml from work/lines.json + work/vo_tx.json (7 lines).

  0 kai   I've gone too far. God stopped looking for me a long time ago.     (night ledge, kai_sit, head down)
  1 narr  Jesus once told a story about a hundred sheep... and the one that wandered off.   (hills, flock, THE ONE)
  2 jesus Luke 15:4 (whole verse)                                           (golden hillside; flock insert on "doth not leave...")
  3 kai   Nobody goes after the one who ran.                                 (night CU)
  4 narr  He does. Into the thorns. Into the dark. Until he finds it.        (shepherd_search on the thorn path; the lamb, beam)
  5 jesus Rejoice with me; for I have found my sheep which was lost.        (shepherd_shoulders walks home; Jesus CU says it)
  6 kai   ...Me?                                                             (night CU, a beam finds him)      card: Luke 19:10
No arm acts (user rule Jan 1): rig2: false, gestures only from drawn poses. The shepherd puppets are NOT drawn as our Jesus,
so the parable is framed as Jesus's story: narrator "Jesus once told a story...", Jesus on screen telling it, a gold label
"JESUS'S STORY" on the shepherd shots, and Jesus himself (lip sync) saying "...I have found my sheep".
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
DUR = json.load(open(P / "work/vo_tx.json"))["duration"]
assert len(L) == 7, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -9.0
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]


def wt(word, k, n=1, end=False):
    c = 0
    for w in W:
        if w["w"].strip(",.?!:;\u2026").lower() == word.lower() and L[k]["s"] - .01 <= w["s"] <= L[k]["e"] + .01:
            c += 1
            if c == n:
                return w["e"] if end else w["s"]
    raise KeyError((word, k))


# ---- shot boundaries
c_hills = r(E[0] + .45)
c_jesus = r(S[2] - .45)
c_flock = r(wt("doth", 2) - .3)
c_jesus2 = r(wt("and", 2, n=1) - .3) if False else r(wt("go", 2) - .35)
c_kai2 = r(E[2] + .5)
c_search = r(S[4] - .35)
c_lamb = r(wt("into", 4, n=2) - .3)
t_find = r(wt("finds", 4))
c_home = r(E[4] + .55)
c_jcu = r(wt("for", 5) - .3)
c_kai3 = r(E[5] + .55)
c_up = r(E[6] + .4)            # wordless: he looks up into the light (kai_tear, shared x47 pose)
c_verse = r(c_up + 1.5)
end = r(DUR + .6)
assert c_flock - c_jesus > 3 and c_jesus2 - c_flock > 2.5 and c_lamb - c_search > 2.2 and c_jcu - c_home > 1.8, \
    (c_jesus, c_flock, c_jesus2, c_search, c_lamb, c_home, c_jcu)

Y = []
w = Y.append
w('title: "The One"')
w("motion_preset: cinematic")
w("rig2: false")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[6] + .3)}}}")
w("caption_style: story")
w("caption_words: 8")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["far", "looking", "hundred", "one", "lost", "ran", "thorns", "dark", "finds", "Rejoice", "found", "Me"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.5, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 0.9, handheld_cu: 0.7}")
w("secondary: {breath: 1.0, sway: 1.0, nod: 0.4}")
w("motion: {leaks: 0}")
w(f"tail: {r(end - E[6] - .3)}")
w('meta: {outcome: "A young man alone at night believes he has gone too far and God stopped looking for him; Jesus tells the parable of '
  'the hundred sheep, the shepherd goes into the thorns and the dark until he finds the one and carries it home rejoicing, and the '
  'young man looks up: Me?", setting: "A night overlook with a stone ledge and city lights; green hills with a flock; a golden hillside; '
  'a thorny cliff path at dusk; a moonlit thicket; a golden road home", hook: "I\'ve gone too far. God stopped looking for me."}')
w("log:")
w('  scripture: "Jesus speaks only KJV words: Luke 15:4 (whole verse) and Luke 15:6 (Rejoice with me; for I have found my sheep which '
  'was lost.). Verse card Luke 19:10. The narrator frames the parable as a story Jesus told; Kai is an original modern character."')
w('  format: "Narrator + two speaking characters with lip sync, parable told by Jesus with the shepherd as a character in His story. '
  'Cinematic preset, reel look, rig2 false (no moving arms), no arm acts."')

cast = {
    "kais": "{puppet: kai_sit}", "jesus": "{puppet: jesus_still_fill}", "shep": "{puppet: shepherd_search}",
    "shepS": "{puppet: shepherd_shoulders}", "lamb": "{puppet: lost_lamb}", "tear": "{puppet: kai_tear}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def label(text, a, b, y=150, size=36):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: {size}, color: gold}}')


w("callouts:")
w(f'  - {{fx: type, text: "THE ONE", key: "ONE", key_color: gold, sub: "A STORY JESUS TOLD", from: {r(c_hills + .35)}, to: {r(c_jesus - .35)}, '
  f'y: 300, size: 120, color: white}}')
label("LUKE 15:4", S[2], c_flock - .3)
label("LUKE 15:4", c_jesus2 + .1, E[2] + .2)
label("JESUS\u2019S STORY \u00b7 THE SHEPHERD", c_search + .2, c_lamb - .3)
label("LUKE 15:6", S[5], c_jcu - .3)
label("LUKE 15:6", c_jcu + .1, E[5] + .25)
w(f'  - {{fx: fade, text: "For the Son of man is come to seek and to save that which was lost.", label: "LUKE 19:10 \u00b7 KJV", '
  f'label_color: gold, wrap: true, from: {r(c_verse + .2)}, to: {r(end)}, y: 640, size: 74, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


NMOTES = "motes start end x=-200 y=1100 n=30 color=#c8d4ff, motes start end x=1280 y=1100 n=30 color=#c8d4ff"
GMOTES = "motes start end x=-220 y=1000 n=12 color=#fff6d0, motes start end x=1300 y=1000 n=12 color=#fff6d0"
FLOWERS = "{kind: flower, n: 22, seed: 11, band: [1720, 2000], scale: [.7, 1.3], layer: near}"

# ---- 0 HOOK: Kai alone on the stone ledge at night, head down (kai_sit; ledge top 1549 -> feet 1549 + 151*s)
KS = 1.5
shot(id="hook", scene="x53_night", mood="x53_night", cut="hard",
     cam="{z: [1.66, 1.98], x: [530, 590], y: [1450, 1410], handheld: 1.0}",
     chars=f"{{kais: [520, {r(1549 + 151 * KS)}, {KS}]}}",
     do=f"[kais talk {r(S[0])} {r(E[0])}, kais look start end x=-2 y=3]",
     fx=f"[{NMOTES}]",
     sfx="[syn_wind 0 -24, syn_swish 0.05 -20]")
# ---- 1 the parable: green hills, the flock; camera drifts right to the one far off on the rocks
shot(id="hills", cut="wipe", xf=0.4, scene="x53_hills", mood="x53_day", **{"from": c_hills},
     cam="{z: [1.12, 1.4], x: [420, 800], y: [1240, 1190], handheld: 0.5}",
     fx=f"[glow {r(wt("one", 1) - .2)} end x=1010 y=1070 r=110 color=#fff6c8 layer=mid, rays start end x=200 y=200, {GMOTES}]",
     scatter=f"[{FLOWERS}]",
     sfx=f"[syn_whoosh {r(c_hills - .15)} -18, x24_birds {r(c_hills)} -22, syn_sparkle {r(wt('one', 1))} -18]")
# draw the lost lamb apart on the ridge (mid layer) as a tiny sheep: done in the scene? no -> stage puppet would slide vs the layer.
# ---- 2 Jesus tells the story, golden hillside, slow push-in
JX = 560
shot(id="jesus", cut="wipe", xf=0.4, scene="x53_teach", mood="x53_gold", **{"from": c_jesus},
     cam="{z: [1.42, 1.6], x: [560, 560], y: [1500, 1470]}",
     chars=f"{{jesus: [{JX}, 2120, 1.7]}}",
     do=f"[jesus talk {r(S[2])} {r(c_flock + .1)}, jesus look start end x=-3 y=1]",
     fx=f"[beam start end x=-60 y=-200 len=2400 w0=220 w1=800 angle=-14 op=.35 motes=10 color=#fff3c8, {GMOTES}]",
     sfx=f"[syn_swish {r(c_jesus - .1)} -20]")
# ---- 2b insert while He speaks: the ninety and nine left on the hills
shot(id="flock", cut="wipe", xf=0.35, wipe_dir=-1, scene="x53_hills", mood="x53_day", **{"from": c_flock},
     cam="{z: [1.3, 1.42], x: [200, 330], y: [1540, 1520], handheld: 0.5}",
     scatter=f"[{FLOWERS}]",
     fx=f"[rays start end x=200 y=200, {GMOTES}]",
     sfx=f"[syn_swish {r(c_flock - .1)} -20, x24_birds {r(c_flock)} -24]")
# ---- 2c back on Jesus, closer: "and go after that which is lost, until he find it?"
shot(id="jesus2", cut="wipe", xf=0.35, scene="x53_teach_cu", mood="x53_gold", **{"from": c_jesus2},
     cam="{z: [1.95, 2.08], x: [560, 560], y: [1290, 1260]}",
     chars=f"{{jesus: [{JX}, 2120, 2.15]}}",
     do=f"[jesus talk {r(c_jesus2)} {r(E[2])}, jesus look start end x=-4 y=2]",
     fx=f"[beam start end x=-60 y=-200 len=2400 w0=220 w1=800 angle=-14 op=.4 motes=12 color=#fff3c8, {GMOTES}]",
     sfx=f"[syn_swish {r(c_jesus2 - .1)} -20, syn_bell_low {r(wt('lost', 2))} -20]")
# ---- 3 Kai, night close-up: "Nobody goes after the one who ran."
KC = 2.15
shot(id="kai2", cut="wipe", xf=0.35, wipe_dir=-1, scene="x53_night_cu", mood="x53_night", **{"from": c_kai2},
     cam="{z: [1.88, 2.14], x: [530, 590], y: [1670, 1630], handheld: 0.9}",
     chars=f"{{kais: [540, 2215, {KC}]}}",
     do=f"[kais talk {r(S[3])} {r(E[3])}, kais look start end x=-3 y=4]",
     fx=f"[{NMOTES}]",
     sfx=f"[syn_swish {r(c_kai2 - .1)} -20, x24_hush {r(c_kai2)} -22]")
# ---- 4 the shepherd searches: thorny cliff path at dusk, a short stroll toward the right (lantern side)
shot(id="search", cut="whip", xf=0.3, scene="x53_thorns", mood="x53_dusk", **{"from": c_search},
     cam="{z: [1.22, 1.36], x: [470, 560], y: [1380, 1350], handheld: 0.7}",
     chars="{shep: [360, 1800, 1.32]}",
     do=f"[shep walk {r(c_search + .15)} {r(c_lamb - .2)} style=stroll, shep move {r(c_search + .15)} {r(c_lamb - .2)} x=560 e=io, shep look start end x=6 y=1]",
     fx=f"[motes start end x=1300 y=900 n=14 color=#ffd8b0, beam start end x=900 y=-200 len=2300 w0=160 w1=620 angle=10 op=.25 motes=8 color=#ffe8d0]",
     sfx=f"[syn_whoosh {r(c_search - .15)} -16, syn_wind {r(c_search)} -16, x24_steps {r(c_search + .2)} -18, syn_heartbeat {r(wt('thorns', 4))} -18, x32_rustle {r(wt('thorns', 4))} -16]")
# ---- 5 the one, caught in the thorns, dark; the light finds it on "finds"
shot(id="lamb", cut="wipe", xf=0.35, scene="x53_thorn_cu", mood="x53_thornnight", **{"from": c_lamb},
     cam="{z: [1.4, 1.74], x: [500, 580], y: [1580, 1530], handheld: 0.9}",
     chars="{lamb: [540, 1900, 1.55]}",
     fx=f"[{NMOTES}, beam {r(t_find - .1)} end x=560 y=-200 len=2300 w0=200 w1=720 angle=4 op=.55 motes=14 color=#fff3c8, "
        f"glow {r(t_find)} end x=540 y=1560 r=300 color=#fff2c8 layer=stage]",
     sfx=f"[syn_swish {r(c_lamb - .1)} -20, syn_heartbeat {r(c_lamb + .1)} -16, syn_riser {r(t_find - 1.2)} -20, x24_shimmer {r(t_find)} -12, syn_bell {r(t_find + .1)} -16]")
# ---- 6 home on his shoulders, golden (wordless start, then Jesus's voice telling it: "Rejoice with me;")
shot(id="home", cut="flash", xf=0, scene="x53_home", mood="x53_gold", **{"from": c_home},
     cam="{z: [1.42, 1.56], x: [400, 500], y: [1420, 1400], handheld: 0.6}",
     chars="{shepS: [300, 1780, 1.3]}",
     do=f"[shepS walk {r(c_home + .1)} {r(c_jcu - .15)} style=stroll, shepS move {r(c_home + .1)} {r(c_jcu - .15)} x=520 e=io, shepS look start end x=5]",
     scatter=f"[{FLOWERS}]",
     fx=f"[rays start end x=540 y=1100, {GMOTES}, motes start end x=540 y=1200 n=14 color=#fff3c8]",
     sfx=f"[syn_cymbal {r(c_home - .3)} -20, x24_steps {r(c_home + .1)} -20, x24_birds {r(c_home)} -22]")
# ---- 7 Jesus says it Himself, warm close-up
shot(id="jcu", cut="wipe", xf=0.35, scene="x53_teach_cu", mood="x53_gold", **{"from": c_jcu},
     cam="{z: [1.94, 2.2], x: [540, 580], y: [1290, 1240]}",
     chars=f"{{jesus: [{JX}, 2120, 2.15]}}",
     do=f"[jesus talk {r(c_jcu)} {r(E[5])}, jesus look start end x=-3 y=1]",
     fx=f"[glow {r(c_jcu)} end x=180 y=1200 r=340 color=#fff2c8, beam start end x=-60 y=-200 len=2400 w0=240 w1=900 angle=-14 op=.45 motes=14 color=#fff3c8, {GMOTES}]",
     sfx=f"[syn_swish {r(c_jcu - .1)} -20, syn_sparkle {r(wt('found', 5))} -18]")
# ---- 8 Kai looks up: "...Me?" A warm beam finds him (from the upper left, never straight behind the head)
shot(id="kai3", cut="wipe", xf=0.35, wipe_dir=-1, scene="x53_night_cu", mood="x53_night", **{"from": c_kai3},
     cam="{z: [2.2, 1.9], x: [600, 540], y: [1620, 1660], handheld: 0.9}",
     chars=f"{{kais: [540, 2215, {KC}]}}",
     do=f"[kais look start {r(S[6] - .1)} x=-2 y=4, kais look {r(S[6] - .1)} end x=-4 y=-6, kais talk {r(S[6])} {r(E[6])}]",
     fx=f"[beam {r(c_kai3 + .3)} end x=260 y=-200 len=2500 w0=220 w1=820 angle=-12 op=.6 motes=16 color=#fff3c8, {NMOTES}]",
     sfx=f"[syn_swish {r(c_kai3 - .1)} -20, x24_shimmer {r(c_kai3 + .3)} -16]")
# ---- 8b wordless: he looks up into the light, a tear (drawn pose kai_tear; static, nobody speaks over it)
shot(id="up", cut="wipe", xf=0.35, scene="x53_night_cu", mood="x53_night", **{"from": c_up},
     cam="{z: [1.12, 1.24], x: [540, 560], y: [1250, 1220], handheld: 0.7}",
     chars="{tear: [540, 2250, 1.5]}",
     fx=f"[beam {r(c_up - .3)} end x=820 y=-200 len=2400 w0=220 w1=820 angle=10 op=.6 motes=18 color=#fff3c8, glow {r(c_up)} end x=860 y=1160 r=200 color=#fff2c8, {NMOTES}]",
     sfx=f"[syn_swish {r(c_up - .1)} -22, syn_sparkle {r(c_up + .1)} -18]")
# ---- card over the golden hills with the flock
shot(id="verse", cut="wipe", xf=0.5, scene="x53_home_card", mood="x53_gold", **{"from": c_verse},
     cam="{z: [1.0, 1.36], x: [460, 640], y: [1200, 1060], handheld: 1.2}",
     scatter=f"[{FLOWERS}]",
     fx=f"[rays start end x=540 y=1100, beam start end x=540 y=-200 len=2300 w0=240 w1=900 angle=0 op=.4 motes=18 color=#fff3c8, "
        f"motes start end x=-220 y=900 n=34 color=#fff3d0, motes start end x=1300 y=900 n=34 color=#fff3d0, motes start end x=540 y=1500 n=24 color=#ffffff]",
     sfx=f"[syn_sparkle {r(c_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/lostsheep.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/lostsheep.yaml: end {end}; cuts hills {c_hills} jesus {c_jesus} flock {c_flock} jesus2 {c_jesus2} kai2 {c_kai2} "
      f"search {c_search} lamb {c_lamb} find {t_find} home {c_home} jcu {c_jcu} kai3 {c_kai3} verse {c_verse}")
