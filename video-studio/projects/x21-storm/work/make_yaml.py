#!/usr/bin/env python3
"""x21-storm v2: write svg/storm.yaml from work/lines.json (18 lines: narrator + Jesus + Peter, ~98 s).

User direction (all posts): up to 2 min, narrator voice-over plus characters who speak with lip sync, bright colourful
palette (no dim "cozy" grade). Every shot time is anchored to the spoken lines.
usage: python3 work/make_yaml.py [--gain DB]
(v1, the 30 s no-narrator version, is in work/v1/.)
"""
import json, pathlib, sys

P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/lines.json"))
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else 0
r = lambda x: round(x, 2)
S = [l["s"] for l in L]
E = [l["e"] for l in L]


def talk(who, k):
    return f"{who} talk {r(S[k])} {r(E[k])}"


end_voice = E[17]
Y = []
w = Y.append
w('title: "Peace, be still (Jesus calms the storm)"')
w("out: build")
w(f"narration: {{file: ../assets/vo.wav, transcript: ../work/vo_tx.json, from: 0, to: {r(end_voice + .3)}}}")
w("caption_style: story")
w('gold_speakers: ["jesus"]')
w('emph: ["perish", "drown", "asleep", "storm", "pillow", "Peace", "still", "calm", "fearful", "faith", "obey", "boat"]')
w("music:")
w("  volume: 0.45")
w("  cap: 0.45")
w("  duck_ratio: 4")
w(f"  gain_db: {gain}")
w("  file: ../assets/score.wav   # one continuous score in D, composed to the line times by work/score.py")
w("tail: 3.6")
w('outro: {comment: "What storm do you need him to calm? One word 🌊"}')
w('meta: {outcome: "They thought he did not care; he was in the boat the whole time, and the wind and sea obey him", setting: "Sea of Galilee: golden evening on the shore, sunset crossing, a sudden storm, Jesus asleep in the stern, the great calm", hook: "Master, carest thou not that we perish?"}')
w("log:")
w('  scripture: "Mark 4:35-41 (KJV). Spoken word for word: 4:35 Let us pass over unto the other side (Jesus); 4:36a, 4:37, 4:38a, 4:39a, 4:39c, 4:41a (narrator); 4:38b Master, carest thou not that we perish? (Peter, voicing the disciples, also the hook); 4:39b Peace, be still (Jesus); 4:40 (Jesus); 4:41b (Peter). Written for the video: Calm water tonight / Bail! Get the water out! Hold that rope! (Peter), the narrator framing lines. Mark has the disciples speak as a group; Peter voices them."')
w('  format: "v2 per user: ~1:40, narrator (Eric) + Jesus (George) + Peter (Liam) with word-aligned lip sync, bright palette (golden shore, sunset sea, vivid teal storm, sunlit calm). ElevenLabs v4 because Gemini TTS was down."')
w('  cta: "comment-only end card: one word for the storm"')
w("cast:")
w("  jesus: {puppet: jesus}")
w("  peter: {puppet: peter}")
w("  boat: {prop: boat}")
w("  boat2: {prop: boat, crew: 2}")
w("  boatc: {prop: boat, crew: 0, sail: false}")
w("  glow: {prop: glow}")
w("  glowbig: {prop: glow, r: 620}")
w("  glowsm: {prop: glow, r: 150}")
w("  bolt: {prop: bolt}")
w("  flash: {prop: flash}")
w("  rope: {prop: rope_hands}")
w("callouts:")
w(f'  - {{fx: fade, text: "MARK 4", label: "the evening crossing", from: {r(S[2])}, to: {r(E[2])}, y: 300, size: 64, color: gold}}')
w(f'  - {{fx: stamp, text: "ASLEEP?!", from: {r(E[9] - 1.0)}, to: {r(E[9] + .5)}, y: 360, size: 96, color: red}}')
w(f'  - {{fx: fade, text: "MARK 4:39", from: {r(S[11])}, to: {r(E[13])}, y: 200, size: 40, color: gold}}')
w(f'  - {{fx: grow, text: "A GREAT CALM", from: {r(E[13] + .2)}, to: {r(S[14] - .3)}, y: 420, size: 88, color: gold}}')
w(f'  - {{fx: fade, text: "MARK 4:40-41", from: {r(S[14])}, to: {r(E[16])}, y: 200, size: 40, color: gold}}')
w(f'  - {{fx: grow, text: "IN THE BOAT WITH YOU", from: {r(E[17] - 2.6)}, to: {r(E[17] + .6)}, y: 420, size: 58, color: gold}}')
w("shots:")


