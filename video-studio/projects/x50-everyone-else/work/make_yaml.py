#!/usr/bin/env python3
"""x50 "Everyone Else": writes svg/everyone.yaml from work/lines.json + work/vo_tx.json (14 lines). Times come from the words.
Flow of AJ3 (viral_blueprints.md): rule-challenge hook at 0.0 s, probe, missing out, Jesus's second question, pushback,
dignity and purpose, pushback 2 (love), the firm counsel, pushback 3 (failed), grace line, the verse spoken, card.

  0 kai   Everyone else is doing it. So why should I wait until I'm married?          park, MCU punch-in, typed EVERYONE ELSE IS
  1 jesus What is that to thee? follow thou me. (John 21:22)                          Jesus MCU, slow push, soft beam
  2 kai   But I'm missing out. My friends have all moved on. I'll be the last one left.   stamps MISSING OUT / MOVED ON / LAST ONE
  3 jesus For what shall it profit a man ... lose his own soul? (Mark 8:36)           wide two-shot, grow LOSE HIS OWN SOUL?
  4 kai   It's my body, though. It's my choice.                                       Kai CU
  5 narr  So Jesus told him what it was made for.                                     sunrise hilltop wide, beam + motes
  6 jesus Have ye not read ... male and female, (Matthew 19:4)                        Jesus on the hill, MADE ON PURPOSE
  7 jesus For this cause ... one flesh? (Matthew 19:5)                                hill two-shot, ONE FLESH
  8 kai   But what if I really love her?                                              Kai CU (hill)
  9 jesus If ye love me, keep my commandments. (John 14:15)                           Jesus CU glow
 10 jesus Blessed are the pure in heart: for they shall see God. (Matthew 5:8)        PURE IN HEART
 11 kai   And what if... I already failed?                                            kai_sit on the bench, soft light, hold
 12 jesus Neither do I condemn thee: go, and sin no more. (John 8:11)                 Jesus beside the bench, gold light, sparkle
 13 narr  For this is the will of God ... abstain from fornication: (1 Thess 4:3)     kai_tear CU, then golden hill wide
      card: 1 Thessalonians 4:3
No arm acts (user rule Jan 1): rig2: false; Jesus = jesus_still (armless rig copy), Kai = kai / kai_sit / kai_tear (drawn poses).
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
assert len(L) == 14, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -8.0
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]


def wt(word, n=1, k=None, end=False):
    c = 0
    for w in W:
        if w["w"].strip(",.?!:;\u2026").lower() == word.lower() and (k is None or L[k]["s"] - .01 <= w["s"] <= L[k]["e"] + .01):
            c += 1
            if c == n:
                return w["e"] if end else w["s"]
    raise KeyError(word)


# ---- shot boundaries
c_j1 = r(S[1] - .45)
c_k2 = r(S[2] - .45)
c_two = r(S[3] - .5)
c_k3 = r(S[4] - .45)
c_hill = r(S[5] - .4)
c_jh = r(S[6] - .35)
c_hill2 = r(S[7] - .35)
c_k4 = r(S[8] - .45)
c_j4 = r(S[9] - .45)
c_k5 = r(S[11] - .55)
c_j5 = r(S[12] - .5)
c_tear = r(E[12] + .35)
c_gold = r(S[13] + 2.2)
t_verse = r(E[13] + .4)
end = r(t_verse + 5.2)

Y = []
w = Y.append
w('title: "Everyone Else"')
w("motion_preset: cinematic")
w("rig2: false")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[13] + .3)}}}")
w("caption_style: story")
w("caption_words: 7")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["everyone", "wait", "missing", "last", "soul", "body", "made", "flesh", "love", "pure", "failed", "condemn", "sanctification"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.5, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 0.9, handheld_cu: 0.7}")
w("secondary: {breath: 1.0, sway: 1.0, nod: 0.35}")
w("motion: {leaks: 0}")
w(f"tail: {r(end - E[13] - .3)}")
w('meta: {outcome: "A young man tells Jesus everyone else is doing it, so why wait until marriage; Jesus answers only in KJV words '
  '(follow me; what profit to lose your soul; He made them male and female, one flesh; if ye love me keep my commandments; '
  'the pure in heart shall see God); when he admits he already failed, Jesus says Neither do I condemn thee: go, and sin no more", '
  'setting: "A bright park on a hill path with a bench under blue sky and green hills; a sunrise hilltop", '
  'hook: "Everyone else is doing it. So why should I wait until I\'m married?"}')
w("log:")
w('  scripture: "Jesus speaks only KJV words (checked with tools/verse.py): John 21:22 (clause), Mark 8:36, Matthew 19:4 (clause) + 19:5, '
  'John 14:15, Matthew 5:8, John 8:11 (clause). The narrator reads 1 Thessalonians 4:3; verse card 1 Thessalonians 4:3. Kai is an original '
  'modern character speaking plain English."')
w('  format: "Two voices + narrator (flow of the AJ3 rule-challenge reel: hook, probe, pushbacks answered, grace for past failure, verse; '
  'lines, characters and art are ours). Cinematic preset, reel look, rig2 false (no moving arms); gestures only from drawn poses."')

cast = {
    "kai": "{puppet: kai}", "kais": "{puppet: kai_sit}", "tear": "{puppet: kai_tear}", "jesus": "{puppet: jesus_still2}",
    "bench": "{prop: x52_bench}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


w("callouts:")
w(f'  - {{fx: type, text: "EVERYONE ELSE IS", key: "ELSE", key_color: gold, from: {r(S[0] + .05)}, to: {r(c_j1 - .35)}, y: 215, size: 74, color: white}}')
label("JOHN 21:22", S[1], min(E[1] + .3, c_k2 - .35))
w(f'  - {{fx: stamp, text: "MISSING OUT", from: {r(wt("missing", k=2) - .05)}, to: {r(c_two - .35)}, y: 230, size: 52, color: cream}}')
w(f'  - {{fx: stamp, text: "MOVED ON", from: {r(wt("moved", k=2) - .05)}, to: {r(c_two - .35)}, y: 320, size: 52, color: cream}}')
w(f'  - {{fx: stamp, text: "LAST ONE", from: {r(wt("last", k=2) - .05)}, to: {r(c_two - .35)}, y: 410, size: 52, color: gold}}')
label("MARK 8:36", S[3], E[3] + .2)
w(f'  - {{fx: grow, text: "LOSE HIS OWN SOUL?", from: {r(wt("lose", k=3) - .05)}, to: {r(c_k3 - .35)}, y: 330, size: 50, color: white}}')
label("MATTHEW 19:4", S[6], min(E[6] + .2, c_hill2 - .35))
w(f'  - {{fx: rise, text: "MADE ON PURPOSE", from: {r(wt("made", 1, k=6) - .05)}, to: {r(c_hill2 - .35)}, y: 1190, size: 58, color: gold}}')
label("MATTHEW 19:5", S[7], E[7] + .2)
w(f'  - {{fx: stamp, text: "ONE FLESH", from: {r(wt("one", k=7) - .05)}, to: {r(c_k4 - .3)}, y: 330, size: 60, color: gold}}')
label("JOHN 14:15", S[9], E[9] + .3)
label("MATTHEW 5:8", S[10], E[10] + .2)
w(f'  - {{fx: rise, text: "PURE IN HEART", from: {r(wt("pure", k=10) - .05)}, to: {r(c_k5 - .35)}, y: 1190, size: 60, color: gold}}')
label("JOHN 8:11", S[12], min(E[12] + .2, c_tear - .3))
label("1 THESSALONIANS 4:3", S[13], E[13] + .2)
w(f'  - {{fx: fade, text: "For this is the will of God, even your sanctification, that ye should abstain from fornication:", '
  f'label: "1 THESSALONIANS 4:3 \u00b7 KJV", label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 660, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


SUN_L = "rays start end x=170 y=300"
MOTES = "motes start end x=-220 y=1000 n=10 color=#fff6d0, motes start end x=1300 y=1000 n=10 color=#fff6d0"
TREES = "{kind: tree, n: 6, seed: 7, band: [1330, 1400], scale: [.7, 1.0], layer: mid}"
FLOWERS = "{kind: flower, n: 24, seed: 11, band: [1700, 2000], scale: [.7, 1.3], layer: near}"
HFLOW = "{kind: flower, n: 26, seed: 5, band: [1480, 2000], scale: [.6, 1.2], layer: near}"
HTREES = "{kind: tree, n: 5, seed: 3, band: [1250, 1320], scale: [.5, .8], layer: mid}"

# ---- 1 HOOK (hard cut in): Kai by the park bench, MCU punch-in; typed EVERYONE ELSE IS
shot(id="hook", scene="x50_park", mood="x50_day", cut="hard",
     cam="{z: [2.25, 2.7], x: [615, 620], y: [1335, 1300]}",
     chars="{bench: [330, 1760, 1], kai: [620, 1800, 1.3]}",
     do=f"[kai talk {r(S[0])} {r(E[0])}, kai look start end x=-3 y=1]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx=f"[{SUN_L}, {MOTES}]",
     sfx="[x24_birds 0 -22, syn_swish 0.05 -18]")
# ---- 2 Jesus MCU, slow push, soft beam
shot(id="j1", cut="wipe", xf=0.35, scene="x50_park_cur", mood="x50_day", **{"from": c_j1},
     cam="{z: [1.95, 2.15], x: [540, 540], y: [1480, 1440]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[1])} {r(E[1])}, jesus look start end x=-4 y=1]",
     fx="[beam start end x=420 y=-200 len=2300 w0=560 w1=1300 angle=-6 op=.24 motes=10 color=#fff3c8]",
     sfx=f"[syn_swish {r(c_j1 - .1)} -20]")
# ---- 3 Kai: missing out (stamps stack above him)
shot(id="k2", cut="wipe", xf=0.35, wipe_dir=-1, scene="x50_park_cu", mood="x50_day", **{"from": c_k2},
     cam="{z: [1.88, 2.02], x: [565, 560], y: [1380, 1370]}",
     chars="{kai: [570, 2200, 1.85]}",
     do=f"[kai talk {r(S[2])} {r(E[2])}, kai look start end x=4 y=1]",
     sfx=f"[syn_swish {r(c_k2 - .1)} -20, thud {r(wt('missing', k=2))} -20, thud {r(wt('moved', k=2))} -20, thud {r(wt('last', k=2))} -18]")
# ---- 4 wide two-shot: Mark 8:36, grow LOSE HIS OWN SOUL?; riser in, taiko on "lose"
shot(id="two", cut="wipe", xf=0.35, scene="x50_park", mood="x50_day", **{"from": c_two},
     cam="{z: [1.14, 1.24], x: [575, 580], y: [1330, 1310]}",
     chars="{bench: [230, 1760, 1], kai: [380, 1800, 1.2], jesus: [760, 1790, 1.2]}",
     do=f"[jesus talk {r(S[3])} {r(E[3])}, jesus look start end x=-6, kai look start end x=7 y=-1]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx=f"[{SUN_L}, {MOTES}]",
     sfx=f"[syn_riser {r(c_two - 1.4)} -18, syn_swish {r(c_two - .1)} -20, syn_taiko {r(wt('lose', k=3))} -12]")
# ---- 5 Kai CU: my body, my choice
shot(id="k3", cut="wipe", xf=0.35, wipe_dir=-1, scene="x50_park_cu", mood="x50_day", **{"from": c_k3},
     cam="{z: [2.12, 2.28], x: [570, 575], y: [1395, 1380]}",
     chars="{kai: [570, 2200, 1.9]}",
     do=f"[kai talk {r(S[4])} {r(E[4])}, kai look start end x=5 y=-2]",
     sfx=f"[syn_swish {r(c_k3 - .1)} -20]")
# ---- 6 sunrise hilltop wide: narrator; beam + motes
shot(id="hill", cut="whip", xf=0.3, scene="x50_hill", mood="x50_sunrise", **{"from": c_hill},
     cam="{z: [1.0, 1.14], x: [560, 580], y: [1180, 1240], handheld: 0.6}",
     chars="{kai: [560, 1560, .62], jesus: [720, 1555, .62]}",
     do="[kai look start end x=6, jesus look start end x=-5]",
     scatter=f"[{HTREES}, {HFLOW}]",
     fx="[rays start end x=300 y=980, glow start end x=300 y=980 r=280 color=#fff2d0 layer=far, "
        "motes start end x=-220 y=1100 n=14 color=#fff3d0, motes start end x=1300 y=1100 n=14 color=#fff3d0]",
     sfx=f"[syn_whoosh {r(c_hill - .15)} -16, x24_shimmer {r(c_hill + .3)} -16, x24_birds {r(c_hill)} -24]")
# ---- 7 Jesus on the hill (J3a): MADE ON PURPOSE
shot(id="jh", cut="wipe", xf=0.35, scene="x50_hill_cu", mood="x50_sunrise", **{"from": c_jh},
     cam="{z: [2.0, 2.25], x: [560, 550], y: [1500, 1445]}",
     chars="{jesus: [560, 2160, 1.75]}",
     do=f"[jesus talk {r(S[6])} {r(E[6])}, jesus look start end x=-3 y=1]",
     fx="[glow start end x=40 y=1000 r=260 color=#fff2d0 layer=far, motes start end x=1300 y=1100 n=10 color=#fff3d0]",
     sfx=f"[syn_swish {r(c_jh - .1)} -20, syn_sparkle {r(wt('made', 1, k=6))} -18]")
# ---- 8 hill two-shot (J3b): ONE FLESH
shot(id="hill2", cut="wipe", xf=0.35, wipe_dir=-1, scene="x50_hill", mood="x50_sunrise", **{"from": c_hill2},
     cam="{z: [1.18, 1.28], x: [595, 600], y: [1370, 1350]}",
     chars="{kai: [415, 1800, 1.15], jesus: [770, 1790, 1.15]}",
     do=f"[jesus talk {r(S[7])} {r(E[7])}, jesus look start end x=-6, kai look start end x=7]",
     scatter=f"[{HTREES}, {HFLOW}]",
     fx="[rays start end x=300 y=980, motes start end x=-220 y=1100 n=12 color=#fff3d0, motes start end x=1300 y=1100 n=12 color=#fff3d0]",
     sfx=f"[syn_swish {r(c_hill2 - .1)} -20, syn_hit {r(wt('one', k=7))} -18]")
# ---- 9 Kai CU: what if I really love her?
shot(id="k4", cut="wipe", xf=0.35, scene="x50_hill_cu", mood="x50_sunrise", **{"from": c_k4},
     cam="{z: [2.12, 2.26], x: [580, 585], y: [1395, 1380]}",
     chars="{kai: [590, 2200, 1.9]}",
     do=f"[kai talk {r(S[8])} {r(E[8])}, kai look start end x=5 y=-3]",
     sfx=f"[syn_swish {r(c_k4 - .1)} -20]")
# ---- 10 Jesus CU glow (J4a + J4b): PURE IN HEART
shot(id="j4", cut="wipe", xf=0.35, wipe_dir=-1, scene="x50_hill_cu", mood="x50_glory", **{"from": c_j4},
     cam="{z: [2.0, 2.3], x: [540, 540], y: [1500, 1450]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[9])} {r(E[9])}, jesus talk {r(S[10])} {r(E[10])}, jesus look start end x=-4 y=1]",
     fx="[glow start end x=540 y=1120 r=380 color=#fff6d8 layer=mid, beam start end x=540 y=-200 len=2300 w0=560 w1=1300 angle=0 op=.26 motes=12 color=#fff3c8]",
     sfx=f"[syn_swish {r(c_j4 - .1)} -20, syn_bell_low {r(wt('pure', k=10))} -18]")
# ---- 11 Kai sits on the bench, soft light: already failed? then a wordless hold
shot(id="k5", cut="wipe", xf=0.4, scene="x50_park_soft", mood="x50_soft", **{"from": c_k5},
     cam="{z: [1.5, 1.66], x: [560, 565], y: [1440, 1420], handheld: 0.5}",
     chars="{bench: [470, 1760, 1], kais: [560, 1800, 1.25]}",
     do=f"[kais talk {r(S[11])} {r(E[11])}, kais look start end x=-2 y=3]",
     scatter=f"[{TREES}, {FLOWERS}]",
     sfx=f"[syn_swish {r(c_k5 - .1)} -22, syn_heartbeat {r(S[11] - .2)} -16, x24_hush {r(c_k5)} -20]")
# ---- 12 Jesus beside the bench, gold light: Neither do I condemn thee; sparkle on go, and sin no more
shot(id="j5", cut="wipe", xf=0.4, wipe_dir=-1, scene="x50_park_gold", mood="x50_glory", **{"from": c_j5},
     cam="{z: [1.14, 1.24], x: [600, 605], y: [1360, 1350]}",
     chars="{bench: [340, 1760, 1], kais: [430, 1800, 1.25], jesus: [775, 1790, 1.12]}",
     do=f"[jesus talk {r(S[12])} {r(E[12])}, jesus look start end x=-7 y=2, kais look start end x=3 y=2]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx=f"[glow start end x=775 y=1250 r=380 color=#fff2c8 layer=mid, beam {r(c_j5 + .3)} end x=775 y=-200 len=2300 w0=560 w1=1300 angle=-3 op=.26 motes=14 color=#fff3c8, "
        f"sparkle {r(wt('go', k=12))} x=775 y=1150, rays start end x=200 y=380]",
     sfx=f"[syn_swish {r(c_j5 - .1)} -20, syn_bell {r(S[12])} -16, syn_sparkle {r(wt('go', k=12))} -16]")
# ---- 13 Kai close-up: eyes up, one tear (narrator begins the verse)
shot(id="tear", cut="wipe", xf=0.45, scene="x50_park_gold_cu", mood="x50_glory", **{"from": c_tear},
     cam="{z: [1.04, 1.22], x: [548, 520], y: [1015, 985], handheld: 0.5}",
     chars="{tear: [540, 2080, 1.7]}",
     fx="[glow start end x=900 y=640 r=300 color=#fff4d0 layer=far]",
     sfx=f"[syn_swish {r(c_tear - .1)} -22, x24_shimmer {r(c_tear + .3)} -18]")
# ---- 14 golden hilltop wide: the two on the crest, narrator finishes the verse
shot(id="gold", cut="wipe", xf=0.45, wipe_dir=-1, scene="x50_hill_gold", mood="x50_glory", **{"from": c_gold},
     cam="{z: [1.12, 1.0], x: [600, 570], y: [1260, 1200], handheld: 0.7}",
     chars="{kai: [580, 1560, .62], jesus: [730, 1555, .62]}",
     do="[kai look start end x=-4 y=-3, jesus look start end x=-4 y=-2]",
     scatter=f"[{HTREES}, {HFLOW}]",
     fx="[rays start end x=320 y=760, glow start end x=320 y=760 r=280 color=#fff2d0 layer=far, "
        "motes start end x=-220 y=1000 n=16 color=#fff3d0, motes start end x=1300 y=1000 n=16 color=#fff3d0]",
     sfx=f"[syn_swish {r(c_gold - .1)} -22, x24_birds {r(c_gold)} -26]")
# ---- card over the golden hill
shot(id="verse", cut="dissolve", xf=0.5, scene="x50_hill_gold", mood="x50_glory", **{"from": t_verse},
     cam="{z: [1.0, 1.2], x: [520, 580], y: [1150, 1060], handheld: 0.9}",
     scatter=f"[{HTREES}, {HFLOW}]",
     fx="[rays start end x=320 y=760, glow start end x=320 y=760 r=280 color=#fff2d0 layer=far, "
        "motes start end x=-220 y=900 n=20 color=#fff3d0, motes start end x=1300 y=900 n=20 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/everyone.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/everyone.yaml: end {end} s, verse {t_verse}; cuts j1 {c_j1} k2 {c_k2} two {c_two} k3 {c_k3} hill {c_hill} jh {c_jh} "
      f"hill2 {c_hill2} k4 {c_k4} j4 {c_j4} k5 {c_k5} j5 {c_j5} tear {c_tear} gold {c_gold}")
