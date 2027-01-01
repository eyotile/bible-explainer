#!/usr/bin/env python3
"""x44 "Too Busy": writes svg/busy.yaml from work/lines.json + work/vo_tx.json (6 lines). Times come from the words.

  0 kai   Not now, Jesus. I'm busy.     (morning bedroom, bed edge, phone glowing on the quilt; Jesus waits by the nightstand)
  1 kai   Not now, Jesus. I'm late!     (front door, street; he hurries off)
      (wordless: Jesus sits on the stone ledge by the bus stop, waiting)
  2 kai   Not now. I'm busy.            (desk, 9:30)
  3 kai   Later, Jesus. I'm tired.      (couch, evening lamp)
      (wordless montage 7:00 / 12:45 / 18:20 / 23:40, Jesus always there in the background; punch to the night floor)
  4 kai   I can't do this anymore.      (collapsed on the floor by the bed, head in hands)
  5 jesus Come unto me, all ye that labour and are heavy laden, and I will give you rest. (Matthew 11:28)
      (wordless: the embrace at sunrise)   card: Matthew 11:28
No arm acts (user rule Jan 1): rig2: false; gestures only from drawn poses (kai_sit, kai_collapse, jesus_sit, jesus_sit_bed,
kai_jesus_embrace). Jesus standing = jesus_still (no arm cut). Phones lie on surfaces, never in a hand.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
W = json.load(open(P / "work/vo_tx.json"))["words"]
assert len(L) == 6, len(L)
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -13.5
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]


def wt(word, n=1, k=None, end=False):
    c = 0
    for w in W:
        if w["w"].strip(",.?!:;\u2026\"").lower() == word.lower() and (k is None or L[k]["s"] - .01 <= w["s"] <= L[k]["e"] + .01):
            c += 1
            if c == n:
                return w["e"] if end else w["s"]
    raise KeyError(word)


# ---- shot boundaries
c_door = r(S[1] - .2)             # 3.0
t_exit = r(E[1] - .25)
c_wait = r(E[1] + .9)             # 6.1
c_desk = r(S[2] - .3)             # 8.0
c_couch = r(E[2] + .5)            # ~10.2
c_m1 = r(E[3] + .12)              # montage start ~12.98
c_crash = r(S[4] - .14)           # punch cut to the floor ~18.9
mlen = (c_crash - c_m1) / 4
c_m2, c_m3, c_m4 = r(c_m1 + mlen), r(c_m1 + 2 * mlen), r(c_m1 + 3 * mlen)
c_jesus = r(S[5] - .34)           # 22.3: wipe reveals Jesus beside him
c_jcu = r(wt("laden", k=5, end=True) + .15)
t_rest = r(wt("rest", k=5))
t_hug = r(E[5] + .36)
t_verse = r(t_hug + 3.6)
end = r(t_verse + 4.2)

Y = []
w = Y.append
w('title: "Too Busy"')
w("motion_preset: cinematic")
w("rig2: false")
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[5] + .3)}}}")
w("caption_style: story")
w("caption_words: 12")
w("gold_speakers: [jesus]")
w("grain: false")
w("twos: false")
w('emph: ["busy", "late", "tired", "anymore", "rest"]')
w("music:")
w("  file: ../assets/music_bed.wav")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.5, ease: smooth}")
w("camera: {ease: carry, live: 3, handheld: 0.9, handheld_cu: 0.7}")
w("secondary: {breath: 1.0, sway: 1.0, nod: 0.4}")
w("motion: {leaks: 0.25}")
w(f"tail: {r(end - E[5] - .3)}")
w('meta: {outcome: "A young man tells Jesus \\"not now\\" four times in one day (bed, front door, desk, couch) while Jesus waits '
  'in every scene; the days pile up until he collapses on his bedroom floor; Jesus, beside him, answers in the KJV words of '
  'Matthew 11:28 and embraces him at sunrise", '
  'setting: "A bright bedroom (morning, night, sunrise), a sunny street with his front door and a bus stop, a study, an evening living room, a phone screen", '
  'hook: "Not now, Jesus. I\'m busy."}')
w("log:")
w('  scripture: "Jesus speaks only KJV words: Matthew 11:28 (Come unto me, all ye that labour and are heavy laden, and I will give '
  'you rest.). Verse card Matthew 11:28. Kai is an original modern character speaking plain English."')
w('  format: "Two-voice reel, no narrator (flow of the viral CT2 \\"excuse four times\\" reel; lines, characters and art are ours). '
  'Cinematic preset, reel look, rig2 false (no moving arms), gestures only from drawn poses."')

cast = {
    "kai": "{puppet: kai}", "kais": "{puppet: kai_sit}", "kaic": "{puppet: kai_collapse}",
    "jesus": "{puppet: jesus_still}", "jsit": "{puppet: jesus_sit}", "jbed": "{puppet: jesus_sit_bed}", "hug": "{puppet: kai_jesus_embrace}",
    "phone": "{prop: x52_phone_flat, lit: 1}",
    "desk": "{prop: x45_desk, w: 800, h: 300, laptop: 200}", "chair": "{prop: x44_chair, top: 470}",
    "couch": "{prop: x44_couch, w: 760, seat: 200}",
    "hd": "{prop: x52_header, name: Notifications, sub: 27 new, color: '#ff6a5a'}",
    "n0": "{prop: x52_bubble, side: in, text: 'Alarm 7:00', name: Clock}",
    "n1": "{prop: x52_bubble, side: in, text: 'Need this by 9!', name: Boss}",
    "n2": "{prop: x52_bubble, side: in, text: 'Meeting moved up', name: Work}",
    "n3": "{prop: x52_bubble, side: in, text: 'Rent due today', name: Bank}",
    "cov": "{prop: x52_cover}",
}
w("cast:")
for k, v in cast.items():
    w(f"  {k}: {v}")


def clock(text, a, b, key=None, y=230):
    kk = f', key: "{key}", key_color: gold' if key else ""
    w(f'  - {{fx: type, text: "{text}"{kk}, from: {r(a)}, to: {r(b)}, y: {y}, size: 110, color: white}}')


w("callouts:")
clock("9:30 AM", c_desk + .25, c_couch - .35, y=800)
clock("7:00", c_m1 + .12, c_m2 - .5, y=700)
clock("12:45", c_m2 + .12, c_m3 - .5, y=800)
clock("18:20", c_m3 + .12, c_m4 - .5)
clock("23:40", c_m4 + .12, c_crash - .5)
w(f'  - {{fx: fade, text: "MATTHEW 11:28", from: {r(S[5])}, to: {r(t_hug - .35)}, y: 150, size: 36, color: gold}}')
w(f'  - {{fx: type, text: "HE WAITED", key: "WAITED", key_color: gold, sub: "all day long", from: {r(t_hug + .5)}, to: {r(t_verse - .35)}, y: 230, size: 104, color: white}}')
w(f'  - {{fx: fade, text: "Come unto me, all ye that labour and are heavy laden, and I will give you rest.", label: "MATTHEW 11:28 \u00b7 KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 600, size: 70, color: cream}}')
w("shots:")


def shot(**k):
    out = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        out.append(f"    {key}: {v}")
    w("\n".join(out))


MOTES = "motes start end x=-220 y=1000 n=10 color=#fff6d0, motes start end x=1300 y=1000 n=10 color=#fff6d0"
PHONE_GLOW = "glow start end x={x} y={y} r=60 color=#bfe6ff core=.4"
# bedroom (x48): bed top y 1560-1640, quilt front to 1780, floor 1780; kai_sit seat = feet - 151 x scale
# ---- 0 HOOK: morning, Kai on the bed edge, phone glowing on the quilt, Jesus waiting by the nightstand
shot(id="hook", scene="x48_room_morning", mood="x48_morning", cut="hard",
     cam="{z: [1.12, 1.3], x: [600, 610], y: [1400, 1440]}",
     chars="{phone: [610, 1602, 1.1], kais: [430, 1830, 1.25], jesus: [880, 1900, 1.2]}",
     do=f"[kais talk {r(S[0])} {r(E[0])}, kais look start end x=3 y=4, jesus look start end x=-6 y=2]",
     fx=f"[{PHONE_GLOW.format(x=610, y=1590)}, rays start end x=480 y=900, {MOTES}]",
     sfx="[x24_birds 0 -24, x52_buzz 0.0 -20]")
# ---- 1 front door: "I'm late!" and he hurries off (left, away from Jesus)
shot(id="door", cut="whip", xf=0.3, scene="x44_street", mood="x52_day", **{"from": c_door},
     cam="{z: [1.16, 1.24], x: [560, 560], y: [1340, 1320]}",
     chars="{kai: [300, 1720, 1.12], jesus: [820, 1790, 1.15]}",
     do=f"[kai talk {r(S[1])} {r(E[1])}, kai look start end x=6, jesus look start end x=-6, "
        f"kai walk {t_exit} {r(c_wait + .1)} style=stroll, kai move {t_exit} {r(c_wait + .1)} x=-300 e=io]",
     sfx=f"[syn_swish {r(c_door - .1)} -20, x44_door {r(c_door + .02)} -12, x44_traffic {r(c_door)} -24, x24_steps {t_exit} -16]")
# ---- 2 WORDLESS: Jesus sits on the ledge by the bus stop, waiting; traffic
shot(id="wait", cut="wipe", xf=0.35, scene="x44_street", mood="x52_day", **{"from": c_wait},
     cam="{z: [1.42, 1.5], x: [900, 820], y: [1330, 1320]}",
     chars="{jsit: [920, 1700, 1.0]}",
     do="[jsit look start end x=-7 y=1]",
     fx="[rays start end x=880 y=300]",
     sfx=f"[x44_traffic {r(c_wait + .2)} -20, x24_birds {r(c_wait)} -26]")
# ---- 3 desk, 9:30: "Not now. I'm busy."
DESK = "chair: [450, 1740, 1], kais: [450, 1740, 1.25], desk: [560, 1790, 1]"
shot(id="desk", cut="wipe", xf=0.35, scene="x44_study_930", mood="x45_day", **{"from": c_desk},
     cam="{z: [1.2, 1.3], x: [690, 680], y: [1330, 1310]}",
     chars=f"{{{DESK}, jesus: [1010, 1850, 1.12]}}",
     do=f"[kais talk {r(S[2])} {r(E[2])}, kais look start end x=4 y=3, jesus look start end x=-6]",
     fx="[glow start end x=760 y=1270 r=90 color=#bfe6ff core=.3]",
     sfx=f"[syn_swish {r(c_desk - .1)} -20, x45_keys {r(c_desk + .1)} -18, x52_tick {r(c_desk)} -22]")
# ---- 4 couch at dusk: "Later, Jesus. I'm tired."
shot(id="couch", cut="wipe", xf=0.35, wipe_dir=-1, scene="x44_living", mood="x44_dusk", **{"from": c_couch},
     cam="{z: [1.16, 1.28], x: [600, 610], y: [1330, 1360]}",
     chars="{couch: [450, 1720, 1], kais: [410, 1760, 1.25], phone: [640, 1502, 1.0], jesus: [910, 1800, 1.15]}",
     do=f"[kais talk {r(S[3])} {r(E[3])}, kais look start end x=3 y=4, jesus look start end x=-6 y=1]",
     fx=f"[glow start end x=540 y=390 r=200 color=#ffd98a, {PHONE_GLOW.format(x=640, y=1490)}]",
     sfx=f"[syn_swish {r(c_couch - .1)} -20, x52_buzz {r(c_couch + .3)} -20]")
# ---- MONTAGE (wordless, wipes): 7:00 phone notifications pile up
ga = [r(c_m1 + .3), r(c_m1 + .6), r(c_m1 + .9)]
BS, INX, HID = 1.15, 250, 1710
slot = [975, 1150, 1325, 1500]
mv = [f"n{k + 1} move {ta} {r(ta + .25)} y={slot[k + 1]} e=out" for k, ta in enumerate(ga)]
shot(id="m1", cut="wipe", xf=0.3, scene="x52_phone", mood="x52_day", **{"from": c_m1},
     cam="{z: [1.02, 1.12], x: [540, 540], y: [1080, 1050], handheld: 0.4}",
     chars=f"{{hd: [540, 425, 1.3], n0: [{INX}, 975, {BS}], n1: [{INX}, {HID}, {BS}], n2: [{INX}, {HID}, {BS}], n3: [{INX}, {HID}, {BS}], cov: [540, 1800, 1]}}",
     do="[" + ", ".join(mv) + "]",
     sfx=f"[syn_whoosh {r(c_m1 - .1)} -16, x44_alarm {r(c_m1 + .02)} -16, x44_ticking {r(c_m1)} -18, "
         f"x44_pop {ga[0]} -14, x44_pop {ga[1]} -14, x44_pop {ga[2]} -13]")
# ---- 12:45 at the desk again, head down; Jesus still there
shot(id="m2", cut="wipe", xf=0.3, scene="x44_study_1245", mood="x45_day", **{"from": c_m2},
     cam="{z: [1.42, 1.56], x: [640, 660], y: [1320, 1300], handheld: 0.5}",
     chars=f"{{{DESK}, jesus: [960, 1850, 1.12]}}",
     do="[kais look start end x=2 y=5, jesus look start end x=-6]",
     fx="[glow start end x=760 y=1270 r=90 color=#bfe6ff core=.3]",
     sfx=f"[syn_swish {r(c_m2 - .1)} -18, x45_keys {r(c_m2)} -16, syn_heartbeat {r(c_m2 + .2)} -20]")
# ---- 18:20 street at dusk: he trudges past; Jesus on the ledge watches him go
shot(id="m3", cut="wipe", xf=0.3, scene="x44_street_dusk", mood="x44_dusk", **{"from": c_m3},
     cam="{z: [1.22, 1.3], x: [700, 650], y: [1330, 1320], handheld: 0.5}",
     chars="{jsit: [1000, 1700, 1.0], kai: [720, 1800, 1.12]}",
     do=f"[kai walk {c_m3} {r(c_m4 + .1)} style=tired, kai move {c_m3} {r(c_m4 + .1)} x=-180 e=io, jsit look start end x=-6]",
     sfx=f"[syn_swish {r(c_m3 - .1)} -18, x44_traffic {r(c_m3)} -20, x24_steps {r(c_m3 + .1)} -18, syn_heartbeat {r(c_m3 + .3)} -17]")
# ---- 23:40 back on the bed edge at night, phone glowing; Jesus by the nightstand
shot(id="m4", cut="wipe", xf=0.3, scene="x48_room_night", mood="x48_night", **{"from": c_m4},
     cam="{z: [1.3, 1.45], x: [560, 570], y: [1440, 1460], handheld: 0.5}",
     chars="{phone: [610, 1602, 1.1], kais: [430, 1830, 1.25], jesus: [880, 1900, 1.2]}",
     do="[kais look start end x=3 y=5, jesus look start end x=-6 y=2]",
     fx=f"[{PHONE_GLOW.format(x=610, y=1590)}]",
     sfx=f"[syn_swish {r(c_m4 - .1)} -18, syn_heartbeat {r(c_m4 + .1)} -15, syn_riser {r(c_m4)} -18]")
# ---- PUNCH: night floor, collapsed; music drops. "I can't do this anymore."
FLOOR = "phone: [585, 1602, 1.0], kaic: [430, 1905, 1.3]"
shot(id="crash", cut="hard", scene="x48_room_night", mood="x48_night", **{"from": c_crash},
     cam="{z: [1.62, 1.72], x: [500, 500], y: [1660, 1650], handheld: 0.4}",
     chars=f"{{{FLOOR}}}",
     do=f"[kaic talk {r(S[4])} {r(E[4])}]",
     fx=f"[{PHONE_GLOW.format(x=585, y=1590)}]",
     sfx=f"[syn_impact {c_crash} -14, x24_hush {r(c_crash + .1)} -20]")
# ---- Jesus is there, sitting on the bed beside him (wipe on the same set reveals Him); beam from the window
shot(id="jesus", cut="wipe", xf=0.5, scene="x48_room_night", mood="x48_night", **{"from": c_jesus},
     cam="{z: [1.2, 1.32], x: [600, 610], y: [1520, 1500]}",
     chars=f"{{jbed: [820, 1807, 1.0], {FLOOR}}}",
     do=f"[jbed talk {r(S[5])} {r(E[5])}, jbed look start end x=-6 y=3]",
     fx=f"[beam {r(c_jesus + .3)} end x=560 y=-200 len=2300 w0=220 w1=800 angle=-6 op=.45 motes=12 color=#fff3c8, "
        f"glow {r(c_jesus + .2)} end x=820 y=1400 r=300 color=#fff2c8]",
     sfx=f"[x24_shimmer {r(c_jesus + .1)} -14]")
# ---- Jesus close-up: "and I will give you rest."
shot(id="jcu", cut="wipe", xf=0.35, scene="x48_room_night", mood="x48_night", **{"from": c_jcu},
     cam="{z: [1.9, 2.05], x: [800, 800], y: [1500, 1480], handheld: 0.6}",
     chars=f"{{jbed: [820, 1807, 1.0], {FLOOR}}}",
     do=f"[jbed talk {r(S[5])} {r(E[5])}, jbed look start end x=-6 y=3]",
     fx=f"[glow start end x=820 y=1400 r=340 color=#fff2c8, beam start end x=700 y=-200 len=2300 w0=220 w1=800 angle=-6 op=.4 motes=10 color=#fff3c8]",
     sfx=f"[syn_swish {r(c_jcu - .1)} -22, syn_bell {t_rest} -16]")
# ---- WORDLESS: the embrace at sunrise
shot(id="hug", cut="flash", xf=0, scene="x48_room_sunrise", mood="x48_sunrise", **{"from": t_hug},
     cam="{z: [1.24, 1.42], x: [540, 545], y: [1480, 1440], handheld: 0.5}",
     chars="{hug: [540, 1890, 1.25]}",
     fx=f"[glow {r(t_hug + .2)} end x=540 y=1350 r=420 color=#fff2c8, beam {r(t_hug + .3)} end x=480 y=-200 len=2300 w0=260 w1=1000 angle=-4 op=.55 motes=16 color=#fff3c8, "
        f"rays start end x=480 y=900, {MOTES}]",
     sfx=f"[syn_cymbal {r(t_hug - .3)} -18, syn_sparkle {r(t_hug + .2)} -16, x24_birds {r(t_hug)} -24]")
# ---- card
shot(id="verse", cut="wipe", xf=0.5, scene="x48_card", mood="x48_morning", **{"from": t_verse},
     cam="{z: [1.0, 1.22], x: [510, 580], y: [1180, 1080], handheld: 0.9}",
     fx="[rays start end x=540 y=1180, beam start end x=540 y=-200 len=2300 w0=240 w1=900 angle=0 op=.4 motes=18 color=#fff3c8, motes start end x=-220 y=900 n=20 color=#fff3d0, motes start end x=1300 y=900 n=20 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_verse + .2)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/busy.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/busy.yaml: end {end} s, verse {t_verse}, hug {t_hug}, door {c_door} wait {c_wait} desk {c_desk} couch {c_couch} "
      f"montage {c_m1}/{c_m2}/{c_m3}/{c_m4} crash {c_crash} jesus {c_jesus} jcu {c_jcu} rest {t_rest}")