def shot(**k):
    lines = [f"  - id: {k.pop('id')}"]
    for key, v in k.items():
        if isinstance(v, list):
            v = "[" + ", ".join(v) + "]"
        lines.append(f"    {key}: {v}")
    w("\n".join(lines))


def flash_at(name, ts, park="y=-3000", on="y=1900"):
    out = []
    for t in ts:
        out += [f"{name} move {r(t)} {r(t + .02)} {on} e=lin", f"{name} move {r(t + .12)} {r(t + .14)} {park} e=lin"]
    return out


CU = "{z: [2.0, 2.06], y: [1150, 1140]}"          # close-up: puppet [x, 2080, 1.85]
MID = "{z: [1.46, 1.38], y: [1250, 1235]}"
WIDE = "{z: [1.08, 1.14], y: [1070, 1060]}"
STORM = ["rain start end", "waves start end y=1700 color=#1679a6 amp=30"]
def bob(names, a=24, rl=6, piv=None):
    pv = f" px={piv[0]} py={piv[1]}" if piv else ""
    return [f"{n} float start end amp={a} roll={rl}{pv}" for n in names]


BC, BW = (480, 1990), (540, 1680)   # pivots: close boat, wide boat
WIND = "wind start end n=14"

# ---- 0. hook: Peter shouts in the storm (0.15-3.8)
shot(id="hook", scene="storm_vivid", mood="stormvivid", cam=CU,
     chars="{flash: [540, -3000, 1], peter: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=[talk("peter", 0), "peter yell start end", "peter fear start end", "peter look start end x=-6 y=-4"] + bob(["peter", "boatc"], 14, 4, BC) + flash_at("flash", [0.05]),
     fx=["rain start end", WIND, "waves start end y=1930 color=#1679a6 amp=22", "shake 0.08 a=14 d=0.4"],
     sfx="[syn_thunder 0.0 0, syn_impact 0.0 -6, amb_storm12 0.0 0]")
shot(id="hookwide", scene="storm_vivid", mood="stormvivid", cut="flash", **{"from": 1.9}, cam=WIDE,
     chars="{flash: [540, -3000, 1], bolt: [860, -3000, 0.9], glowsm: [400, 1560, 1], peter: [640, 1590, 0.6], boat: [540, 1680, 0.85]}",
     do=bob(["boat", "peter", "glowsm"], 30, 8, BW) + ["peter fear start end"] + flash_at("bolt", [1.9], on="y=900"),
     fx=STORM + [WIND, "spray 2.9 x=560 y=1640", "shake 1.92 a=16 d=0.4"], sfx="[syn_thunder 1.9 0, syn_wave 2.8 -2]")
# ---- 1. narrator: they were sure they'd drown ... the one man was asleep
t = r(S[1] + 3.2)
shot(id="rope", scene="storm_vivid", mood="stormvivid", **{"from": r(E[0] + .1)}, cam="{z: [1.3, 1.36], y: [1020, 1010]}",
     chars="{rope: [600, 1460, 1.0]}", do=["rope shiver start end", "rope float start end amp=16 roll=3"],
     fx=STORM + [WIND], sfx=f"[syn_wave {r(E[0] + .5)} -4]")
shot(id="asleep1", scene="storm_vivid", mood="stormvivid", **{"from": t}, cam=CU,
     chars="{glow: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=["jesus pray start end", "jesus lean start end deg=-10"] + bob(["jesus", "boatc", "glow"], 10, 3, BC),
     fx=["rain start end", "waves start end y=1930 color=#1679a6 amp=20"])
