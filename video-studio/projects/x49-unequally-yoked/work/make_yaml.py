#!/usr/bin/env python3
"""x49 "But He's Good" (AJ2 flow): writes svg/yoked.yaml from work/lines.json + work/vo_tx.json (13 lines). Times come from the words.

  0 leah  I'm dating a guy who doesn't believe in you...   7 leah  I do. But what if he believes later? People change.
  1 jesus What seek ye? (John 1:38)                          8 jesus For which of you... (Luke 14:28)      COUNT THE COST
  2 leah  I don't know... He's kinder than half...            9 jesus But seek ye first... (Matthew 6:33)
  3 jesus Every good gift... (James 1:17a)  concedes         10 leah  That's... really hard to hear.   (music dip)
  4 leah  So... it's okay?                                  11 jesus What I do thou knowest not now... (John 13:7)
  5 jesus Can two walk together... (Amos 3:3)   TYPE        12 jesus Be ye not unequally yoked... (2 Cor 6:14)  BEAM + STRIKE
  6 jesus lovest thou me more than these? (John 21:15)         card: 2 Corinthians 6:14
No moving arms (user rule Jan 1): rig2: false, no arm acts; life = camera, cuts, reel look, gentle head life, lip sync.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
assert len(L) == 13, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -14.5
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


t_verse = r(E[12] + 1.1)   # room for the strike -> NO COMMUNION beat after "darkness"
end = r(t_verse + 4.5)
Y = []
w = Y.append
w('title: "But He\'s Good"')
w("motion_preset: cinematic")
w("rig2: false")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[12] + .3)}}}")
w("caption_style: story")
w("caption_words: 6")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["believe", "good", "kinder", "small", "gift", "okay", "together", "these", "later", "cost", "first", "hard", "hereafter", "unequally", "light", "darkness"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.5, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 0.9, handheld_cu: 0.7}")
w("secondary: {breath: 1.3, sway: 0.8, nod: 0.35}")
w("motion: {leaks: 0}")
w(f"tail: {r(end - E[12] - .3)}")
w('meta: {outcome: "A young woman tells Jesus she is dating a kind man who does not believe; Jesus grants that every good gift is from above, '
  'asks whether two can walk together unless they agree, and gives the verdict in 2 Corinthians 6:14", '
  'setting: "A bright park at golden hour: blue sky, soft clouds, green hills, round trees, a winding sand path, a bench and flower beds", '
  'hook: "I\'m dating a guy who doesn\'t believe in you. But he\'s good to me."}')
w("log:")
w('  scripture: "Jesus speaks only KJV words, checked with tools/verse.py: John 1:38 (What seek ye?), James 1:17 first clause, Amos 3:3, '
  'John 21:15 (lovest thou me more than these?), Luke 14:28, Matthew 6:33, John 13:7 clause, 2 Corinthians 6:14 (whole verse). '
  'Verse card 2 Corinthians 6:14. Leah is an original modern character speaking plain English."')
w('  format: "AJ2 flow remake (two voices, no narrator, cut on speaker change): dilemma hook with a built-in defence, probe, context, '
  'Jesus concedes a point, pushback, two reframing questions, second pushback, the firm line, the admission, the verse as verdict, card. '
  'Lines, character and art are ours. Cinematic preset, reel look, rig2 false (no moving arms)."')

cast = {"leah": "{puppet: leah_still}", "jesus": "{puppet: jesus_still}"}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


# ---- shot boundaries (cut on the change of speaker; wipes between framings of one character)
c_j1 = r(S[1] - .5)
c_l2 = r(S[2] - .45)
c_j2 = r(S[3] - .5)
c_l3 = r(S[4] - .45)
c_j3 = r(S[5] - .5)
c_two = r(S[6] - .5)          # lovest thou me: the two-shot
c_l4 = r(S[7] - .45)
c_j5 = r(S[8] - .5)
c_j6 = r(S[9] - .55)          # seek ye first: wider, the sun behind him
c_l5 = r(S[10] - .5)
c_j7 = r(S[11] - .5)          # what I do: tender two-shot
c_j8 = r(S[12] - .6)          # the verdict: close, beam

w("callouts:")
label("JOHN 1:38", S[1], E[1] + .2)
label("JAMES 1:17", S[3], E[3] + .3)
label("AMOS 3:3", S[5], E[5] + .3)
w(f'  - {{fx: type, text: "CAN TWO WALK TOGETHER?", key: "TOGETHER?", key_color: gold, from: {r(S[5] + .1)}, to: {r(c_two - .35)}, y: 330, size: 64, color: white}}')
label("JOHN 21:15", S[6], E[6] + .2)
label("LUKE 14:28", S[8], E[8] + .3)
w(f'  - {{fx: stamp, text: "COUNT THE COST", from: {r(wt("counteth") - .05)}, to: {r(c_j6 - .35)}, y: 360, size: 46, color: cream}}')
label("MATTHEW 6:33", S[9], E[9] + .2)
w(f'  - {{fx: rise, text: "SEEK YE FIRST", from: {r(wt("first", k=9) - .1)}, to: {r(c_l5 - .35)}, y: 360, size: 60, color: gold}}')
label("JOHN 13:7", S[11], E[11] + .3)
label("2 CORINTHIANS 6:14", S[12], E[12] + .2)
w(f'  - {{fx: strike, text: "LIGHT + DARKNESS", at: {r(wt("darkness") + .05)}, then: "NO COMMUNION", then_at: {r(wt("darkness") + .4)}, '
  f'from: {r(wt("light") - .1)}, to: {r(t_verse - .35)}, y: 265, size: 54, color: cream, then_size: 48}}')
w(f'  - {{fx: fade, text: "Be ye not unequally yoked together with unbelievers: for what fellowship hath righteousness with unrighteousness? '
  f'and what communion hath light with darkness?", label: "2 CORINTHIANS 6:14 \u00b7 KJV", label_color: gold, wrap: true, '
  f'from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 58, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


MOTES = "motes start end x=-220 y=1000 n=10 color=#fff2c8, motes start end x=1300 y=1000 n=10 color=#fff2c8"
BEAM = "beam start end x={x} y=-180 len=2300 w0=240 w1=900 angle={a} op={op} motes=14 color=#fff3c8"
FLOWERS = "{kind: flower, n: 26, seed: 11, band: [1560, 1980], scale: [.7, 1.3], layer: near}"

# ---- 0 HOOK: wide two-shot in the park, slow push to Leah
shot(id="hook", scene="x49_park", mood="x49_gold", cut="hard",
     cam="{z: [1.04, 1.16], x: [540, 485], y: [1300, 1340]}",
     chars="{leah: [330, 1760, 1.15], jesus: [700, 1750, 1.15]}",
     do=f"[leah talk {r(S[0])} {r(E[0])}, leah look start end x=6, jesus look start end x=-6]",
     scatter=f"[{FLOWERS}]",
     fx=f"[rays start end x=880 y=840, {MOTES}]",
     sfx=f"[x24_birds 0.0 -20, syn_sparkle {r(wt('good', n=2) - .05)} -20]")
# ---- 1 Jesus, medium, gentle drift: What seek ye?
shot(id="j1", cut="wipe", xf=0.35, scene="x49_park_cu_r", mood="x49_gold", **{"from": c_j1},
     cam="{z: [1.5, 1.58], x: [520, 550], y: [1500, 1490]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[1])} {r(E[1])}, jesus look start end x=-5 y=2]",
     fx=f"[motes start end x=-200 y=1200 n=8 color=#fff2c8]",
     sfx=f"[syn_swish {r(c_j1 - .1)} -18]")
# ---- 2 Leah MCU: context
shot(id="l2", cut="wipe", xf=0.35, wipe_dir=-1, scene="x49_park_cu", mood="x49_gold", **{"from": c_l2},
     cam="{z: [1.55, 1.68], x: [540, 560], y: [1480, 1460]}",
     chars="{leah: [560, 2180, 1.8]}",
     do=f"[leah talk {r(S[2])} {r(E[2])}, leah look start end x=5 y=1]",
     fx=f"[motes start end x=1300 y=1200 n=8 color=#fff2c8]",
     sfx=f"[syn_swish {r(c_l2 - .1)} -18]")
# ---- 3 Jesus concedes a point: soft beam
shot(id="j2", cut="wipe", xf=0.35, scene="x49_park_cu_r", mood="x49_glory", **{"from": c_j2},
     cam="{z: [1.55, 1.7], x: [540, 540], y: [1520, 1480]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[3])} {r(E[3])}, jesus look start end x=-5 y=2]",
     fx=f"[{BEAM.format(x=420, a=4, op=.5)}, glow start end x=180 y=980 r=260 color=#fff2c0 layer=far]",
     sfx=f"[syn_swish {r(c_j2 - .1)} -18, syn_bell {r(wt('gift') - .1)} -18]")
# ---- 4 Leah close: So... it's okay? (hopeful)
shot(id="l3", cut="wipe", xf=0.35, wipe_dir=-1, scene="x49_park_cu", mood="x49_gold", **{"from": c_l3},
     cam="{z: [1.8, 1.9], x: [560, 560], y: [1420, 1410], handheld: 0.5}",
     chars="{leah: [560, 2180, 1.8]}",
     do=f"[leah talk {r(S[4])} {r(E[4])}, leah look start end x=5 y=-2]",
     sfx=f"[syn_swish {r(c_l3 - .1)} -18]")
# ---- 5 Jesus: Can two walk together? (typed headline)
shot(id="j3", cut="wipe", xf=0.35, scene="x49_park_cu_r", mood="x49_gold", **{"from": c_j3},
     cam="{z: [1.45, 1.6], x: [540, 530], y: [1540, 1500]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[5])} {r(E[5])}, jesus look start end x=-5 y=2]",
     fx=f"[motes start end x=-200 y=1200 n=8 color=#fff2c8]",
     sfx=f"[syn_swish {r(c_j3 - .1)} -18, x24_steps {r(wt('walk') - .1)} -24]")
# ---- 6 two-shot (reverse angle): lovest thou me more than these?
shot(id="two", cut="wipe", xf=0.35, wipe_dir=-1, scene="x49_park_r", mood="x49_gold", **{"from": c_two},
     cam="{z: [1.22, 1.34], x: [520, 520], y: [1440, 1420]}",
     chars="{leah: [330, 1860, 1.25], jesus: [670, 1850, 1.25]}",
     do=f"[jesus talk {r(S[6])} {r(E[6])}, jesus look start end x=-6, leah look start end x=6]",
     fx=f"[glow start end x=200 y=840 r=300 color=#fff2c0 layer=far, {MOTES}]",
     sfx=f"[syn_swish {r(c_two - .1)} -18, syn_bell_low {r(S[6])} -20]")
# ---- 7 Leah: I do. But what if he believes later?
shot(id="l4", cut="wipe", xf=0.35, scene="x49_park_cu", mood="x49_gold", **{"from": c_l4},
     cam="{z: [1.6, 1.75], x: [560, 560], y: [1470, 1440]}",
     chars="{leah: [560, 2180, 1.8]}",
     do=f"[leah talk {r(S[7])} {r(E[7])}, leah look start end x=5 y=1]",
     sfx=f"[syn_swish {r(c_l4 - .1)} -18]")
# ---- 8 the firm line: Luke 14:28, COUNT THE COST stamp + glow
shot(id="j5", cut="wipe", xf=0.35, wipe_dir=-1, scene="x49_park_cu_r", mood="x49_gold", **{"from": c_j5},
     cam="{z: [1.5, 1.72], x: [540, 540], y: [1530, 1470]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[8])} {r(E[8])}, jesus look start end x=-4 y=2]",
     fx=f"[glow start end x=180 y=980 r=300 color=#ffe6a0 layer=far, motes start end x=-200 y=1200 n=8 color=#fff2c8]",
     sfx=f"[syn_swish {r(c_j5 - .1)} -18, syn_impact {r(wt('counteth') - .05)} -14]")
# ---- 9 Matthew 6:33: wider, the low sun behind him, beam
shot(id="j6", cut="wipe", xf=0.35, scene="x49_park_r", mood="x49_glory", **{"from": c_j6},
     cam="{z: [1.25, 1.4], x: [600, 620], y: [1420, 1400]}",
     chars="{jesus: [640, 1840, 1.3]}",
     do=f"[jesus talk {r(S[9])} {r(E[9])}, jesus look start end x=-6 y=2]",
     scatter=f"[{FLOWERS}]",
     fx=f"[{BEAM.format(x=640, a=0, op=.55)}, rays start end x=200 y=840, {MOTES}]",
     sfx=f"[syn_swish {r(c_j6 - .1)} -18, syn_sparkle {r(wt('kingdom') - .1)} -20]")
# ---- 10 Leah close, the sun behind a cloud: That's... really hard to hear. (music dips)
shot(id="l5", cut="wipe", xf=0.35, wipe_dir=-1, scene="x49_park_cool", mood="x49_cool", **{"from": c_l5},
     cam="{z: [1.8, 1.95], x: [560, 560], y: [1420, 1400], handheld: 0.4}",
     chars="{leah: [560, 2180, 1.8]}",
     do=f"[leah talk {r(S[10])} {r(E[10])}, leah look start end x=3 y=5]",
     sfx=f"[x24_hush {r(c_l5)} -18]")
# ---- 11 tender two-shot: What I do thou knowest not now
shot(id="j7", cut="wipe", xf=0.35, scene="x49_park", mood="x49_gold", **{"from": c_j7},
     cam="{z: [1.22, 1.32], x: [515, 515], y: [1450, 1430]}",
     chars="{leah: [300, 1860, 1.25], jesus: [640, 1850, 1.25]}",
     do=f"[jesus talk {r(S[11])} {r(E[11])}, jesus look start end x=-6, leah look start end x=6 y=2]",
     fx=f"[glow start end x=880 y=840 r=300 color=#fff2c0 layer=far, {MOTES}]",
     sfx=f"[syn_swish {r(c_j7 - .1)} -18]")
# ---- 12 THE VERDICT: Jesus close, beam payoff, LIGHT + DARKNESS struck
shot(id="j8", cut="flash", xf=0, scene="x49_park_cu_r", mood="x49_glory", **{"from": c_j8},
     cam="{z: [1.55, 1.8], x: [540, 540], y: [1560, 1460]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[12])} {r(E[12])}, jesus look start end y=3]",
     fx=f"[{BEAM.format(x=540, a=0, op=.6)}, glow start end x=540 y=1180 r=380 color=#fff6d8, {MOTES}]",
     sfx=f"[syn_riser {r(c_j8 - 1.0)} -20, syn_cymbal {r(c_j8 - .2)} -18, syn_bell {r(wt('light') - .05)} -18]")
# ---- card
shot(id="verse", cut="wipe", xf=0.5, scene="x42_card", mood="x49_glory", **{"from": t_verse},
     cam="{z: [1.05, 1.15], x: [540, 560], y: [1100, 1060]}",
     fx="[rays start end x=540 y=1180, motes start end x=-220 y=900 n=14 color=#fff3d0, motes start end x=1300 y=900 n=14 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -16]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/yoked.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/yoked.yaml: end {end} s, verse {t_verse}")
