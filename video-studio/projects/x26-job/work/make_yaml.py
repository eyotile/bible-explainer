#!/usr/bin/env python3
"""x26-job v2 (user feedback: ~1:30 story, narrator voice-over, characters lip-synced, bright colourful scenes).

Writes svg/job.yaml from work/lines.json (14 lines, order below). Every shot time is anchored to the spoken lines,
so new audio only needs `python3 work/make_yaml.py` and a build.
  0 job   13:24 hook (cold open)        7 narr  friends / silence
  1 narr  Uz, Job, perfect and upright   8 job   19:25 my redeemer liveth
  2 narr  sons, daughters, flocks        9 narr  out of the whirlwind
  3 narr  in a single day, all taken    10 lord  38:4
  4 narr  tore his robe, worshipped     11 lord  38:7
  5 job   1:21                          12 job   42:5
  6 narr  boils, ashes, potsherd        13 narr  twice as much (42:10)
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
assert len(L) == 14, f"expected 14 lines, got {len(L)}"
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else -3
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]
mid = lambda k, f=.5: r(S[k] + (E[k] - S[k]) * f)

cut1 = 1.8
t_face = r(max(E[0] - 1.3, cut1 + 1.0))
t_cosmos = r(E[9] + .9)                       # wordless lift between the narrator's "whirlwind" and the LORD
t_shard = r(E[11] + .35)
t_verse = r(E[13] + 1.4)
end = r(t_verse + 4.4)

Y = []
w = Y.append
w('title: "Wherefore hidest thou thy face (the story of Job)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(E[13] + .3)}}}")
w("caption_style: story")
w("caption_words: 14")
w('emph: ["hidest", "enemy", "perfect", "taken", "worshipped", "blessed", "ashes", "silent", "redeemer", "liveth", "whirlwind", "foundations", "sang", "seeth", "twice"]')
w("music:")
w("  volume: 0.45")
w("  cap: 0.45")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w(f'  synth: ["0 dread 1.0", "{r(S[1] - .3)} warm 0.8", "{r(S[3] - .2)} tense 0.9", "{r(S[5] - .3)} tears 0.8", "{r(S[6] - .3)} sad 0.8", '
  f'"{r(S[8] - .3)} rise 0.8", "{r(S[9] - .3)} epic 0.9", "{t_cosmos} glory 0.8", "{r(S[12] - .4)} tender 0.8", "{r(S[13] - .3)} triumph 0.8", "{t_verse} end 0.8"]')
w(f"tail: {r(end - E[13] - .3)}")
w('meta: {outcome: "Job loses everything, cries out, and is answered by God from the whirlwind; he sees God and is restored", '
  'setting: "Bright land of Uz; the storm of loss; the ash heap at sunset; the whirlwind and the stars; dawn; the restored land", '
  'hook: "Wherefore hidest thou thy face, and holdest me for thine enemy?"}')
w("log:")
w('  scripture: "Job (KJV). Job speaks 13:24, 1:21b, 19:25a, 42:5 word for word; the LORD speaks 38:4a and 38:7 word for word. '
  'Narrator: 1:1a quoted, bridges paraphrase 1:2-3, 1:13-20, 2:7-8, chapters 3-37 (friends), 38:1, and quotes 42:10b. Verse card 42:5."')
w('  format: "v1 story style per user (Dec 19): ~1:30, narrator voice-over plus lip-synced characters (Job, the LORD as voice and light), bright colourful scenes, verse card end."')
w("cast:")
w("  job: {puppet: job}")
w("  camel: {puppet: camel}")
w("  camel2: {puppet: camel}")
for i in range(8):
    w(f"  sh{i}: {{prop: sheep}}")
w("  mound: {prop: ash_mound}")
w("  wind: {prop: whirlwind}")
w("  shard: {prop: shard}")
w("  glow: {prop: dawn_glow}")
w("  glowsm: {prop: dawn_glow, r: 300}")


def label(text, a, b):
    w(f'  - {{fx: fade, text: "{text}", from: {r(a)}, to: {r(b)}, y: 150, size: 36, color: gold}}')


w("callouts:")
label("JOB 13:24", S[0] + .1, E[0] + .4)
label("JOB 1:1", S[1], E[1] + .2)
label("JOB 1:21", S[5], E[5] + .4)
label("JOB 19:25", S[8], E[8] + .4)
label("JOB 38:4-7", S[10], E[11] + .4)
label("JOB 42:5", S[12], E[12] + .4)
label("JOB 42:10", S[13], E[13] + .4)
w(f'  - {{fx: fade, text: "I have heard of thee by the hearing of the ear: but now mine eye seeth thee.", label: "JOB 42:5 · KJV", '
  f'label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 640, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


FACE = "{z: [2.0, 2.1], y: [1170, 1150]}"          # waist-up close-up of the puppet at (540, 2080, 1.85)
TIGHT = "{z: [3.0, 3.15], y: [1160, 1150]}"        # face only (hands out of frame)

# ---- 0: cold open, the hook from the ash heap at sunset
shot(id="hook", scene="ash_sunset", mood="dusk", cut="hard",
     cam="{z: [1.12, 1.2], y: [1180, 1170]}",
     chars="{glowsm: [540, 1360, 1.0], job: [540, 1640, 0.8], mound: [540, 1700, 0.75]}",
     do=f"[job talk {r(S[0])} {cut1}, job look start end y=-6, job sad start end]",
     fx="[motes start end x=540 y=1500 n=10 color=#ffd090]",
     sfx="[syn_impact 0.0 -6, syn_wind 0.0 -14]")
shot(id="hand", scene="ash_sunset", mood="dusk", cut="hard", **{"from": cut1},
     cam="{z: [5.2, 5.6], x: [478, 478], y: [1515, 1510]}",
     chars="{job: [540, 2080, 1.85]}",
     do=f"[job shiver start end, job talk {cut1} {t_face}]")
shot(id="cry", scene="ash_sunset", mood="dusk", cut="hard", **{"from": t_face},
     cam=FACE, chars="{job: [540, 2080, 1.85]}",
     do=f"[job talk {t_face} {r(E[0])}, job look start end y=-8, job sad start end]")

# ---- 1-2: the land of Uz in the good days (Job himself is not shown: his puppet wears the rags of his loss)
shot(id="uz", scene="uz_pasture", mood="midday", cut="hard", **{"from": r(S[1] - .45)},
     cam="{z: [1.0, 1.12], x: [460, 620], y: [1100, 1080]}",
     chars="{sh0: [180, 1600, .7], sh1: [330, 1660, .75, -1], sh2: [700, 1620, .7], sh3: [880, 1700, .8, -1], camel: [1000, 1520, .55, -1]}",
     do="[sh0 float start end amp=4, sh1 float start end amp=5, sh2 float start end amp=4, sh3 float start end amp=5, camel move start end x=760 e=lin]",
     fx="[motes start end x=540 y=900 n=8 color=#fff6c8]",
     sfx=f"[syn_sparkle {r(S[1])} -14]")
shot(id="flocks", scene="uz_pasture", mood="midday", cut="hard", **{"from": r(S[2] - .3)},
     cam="{z: [1.45, 1.35], y: [1450, 1420]}",
     chars="{camel: [880, 1560, .7, -1], camel2: [1020, 1600, .62, -1], sh0: [120, 1640, 1.0], sh1: [300, 1700, 1.05, -1], sh2: [470, 1650, .95], sh3: [620, 1730, 1.1, -1], sh4: [240, 1800, 1.2], sh5: [520, 1840, 1.25, -1]}",
     do="[camel move start end x=820 e=lin, camel2 move start end x=940 e=lin, sh0 float start end amp=4, sh1 float start end amp=5, sh2 float start end amp=4, sh3 float start end amp=5, sh4 float start end amp=4, sh5 float start end amp=5]")

# ---- 3-4: the day of loss
shot(id="loss", scene="uz_storm", mood="storm", cut="hard", **{"from": r(S[3] - .3)},
     cam="{z: [1.2, 1.05], y: [1250, 1150]}",
     chars="{sh0: [300, 1650, .9], sh1: [520, 1700, 1.0, -1], camel: [820, 1560, .6, -1]}",
     do=f"[sh0 move {mid(3, .25)} {r(E[3])} x=-300 e=in, sh1 move {mid(3, .4)} {r(E[3])} x=-260 e=in, camel move {mid(3, .55)} {r(E[3])} x=1500 e=in]",
     fx=f"[shake {r(S[3])} a=12 d=.5, dust {mid(3, .3)} x=420 y=1650, rain start end]",
     sfx=f"[syn_taiko {r(S[3] - .1)} -6, syn_hit {mid(3, .45)} -10, syn_wind {r(S[3])} -10]")
shot(id="rent", scene="uz_storm", mood="storm", cut="hard", **{"from": r(S[4] - .3)},
     cam="{z: [1.3, 1.45], y: [1380, 1340]}",
     chars="{job: [540, 1720, 1.0]}",
     do=f"[job sad start end, job lean {mid(4, .5)} end deg=14, job look start end y=6]",
     fx="[rain start end]")
shot(id="gave", scene="uz_storm", mood="storm", cut="hard", **{"from": r(S[5] - .4)},
     cam=FACE, chars="{job: [540, 2080, 1.85]}",
     do=f"[job talk {r(S[5])} {r(E[5])}, job sad start {mid(5, .55)}, job look start end y=-6, job happy {mid(5, .7)} end]",
     fx=f"[rays {mid(5, .6)} end x=540 y=600]",
     sfx=f"[syn_bell_low {mid(5, .62)} -12]")

# ---- 6-7: boils, the ash heap, the potsherd, the silence
shot(id="ashes", scene="ash_sunset", mood="dusk", cut="hard", **{"from": r(S[6] - .35)},
     cam="{z: [1.3, 1.15], y: [1300, 1250]}",
     chars="{glowsm: [540, 1360, 1.0], job: [540, 1640, 0.8], mound: [540, 1700, 0.75]}",
     do="[job sad start end, job look start end y=4]",
     fx="[motes start end x=540 y=1500 n=10 color=#ffd090]")
shot(id="sherd", scene="ash_sunset", mood="dusk", cut="hard", **{"from": mid(6, .62)},
     cam="{z: [5.0, 5.4], x: [478, 478], y: [1515, 1510]}",
     chars="{job: [540, 2080, 1.85]}",
     do="[job shiver start end]")
shot(id="silent", scene="ash_sunset", mood="dusk", cut="hard", **{"from": r(S[7] - .3)},
     cam="{z: [1.0, 1.0], y: [1250, 760]}",
     chars="{job: [540, 1640, 0.8], mound: [540, 1700, 0.75]}",
     do="[job sad start end, job look start end y=-6]",
     fx="[motes start end x=540 y=1200 n=8 color=#ffe0b0]")
shot(id="redeemer", scene="ash_sunset", mood="dusk", cut="hard", **{"from": r(S[8] - .35)},
     cam="{z: [2.0, 2.25], y: [1170, 1130]}",
     chars="{glow: [420, 900, 1.0], job: [540, 2080, 1.85]}",
     do=f"[job talk {r(S[8])} {r(E[8])}, job look start end y=-10, job happy {mid(8, .6)} end]",
     fx=f"[motes {r(S[8])} end x=420 y=1000 n=10 color=#fff3d0]",
     sfx=f"[syn_riser {r(S[8] - .2)} -14]")

# ---- 9: the whirlwind rises; the wordless lift to the stars
shot(id="rise", scene="ash_sunset", mood="dusk", cut="hard", **{"from": r(S[9] - .3)},
     cam="{z: [1.15, 1.0], y: [1150, 760]}",
     chars="{wind: [780, 2300, 0.55], job: [540, 1640, 0.8], mound: [540, 1700, 0.75]}",
     do=f"[wind move {r(S[9])} {t_cosmos} y=1500, wind float start end amp=18 roll=4, job look start end x=4 y=-8]",
     fx=f"[motes start end x=640 y=1300 n=14 color=#fff0c0, shake {r(S[9] + .2)} a=6 d=.8]",
     sfx=f"[syn_wind {r(S[9])} -6, syn_whoosh {mid(9, .7)} -8]")
shot(id="cosmos", scene="job_cosmos", mood="cosmos", **{"from": t_cosmos},
     cam="{z: [1.25, 1.0], y: [1500, 1000]}",
     fx=f"[rays {t_cosmos} end, motes start end x=540 y=900 n=14 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(t_cosmos + .5)} -12]")

# ---- 10-11: the LORD answers (light and wind, no face)
shot(id="voice", scene="job_cosmos", mood="cosmos", cut="hard", **{"from": r(S[10] - .4)},
     cam="{z: [1.0, 1.2], y: [900, 840]}",
     chars="{wind: [540, 1500, 0.7]}",
     do="[wind float start end amp=10 roll=3]",
     fx="[rays start end, motes start end x=540 y=800 n=14 color=#fff3d0]",
     sfx=f"[syn_bell_low {r(S[10] - .1)} -8]")
shot(id="listen", scene="ash_sunset", mood="dusk", cut="hard", **{"from": r(E[10] + .1)},
     cam=FACE, chars="{glow: [420, 900, 1.0], job: [540, 2080, 1.85]}",
     do="[job look start end y=-10, job shiver start end]")
shot(id="stars", scene="job_cosmos", mood="cosmos", cut="hard", **{"from": mid(11, .45)},
     cam="{z: [1.0, 1.3], y: [600, 560]}",
     fx="[rays start end, motes start end x=540 y=600 n=14 color=#fff3d0]",
     sfx=f"[syn_sparkle {mid(11, .6)} -10]")

# ---- the potsherd falls; 12: Job sees God at dawn
shot(id="drop", scene="ash_sunset", mood="dusk", cut="hard", **{"from": t_shard},
     cam="{z: [2.3, 2.4], y: [1640, 1640]}",
     chars="{glowsm: [520, 1720, 0.8], shard: [520, 1330, 1.5]}",
     do=f"[shard move {r(t_shard + .2)} {r(t_shard + .7)} y=1730 e=in]",
     fx=f"[motes {r(t_shard + .65)} end x=520 y=1720 n=10 color=#ffe0c0]",
     sfx=f"[thud {r(t_shard + .7)} -10]")
shot(id="seeth", scene="ash_dawn", mood="jobdawn", cut="hard", **{"from": r(S[12] - .4)},
     cam=TIGHT, chars="{glow: [300, 1300, 1.2], job: [540, 2080, 1.85]}",
     do=f"[job talk {r(S[12])} {r(E[12])}, job look start end x=-4 y=-8, job happy {mid(12, .55)} end]",
     fx="[rays start end, motes start end x=400 y=1000 n=12 color=#fff3d0]",
     sfx=f"[syn_bell {mid(12, .5)} -10]")

# ---- 13: restored, twice as much
shot(id="restored", scene="uz_restored", mood="midday", cut="hard", **{"from": r(S[13] - .3)},
     cam="{z: [1.3, 1.05], y: [1400, 1150]}",
     chars="{camel: [700, 1520, .55, -1], camel2: [1000, 1560, .6, -1], sh0: [100, 1640, .9], sh1: [260, 1700, .95, -1], sh2: [420, 1650, .85], sh3: [580, 1740, 1.0, -1], sh4: [200, 1820, 1.1], sh5: [470, 1860, 1.15, -1], sh6: [760, 1820, 1.05], sh7: [940, 1880, 1.1, -1]}",
     do="[sh0 float start end amp=4, sh1 float start end amp=5, sh2 float start end amp=4, sh3 float start end amp=5, sh4 float start end amp=4, sh5 float start end amp=5, sh6 float start end amp=4, sh7 float start end amp=5]",
     fx="[motes start end x=540 y=900 n=10 color=#fff6c8]",
     sfx=f"[syn_sparkle {mid(13, .6)} -12]")
shot(id="verse", scene="uz_restored", mood="midday", **{"from": t_verse},
     cam="{z: [1.05, 1.0], y: [1100, 1080]}",
     chars="{camel: [900, 1540, .55, -1], sh0: [160, 1640, .8], sh1: [360, 1700, .85, -1], sh2: [620, 1660, .8]}",
     do="[sh0 float start end amp=4, sh1 float start end amp=5, sh2 float start end amp=4]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/job.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/job.yaml: end {end} s")