# ---- 2. flashback: a quiet golden evening on the shore
shot(id="shore", scene="galilee_shore", mood="sunny", **{"from": r(S[2] - .4)}, cam="{z: [1.05, 1.12], y: [1080, 1070]}",
     chars="{jesus: [430, 1700, 0.75], peter: [700, 1720, 0.7, -1], boatc: [1120, 1470, 0.55]}",
     do=["jesus welcome start end", "jesus look start end x=4", "peter look start end x=-6", "peter nod start end"],
     fx=[f"motes start end x=540 y=1150 n=10 color=#fff3b0"],
     sfx=f"[syn_sparkle {r(S[2] - .2)} -14, amb_calm12 {r(S[2] - .6)} 0, amb_calm12 {r(S[4] + 1.0)} 0, syn_lap {r(S[2] + 1.0)} -4]")
shot(id="shore2", scene="galilee_shore", mood="sunny", **{"from": r(S[2] + 2.7)}, cam=MID,
     chars="{jesus: [540, 2080, 1.85]}", do=["jesus welcome start end", "jesus happy start end", "jesus look start end x=-4"])
# ---- 3. Jesus: Let us pass over unto the other side
shot(id="passover", scene="galilee_shore", mood="sunny", **{"from": r(S[3] - .4)}, cam=CU,
     chars="{jesus: [540, 2080, 1.85]}", do=[talk("jesus", 3), f"jesus raise {r(S[3])} {r(E[3] + .3)} arm=A", "jesus happy start end", "jesus look start end x=6"])
# ---- 4. narrator: they pushed off across the sea
shot(id="sail", scene="galilee_sunset", mood="dusk", **{"from": r(S[4] - .4)}, cam=WIDE,
     chars="{boat: [380, 1660, 0.75], jesus: [300, 1590, 0.5], peter: [450, 1595, 0.5, -1]}",
     do=["boat move start end x=640", "jesus move start end x=560", "peter move start end x=710"] + bob(["boat", "jesus", "peter"], 6, 2),
     fx=[f"sweep {r(S[4] - .2)} d=1.6 a=0.35", "ripples start end x=520 y=1720"],
     sfx=f"[syn_whoosh {r(S[4] - .3)} -14, syn_lap {r(S[4] + .8)} -4]")
shot(id="sail2", scene="galilee_sunset", mood="dusk", **{"from": r(S[4] + 2.6)}, cam="{z: [1.42, 1.48], y: [1220, 1210]}",
     chars="{jesus: [400, 1840, 1.1], peter: [690, 1850, 1.1, -1], boatc: [520, 1900, 1.2]}",
     do=["jesus look start end x=6", "peter look start end x=-6", "jesus happy start end"] + bob(["jesus", "peter", "boatc"], 8, 2, (520, 1900)))
