#!/usr/bin/env python3
"""x41 "I Am Joseph": writes svg/joseph.yaml from work/lines.json (line start/end times).

  python3 work/make_yaml.py            # real voices (work/lines.json from dialogue.py)
  python3 work/make_yaml.py --fake     # estimated timings + silent vo + stand-in puppets, to build scenes before voices exist
"""
import json, pathlib, sys, wave, struct
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lines_final import L

P = pathlib.Path(__file__).resolve().parents[1]
FAKE = "--fake" in sys.argv
PUP = {"joseph": "joseph_egypt", "judah": "judah", "benj": "benjamin"}
if FAKE or not (P.parents[2] / "video-studio/brand/puppets/joseph_egypt").exists():
    PUP = {"joseph": "simon", "judah": "peter", "benj": "daniel"}      # stand-ins until the new puppets exist

# pause after each line (s): the wordless beats live here
PAUSE = {"j_hook": 1.4, "n1": .5, "n2": .3, "n3": .6, "n4": .6, "n5": .5, "n6": .7, "u1": .8, "n7": .6, "j_out": .5,
         "n8": .6, "j_near": 2.4, "j_grief": 3.7, "n9": .6, "j_fear": .5, "j_good": .9, "n10": 0.0}
CARD = 4.5


def fake_lines():
    t, out, words = 0.15, [], []
    for k, (who, i, text, ref) in enumerate(L):
        d = len(text) / (13.5 if who == "narr" else 11.5)
        out.append({"k": k, "id": i, "who": who, "s": round(t, 2), "e": round(t + d, 2), "text": text})
        ws = text.split()
        for j, w in enumerate(ws):
            words.append({"w": w, "s": round(t + d * j / len(ws), 2), "e": round(t + d * (j + 1) / len(ws), 2), "p": .9, "who": who})
        t += d + PAUSE[i]
    dur = round(t + CARD, 2)
    (P / "work").mkdir(exist_ok=True)
    json.dump(out, open(P / "work/lines_fake.json", "w"), indent=1)
    json.dump({"source": "fake", "duration": dur, "words": words}, open(P / "work/vo_tx_fake.json", "w"), indent=1)
    (P / "assets").mkdir(exist_ok=True)
    with wave.open(str(P / "assets/vo_fake.wav"), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
        w.writeframes(struct.pack("<h", 0) * int(24000 * dur))
    return out, dur


if FAKE:
    lines, DUR = fake_lines()
    VO, TX = "../assets/vo_fake.wav", "../work/vo_tx_fake.json"
else:
    lines = json.load(open(P / "work/lines.json"))
    for ln, (who, i, text, ref) in zip(lines, L):
        ln["id"] = i
    DUR = round(lines[-1]["e"] + CARD, 2)
    VO, TX = "../assets/vo.wav", "../work/vo_tx.json"
S = {ln["id"]: ln["s"] for ln in lines}
E = {ln["id"]: ln["e"] for ln in lines}
r2 = lambda v: round(v, 2)
print("duration", DUR)

shots, callouts = [], []
def shot(**k): shots.append(k)
def co(**k): callouts.append(k)

BRO = {"b1": "gideon", "b2": "shepherd", "b3": "thomas", "b4": "elijah"}
cast = {"joseph": {"puppet": PUP["joseph"]}, "judah": {"puppet": PUP["judah"]}, "benj": {"puppet": PUP["benj"]},
        **{k: {"puppet": v} for k, v in BRO.items()},
        "coat": {"prop": "x41_coat"}, "torn": {"prop": "x41_coat_torn"}, "torn2": {"prop": "x41_coat_torn"},
        "coins": {"prop": "x41_coins"}, "sacks": {"prop": "x41_sacks"}, "sacks2": {"prop": "x41_sacks"},
        "glow": {"prop": "x41_glow"}, "glow2": {"prop": "x41_glow", "r": 600}}

# a group of brothers on the hall floor, facing Joseph (who stands right, flipped to face left)
def brothers(x0=250, y=1680, s=.68, front=True):
    g = {"b1": [x0, y - 70, s * .9], "b2": [x0 + 160, y - 80, s * .88], "b3": [x0 + 310, y - 70, s * .9], "b4": [x0 + 430, y - 80, s * .88]}
    if front:
        g.update({"sacks": [x0 - 80, y + 40, .55], "judah": [x0 + 80, y, s], "benj": [x0 + 260, y + 10, s * .95]})
    return g

MOTES = lambda col="#fff1b0": [f"motes start end x=-220 y=1100 n=8 color={col}", f"motes start end x=1300 y=1100 n=8 color={col}"]

# 1 HOOK: Joseph close, voice at 0.0
shot(id="hook", scene="x41_hall_cu", mood="golden", cam={"z": [1.55, 1.75], "y": [1240, 1215]},
     chars={"joseph": [540, 2080, 1.85], "glow": [540, 2080, 1.3]},
     do=[f"joseph talk {S['j_hook']} {E['j_hook']}", "joseph look start end x=-6 y=2"],
     fx=MOTES(), sfx=["syn_impact 0.0 -8", "x24_hush 0.0 -20"])
co(fx="fade", text="GENESIS 45:3", **{"from": S["j_hook"] + .1, "to": E["j_hook"] + .3}, y=240, size=40, color="#ffffff")
# 2 the brothers, stunned (whip), title
t2 = r2(E["j_hook"] + .25)
shot(id="stunned", scene="x41_hall", mood="midday", cut="whip", xf=0.35, **{"from": t2},
     cam={"z": [1.1, 1.24], "x": [520, 560], "y": [1260, 1290]}, dof={"rack": [1.0, 0.55], "at": [r2(t2 + 1.4), r2(t2 + 2.4)]},
     chars={**brothers(), "joseph": [840, 1665, .8, -1]},
     do=["judah fear start end", "benj fear start end", "b1 lean start end deg=-5", "b3 lean start end deg=-5", "joseph sad start end"],
     fx=MOTES(), sfx=[f"syn_swish {r2(t2 - .25)} -12", f"syn_taiko {r2(t2 + .9)} -8"])
co(fx="grow", text="I AM JOSEPH", **{"from": r2(t2 + .5), "to": r2(S["n1"] + 2.2)}, y=520, size=96, color="gold")
# 3 the coat of many colours (memory, dip)
shot(id="coat", scene="x41_canaan", mood="golden", cut="dip", xf=0.4, **{"from": r2(S["n2"] - .2)},
     cam={"z": [1.0, 1.35], "y": [1250, 1330]}, chars={"coat": [540, 1760, .85]},
     do=["coat float start end amp=6 roll=2"], fx=["wind start end s=1.0"] + MOTES(),
     sfx=[f"syn_swish {r2(S['n2'] - .4)} -14", f"x24_birds {r2(S['n2'] - .2)} -20", f"syn_sparkle {r2(S['n2'] + 1.6)} -16"])
co(fx="rise", text="A COAT OF MANY COLOURS", **{"from": r2(S["n2"] + 1.2), "to": r2(S["n2"] + 3.6)}, y=500, size=58, color="#ffffff")
# 4 torn, the pit, the silver
tp = r2(S["n2"] + (E["n2"] - S["n2"]) * .62)     # "His brothers tore it off him"
shot(id="pit", scene="x41_pit", mood="midday", cut="flash", xf=0.35, **{"from": tp},
     cam={"z": [1.0, 1.9], "x": [540, 540], "y": [1300, 1560]},
     chars={"torn": [320, 1480, .34], "coins": [800, 1470, .62]},
     do=["torn float start end amp=3 roll=1"], fx=["dust start end x=540 y=1500"],
     sfx=[f"syn_hit {tp} -10", f"thud {r2(S['n3'] + .6)} -10", f"syn_bell_low {r2(E['n3'] - .9)} -14"])
co(fx="stamp", text="20 PIECES OF SILVER", **{"from": r2(E["n3"] - 1.4), "to": r2(E["n3"] + .5)}, y=520, size=60, color="#e6eef8")
# 5 the torn coat goes home
shot(id="blood", scene="x41_canaan", mood="dusk", cut="dip", xf=0.4, **{"from": r2(S["n4"] - .2)},
     cam={"z": [1.25, 1.6], "y": [1380, 1440]}, chars={"torn2": [540, 1770, .85]},
     fx=["wind start end s=.6"], sfx=[f"syn_drone {r2(S['n4'] - .2)} -16"])
# 6 Egypt: slave, prisoner, ruler
n5 = S["n5"]; d5 = E["n5"] - n5
shot(id="egypt", scene="x41_nile", mood="midday", cut="dip", xf=0.4, **{"from": r2(n5 - .25)},
     cam={"z": [1.0, 1.3], "x": [460, 620], "y": [1200, 1260]}, chars={"joseph": [780, 1700, .78, -1], "glow2": [780, 1700, .9]},
     fx=MOTES(), sfx=[f"syn_swish {r2(n5 - .4)} -14", f"syn_hit {r2(n5 + d5 * .16)} -12", f"syn_hit {r2(n5 + d5 * .3)} -12",
                      f"syn_riser {r2(n5 + d5 * .4)} -14", f"syn_sparkle {r2(n5 + d5 * .62)} -12"])
co(fx="stamp", text="SLAVE", **{"from": r2(n5 + d5 * .14), "to": r2(n5 + d5 * .3)}, y=420, size=84, color="#ffffff")
co(fx="stamp", text="PRISONER", **{"from": r2(n5 + d5 * .3), "to": r2(n5 + d5 * .46)}, y=560, size=84, color="#ffffff")
co(fx="grow", text="RULER OF EGYPT", **{"from": r2(n5 + d5 * .5), "to": r2(E["n5"] + .3)}, y=500, size=76, color="gold")
# 7 the brothers bow
shot(id="bow", scene="x41_hall", mood="midday", cut="push", xf=0.5, **{"from": r2(S["n6"] - .2)},
     cam={"z": [1.1, 1.24], "x": [580, 540], "y": [1250, 1280]},
     chars={**brothers(), "joseph": [840, 1665, .8, -1]},
     do=["judah lean start end deg=14", "benj lean start end deg=10", "b1 lean start end deg=12", "b2 lean start end deg=12",
         "b3 lean start end deg=12", "b4 lean start end deg=12"],
     fx=MOTES(), sfx=[f"x24_desert {r2(S['n6'] - .2)} -24", f"syn_toll {r2(S['n6'] + 1.4)} -16"])
co(fx="fade", text="GENESIS 42:6-8", **{"from": S["n6"], "to": r2(E["n6"] + .3)}, y=240, size=40, color="#ffffff")
# 8 Judah's plea (close)
shot(id="judah", scene="x41_hall_cu", mood="midday", cut="push", xf=0.45, **{"from": r2(S["u1"] - .25)},
     cam={"z": [1.5, 1.75], "x": [520, 540], "y": [1250, 1220]}, chars={"judah": [540, 2080, 1.85]},
     do=[f"judah talk {S['u1']} {E['u1']}", "judah look start end x=6 y=-2"], fx=MOTES(),
     sfx=[f"syn_heartbeat {r2(S['u1'] + .2)} -16"])
co(fx="fade", text="GENESIS 44:33-34", **{"from": S["u1"], "to": r2(E["u1"] + .3)}, y=240, size=40, color="#ffffff")
# 9 Joseph breaks (close; hard cut between two close-ups)
shot(id="breaks", scene="x41_hall_cu", mood="golden", cut="hard", **{"from": r2(S["n7"] - .1)},
     cam={"z": [1.5, 1.9], "y": [1250, 1200]}, chars={"joseph": [540, 2080, 1.85], "glow": [540, 2080, 1.3]},
     do=[f"joseph sad {r2(S['n7'] + 2.6)} end", "joseph look start end x=-5 y=3"], fx=MOTES(),
     sfx=[f"syn_drone {r2(S['n7'])} -18"])
co(fx="grow", text="BENJAMIN", **{"from": r2(S["n7"] + (E["n7"] - S["n7"]) * .55), "to": r2(E["n7"] - .4)}, y=500, size=80, color="gold")
# 10 "Cause every man to go out" + he weeps aloud (one shot)
shot(id="out", scene="x41_hall", mood="golden", cut="dip", xf=0.35, **{"from": r2(S["j_out"] - .3)},
     cam={"z": [1.12, 1.3], "x": [560, 620], "y": [1250, 1300]}, chars={**brothers(), "joseph": [840, 1665, .8, -1]},
     do=[f"joseph talk {S['j_out']} {E['j_out']}", f"joseph sad {r2(E['j_out'] + .3)} end", "judah fear start end", "benj fear start end"],
     fx=MOTES(), sfx=[f"syn_impact {r2(S['j_out'] - .1)} -10", f"syn_swish {r2(E['j_out'] + .1)} -16"])
co(fx="fade", text="GENESIS 45:1-2", **{"from": S["j_out"], "to": r2(E["n8"] + .3)}, y=240, size=40, color="#ffffff")
# 11 the reveal + the brothers flinch (rack focus from Joseph to them)
shot(id="reveal", scene="x41_hall", mood="golden", cut="dip", xf=0.35, **{"from": r2(S["j_near"] - .3)},
     cam={"z": [1.3, 1.25], "x": [660, 545], "y": [1280, 1290]},
     dof={"rack": [1.0, 0.7], "at": [r2(E["j_near"] + .2), r2(E["j_near"] + 1.2)]},
     chars={**brothers(), "joseph": [840, 1665, .8, -1], "glow": [840, 1665, .75]},
     do=[f"joseph talk {S['j_near']} {E['j_near']}", f"judah fear {r2(E['j_near'] - 1.0)} end", f"benj fear {r2(E['j_near'] - 1.0)} end",
         f"b1 lean {r2(E['j_near'] + .1)} end deg=-9", f"b2 lean {r2(E['j_near'] + .2)} end deg=-9", f"b3 lean {r2(E['j_near'] + .1)} end deg=-9",
         f"b4 lean {r2(E['j_near'] + .3)} end deg=-9", f"judah lean {r2(E['j_near'] + .1)} end deg=-8"],
     fx=MOTES(), sfx=[f"syn_heartbeat {r2(E['j_near'] + .1)} -10", f"syn_taiko {r2(E['j_near'] + .05)} -8"])
co(fx="fade", text="GENESIS 45:4", **{"from": S["j_near"], "to": r2(E["j_near"] + .3)}, y=240, size=40, color="#ffffff")
co(fx="slam", text="WHOM YE SOLD", **{"from": r2(E["j_near"] - 1.3), "to": r2(E["j_near"] + 1.6)}, y=520, size=78, color="#ffffff")
# 12 mercy + the embrace with Benjamin (warm hall, one shot)
jg, eg = S["j_grief"], E["j_grief"]
shot(id="embrace", scene="x41_hall_warm", mood="golden", cut="flash", xf=0.5, **{"from": r2(jg - .3)},
     cam={"z": [1.2, 1.6], "x": [640, 600], "y": [1260, 1360]},
     chars={"benj": [470, 1650, .8], "joseph": [840, 1650, .82, -1], "glow2": [660, 1650, .9]},
     do=[f"joseph talk {jg} {eg}", f"joseph walk {r2(eg + .3)} {r2(eg + 1.5)} style=tired", f"joseph move {r2(eg + .3)} {r2(eg + 1.5)} x=610",
         f"joseph lean {r2(eg + 1.4)} end deg=-10", f"benj lean {r2(eg + 1.5)} end deg=8",
         f"joseph sad {r2(eg + 1.6)} end", f"benj sad {r2(eg + 1.6)} end", "benj fear start {0}".format(r2(eg - .5))],
     fx=MOTES("#fff6d0") + [f"sparkle {r2(eg + 1.6)} end target=joseph"],
     sfx=[f"syn_sparkle {r2(jg - .2)} -14", f"x24_steps {r2(eg + .3)} -14", f"x24_shimmer {r2(eg + 1.5)} -10"])
co(fx="fade", text="GENESIS 45:5", **{"from": jg, "to": r2(eg + .3)}, y=240, size=40, color="#ffffff")
co(fx="fade", text="GENESIS 45:14", **{"from": r2(eg + 1.5), "to": r2(S["n9"] - .4)}, y=240, size=40, color="#ffffff")
co(fx="grow", text="TO PRESERVE LIFE", **{"from": r2(eg - 2.0), "to": r2(eg + .6)}, y=500, size=68, color="gold")
# 13 years later: the brothers afraid again
shot(id="later", scene="x41_hall", mood="dusk", cut="dip", xf=0.45, **{"from": r2(S["n9"] - .3)},
     cam={"z": [1.1, 1.24], "x": [460, 500], "y": [1260, 1290]}, chars=brothers(),
     do=["judah fear start end", "benj fear start end", "b1 lean start end deg=10", "b2 lean start end deg=10", "b3 lean start end deg=10", "b4 lean start end deg=10"],
     fx=MOTES("#ffd8a0"), sfx=[f"syn_toll {r2(S['n9'] + .2)} -14", f"syn_heartbeat {r2(S['n9'] + 2.5)} -14"])
co(fx="type", text="YEARS LATER", **{"from": r2(S["n9"]), "to": r2(S["n9"] + 2.2)}, y=480, size=60, color="#ffffff")
co(fx="fade", text="GENESIS 50:15", **{"from": r2(S["n9"] + 2.4), "to": r2(E["n9"] + .3)}, y=240, size=40, color="#ffffff")
# 14 "Fear not ... God meant it unto good" (warm close)
shot(id="good", scene="x41_hall_cu_warm", mood="golden", cut="push", xf=0.45, **{"from": r2(S["j_fear"] - .3)},
     cam={"z": [1.45, 1.8], "y": [1250, 1200]}, chars={"joseph": [540, 2080, 1.85], "glow": [540, 2080, 1.3]},
     do=[f"joseph talk {S['j_fear']} {E['j_fear']}", f"joseph talk {S['j_good']} {E['j_good']}", "joseph look start end x=-4 y=0",
         f"joseph happy {r2(E['j_good'] + .25)} end"],
     fx=MOTES("#fff6d0") + [f"rays {S['j_good']} end"], sfx=[f"x24_shimmer {r2(S['j_good'] - .1)} -12"])
co(fx="fade", text="GENESIS 50:19", **{"from": S["j_fear"], "to": r2(E["j_fear"] + .2)}, y=240, size=40, color="#ffffff")
co(fx="fade", text="GENESIS 50:20", **{"from": S["j_good"], "to": r2(E["j_good"] + .4)}, y=240, size=40, color="gold")
# 15 the two coats: torn coat, then the royal robe (dissolve between shots that share no subject)
n10, e10 = S["n10"], E["n10"]
mid10 = r2(n10 + (e10 - n10) * .5)
shot(id="torncoat", scene="x41_canaan", mood="golden", cut="dip", xf=0.35, **{"from": r2(n10 - .3)},
     cam={"z": [1.2, 1.45], "y": [1380, 1420]}, chars={"torn2": [540, 1770, .85]}, fx=["wind start end s=.6"],
     sfx=[f"syn_swish {r2(n10 - .4)} -16"])
co(fx="rise", text="THE TORN COAT", **{"from": r2(n10 + .2), "to": r2(mid10 - .35)}, y=480, size=64, color="#ffffff")
shot(id="robe", scene="x41_hall_warm", mood="glory", **{"from": mid10},
     cam={"z": [1.05, 1.3], "x": [600, 560], "y": [1200, 1260]},
     chars={**brothers(front=False), "benj": [430, 1660, .62], "judah": [250, 1660, .64], "joseph": [760, 1650, .8, -1], "glow2": [760, 1650, 1.0]},
     do=["joseph happy start end", "benj happy start end", "judah happy start end"],
     fx=MOTES("#fff6d0") + ["rays start end", "sparkle start end target=joseph"], sfx=[f"syn_bell {r2(mid10 + .3)} -12", f"syn_riser {r2(e10 - 1.2)} -16"])
co(fx="grow", text="THE ROYAL ROBE", **{"from": r2(mid10 + .3), "to": r2(e10 + .2)}, y=480, size=64, color="gold")
# 16 verse card
vc = r2(e10 + .4)
shot(id="verse", scene="x41_verse", mood="golden", cut="dip", xf=0.4, **{"from": vc}, cam={"z": [1.0, 1.12], "y": [1000, 980]},
     fx=["motes start end x=540 y=1300 n=12 color=#fff1c8", "rays start end"], sfx=[f"syn_cymbal {r2(vc - .2)} -14", f"syn_bell {r2(vc + .3)} -12"])
co(fx="fade", text="But as for you, ye thought evil against me; but God meant it unto good, to bring to pass, as it is this day, to save much people alive.",
   label="GENESIS 50:20 · KJV", label_color="gold", wrap=True, **{"from": r2(vc + .25), "to": r2(DUR - .2)}, y=640, size=58, color="#ffffff")

story = {
    "motion_preset": "cinematic",
    "title": "I Am Joseph (Genesis 45)",
    "out": "build",
    "narration": {"file": VO, "transcript": TX, "from": 0, "to": DUR},
    "caption_style": "story", "caption_words": 8, "grain": False, "twos": False,
    "gold_speakers": ["joseph"],
    "emph": ["Joseph", "coat", "pit", "silver", "Egypt", "Benjamin", "brother", "God", "good", "robe"],
    "music": ({"file": "../assets/gen/music_a.mp3", "volume": 0.6, "cap": 0.6, "duck_ratio": 4, "gain_db": -10}
              if (P / "assets/gen/music_a.mp3").exists() and not FAKE else
              {"volume": .45, "cap": .45, "duck_ratio": 4, "gain_db": 2,
               "synth": ["0 tears 0.8", f"{r2(S['n2'] - .3)} dream 0.7", f"{r2(S['n2'] + 4)} dread 0.7", f"{r2(S['n5'])} rise 0.8",
                         f"{r2(S['n6'])} tense 0.7", f"{r2(S['n7'])} tears 0.8", f"{r2(S['j_near'])} dread 0.7", f"{r2(S['j_grief'])} promise 0.85",
                         f"{r2(S['n9'])} sad 0.7", f"{r2(S['j_good'])} glory 0.9", f"{r2(vc)} end 0.8"]}),
    "transition": {"type": "dissolve", "d": 0.6},
    "motion": {"leaks": 0.3},
    "tail": 0.3,
    "meta": {"outcome": "Joseph reveals himself to the brothers who sold him, weeps on Benjamin, and forgives them: God meant it unto good",
             "setting": "Joseph's palace hall in Egypt, gold and lapis under a bright sky; memories of the green hills of Canaan, the pit and the Nile",
             "hook": "I am Joseph; doth my father yet live?"},
    "log": {"scripture": "KJV word for word, checked with tools/verse.py. Joseph: Gen 45:3, 45:1b, 45:4 (two clauses, narration between them omitted), 45:5, 50:19, 50:20 (clause 'ye thought evil against me; but God meant it unto good'). Judah: 44:33-34 (from 'let thy servant'). Narrator paraphrases 37:3, 37:23-24, 37:28, 37:31-33, 39-41, 41:42, 42:6-8, 44:33, 45:2, 50:15. Verse card: Gen 50:20 in full.",
            "metaphor": "the torn coat vs the royal robe", "cta": "share line in caption: Send this to someone you need to forgive."},
    "cast": cast, "callouts": callouts, "shots": shots,
}
for s in shots:
    s.setdefault("from", 0)
import yaml
(P / "svg").mkdir(exist_ok=True)
out = P / "svg/joseph.yaml"
yaml.safe_dump(story, open(out, "w"), sort_keys=False, allow_unicode=True, width=200)
print("wrote", out, len(shots), "shots", len(callouts), "callouts")
