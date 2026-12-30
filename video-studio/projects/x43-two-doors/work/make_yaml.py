#!/usr/bin/env python3
"""x43 "Two Doors": writes svg/doors.yaml from work/lines.json + work/vo_tx.json (9 lines). Every time comes from the words.

  0 kai   Jesus! Open this door. Now.            5 kai   It's my life. My choice.
  1 jesus What seek ye? (John 1:38)                  (breath: the gold glow falters, a crack shows darkness)
  2 kai   My dream. My big break. ...            6 jesus I am the door: by me ... (John 10:9)   TURN
      (wordless: Jesus points to the plain door) 7 kai   What if I'm scared it won't work out?
  3 kai   That one? It's plain. ...              8 jesus I am with you alway. (Matthew 28:20)  PAYOFF
  4 jesus Follow me. (Matthew 9:9)                   (wordless: both hands on the plain door, it opens; the garden)
                                                      card: Proverbs 16:9
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
assert len(L) == 9, len(L)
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


t_door = r(E[8] + .45)          # wordless: hands on the plain door
t_open = r(t_door + 1.0)        # the leaf swings
t_garden = r(t_door + 2.3)
t_verse = r(t_garden + 2.1)
end = r(t_verse + 4.2)
Y = []
w = Y.append
w('title: "Two Doors"')
w("motion_preset: cinematic")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[8] + .3)}}}")
w("caption_style: story")
w("caption_words: 12")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["Now", "dream", "plain", "boring", "Follow", "choice", "door", "saved", "scared", "alway"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.5, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 1.0, handheld_cu: 0.8}")
w("secondary: {breath: 1.5, sway: 1.2, nod: 1.3}")
w("motion: {leaks: 0.3}")
w(f"tail: {r(end - E[8] - .3)}")
w('meta: {outcome: "A young man demands that Jesus open a glowing gold door (his own plan); Jesus points him to a small plain door, '
  'answers only in KJV words, and they open the plain door together onto a bright garden path", '
  'setting: "A bright open hall with tall arches onto blue sky and green hills; a glossy gold door; a small plain wooden door; a garden path", '
  'hook: "Jesus! Open this door. Now."}')
w("log:")
w('  scripture: "Jesus speaks only KJV words: John 1:38 (What seek ye?), Matthew 9:9 (Follow me.), John 10:9 (I am the door: by me if any man enter in, '
  'he shall be saved.), Matthew 28:20 (I am with you alway.). Verse card Proverbs 16:9. Kai is an original modern character speaking plain English."')
w('  format: "Two-voice dialogue reel, no narrator (x43 brief: flow of the most-viewed reel studied; lines, characters and art are ours). '
  'Cinematic preset, reel look, rig v2 (reach to the door handles, pointing arm, the door swings)."')

cast = {
    "kai": "{puppet: kai}", "jesus": "{puppet: jesus}",
    "gold": "{prop: x43_gold, w: 400, h: 760, anchors: {handle: [-41, -274]}}",
    "crack": "{prop: x43_crack, len: 260, seed: 3}",
    "pframe": "{prop: x43_pframe, w: 250, h: 470}",
    "pleaf": "{prop: x43_pleaf, w: 250, h: 470, anchors: {handle: [-214, -258], push: [-120, -300]}}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


# ---- shot boundaries
c_rev = r(S[1] - .55)              # reverse shot on Jesus
c_dream = r(S[2] - .45)
c_dins = r(wt("Everything") - .15)  # insert: the gold door, MY PLAN
c_point = r(E[2] + .3)             # wordless point
c_scoff = r(S[3] - .35)
c_pins = r(wt("small") - .25)       # insert: the plain door, HIS WAY
c_follow = r(S[4] - .5)
c_defy = r(S[5] - .45)
c_breath = r(E[5] + .3)
c_turn = r(S[6] - .45)
c_scared = r(S[7] - .45)
c_pay = r(S[8] - .45)

w("callouts:")
label("JOHN 1:38", S[1], E[1] + .2)
w(f'  - {{fx: type, text: "MY PLAN", key: "PLAN", key_color: gold, from: {r(c_dins + .15)}, to: {r(c_point - .35)}, y: 170, size: 84, color: white}}')
w(f'  - {{fx: type, text: "HIS WAY", key: "WAY", key_color: gold, from: {r(c_pins + .15)}, to: {r(c_follow - .35)}, y: 330, size: 84, color: white}}')
label("MATTHEW 9:9", S[4], E[4] + .3)
label("JOHN 10:9", S[6], E[6] + .3)
label("MATTHEW 28:20", S[8], E[8] + .2)
w(f'  - {{fx: fade, text: "A man\u2019s heart deviseth his way: but the LORD directeth his steps.", label: "PROVERBS 16:9 \u00b7 KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 70, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


SUN = "rays start end x=820 y=300"
MOTES = "motes start end x=-220 y=1000 n=10 color=#fff6d0, motes start end x=1300 y=1000 n=10 color=#fff6d0"
GOLDGLOW = "glow start end x={x} y={y} r={rr} color=#ffd860 layer=stage"

# ---- 0 HOOK (hard cut in): Kai yanks the gold door handle, Jesus beside him
shot(id="hook", scene="x43_hall", mood="x43_day", cut="hard",
     cam="{z: [1.1, 1.18], x: [580, 600], y: [1240, 1250]}",
     chars="{jesus: [345, 1680, 1.1], gold: [770, 1660, 1], kai: [595, 1720, 1.25]}",
     do=f"[kai reach 0 end to=gold.handle arm=B, kai lean 0.3 {r(E[0])} deg=-5, kai talk {r(S[0])} {r(E[0])}, "
        f"jesus look start end x=6]",
     fx=f"[{SUN}, {GOLDGLOW.format(x=770, y=1280, rr=330)}, {MOTES}]",
     sfx=f"[syn_impact 0.05 -10, x43_rattle 0.25 -8, x43_rattle 1.7 -10]")
# ---- 1 reverse: Jesus, calm
shot(id="rev", cut="wipe", xf=0.35, scene="x43_hall_cu", mood="x43_day", **{"from": c_rev},
     cam="{z: [1.5, 1.6], x: [540, 540], y: [1500, 1480]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[1])} {r(E[1])}, jesus look start end x=6 y=2]",
     fx=f"[motes start end x=1300 y=1200 n=8 color=#fff6d0]",
     sfx=f"[syn_swish {r(c_rev - .1)} -18]")
# ---- 2 Kai, excited, gestures at the gold door
shot(id="dream", cut="wipe", xf=0.35, wipe_dir=-1, scene="x43_hall", mood="x43_day", **{"from": c_dream},
     cam="{z: [1.45, 1.6], x: [600, 640], y: [1300, 1280]}",
     chars="{gold: [930, 1660, 1], kai: [520, 1760, 1.3]}",
     do=f"[kai talk {r(S[2])} {r(E[2])}, kai happy {r(S[2] - .4)} {r(S[2])}, kai reach {r(wt('dream') - .2)} {r(wt('break', end=True) + .2)} to=705:1425 arm=B, kai look start end x=6]",
     fx=f"[{GOLDGLOW.format(x=930, y=1280, rr=330)}, {MOTES}]",
     sfx=f"[syn_swish {r(c_dream - .1)} -18, syn_sparkle {r(wt('dream'))} -16]")
# ---- 2b insert: the gold door, glossy and glowing; MY PLAN
shot(id="goldins", cut="whip", xf=0.3, scene="x43_hall", mood="x43_glory", **{"from": c_dins},
     cam="{z: [1.15, 1.25], x: [540, 540], y: [1360, 1340]}",
     chars="{gold: [540, 1560, .9]}",
     fx=f"[{GOLDGLOW.format(x=540, y=1180, rr=380)}, sparkle {r(c_dins + .4)} x=380 y=950, sparkle {r(c_dins + 1.4)} x=700 y=1300, {MOTES}]",
     sfx=f"[syn_whoosh {r(c_dins - .1)} -14, syn_bell {r(c_dins + .2)} -16]")
# ---- 3 WORDLESS: Jesus turns and points across the hall; a beam finds the small plain door
shot(id="point", cut="wipe", xf=0.35, scene="x43_hall", mood="x43_day", **{"from": c_point},
     cam="{z: [1.15, 1.1], x: [560, 470], y: [1260, 1300]}",
     chars="{pframe: [190, 1640, 1.0], pleaf: [315, 1640, 1.0], jesus: [700, 1700, 1.2]}",
     do=f"[jesus reach {r(c_point + .15)} end to=60:1180 arm=A, jesus look start end x=-8]",
     fx=f"[beam {r(c_point + .4)} end x=190 y=-200 len=2100 w0=180 w1=620 angle=-6 op=.55 motes=12 color=#fff3c8, {MOTES}]",
     sfx=f"[syn_swish {r(c_point - .1)} -18, x24_shimmer {r(c_point + .5)} -12]")
# ---- 4 Kai scoffs (faces left, toward the plain door)
shot(id="scoff", cut="wipe", xf=0.35, wipe_dir=-1, scene="x43_hall_cu", mood="x43_day", **{"from": c_scoff},
     cam="{z: [1.5, 1.55], x: [560, 560], y: [1500, 1490]}",
     chars="{kai: [580, 2180, 1.8, -1]}",
     do=f"[kai talk {r(S[3])} {r(E[3])}, kai shake_head {r(wt('one') - .1)} {r(wt('plain', end=True))}, kai look start end x=6]",
     sfx=f"[syn_swish {r(c_scoff - .1)} -18]")
# ---- 4b insert: the plain door; HIS WAY
shot(id="plainins", cut="wipe", xf=0.35, scene="x43_hall", mood="x43_day", **{"from": c_pins},
     cam="{z: [1.35, 1.5], x: [540, 540], y: [1440, 1400]}",
     chars="{pframe: [540, 1820, 1.3], pleaf: [702, 1820, 1.3]}",
     fx=f"[beam start end x=540 y=-200 len=2200 w0=200 w1=700 angle=0 op=.5 motes=12 color=#fff3c8, {MOTES}]",
     sfx=f"[syn_swish {r(c_pins - .1)} -18, syn_sparkle {r(c_pins + .3)} -18]")
# ---- 5 Jesus holds out his hand: Follow me.
shot(id="follow", cut="wipe", xf=0.35, wipe_dir=-1, scene="x43_hall_cu", mood="x43_day", **{"from": c_follow},
     cam="{z: [1.5, 1.6], x: [520, 540], y: [1500, 1480]}",
     chars="{jesus: [470, 2160, 1.75]}",
     do=f"[jesus reach {r(S[4] - .3)} end to=820:1560 arm=B, jesus talk {r(S[4])} {r(E[4])}, jesus look start end x=6 y=2]",
     fx=f"[glow start end x=470 y=1150 r=300 color=#fff6d8, motes start end x=1300 y=1200 n=8 color=#fff6d0]",
     sfx=f"[syn_swish {r(c_follow - .1)} -18, syn_bell_low {r(S[4])} -18]")
# ---- 6 Kai walks back to the gold door, defiant
shot(id="defy", cut="wipe", xf=0.35, scene="x43_hall", mood="x43_day", **{"from": c_defy},
     cam="{z: [1.2, 1.3], x: [560, 640], y: [1260, 1250]}",
     chars="{gold: [860, 1660, 1], kai: [400, 1730, 1.22]}",
     do=f"[kai walk {r(c_defy + .2)} {r(E[5] + .1)} style=stroll, kai move {r(c_defy + .2)} {r(E[5] + .1)} x=580 e=io, kai talk {r(S[5])} {r(E[5])}, "
        f"kai shake_head {r(S[5])} {r(E[5])}]",
     fx=f"[{GOLDGLOW.format(x=860, y=1280, rr=330)}]",
     sfx=f"[syn_swish {r(c_defy - .1)} -18, x24_steps {r(c_defy + .25)} -16]")
# ---- 7 THE BREATH: close on the gold door; the glow flickers and a crack opens on darkness
t_cr = r(c_breath + .55)
shot(id="breath", cut="wipe", xf=0.35, scene="x43_hall_cu_dim", mood="x43_cool", **{"from": c_breath},
     cam="{z: [1.4, 1.6], x: [540, 520], y: [1380, 1360], handheld: 0.4}",
     chars="{gold: [540, 1880, 1.2], crack: [380, 1400, 1.2, 0.04]}",
     do=f"[crack swing {t_cr} {r(t_cr + .55)} to=25 e=out]",
     fx=f"[glow start end x=540 y=1420 r=380 color=#ffd860 flicker=1 layer=stage, shake {t_cr} a=8 d=.3]",
     sfx=f"[x43_crack {t_cr} -6, syn_drone {r(c_breath)} -16, syn_heartbeat {r(t_cr + .5)} -14]")
# ---- 8 THE TURN: low angle on Jesus, warm bloom, beam
shot(id="turn", cut="flash", xf=0, scene="x43_hall_cu", mood="x43_glory", **{"from": c_turn},
     cam="{z: [1.55, 1.75], x: [540, 540], y: [1560, 1470]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[6])} {r(E[6])}, jesus look start end y=4, jesus hand_chest {r(wt('door') - .3)} {r(wt('door', end=True) + .5)} arm=B]",
     fx=f"[beam start end x=540 y=-200 len=2300 w0=240 w1=900 angle=0 op=.55 motes=14 color=#fff3c8, glow start end x=540 y=1180 r=380 color=#fff6d8, {MOTES}]",
     sfx=f"[syn_cymbal {r(c_turn - .3)} -16, syn_riser {r(c_turn - 1.2)} -18]")
# ---- 9 Kai close, quiet
shot(id="scared", cut="wipe", xf=0.35, wipe_dir=-1, scene="x43_hall_cu", mood="x43_day", **{"from": c_scared},
     cam="{z: [1.6, 1.75], x: [580, 580], y: [1460, 1430], handheld: 0.5}",
     chars="{kai: [600, 2200, 1.85, -1]}",
     do=f"[kai talk {r(S[7])} {r(E[7])}, kai look start end x=4 y=5]",
     sfx=f"[x24_hush {r(c_scared)} -18]")
# ---- 10 PAYOFF two-shot: Jesus's hand on his shoulder
shot(id="payoff", cut="wipe", xf=0.35, scene="x43_hall", mood="x43_glory", **{"from": c_pay},
     cam="{z: [1.35, 1.45], x: [550, 550], y: [1500, 1490]}",
     chars="{jesus: [390, 1970, 1.35], kai: [720, 1990, 1.3, -1]}",
     do=f"[jesus reach {r(S[8] - .2)} end to=660:1420 arm=B, jesus talk {r(S[8])} {r(E[8])}, jesus look start end x=6, kai look start end x=6 y=-2]",
     fx=f"[glow start end x=390 y=1300 r=320 color=#fff3c0, sparkle {r(E[8] + .1)} x=880 y=1250, {MOTES}]",
     sfx=f"[syn_bell {r(S[8] - .2)} -14, syn_sparkle {r(E[8])} -16]")
# ---- 11 WORDLESS: both hands on the plain door; it swings open onto light
shot(id="open", cut="wipe", xf=0.35, scene="x43_hall", mood="x43_glory", **{"from": t_door},
     cam="{z: [1.08, 1.13], x: [545, 545], y: [1360, 1350]}",
     chars="{pframe: [540, 1760, 1.3], pleaf: [703, 1760, 1.3], kai: [250, 1790, 1.2], jesus: [860, 1780, 1.2]}",
     do=f"[kai reach {r(t_door + .1)} {r(t_open + .3)} to=pleaf.handle arm=B, jesus reach {r(t_door + .25)} {r(t_open + .3)} to=pleaf.push arm=A, "
        f"pleaf swing {t_open} {r(t_open + 1.0)} to=.12 e=out, kai look start end x=6, jesus look start end x=-6]",
     fx=f"[glow {t_open} end x=540 y=1480 r=420 color=#fff6d0, beam {t_open} end x=540 y=-200 len=2300 w0=220 w1=800 angle=0 op=.55 motes=14 color=#fff3c8, {MOTES}]",
     sfx=f"[x43_creak {r(t_open - .05)} -10, syn_riser {r(t_door)} -16, syn_bell {r(t_open + .6)} -12]")
# ---- 12 the garden path: they walk in together (wide)
shot(id="garden", cut="flash", xf=0, scene="x43_garden", mood="x43_glory", **{"from": t_garden},
     cam="{z: [1.15, 1.0], x: [560, 540], y: [1400, 1300]}",
     chars="{jesus: [200, 1760, .95], kai: [-60, 1780, .95]}",
     do=f"[jesus walk {r(t_garden + .1)} end style=stroll, jesus move {r(t_garden + .1)} end x=600 e=lin, "
        f"kai walk {r(t_garden + .1)} end style=stroll, kai move {r(t_garden + .1)} end x=330 e=lin]",
     scatter="[{kind: flower, n: 30, seed: 11, band: [1640, 2000], scale: [.7, 1.4], layer: near}, {kind: tree, n: 7, seed: 5, band: [1120, 1240], scale: [.6, 1.0], layer: mid}]",
     fx=f"[rays start end x=560 y=520, {MOTES}]",
     sfx=f"[syn_sparkle {r(t_garden)} -12, x24_birds {r(t_garden)} -16, x24_steps {r(t_garden + .2)} -20]")
# ---- card
shot(id="verse", cut="wipe", xf=0.5, scene="x42_card", mood="x43_glory", **{"from": t_verse},
     cam="{z: [1.05, 1.15], x: [540, 560], y: [1100, 1060]}",
     fx="[rays start end x=540 y=1180, motes start end x=-220 y=900 n=14 color=#fff3d0, motes start end x=1300 y=900 n=14 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/doors.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/doors.yaml: end {end} s, verse {t_verse}")