# ---- 5. Peter: Calm water tonight
shot(id="calmwater", scene="galilee_sunset", mood="dusk", **{"from": r(S[5] - .35)}, cam=CU,
     chars="{peter: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=[talk("peter", 5), "peter happy start end", "peter look start end x=-5"] + bob(["peter", "boatc"], 6, 2, BC))
# ---- 6. narrator: the lake lies low; the wind can fall in minutes
shot(id="hills", scene="galilee_sunset", mood="dusk", **{"from": r(S[6] - .4)}, cam="{z: [1.0, 1.08], y: [1000, 1040]}",
     chars="{boat2: [540, 1640, 0.5]}", do=bob(["boat2"], 6, 2), sfx=f"[syn_wind {r(S[6] + 2.0)} -8, amb_storm {r(S[12] - .15 - 30)} 0]")
shot(id="turn", scene="storm_vivid", mood="stormvivid", **{"from": r(S[6] + 2.6)}, cam="{z: [1.0, 1.06], y: [1040, 1050]}",
     chars="{boat2: [540, 1640, 0.5]}", do=bob(["boat2"], 18, 5), fx=["rain " + str(r(S[6] + 3.6)) + " end", f"wind {r(S[6] + 3.0)} end n=14", "waves start end y=1700 color=#1679a6 amp=22"],
     sfx=f"[syn_thunder {r(S[6] + 4.2)} -6]")
# ---- 7. narrator: a great storm of wind ... the ship was now full
shot(id="storm", scene="storm_vivid", mood="stormvivid", cut="flash", **{"from": r(S[7] - .3)}, cam=WIDE,
     chars="{flash: [540, -3000, 1], bolt: [300, -3000, 0.9], glowsm: [400, 1560, 1], peter: [640, 1590, 0.6], boat: [540, 1680, 0.85]}",
     do=bob(["boat", "peter", "glowsm"], 34, 9, BW) + ["peter fear start end"] + flash_at("bolt", [r(S[7] - .3)], on="y=900"),
     fx=STORM + [WIND, f"shake {r(S[7] - .28)} a=18 d=0.5", f"spray {r(S[7] + 1.4)} x=560 y=1640"],
     sfx=f"[syn_thunder {r(S[7] - .3)} 0, syn_wave {r(S[7] + 1.3)} -2]")
shot(id="rope2", scene="storm_vivid", mood="stormvivid", **{"from": r(S[7] + 2.4)}, cam="{z: [1.3, 1.36], y: [1020, 1010]}",
     chars="{rope: [600, 1460, 1.0]}", do=["rope shiver start end", "rope float start end amp=18 roll=4"], fx=STORM + [WIND],
     sfx=f"[syn_wave {r(S[7] + 3.0)} -4]")
shot(id="bailing", scene="storm_vivid", mood="stormvivid", **{"from": r(S[7] + 4.4)}, cam=CU,
     chars="{peter: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=["peter fear start end", "peter look start end x=-4 y=8"] + bob(["peter", "boatc"], 16, 5, BC),
     fx=["rain start end", "waves start end y=1930 color=#1679a6 amp=24"])
# ---- 8. Peter: Bail! Get the water out! Hold that rope!
shot(id="bail", scene="storm_vivid", mood="stormvivid", cut="whip", **{"from": r(S[8] - .3)}, cam=CU,
     chars="{flash: [540, -3000, 1], peter: [600, 2080, 1.85, -1], boatc: [480, 1990, 1.7]}",
     do=[talk("peter", 8), "peter yell start end", "peter fear start end", "peter look start end x=-8"] + bob(["peter", "boatc"], 16, 5, BC) + flash_at("flash", [r(S[8] + 1.2)]),
     fx=["rain start end", WIND, "waves start end y=1930 color=#1679a6 amp=24", f"shake {r(S[8] + 1.22)} a=12 d=0.3", f"spray {r(S[8] + 1.25)} x=300 y=1900"],
     sfx=f"[syn_thunder {r(S[8] + 1.2)} -3, syn_wave {r(S[8] + 1.25)} -4]")
# ---- 9. narrator: And Jesus? asleep on a pillow
shot(id="chaos", scene="storm_vivid", mood="stormvivid", **{"from": r(S[9] - .4)}, cam=WIDE,
     chars="{glowsm: [400, 1560, 1], peter: [640, 1590, 0.6], boat: [540, 1680, 0.85]}",
     do=bob(["boat", "peter", "glowsm"], 34, 9, BW) + ["peter fear start end"], fx=STORM + [WIND, f"spray {r(S[9] + .2)} x=560 y=1640"],
     sfx=f"[syn_wave {r(S[9] + .1)} -3]")
shot(id="asleep2", scene="storm_vivid", mood="stormvivid", **{"from": r(S[9] + 1.6)}, cam="{z: [2.0, 2.16], y: [1150, 1120]}",
     chars="{glow: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=["jesus pray start end", "jesus lean start end deg=-10"] + bob(["jesus", "boatc", "glow"], 10, 3, BC),
     fx=["rain start end", "waves start end y=1930 color=#1679a6 amp=20"])
# ---- 10. Peter wakes him: Master, carest thou not that we perish?
shot(id="wake", scene="storm_vivid", mood="stormvivid", cut="whip", **{"from": r(S[10] - .4)}, cam="{z: [1.55, 1.6], y: [1260, 1250]}",
     chars="{glow: [380, 2080, 0.8], jesus: [380, 2080, 1.4], peter: [740, 2090, 1.4, -1], boatc: [520, 2010, 1.5]}",
     do=[talk("peter", 10), "peter fear start end", "peter lean start end deg=8", "jesus pray start end", "jesus lean start end deg=-10"] + bob(["jesus", "peter", "boatc", "glow"], 12, 4, (520, 2010)),
     fx=["rain start end", "waves start end y=1960 color=#1679a6 amp=24"], sfx=f"[syn_impact {r(S[10])} -8]")
# ---- 11. narrator: he arose, rebuked the wind
shot(id="arise", scene="storm_vivid", mood="stormvivid", **{"from": r(S[11] - .3)}, cam=CU,
     chars="{glow: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=[f"jesus pray start {r(S[11] + .5)}", f"jesus lean start {r(S[11] + .5)} deg=-10", "jesus look start end y=-6"] + bob(["jesus", "boatc", "glow"], 10, 3, BC),
     fx=["rain start end", "waves start end y=1930 color=#1679a6 amp=22"])
shot(id="rebuke", scene="storm_vivid", mood="stormvivid", **{"from": r(S[11] + 2.0)}, cam=MID,
     chars="{glowbig: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=[f"jesus raise {r(S[11] + 2.2)} end arm=A", "jesus look start end y=-6"] + bob(["jesus", "boatc", "glowbig"], 8, 2, BC),
     fx=["rain start end", "waves start end y=1900 color=#1679a6 amp=20"], sfx=f"[syn_whoosh {r(S[11] + 2.1)} -10]")
# ---- 12. Jesus: Peace, be still.
shot(id="peace", scene="storm_vivid", mood="stormvivid", **{"from": r(S[12] - .3)}, cam="{z: [1.6, 1.5], y: [1220, 1230]}",
     chars="{glowbig: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=[talk("jesus", 12), f"jesus raise start {r(E[12] + .6)} arm=A", "jesus look start end y=-6"],
     fx=[f"rays {r(S[12])} end x=540 y=760", f"bloom {r(S[12])} {r(E[12] + .6)} x=540 y=640 r=420 a=0.55", f"motes {r(S[12])} end x=540 y=900 n=14 color=#fff3d0", f"rain start {r(E[12] + .2)}", "waves start end y=1900 color=#1679a6 amp=12"],
     sfx=f"[syn_bell_low {r(S[12] + .05)} -6, syn_cymbal {r(E[12] + .1)} -12]")
# ---- 13. narrator: the wind ceased ... a great calm (then a wordless calm)
shot(id="ceased", scene="galilee_bright", mood="glory", cut="flash", **{"from": r(E[12] + .5)}, cam=WIDE,
     chars="{glow: [470, 1600, 0.55], jesus: [470, 1600, 0.55], peter: [660, 1610, 0.55, -1], boat: [540, 1680, 0.85]}",
     do=bob(["boat", "jesus", "peter", "glow"], 6, 2, BW) + ["peter look start end x=-6"], fx=["ripples start end x=540 y=1720", f"motes start end x=540 y=1000 n=10 color=#fffbe0"],
     sfx=f"[amb_calm {r(E[12] + .3)} 0, syn_lap {r(E[12] + 1.5)} -4]")
shot(id="calm", scene="galilee_bright", mood="glory", **{"from": r(S[13] + 1.8)}, cam="{z: [1.0, 1.1], y: [1000, 1080]}",
     chars="{glow: [470, 1620, 0.55], jesus: [470, 1620, 0.55], peter: [660, 1630, 0.55, -1], boat: [540, 1700, 0.85]}",
     do=bob(["boat", "jesus", "peter", "glow"], 4, 1, (540, 1700)) + ["peter look start end x=-6"], fx=[f"motes start end x=540 y=900 n=12 color=#fffbe0", "ripples start end x=540 y=1740", f"sweep {r(S[13] + 2.0)} d=1.6 a=0.45"],
     sfx=f"[syn_sparkle {r(S[13] + 1.9)} -10, syn_lap {r(S[13] + 3.5)} -4]")
shot(id="calmrope", scene="galilee_bright", mood="glory", **{"from": r(E[13] + .9)}, cam="{z: [1.3, 1.34], y: [1020, 1015]}",
     chars="{rope: [600, 1460, 1.0]}", do=["rope float start end amp=3 roll=1"], fx=["ripples start end x=560 y=1700"],
     sfx=f"[syn_lap {r(E[13] + 1.2)} -4]")
# ---- 14. Jesus: Why are ye so fearful?
shot(id="ask", scene="galilee_bright", mood="glory", **{"from": r(S[14] - .45)}, cam=CU,
     chars="{glow: [540, 2080, 1.0], jesus: [540, 2080, 1.85], boatc: [480, 1990, 1.7]}",
     do=[talk("jesus", 14), "jesus look start end x=6", f"jesus welcome {r(S[14] + .3)} end"])
# ---- 15. narrator: they feared exceedingly
shot(id="awe", scene="galilee_bright", mood="glory", **{"from": r(S[15] - .3)}, cam=CU,
     chars="{peter: [540, 2080, 1.85, -1], boatc: [480, 1990, 1.7]}", do=["peter look start end x=-8 y=-3", "peter fear start end"])
shot(id="awewide", scene="galilee_bright", mood="glory", **{"from": r(S[15] + 2.2)}, cam="{z: [1.42, 1.48], y: [1220, 1210]}",
     chars="{glow: [400, 1840, 0.6], jesus: [400, 1840, 1.1], peter: [690, 1850, 1.1, -1], boatc: [520, 1900, 1.2]}",
     do=["peter look start end x=-8", "jesus look start end x=6", "jesus happy start end"])
# ---- 16. Peter whispers: What manner of man is this?
shot(id="payoff", scene="galilee_bright", mood="glory", **{"from": r(S[16] - .4)}, cam=CU,
     chars="{peter: [540, 2080, 1.85, -1], boatc: [480, 1990, 1.7]}", do=[talk("peter", 16), "peter fear start end", "peter look start end x=-6 y=-3"],
     sfx=f"[syn_bell {r(E[16] + .1)} -10]")
# ---- 17. narrator: he is in the boat with you
shot(id="hold", scene="galilee_bright", mood="glory", **{"from": r(S[17] - .5)}, cam="{z: [1.25, 1.32], y: [1180, 1170]}",
     chars="{glow: [450, 2000, .95], peter: [680, 2010, 1.3, -1], jesus: [450, 2000, 1.3]}",
     do=["jesus welcome start end", "jesus happy start end", "peter look start end x=-6", "peter happy start end"],
     fx=[f"motes start end x=540 y=1300 n=12 color=#fff3b0"], sfx=f"[amb_calm12 {r(S[17] - .5)} 0]")
shot(id="sunset", scene="galilee_sunset", mood="golden", **{"from": r(S[17] + 3.6)}, cam="{z: [1.0, 0.94], y: [1080, 1060]}",
     chars="{glowsm: [480, 1600, 1], boat: [540, 1660, 0.6]}", do=bob(["boat", "glowsm"], 4, 1, (540, 1660)),
     fx=["ripples start end x=540 y=1700", f"sweep {r(E[17] - 2.4)} d=1.8 a=0.4"], sfx=f"[syn_lap {r(S[17] + 5.0)} -5]")

open(P / "svg/storm.yaml", "w").write("\n".join(Y) + "\n")
print(f"wrote svg/storm.yaml: voice ends {r(end_voice)} s")
