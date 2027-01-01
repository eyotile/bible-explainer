#!/usr/bin/env python3
"""x52 "Chose You First": writes svg/chose.yaml from work/lines.json + work/vo_tx.json (5 lines). Times come from the words.

  0 kai   Jesus... everybody takes me for granted. Who's ever there for me?   (park, phone face-up on the bench)
      (wordless inserts: "Happy birthday" -> Seen; his own cake, three empty chairs; group chat: can't / next time / sorry bro)
  1 kai   I keep chasing people who never choose me.                           (closer, quieter)
  2 jesus Ye have not chosen me, but I have chosen you. (John 15:16)          (Jesus walks in, beam)
  3 kai   You... chose me?
  4 jesus Yea, I have loved thee with an everlasting love. (Jeremiah 31:3)
      (wordless: the embrace; the phone buzzes on the bench, he doesn't look; light grows)   card: 1 John 4:19
No arm acts (user rule Jan 1): rig2: false, gestures only from the drawn pose kai_jesus_embrace.
Jesus = jesus_still (same art, no arm cut: the old rig's arm-cut edges showed thin vertical lines at the shoulders).
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
assert len(L) == 5, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -12.0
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
c_bday = r(E[0] + .12)          # insert 1: birthday text -> Seen
c_cake = r(c_bday + 1.5)       # insert 2: his cake, three empty chairs
c_group = r(c_cake + 1.45)       # insert 3: group chat excuses
c_close = r(S[1] - .45)         # back on the bench, closer
c_arrive = r(E[1] + .4)         # Jesus walks in
c_kcu = r(S[3] - .5)
c_jcu = r(S[4] - .45)
t_emb = r(E[4] + .45)           # wordless embrace
t_verse = r(t_emb + 3.6)
end = r(t_verse + 4.2)
assert c_group + 1.4 < c_close, (c_group, c_close)

Y = []
w = Y.append
w('title: "Chose You First"')
w("motion_preset: cinematic")
w("rig2: false")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[4] + .3)}}}")
w("caption_style: story")
w("caption_words: 12")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["granted", "chasing", "never", "chosen", "chose", "everlasting"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.5, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 0.9, handheld_cu: 0.7}")
w("secondary: {breath: 1.0, sway: 1.0, nod: 0.4}")
w("motion: {leaks: 0.3}")
w(f"tail: {r(end - E[4] - .3)}")
w('meta: {outcome: "A young man who always shows up for everyone feels taken for granted (a birthday text left on Seen, his own cake with '
  'empty chairs, a group chat of excuses); Jesus answers only in KJV words that He chose him first, and embraces him", '
  'setting: "A sunny park with a bench under blue sky and green hills; a bright little dining room; a phone screen", '
  'hook: "Jesus... everybody takes me for granted."}')
w("log:")
w('  scripture: "Jesus speaks only KJV words: John 15:16 (Ye have not chosen me, but I have chosen you.), Jeremiah 31:3 (Yea, I have loved thee '
  'with an everlasting love.). Verse card 1 John 4:19. Kai is an original modern character speaking plain English."')
w('  format: "Two-voice dialogue reel, no narrator (flow of @christthroughai DgC-EqaN3HP: one-sided relationships; lines, characters and art are ours). '
  'Cinematic preset, reel look, rig2 false (no moving arms), the embrace is one drawn pose."')

cast = {
    "kai": "{puppet: kai}", "kais": "{puppet: kai_sit}", "jesus": "{puppet: jesus_still}", "hug": "{puppet: kai_jesus_embrace}",
    "bench": "{prop: x52_bench}", "phone": "{prop: x52_phone_flat}", "phonelit": "{prop: x52_phone_flat, lit: 1}",
    "table": "{prop: x52_table, w: 900, h: 330}", "cake": "{prop: cake, lit: true}",
    "ch1": "{prop: x52_chair, color: '#d98f55'}", "ch2": "{prop: x52_chair, color: '#5fb0d8'}", "ch3": "{prop: x52_chair, color: '#8cc860'}",
    "hd1": "{prop: x52_header, name: Maya, sub: online, color: '#ff8fa8'}",
    "b1": "{prop: x52_bubble, side: out, text: 'Happy birthday Maya!!'}",
    "b2": "{prop: x52_bubble, side: out, text: 'Have the best day!'}",
    "seen": "{prop: x52_bubble, kind: seen, text: 'Seen 9:41'}",
    "hd2": "{prop: x52_header, name: Weekend crew, sub: 5 members, color: '#5fc46a'}",
    "g0": "{prop: x52_bubble, side: out, text: \"Who's free Friday?\"}",
    "g1": "{prop: x52_bubble, side: in, text: \"can't\", name: Jay}",
    "g2": "{prop: x52_bubble, side: in, text: 'next time', name: Sam}",
    "g3": "{prop: x52_bubble, side: in, text: 'sorry bro', name: Leo}",
    "cov": "{prop: x52_cover}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


w("callouts:")
label("JOHN 15:16", S[2], E[2] + .25)
w(f'  - {{fx: strike, text: "NEVER CHOSEN", at: {r(wt("chosen", 2, k=2) - .05)}, then: "CHOSEN BY HIM", then_at: {r(wt("you", k=2) + .1)}, '
  f'from: {r(S[2] + .2)}, to: {r(c_kcu - .35)}, y: 250, size: 78, color: white}}')
label("JEREMIAH 31:3", S[4], E[4] + .25)
w(f'  - {{fx: type, text: "LOVED FIRST", key: "FIRST", key_color: gold, from: {r(t_emb + .5)}, to: {r(t_verse - .35)}, y: 230, size: 96, color: white}}')
w(f'  - {{fx: fade, text: "We love him, because he first loved us.", label: "1 JOHN 4:19 \u00b7 KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 78, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


SUN = "rays start end x=860 y=320"
MOTES = "motes start end x=-220 y=1000 n=10 color=#fff6d0, motes start end x=1300 y=1000 n=10 color=#fff6d0"
TREES = "{kind: tree, n: 6, seed: 7, band: [1330, 1400], scale: [.7, 1.0], layer: mid}"
FLOWERS = "{kind: flower, n: 22, seed: 11, band: [1700, 2000], scale: [.7, 1.3], layer: near}"

# ---- 0 HOOK (hard cut in): Kai alone by the park bench, his phone face-up on the seat; he looks down at it
shot(id="hook", scene="x52_park", mood="x52_day", cut="hard",
     cam="{z: [1.34, 1.5], x: [470, 480], y: [1420, 1410]}",
     chars="{bench: [430, 1760, 1], phone: [280, 1594, 1.1], kais: [520, 1800, 1.25]}",
     do=f"[kais talk {r(S[0])} {r(E[0])}, kais look start end x=-2 y=3]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx=f"[{SUN}, {MOTES}]",
     sfx=f"[x24_birds 0 -22, syn_swish 0.05 -18]")
# ---- 1 insert: his birthday text to Maya -> Seen, no reply. New bubbles slide up from behind the input bar (cov), like a messenger.
t1 = r(c_bday + .3)
BS, OUTX, INX, HID = 1.15, 840, 240, 1710
shot(id="bday", cut="whip", xf=0.3, scene="x52_phone", mood="x52_day", **{"from": c_bday},
     cam="{z: [1.02, 1.1], x: [540, 540], y: [1080, 1060], handheld: 0.3}",
     chars=f"{{hd1: [540, 425, 1.3], b1: [{OUTX}, 1365, {BS}], b2: [{OUTX}, {HID}, {BS}], seen: [{OUTX - 6}, 1610, {BS}], cov: [540, 1800, 1]}}",
     do=f"[b2 move {t1} {r(t1 + .25)} y=1500 e=out, seen move {r(t1 + .7)} {r(t1 + .9)} y=1545 e=out]",
     sfx=f"[syn_whoosh {r(c_bday - .1)} -16, x52_send {t1} -12]")
# ---- 2 insert: his own cake with one candle, three empty chairs
shot(id="cake", cut="wipe", xf=0.35, scene="x52_room", mood="x52_soft", **{"from": c_cake},
     cam="{z: [1.36, 1.54], x: [540, 530], y: [1190, 1180], handheld: 0.4}",
     chars="{ch1: [540, 1640, 1], ch2: [690, 1640, 1], ch3: [840, 1640, 1], kai: [330, 1640, 1.2], table: [540, 1700, 1], cake: [410, 1352, 1.1]}",
     do=f"[kai look start end x=6 y=4]",
     fx=f"[glow start end x=410 y=1187 r=90 color=#ffd88a flicker=1 layer=stage]",
     sfx=f"[syn_swish {r(c_cake - .1)} -20, x52_tick {r(c_cake + .1)} -20]")
# ---- 3 insert: the group chat piles up excuses (each reply pushes the chat up one slot)
ga = [r(c_group + .3), r(c_group + .65), r(c_group + 1.0)]
slot = [975, 1150, 1325, 1500]          # g0 is already there; each reply rises from behind the input bar to the next slot down
# (visible bubbles never move: a `move` on a prop adds the engine's 0.2 s anticipation lean, which tilts a bubble)
mv = [f"g{k + 1} move {ta} {r(ta + .3)} y={slot[k + 1]} e=out" for k, ta in enumerate(ga)]
shot(id="group", cut="wipe", xf=0.35, scene="x52_phone", mood="x52_day", **{"from": c_group},
     cam="{z: [1.02, 1.1], x: [540, 540], y: [1080, 1060], handheld: 0.3}",
     chars=f"{{hd2: [540, 425, 1.3], g0: [{OUTX}, 975, {BS}], g1: [{INX}, {HID}, {BS}], g2: [{INX}, {HID}, {BS}], g3: [{INX}, {HID}, {BS}], cov: [540, 1800, 1]}}",
     do="[" + ", ".join(mv) + "]",
     sfx=f"[syn_swish {r(c_group - .1)} -20, x52_ping {ga[0]} -12, x52_ping {ga[1]} -13, x52_ping {ga[2]} -12]")
# ---- 4 back at the bench, closer and quieter
shot(id="close", cut="wipe", xf=0.35, wipe_dir=-1, scene="x52_park_cu", mood="x52_soft", **{"from": c_close},
     cam="{z: [1.86, 2.0], x: [560, 565], y: [1530, 1510], handheld: 0.5}",
     chars="{kais: [560, 2150, 1.9]}",
     do=f"[kais talk {r(S[1])} {r(E[1])}, kais look start end x=-2 y=4]",
     sfx=f"[syn_swish {r(c_close - .1)} -20, x24_hush {r(c_close)} -20]")
# ---- 5 Jesus walks in and stands beside him; a soft beam
shot(id="arrive", cut="wipe", xf=0.35, scene="x52_park", mood="x52_glory", **{"from": c_arrive},
     cam="{z: [1.14, 1.2], x: [560, 580], y: [1290, 1280]}",
     chars="{bench: [330, 1760, 1], phone: [180, 1594, 1.1], kais: [420, 1800, 1.25], jesus: [1130, 1780, 1.2]}",
     do=f"[jesus walk {r(c_arrive + .1)} {r(S[2] + .05)} style=stroll, jesus move {r(c_arrive + .1)} {r(S[2] + .05)} x=800 e=io, "
        f"jesus talk {r(S[2])} {r(E[2])}, jesus look start end x=-6, kais look start end x=7 y=-2]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx=f"[beam {r(c_arrive + .6)} end x=800 y=-200 len=2200 w0=200 w1=700 angle=-4 op=.5 motes=12 color=#fff3c8, {SUN}, {MOTES}]",
     sfx=f"[syn_swish {r(c_arrive - .1)} -20, x24_steps {r(c_arrive + .15)} -18, x24_shimmer {r(c_arrive + .6)} -14, syn_bell_low {r(wt('chosen', 2, k=2))} -18]")
# ---- 6 Kai close-up: You... chose me?
shot(id="kcu", cut="wipe", xf=0.35, wipe_dir=-1, scene="x52_park_cu", mood="x52_day", **{"from": c_kcu},
     cam="{z: [2.1, 2.24], x: [570, 570], y: [1390, 1375], handheld: 0.5}",
     chars="{kai: [580, 2200, 1.85]}",
     do=f"[kai talk {r(S[3])} {r(E[3])}, kai look start end x=5 y=-4]",
     fx=f"[motes start end x=1300 y=1200 n=8 color=#fff6d0]",
     sfx=f"[syn_swish {r(c_kcu - .1)} -20]")
# ---- 7 Jesus close-up, warm glow
shot(id="jcu", cut="wipe", xf=0.35, scene="x52_park_gold_cu", mood="x52_glory", **{"from": c_jcu},
     cam="{z: [1.52, 1.7], x: [540, 540], y: [1520, 1470]}",
     chars="{jesus: [540, 2160, 1.75]}",
     do=f"[jesus talk {r(S[4])} {r(E[4])}, jesus look start end x=-5 y=2]",
     fx=f"[glow start end x=540 y=1160 r=360 color=#fff6d8, beam start end x=540 y=-200 len=2300 w0=240 w1=900 angle=0 op=.45 motes=12 color=#fff3c8, {MOTES}]",
     sfx=f"[syn_swish {r(c_jcu - .1)} -20, syn_bell {r(wt('everlasting', k=4))} -18]")
# ---- 8 WORDLESS: the embrace; the phone buzzes on the bench and he doesn't look; the light grows
t_bz = r(t_emb + 1.3)
shot(id="embrace", cut="flash", xf=0, scene="x52_park_gold", mood="x52_glory", **{"from": t_emb},
     cam="{z: [1.4, 1.56], x: [555, 575], y: [1410, 1390], handheld: 0.5}",
     chars="{bench: [290, 1760, 1], phonelit: [400, 1594, 1.1], hug: [720, 1800, 1.28]}",
     do=f"[phonelit shiver {t_bz} {r(t_bz + .45)}, phonelit shiver {r(t_bz + .6)} {r(t_bz + 1.0)}]",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx=f"[glow {r(t_emb + .2)} end x=720 y=1150 r=420 color=#fff2c8, beam {r(t_emb + .4)} end x=720 y=-200 len=2300 w0=260 w1=1000 angle=0 op=.55 motes=16 color=#fff3c8, "
        f"glow {t_bz} {r(t_bz + 1.0)} x=400 y=1580 r=70 color=#bfe6ff, {SUN}, {MOTES}]",
     sfx=f"[syn_cymbal {r(t_emb - .3)} -18, syn_sparkle {r(t_emb + .2)} -16, x52_buzz {t_bz} -14]")
# ---- card
shot(id="verse", cut="wipe", xf=0.5, scene="x52_park_gold", mood="x52_glory", **{"from": t_verse},
     cam="{z: [1.0, 1.22], x: [510, 580], y: [1180, 1080], handheld: 0.9}",
     scatter=f"[{TREES}, {FLOWERS}]",
     fx="[rays start end x=540 y=1180, beam start end x=540 y=-200 len=2300 w0=240 w1=900 angle=0 op=.4 motes=18 color=#fff3c8, motes start end x=-220 y=900 n=20 color=#fff3d0, motes start end x=1300 y=900 n=20 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/chose.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/chose.yaml: end {end} s, verse {t_verse}, cuts bday {c_bday} cake {c_cake} group {c_group} close {c_close} arrive {c_arrive}")
