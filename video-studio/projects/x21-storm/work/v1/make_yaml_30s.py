#!/usr/bin/env python3
"""x21-storm: write svg/storm.yaml from work/lines.json (4 lines: hook, peace, ask, payoff).

Every shot time is anchored to the spoken lines, so new audio only needs `python3 work/make_yaml.py` and a build.
usage: python3 work/make_yaml.py [--gain DB]
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else 11
hook, peace, ask, pay = L
r = lambda x: round(x, 2)

# ---- timeline anchors
cut1 = 1.8                                   # first cut (playbook: ~1.8 s)
t_sleep = r(cut1 + .75)                     # sleeping face while the shout ends
t_wake = r(peace["s"] - .7)                # eyes open, he rises
t_peace = r(peace["s"] - .35)
calm0 = r(peace["e"] + .85)                  # wordless stretch begins
t_ask = r(ask["s"] - .55)
calm_len = t_ask - calm0
c1, c2 = r(calm0 + calm_len * .30), r(calm0 + calm_len * .55)
t_pay = r(pay["s"] - .6)
t_hold = r(pay["e"] + .9)
t_verse = r(t_hold + 2.6)
end = r(t_verse + 4.2)

Y = []
w = Y.append
w('title: "Peace, be still (Jesus calms the storm)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(pay['e'] + .3)}}}")
w("caption_style: story")
w("caption_words: 14")
w('gold_speakers: ["jesus"]')
w('emph: ["perish", "Peace", "still", "fearful", "faith", "obey"]')
w("music:")
w("  volume: 0.45")
w("  cap: 0.45")
w("  duck_ratio: 3")
w(f"  gain_db: {gain}")
w(f'  synth: ["0 dread 1.0", "{r(t_peace)} rise 0.9", "{r(calm0)} slowmo 0.8", "{c2} glory 0.7", "{r(t_ask)} tender 0.8", "{r(t_pay)} promise 0.8", "{r(t_verse)} end 0.8"]')
w(f"tail: {r(end - pay['e'] - .3)}")
w('meta: {outcome: "The storm obeys him; fear gives way to awe", setting: "Sea of Galilee at night: the storm, Jesus asleep in the stern, the great calm under the moon", hook: "Master, carest thou not that we perish?"}')
w("log:")
w('  scripture: "Mark 4:35-41 (KJV). Spoken word for word: 4:38b (Peter, for the disciples), 4:39 Peace, be still (Jesus), 4:40 (Jesus), 4:41b (Peter, for the disciples). Verse card 4:39b. Mark has the disciples speak as a group; Peter voices them. Asleep on a pillow in the hinder part of the ship (4:38). Moon not in the text: night is implied by 4:35 (even was come)."')
w('  format: "playbook v2, format 1 (defiant dialogue). No narrator. Hook at 0.0 s, first cut 1.8 s, 0.6-1.2 s gaps, 6-7 s wordless calm, payoff whisper, hand on the shoulder, 4 s verse card."')
w("cast:")
w("  jesus: {puppet: jesus}")
w("  peter: {puppet: peter}")
w("  boat: {prop: boat}")
w("  boatc: {prop: boat, crew: 0, sail: false}")
w("  glow: {prop: glow}")
w("  glowbig: {prop: glow, r: 620}")
w("  glowsm: {prop: glow, r: 150}")
w("  bolt: {prop: bolt}")
w("  flash: {prop: flash}")
w("  rope: {prop: rope_hands}")
w("  pillow: {prop: pillow}")
w("callouts:")
w(f'  - {{fx: fade, text: "MARK 4:38-41", from: {r(hook["s"] + .1)}, to: {r(pay["e"] + .5)}, y: 150, size: 36, color: gold}}')
w(f'  - {{fx: fade, text: "Peace, be still. And the wind ceased, and there was a great calm.", label: "MARK 4:39 · KJV", label_color: gold, wrap: true, from: {r(t_verse + .2)}, to: {r(end)}, y: 760, size: 66, color: cream}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


def flash_at(name, ts, park="y=-3000", on="y=1900"):
    """lightning: move the parked prop in for ~0.1 s at each time."""
    out = []
    for t in ts:
        out += [f"{name} move {r(t)} {r(t + .02)} {on} e=lin", f"{name} move {r(t + .12)} {r(t + .14)} {park} e=lin"]
    return out


# 1. hook: wide boat in chaos, Peter shouting
shot(id="wide", scene="storm_sea", mood="storm", cut="hard",
     cam="{z: [1.12, 1.2], y: [1060, 1050]}",
     chars="{flash: [540, -3000, 1], bolt: [860, -3000, 0.9], glowsm: [300, 1520, 1], peter: [620, 1560, 0.62], boat: [540, 1640, 0.85]}",
     do=str([f"boat float start end amp=30 roll=8", f"peter float start end amp=30 roll=8", f"glowsm float start end amp=30 roll=8",
             f"peter shout {r(hook['s'])} {r(cut1)}", f"peter talk {r(hook['s'])} {r(cut1)}", "peter look start end x=-8"]
            + flash_at("flash", [0.05, 1.1]) + flash_at("bolt", [0.05], on="y=900")).replace("'", ""),
     fx="[rain start end, waves start end y=1700 color=#2f6fa3 amp=30, shake 0.08 a=16 d=0.45]",
     sfx="[syn_impact 0.0 -4, syn_wind 0.0 -6, syn_splash 1.1 -8]")
# 2. hands on the rope (hook continues)
shot(id="rope", scene="storm_sea", mood="storm", cut="hard", **{"from": cut1},
     cam="{z: [1.3, 1.38], y: [1020, 1000]}",
     chars="{flash: [540, -3000, 1], rope: [600, 1460, 1.0]}",
     do=str(["rope shiver start end", "rope float start end amp=16 roll=3"] + flash_at("flash", [cut1 + .55])).replace("'", ""),
     fx="[rain start end, waves start end y=1560 color=#2a5d8f amp=34, shake " + str(r(cut1 + .55)) + " a=10 d=0.3]",
     sfx=f"[syn_splash {r(cut1 + .5)} -8]")
# 3. he is asleep on a pillow
shot(id="asleep", scene="storm_sea", mood="storm", cut="hard", **{"from": t_sleep},
     cam="{z: [2.0, 2.06], y: [1150, 1140]}",
     chars="{glow: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1830, 1.7]}",
     do=f"[jesus pray start {r(t_wake)}, jesus lean start {r(t_wake)} deg=-10, jesus float start end amp=10 roll=3, boatc float start end amp=10 roll=3, glow float start end amp=10 roll=3]",
     fx="[rain start end, waves start end y=1930 color=#2f6fa3 amp=22]")
# 4. "Peace, be still." the glow spreads
shot(id="peace", scene="storm_sea", mood="storm", cut="hard", **{"from": t_peace},
     cam="{z: [1.46, 1.36], y: [1250, 1230]}",
     chars="{glowbig: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=f"[jesus talk {r(peace['s'])} {r(peace['e'])}, jesus raise {r(peace['s'] - .2)} {r(peace['e'] + .6)} arm=A, jesus look start end y=-4, boatc float start end amp=6 roll=2]",
     fx=f"[rays {r(peace['s'])} end x=540 y=760, motes {r(peace['s'])} end x=540 y=900 n=12 color=#fff3d0, rain start {r(peace['e'] + .3)}, waves start end y=1900 color=#2f6fa3 amp=14]",
     sfx=f"[syn_whoosh {r(peace['s'] - .25)} -8, syn_bell_low {r(peace['s'] + .05)} -6, syn_cymbal {r(peace['e'] + .1)} -12]")
# 5. the wordless calm: wind dies, waves flatten, the light warms, the moon comes out
shot(id="calm1", scene="storm_sea", mood="storm", **{"from": calm0},
     cam="{z: [1.05, 1.1], y: [1080, 1070]}",
     chars="{glow: [470, 1600, 0.55], jesus: [470, 1600, 0.55], peter: [660, 1610, 0.55, -1], boat: [540, 1680, 0.85]}",
     do="[boat float start end amp=8 roll=2, jesus float start end amp=8 roll=2, peter float start end amp=8 roll=2, glow float start end amp=8 roll=2, peter look start end x=-6]",
     fx="[waves start end y=1720 color=#2f6fa3 amp=8]")
shot(id="calm2", scene="storm_sea", mood="moonwarm", **{"from": c1},
     cam="{z: [1.3, 1.34], y: [1020, 1015]}",
     chars="{rope: [600, 1460, 1.0]}",
     do="[rope float start end amp=3 roll=1]",
     fx="[waves start end y=1560 color=#3a4a7a amp=5]")
shot(id="moon", scene="galilee_calm", mood="moonwarm", **{"from": c2},
     cam="{z: [1.35, 1.0], y: [620, 1060]}",
     chars="{glow: [470, 1560, 0.5], jesus: [470, 1560, 0.5], peter: [650, 1570, 0.5, -1], boat: [540, 1640, 0.78]}",
     do="[boat float start end amp=3 roll=1, jesus float start end amp=3 roll=1, peter float start end amp=3 roll=1, glow float start end amp=3 roll=1, peter look start end x=-6]",
     fx="[motes start end x=540 y=700 n=10 color=#fff3d0]",
     sfx=f"[syn_sparkle {r(c2 + .6)} -12]")
# 6. "Why are ye so fearful?" gentle
shot(id="ask", scene="galilee_calm", mood="moonwarm", cut="hard", **{"from": t_ask},
     cam="{z: [1.46, 1.5], y: [1260, 1250]}",
     chars="{glow: [540, 2080, 1.0], jesus: [540, 2080, 1.85]}",
     do=f"[jesus talk {r(ask['s'])} {r(ask['e'])}, jesus happy {r(ask['e'] - .4)} end, jesus look start end x=6 y=2]",
     fx="[motes start end x=540 y=900 n=10 color=#fff3d0]")
# 7. the payoff whisper
shot(id="payoff", scene="galilee_calm", mood="moonwarm", cut="hard", **{"from": t_pay},
     cam="{z: [1.46, 1.54], y: [1260, 1250]}",
     chars="{peter: [540, 2080, 1.85]}",
     do=f"[peter talk {r(pay['s'])} {r(pay['e'])}, peter look start end x=-8 y=-4, peter shiver {r(pay['s'])} {r(pay['s'] + 1.2)}]",
     sfx=f"[syn_bell {r(pay['e'] + .1)} -10]")
# 8. hold on faces; his hand on Peter's shoulder
shot(id="hold", scene="galilee_calm", mood="moonwarm", cut="hard", **{"from": t_hold},
     cam="{z: [1.25, 1.3], y: [1300, 1290]}",
     chars="{glow: [450, 2000, 0.95], peter: [680, 2010, 1.3, -1], jesus: [450, 2000, 1.3]}",
     do="[jesus happy start end, jesus look start end x=6, peter look start end x=-6 y=-2, peter nod 1.0 1.0]".replace("1.0 1.0", f"{r(t_hold + .8)} {r(t_hold + 1.6)}"),
     fx="[motes start end x=540 y=900 n=8 color=#fff3d0]")
# 9. verse card on the calm sea
shot(id="verse", scene="galilee_calm", mood="moonwarm", **{"from": t_verse},
     cam="{z: [1.0, 1.04], y: [1060, 1050]}",
     chars="{glowsm: [470, 1560, 1], boat: [540, 1640, 0.6]}",
     do="[boat float start end amp=3 roll=1, glowsm float start end amp=3 roll=1]")

(P / "svg").mkdir(exist_ok=True)
(P / "svg/storm.yaml").write_text("\n".join(Y) + "\n")
print(f"wrote svg/storm.yaml: end {end} s; calm {calm0}-{t_ask} ({r(calm_len)} s)")
