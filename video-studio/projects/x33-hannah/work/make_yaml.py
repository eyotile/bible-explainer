#!/usr/bin/env python3
"""x33-hannah "A Woman of a Sorrowful Spirit" (1 Samuel 1). Writes svg/hannah.yaml from work/lines.json.

Lines (14, order fixed by work/plan.json):
  0 eli    1:14 hook "How long wilt thou be drunken?"   7 eli    1:17 "Go in peace"
  1 narr   lips moving, priest sure she was drunk        8 narr   she went her way, no longer sad
  2 narr   her name was Hannah, empty arms, taunted      -- wordless: seasons at Ramah (rain > bloom > gold)
  3 narr   poured it out in her heart                    9 narr   the LORD remembered her; Samuel
  4 hannah 1:11 silent prayer (whispered inner voice)   10 narr   weaned, back to Shiloh
  5 hannah 1:15 "No, my lord…"                          11 hannah 1:26 "I am the woman…"
  6 narr   the priest who misjudged her blessed her     12 hannah 1:27 "For this child I prayed…"
                                                        13 narr   still waiting on a prayer?
usage: python3 work/make_yaml.py [--gain DB] [--stand]   (--stand: stand-in puppets ruth/mary for a layout test)
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
assert len(L) == 14, f"expected 14 lines, got {len(L)}"
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -4
stand = "--stand" in sys.argv
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]
mid = lambda k, f=.5: r(S[k] + (E[k] - S[k]) * f)

t_wl = r(E[8] + .6)                       # wordless seasons start
t_bloom = r(t_wl + (S[9] - t_wl) * .36)
t_gold = r(t_wl + (S[9] - t_wl) * .68)
t_verse = r(E[13] + .9)
end = r(t_verse + 4.4)

Y = []
w = Y.append
w('title: "A Woman of a Sorrowful Spirit (1 Samuel 1)"')
w("out: build")
w("motion_preset: cinematic")
w("grain: false")
w("twos: false")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[13] + .3)}}}")
w("caption_style: story")
w("caption_words: 8")
w('emph: ["drunken", "Hannah", "empty", "heart", "sorrowful", "soul", "peace", "petition", "remembered", "Samuel", "prayed", "child"]')
w("music:")
w("  file: ../assets/gen/music_a.mp3")
w("  volume: 0.6")
w("  cap: 0.6")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("transition: {type: dissolve, d: 0.6}")
w("motion: {leaks: 0.3}")
w("camera: {handheld: 1.05}")
w(f"tail: {r(end - E[13] - .3)}")
w('meta: {outcome: "Hannah, mocked and misjudged, pours out her soul in silent prayer; God remembers her and she returns with Samuel in her arms", '
  'setting: "The sanctuary at Shiloh at dusk with lamps; Ramah through the seasons; Shiloh again in spring gold", '
  'hook: "How long wilt thou be drunken? put away thy wine from thee."}')
w("log:")
w('  scripture: "1 Samuel 1 (KJV). Eli speaks 1:14 and 1:17 word for word; Hannah speaks 1:11 (clause trim), 1:15, 1:26 (clause trim), 1:27 '
  '(to the colon). Narrator paraphrases 1:2-7, 1:12-13, 1:18-20, 1:24. Verse card 1:27. All checked with tools/verse.py."')
w('  accuracy: "Her prayer is a whispered inner voice: she spake in her heart, only her lips moved (1:13). Samuel returns weaned and young (1:24), '
  'so he is a small child in her arms, not a newborn. Eli sat on a seat by a post of the temple (1:9)."')
w('  format: "narrated story (user standard Dec 19): narrator links scenes, Hannah and Eli speak KJV with lip sync, bright palette, verse card end, cinematic motion"')
w("cast:")
w(f"  hannah: {{puppet: {'ruth' if stand else 'hannah'}}}")
w(f"  mother: {{puppet: {'mary' if stand else 'hannah_samuel'}}}")
w("  eli: {puppet: simeon}")
w("  seat: {prop: x33_seat}")
w("  seatg: {prop: x33_seat, c: '#f2d29a', c2: '#e0b070'}")
w("  back: {prop: x33_seatback}")
w("  backg: {prop: x33_seatback, c: '#f2d29a', c2: '#e0b070'}")
w("  post: {prop: x33_post}")
w("  postg: {prop: x33_post, c: '#f6e2b8', c2: '#e0b070'}")
w("  glow: {prop: x33_glow}")
w("  glowg: {prop: x33_glow, r: 320, op: .6}")


def label(text, a, b, y=150):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: {y}, size: 36, color: gold}}')


w("callouts:")
label("1 SAMUEL 1:14", S[0] + .1, E[0] + .3)
# title card after the hook: three stacked lines (width rule: len x .85 x size x 1.2 <= 980)
w(f'  - {{fx: grow, text: "A WOMAN OF A", from: {r(E[0] + .25)}, to: {r(S[1] + 1.9)}, y: 430, size: 72, color: cream}}')
w(f'  - {{fx: grow, text: "SORROWFUL", from: {r(E[0] + .45)}, to: {r(S[1] + 1.9)}, y: 530, size: 100, color: gold}}')
w(f'  - {{fx: grow, text: "SPIRIT", from: {r(E[0] + .65)}, to: {r(S[1] + 1.9)}, y: 650, size: 100, color: gold}}')
w(f'  - {{fx: stamp, text: "YEAR AFTER YEAR", from: {mid(2, .3)}, to: {mid(2, .62)}, y: 420, size: 64, color: cream}}')
w(f'  - {{fx: stamp, text: "EMPTY ARMS", from: {mid(2, .66)}, to: {r(min(E[2] + .2, S[3] - 1.35))}, y: 420, size: 80, color: gold}}')
label("1 SAMUEL 1:11", S[4], E[4] + .3)
label("1 SAMUEL 1:15", S[5], E[5] + .3)
label("1 SAMUEL 1:17", S[7], E[7] + .3)
w(f'  - {{fx: timeline, from: {t_wl}, to: {r(S[9] - .2)}, y: 380, marks: [["RAIN", 0.12, {r(t_wl + .3)}], ["BLOSSOM", 0.5, {t_bloom}], ["HARVEST", 0.88, {t_gold}]]}}')
w(f'  - {{fx: grow, text: "SAMUEL", from: {mid(9, .55)}, to: {r(min(E[9] + .5, S[10] - 1.0))}, y: 420, size: 110, color: gold}}')
w(f'  - {{fx: map, from: {r(S[10] - .1)}, to: {r(E[10] + .2)}, a: "RAMAH", b: "SHILOH", ax: 260, ay: 560, bx: 820, by: 400}}')
label("1 SAMUEL 1:26", S[11], E[11] + .2)
label("1 SAMUEL 1:27", S[12], E[12] + .3)
w(f'  - {{fx: fade, text: "For this child I prayed; and the LORD hath given me my petition which I asked of him.", label: "1 SAMUEL 1:27 · KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 780, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


CU = "[540, 2080, 1.85]"           # waist-up close-up position
ELI_SET = "post: [985, 1600, 0.9], back: [790, 1800, 0.95], eli: [790, 1800, 0.95], seat: [790, 1800, 0.95]"
ELI_SETG = "postg: [985, 1600, 0.9], backg: [790, 1800, 0.95], eli: [790, 1800, 0.95], seatg: [790, 1800, 0.95]"

# ---- 0: the hook, Shiloh at dusk. Eli on his seat by the post scolds; Hannah prays at the left.
shot(id="hook", scene="x33_shiloh_dusk", mood="x33_dusk", cut="hard",
     cam="{z: [1.0, 1.3], x: [540, 560], y: [1150, 1330]}",
     chars=f"{{{ELI_SET}, glow: [290, 1700, 0.95], hannah: [290, 1700, 0.95]}}",
     do=f"[eli talk {r(S[0])} {r(E[0])}, hannah look start end x=4 y=-12]",
     fx="[motes start end x=220 y=1300 n=10 color=#ffd27a]",
     sfx=f"[syn_hit 0.0 -10, syn_crackle 0.0 -22, syn_drone {r(E[0])} -20]")
# ---- 1: whip to her: lips moving, no sound (her mouth follows the narration while she 'prays')
shot(id="lips", scene="x33_shiloh_cu_dusk", mood="x33_dusk", cut="whip", xf=0.35, **{"from": r(S[1] - .35)},
     cam="{z: [1.75, 2.15], y: [1190, 1160]}",
     chars=f"{{glow: [540, 2080, 1.85], hannah: {CU}}}",
     do=f"[hannah talk {mid(1, .0)} {mid(1, .45)}, hannah look start end x=3 y=-12]",
     fx="[motes start end x=-220 y=1200 n=8 color=#ffd27a, motes start end x=1300 y=1000 n=8 color=#ffd27a]",
     sfx=f"[syn_whoosh {r(S[1] - .45)} -14]")
# ---- 2: year after year, empty arms (on the road up to Shiloh at dusk)
shot(id="road", scene="x33_road_dusk", mood="x33_dusk", cut="whip", xf=0.35, **{"from": r(S[2] - .3)},
     cam="{z: [1.0, 1.22], x: [420, 600], y: [1120, 1200]}",
     chars="{hannah: [150, 1720, 0.9]}",
     do=f"[hannah walk start {mid(2, .8)} style=tired, hannah move start {mid(2, .8)} x=620 e=lin]",
     fx="[motes start end x=860 y=1300 n=8 color=#ffd0a0]",
     sfx=f"[syn_whoosh {r(S[2] - .45)} -14, syn_steps {r(S[2])} -18, syn_wind {r(S[2])} -22]")
# ---- 3-4: she pours it out in her heart: close, eyes up, whispered prayer with lip sync
shot(id="pray", scene="x33_shiloh_cu_dusk", mood="x33_dusk", cut="dip", xf=0.7, **{"from": r(S[3] - .3)},
     cam="{z: [1.9, 2.35], y: [1180, 1150]}",
     chars=f"{{glow: [540, 2080, 1.85], hannah: {CU}}}",
     do=f"[hannah look start end x=0 y=-14, hannah talk {r(S[4])} {r(E[4])}]",
     fx=f"[rays {mid(4, .2)} end x=540 y=200, motes start end x=-220 y=1100 n=10 color=#ffe0a0, motes start end x=1300 y=1100 n=10 color=#ffe0a0]",
     sfx=f"[syn_heartbeat {r(S[3])} -18, x24_hush {r(S[4] - .2)} -16]")
# ---- 5: she answers Eli: two-shot, push in on her
shot(id="answer", scene="x33_shiloh_dusk", mood="x33_dusk", cut="whip", xf=0.35, **{"from": r(S[5] - .4)},
     cam="{z: [1.12, 1.32], x: [560, 540], y: [1260, 1340]}",
     chars=f"{{{ELI_SET}, glow: [300, 1720, 1.0], hannah: [300, 1720, 1.0]}}",
     do=f"[hannah talk {r(S[5])} {r(E[5])}, eli look start end x=-8 y=2, hannah look start end x=6 y=-2]",
     fx="[motes start end x=180 y=1300 n=10 color=#ffd27a]",
     sfx=f"[syn_bell_low {mid(5, .82)} -16]")
# ---- 6-7: the priest who misjudged her blesses her (Eli close; hard cut = speaker close-up rule)
shot(id="bless", scene="x33_shiloh_cu_dusk", mood="x33_dusk", cut="hard", **{"from": r(S[6] - .2)},
     cam="{z: [1.8, 2.1], x: [600, 560], y: [1200, 1170]}",
     chars=f"{{glow: [560, 2080, 1.85], eli: [560, 2080, 1.85], seat: [560, 2080, 1.85]}}",
     do=f"[eli talk {r(S[7])} {r(E[7])}, eli look start end x=-8 y=2]",
     fx=f"[rays {mid(7, .3)} end x=300 y=300, motes start end x=1300 y=1100 n=10 color=#ffe0a0, sparkle {mid(7, .6)} x=300 y=600]",
     sfx=f"[syn_sparkle {mid(7, .55)} -14]")
# ---- 8: she goes her way, no longer sad (the dusk road, walking lighter)
shot(id="goes", scene="x33_road_dusk", mood="x33_dusk", cut="dissolve", xf=0.6, **{"from": r(S[8] - .3)},
     cam="{z: [1.15, 1.0], x: [640, 560], y: [1180, 1100]}",
     chars="{hannah: [700, 1720, 0.9, -1]}",
     do=f"[hannah walk start {r(E[8] + .2)}, hannah move start {r(E[8] + .2)} x=1320 e=lin]",
     fx="[motes start end x=860 y=1200 n=10 color=#ffe0b0]",
     sfx=f"[syn_steps {r(S[8])} -18]")
# ---- wordless: seasons at Ramah. Match dissolves (same camera, same place): rain > bloom > gold, empty arms > full arms
shot(id="rain", scene="x33_ramah_rain", mood="x33_rain", cut="dip", xf=0.4, **{"from": t_wl},
     cam="{z: [1.12, 1.18], y: [1120, 1110]}",
     chars="{hannah: [560, 1720, 0.95]}",
     do="[hannah look start end x=0 y=-10]",
     fx="[rain start end, wind start end s=.8]",
     sfx=f"[syn_rain {t_wl} -14, syn_swish {r(t_wl - .3)} -16]")
shot(id="bloom", scene="x33_ramah_bloom", mood="x33_bloom", cut="dissolve", xf=0.9, **{"from": t_bloom},
     cam="{z: [1.18, 1.24], y: [1110, 1100]}",
     chars="{hannah: [560, 1720, 0.95]}",
     do="[hannah look start end x=4 y=-6]",
     fx="[motes start end x=920 y=1100 n=14 color=#ffb0d8, wind start end s=.5]",
     sfx=f"[x24_birds {t_bloom} -18]")
shot(id="gold", scene="x33_ramah_gold", mood="x33_gold", cut="dip", xf=0.8, **{"from": t_gold},
     cam="{z: [1.24, 1.5], y: [1100, 1260]}",
     chars="{glowg: [560, 1720, 0.95], mother: [560, 1720, 0.95]}",
     do="[mother look start end x=-4 y=6]",
     fx=f"[rays {t_gold} end x=820 y=900, motes start end x=920 y=1100 n=14 color=#fff0a0, sparkle {mid(9, .62)} x=760 y=1300]",
     sfx=f"[syn_riser {r(t_gold - 1.2)} -16, syn_cymbal {t_gold} -16, syn_bell {mid(9, .62)} -14, x24_birds {t_gold} -20]")
# ---- 10: weaned, back to Shiloh, to the same old priest
shot(id="return", scene="x33_shiloh_gold", mood="x33_gold", cut="whip", xf=0.35, **{"from": r(S[10] - .3)},
     cam="{z: [1.0, 1.2], x: [540, 600], y: [1060, 1160]}",
     chars=f"{{{ELI_SETG}, mother: [-120, 1720, 0.95]}}",
     do=f"[mother walk start {r(E[10] + .1)}, mother move start {r(E[10] + .1)} x=360 e=out, eli look start end x=-8 y=0]",
     fx="[motes start end x=300 y=1100 n=10 color=#fff6c8]",
     sfx=f"[syn_swish {r(S[10] - .5)} -16, syn_steps {r(S[10])} -18, x24_birds {r(S[10])} -22]")
# ---- 11-12: "I am the woman…" / "For this child I prayed": push in to her, full arms, rays and bloom
shot(id="child", scene="x33_shiloh_cu_gold", mood="x33_gold", cut="dip", xf=0.6, **{"from": r(S[11] - .35)},
     cam="{z: [1.6, 2.1], x: [560, 540], y: [1320, 1200]}",
     chars=f"{{glowg: [540, 2080, 1.85], mother: {CU}}}",
     do=f"[mother talk {r(S[11])} {r(E[11])}, mother talk {r(S[12])} {r(E[12])}, mother look start end x=-6 y=0]",
     fx=f"[rays start end x=820 y=300, bloom {mid(12, .5)} x=540 y=1100 r=420, motes start end x=-220 y=1100 n=10 color=#fff3cf, motes start end x=1300 y=1000 n=10 color=#fff3cf]",
     sfx=f"[syn_sparkle {mid(12, .55)} -12, x24_shimmer {r(E[12])} -14]")
# ---- 13: wide, golden: the same place, the same woman, the answered prayer
shot(id="wide", scene="x33_shiloh_gold", mood="x33_gold", cut="dip", xf=0.6, **{"from": r(S[13] - .3)},
     cam="{z: [1.25, 1.05], x: [480, 540], y: [1220, 1100]}",
     chars=f"{{{ELI_SETG}, glowg: [360, 1720, 0.95], mother: [360, 1720, 0.95]}}",
     do="[mother look start end x=6 y=0, eli look start end x=-8 y=0]",
     fx="[rays start end x=820 y=500, motes start end x=540 y=1000 n=12 color=#fff6c8]")
shot(id="verse", scene="x33_card", mood="x33_gold", cut="dissolve", xf=0.8, **{"from": t_verse},
     cam="{z: [1.0, 1.12], y: [1000, 980]}",
     fx="[rays start end x=540 y=1500, motes start end x=540 y=1200 n=30 color=#fff6c8]",
     sfx=f"[syn_bell_low {r(t_verse + .1)} -14]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/hannah.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/hannah.yaml: end {end} s, verse {t_verse}, wordless {t_wl}-{r(S[9])}")
