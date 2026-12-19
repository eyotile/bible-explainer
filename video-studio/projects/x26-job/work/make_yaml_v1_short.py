#!/usr/bin/env python3
"""x26-job: write svg/job.yaml from work/lines.json (3 lines: hook, the LORD, payoff).

Every shot time is anchored to the spoken lines, so new audio only needs `python3 work/make_yaml.py` and a build.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else 4
hook, lord, pay = L
r = lambda x: round(x, 2)

# ---- timeline anchors
cut1 = 1.8                                       # first cut (playbook: ~1.8 s)
t_face = r(max(hook["e"] - 1.1, cut1 + 1.0))     # his face as the line ends
t_wind = r(hook["e"] + .7)                       # wordless: the whirlwind rises
t_lift = r(t_wind + (lord["s"] - .5 - t_wind) * .42)   # the camera is up among the stars
t_voice = r(lord["s"] - .5)                      # the LORD answers
t_listen = r(lord["s"] + (lord["e"] - lord["s"]) * .62)
t_shard = r(lord["e"] + .55)                     # the potsherd falls
t_pay = r(pay["s"] - .55)
t_hold = r(pay["e"] + .9)
t_verse = r(t_hold + 2.9)
end = r(t_verse + 4.2)

Y = []
w = Y.append
w('title: "Wherefore hidest thou thy face (Job and the whirlwind)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(pay['e'] + .3)}}}")
w("caption_style: story")
w("caption_words: 14")
w('emph: ["hidest", "enemy", "foundations", "earth", "seeth"]')
w("music:")
w("  volume: 0.45")
w("  cap: 0.45")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w(f'  synth: ["0 dread 1.0", "{t_wind} rise 0.9", "{t_lift} glory 0.8", "{t_voice} prophecy 0.8", "{t_shard} tender 0.8", "{t_pay} promise 0.8", "{t_verse} end 0.8"]')
w(f"tail: {r(end - pay['e'] - .3)}")
w('meta: {outcome: "Job stops demanding answers: he has seen God", setting: "Job on the ash heap under a violet night sky; the whirlwind lifts us to the stars and the curve of the earth; dawn breaks over the ashes", hook: "Wherefore hidest thou thy face, and holdest me for thine enemy?"}')
w("log:")
w('  scripture: "Job (KJV). Spoken word for word: 13:24 (Job), 38:4a to the question mark (the LORD, out of the whirlwind per 38:1), 42:5b from \\"but now\\" (Job). Verse card 42:5 in full. Potsherd and ashes: 2:8. Stars and morning: 38:7, 38:12."')
w('  format: "playbook v2, format 1 (defiant dialogue). No narrator. Hook at 0.0 s, first cut 1.8 s, wordless whirlwind/cosmos stretch, God as light with no face, shortest-line payoff at dawn, 4 s verse card."')
w("cast:")
w("  job: {puppet: job}")
w("  mound: {prop: ash_mound}")
w("  mounddawn: {prop: ash_mound, dawn: true}")
w("  wind: {prop: whirlwind}")
w("  shard: {prop: shard}")
w("  glow: {prop: dawn_glow}")
w("  glowsm: {prop: dawn_glow, r: 300}")
w("callouts:")
w(f'  - {{fx: fade, text: "JOB 13:24", from: {r(hook["s"] + .1)}, to: {r(hook["e"] + .4)}, y: 150, size: 36, color: gold}}')
w(f'  - {{fx: fade, text: "JOB 38:4", from: {r(lord["s"])}, to: {r(lord["e"] + .4)}, y: 150, size: 36, color: gold}}')
w(f'  - {{fx: fade, text: "JOB 42:5", from: {r(pay["s"])}, to: {r(pay["e"] + .5)}, y: 150, size: 36, color: gold}}')
w(f'  - {{fx: fade, text: "I have heard of thee by the hearing of the ear: but now mine eye seeth thee.", label: "JOB 42:5 · KJV", label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 700, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


# hand close-up: the hand with the potsherd sits at art (300,517); puppet (540,2080,1.85) -> screen (473,1518)
# 1. hook: wide, Job small in the ash heap under the violet sky
shot(id="wide", scene="ash_night", mood="ashnight", cut="hard",
     cam="{z: [1.12, 1.2], y: [1180, 1170]}",
     chars="{glowsm: [540, 1360, 1.0], job: [540, 1640, 0.8], mound: [540, 1700, 0.75]}",
     do=f"[job talk {r(hook['s'])} {cut1}, job look start end y=-6, job sad start end]",
     fx="[motes start end x=540 y=1500 n=10 color=#ffb070]",
     sfx="[syn_impact 0.0 -6, syn_wind 0.0 -12]")
# 2. his hand gripping the potsherd
shot(id="hand", scene="ash_night", mood="ashnight", cut="hard", **{"from": cut1},
     cam="{z: [5.2, 5.6], x: [478, 478], y: [1515, 1510]}",
     chars="{job: [540, 2080, 1.85]}",
     do="[job shiver start end]",
     fx="[motes start end x=473 y=1600 n=8 color=#ffb070]")
# 3. his face, looking up as the line ends
shot(id="face", scene="ash_night", mood="ashnight", cut="hard", **{"from": t_face},
     cam="{z: [2.0, 2.1], y: [1170, 1150]}",
     chars="{job: [540, 2080, 1.85]}",
     do=f"[job talk {t_face} {r(hook['e'])}, job look start end y=-8, job sad start end]")
# 4. wordless: wind lifts the ash, the whirlwind of light rises, the camera starts to lift
shot(id="rise", scene="ash_night", mood="ashnight", cut="hard", **{"from": t_wind},
     cam="{z: [1.15, 1.0], y: [1150, 720]}",
     chars=f"{{wind: [760, 2300, 0.55], job: [540, 1640, 0.8], mound: [540, 1700, 0.75]}}",
     do=f"[wind move {t_wind} {r(t_lift)} y=1500, wind float start end amp=18 roll=4, job look start end x=4 y=-8]",
     fx=f"[dust {r(t_wind + .3)} x=540 y=1600, motes start end x=640 y=1300 n=14 color=#ffe0a0, shake {r(t_wind + .2)} a=6 d=.8]",
     sfx=f"[syn_wind {t_wind} -6, syn_riser {r(t_wind + .2)} -8]")
# 5. among the stars, the curve of the earth below
shot(id="cosmos", scene="job_cosmos", mood="cosmos", **{"from": t_lift},
     cam="{z: [1.25, 1.0], y: [1500, 1000]}",
     fx=f"[rays {t_lift} end, motes start end x=540 y=900 n=14 color=#fff3d0]",
     sfx=f"[syn_whoosh {t_lift} -8, syn_sparkle {r(t_lift + 1.0)} -12]")
# 6. the LORD answers out of the whirlwind: light, no face
shot(id="voice", scene="job_cosmos", mood="cosmos", cut="hard", **{"from": t_voice},
     cam="{z: [1.0, 1.25], y: [900, 820]}",
     chars="{wind: [540, 1500, 0.7]}",
     do="[wind float start end amp=10 roll=3]",
     fx=f"[rays start end, motes start end x=540 y=800 n=14 color=#fff3d0]",
     sfx=f"[syn_bell_low {r(lord['s'] - .1)} -8]")
# 7. Job listening, lit from above
shot(id="listen", scene="ash_night", mood="ashnight", cut="hard", **{"from": t_listen},
     cam="{z: [2.0, 2.15], y: [1170, 1150]}",
     chars="{glow: [420, 900, 1.0], job: [540, 2080, 1.85]}",
     do="[job look start end y=-10, job shiver start end]")
# 8. the potsherd falls into the ash
shot(id="shard", scene="ash_night", mood="ashnight", cut="hard", **{"from": t_shard},
     cam="{z: [2.3, 2.4], y: [1640, 1640]}",
     chars=f"{{glowsm: [520, 1720, 0.8], shard: [520, 1330, 1.5]}}",
     do=f"[shard move {r(t_shard + .25)} {r(t_shard + .75)} y=1730 e=in]",
     fx=f"[motes {r(t_shard + .7)} end x=520 y=1720 n=10 color=#d8c8d0]",
     sfx=f"[thud {r(t_shard + .75)} -10]")
# 9. the payoff, quiet: dawn breaks behind him
shot(id="payoff", scene="ash_dawn", mood="jobdawn", cut="hard", **{"from": t_pay},
     cam="{z: [3.4, 3.55], y: [1150, 1140]}",
     chars="{glow: [300, 1300, 1.2], job: [540, 2080, 1.85]}",
     do=f"[job talk {r(pay['s'])} {r(pay['e'])}, job look start end x=-4 y=-8, job happy {r(pay['e'] - .2)} end]",
     fx=f"[rays start end, motes start end x=400 y=1000 n=12 color=#fff3d0]",
     sfx=f"[syn_bell {r(pay['s'] - .2)} -10]")
# 10. hold: the dawn widens over the ash heap
shot(id="hold", scene="ash_dawn", mood="jobdawn", cut="hard", **{"from": t_hold},
     cam="{z: [1.35, 1.2], y: [1300, 1250]}",
     chars="{glowsm: [540, 1300, 1.2], job: [540, 1700, 1.0], mounddawn: [540, 1730, 1.6]}",
     do=f"[job happy start end, job look start end x=-6 y=-6, job nod {r(t_hold + .9)} {r(t_hold + 1.7)}]",
     fx="[rays start end, motes start end x=540 y=1200 n=12 color=#fff3d0]")
# 11. verse card over the dawn
shot(id="verse", scene="ash_dawn", mood="jobdawn", **{"from": t_verse},
     cam="{z: [1.15, 1.08], y: [1200, 1180]}",
     chars="{glowsm: [540, 1380, 1.0], job: [540, 1680, 0.8], mounddawn: [540, 1720, 1.3]}",
     do="[job happy start end, job look start end x=-6 y=-6]",
     fx="[rays start end]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/job.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/job.yaml: end {end} s; wordless {r(hook['e'])}-{r(lord['s'])} ({r(lord['s'] - hook['e'])} s)")
