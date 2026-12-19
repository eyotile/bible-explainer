"""x29 v3 story file: smooth dissolves, motion graphics, story-matched score, no clipped titles.
Run: python3 work/make_yaml_v3.py  (writes svg/psalm51.yaml from work/lines.json)."""
import json, pathlib, yaml
P = pathlib.Path(__file__).resolve().parents[1]
L = json.load(open(P / "work/lines.json"))
# close-ups sit off the throne's centre line so its gold back never frames a head like a halo
def cu(x, z=(2.0, 2.08)): return {"z": list(z), "x": [x, x], "y": [1160, 1150]}
DR, NL = 700, 380           # David right of the throne, Nathan left: over-the-shoulder dialogue geometry
S = [  # id, scene, from, cam, chars, do, fx, sfx, hard
 ("hook", "palace", 0, cu(DR), {"david": [DR, 2080, 1.85]}, ["david happy 0.3 2.4", "david look 0 2.4 x=-4 y=-3"], ["motes 0 2.4 x=540 y=900 n=10 color=#fff3b0"], ["syn_bell 0.35 -12"], 1),
 ("royal_wide", "jerusalem", 2.4, {"z": [1.12, 1.2], "x": [540, 560], "y": [1330, 1300]}, {"david": [300, 1960, 1.15]}, ["david happy 2.4 4.8", "david look 2.4 4.8 x=4"], ["motes 2.4 4.8 x=540 y=900 n=12 color=#fff3b0"], ["syn_whoosh 2.35 -16"], 0),
 ("roof_walk", "jerusalem", 4.8, {"z": [1.2, 1.24], "x": [540, 600], "y": [1300, 1290]}, {"david": [300, 1960, 1.15]}, ["david walk 4.9 7.9", "david move 4.9 7.9 x=640 e=io"], ["motes 4.8 8.2 x=540 y=1000 n=10 color=#ffe7a0"], [], 0),
 ("roof_look", "jerusalem", 8.2, {"z": [1.9, 2.05], "x": [540, 520], "y": [1170, 1150]}, {"david": [540, 2080, 1.85]}, ["david look 8.4 13.8 x=12 y=1"], [], [], 0),
 ("took", "jerusalem", 13.8, {"z": [1.55, 1.8], "x": [540, 540], "y": [1250, 1200]}, {"david": [540, 2040, 1.6]}, ["david look 13.8 16.2 x=-6 y=7", "david sad 15.2 16.2"], [], ["syn_heartbeat 14.6 -14"], 0),
 ("front", "valley", 16.2, {"z": [1.0, 1.14], "x": [540, 560], "y": [1300, 1270]}, {}, [], ["dust 16.5 x=760 y=1720", "dust 17.4 x=300 y=1760"], ["syn_whoosh 16.15 -16", "syn_taiko 16.45 -10", "syn_swish 18.1 -14", "syn_toll 21.0 -12"], 0),
 ("hidden", "palace", 21.3, cu(DR), {"david": [DR, 2080, 1.85]}, ["david look 21.3 23.3 x=-9 y=3", "david look 23.3 25.0 x=9 y=3", "david sad 21.6 22.8"], [], ["syn_impact 22.05 -14"], 0),
 ("god_knew", "glory", 25.0, {"z": [1.0, 1.1], "x": [540, 540], "y": [1280, 1250]}, {}, [], ["rays 25.0 27.0 x=540 y=700", "burst 25.7 x=540 y=760", "motes 25.0 27.0 x=540 y=900 n=16 color=#fff3b0"], ["syn_bell 25.7 -9", "syn_sparkle 25.75 -12"], 1),
 ("nathan_comes", "jerusalem", 27.0, {"z": [1.1, 1.22], "x": [440, 560], "y": [1320, 1290]}, {"nathan": [200, 1960, 1.2]}, ["nathan walk 27.1 30.2", "nathan move 27.1 30.2 x=600 e=io"], [], ["syn_whoosh 26.95 -16"], 0),
 ("two_shot", "palace", 30.6, {"z": [1.15, 1.24], "x": [540, 540], "y": [1320, 1300]}, {"nathan": [300, 1980, 1.2], "david": [790, 1980, 1.2]}, ["david look 30.6 33.1 x=-9", "nathan look 30.6 33.1 x=7", "nathan nod 31.0 31.8"], [], [], 0),
 ("nathan_tells", "palace", 33.1, cu(NL), {"nathan": [NL, 2080, 1.85]}, ["nathan look 33.1 39.6 x=5 y=2", "nathan nod 36.4 37.2"], [], [], 0),
 ("rich", "meadow", 39.6, {"z": [1.05, 1.14], "x": [540, 540], "y": [1300, 1280]},
  {"s1": [220, 1520, .62], "s2": [430, 1560, .7], "s3": [660, 1520, .62], "s4": [860, 1570, .7], "s5": [330, 1640, .78], "s6": [760, 1650, .78]},
  [], ["motes 39.6 42.6 x=540 y=900 n=8 color=#fff3b0"], ["syn_whoosh 39.55 -16", "syn_sparkle 40.84 -16"], 0),
 ("poor", "meadow", 42.6, {"z": [1.45, 1.56], "x": [540, 540], "y": [1250, 1225]}, {"shepherd": [540, 2000, 1.35]}, ["shepherd happy 42.6 47.6", "shepherd look 42.6 47.6 x=4"], ["motes 42.6 47.6 x=540 y=1000 n=8 color=#fff3b0"], [], 0),
 ("taken", "meadow", 47.6, {"z": [1.2, 1.32], "x": [540, 600], "y": [1280, 1260]}, {"lamb": [460, 1980, 1.0]}, ["lamb look 47.6 49.6 x=6", "lamb look 49.7 51.8 x=-8 y=4"], [], ["syn_impact 49.74 -12", "syn_swish 49.8 -16"], 0),
 ("david_angry", "palace", 51.8, cu(DR, (1.95, 2.12)), {"david": [DR, 2080, 1.85]}, ["david shout 52.05 56.9", "david look 51.8 57.3 x=-5 y=-4"], ["shake 52.5 a=8", "shake 56.4 a=10"], ["syn_impact 56.4 -10"], 0),
 ("lean_in", "palace", 57.3, {"z": [1.15, 1.45], "x": [540, 540], "y": [1320, 1240]}, {"nathan": [300, 1980, 1.2], "david": [790, 1980, 1.2]}, ["nathan look 57.3 60.1 x=9", "david look 57.3 60.1 x=-7"], [], ["syn_riser 58.0 -12"], 0),
 ("thou_art", "palace", 60.1, cu(NL, (2.1, 2.28)), {"nathan": [NL, 2080, 1.85]}, ["nathan look 60.1 62.6 x=6 y=2"], ["shake 60.35 a=9", "burst 60.3 x=540 y=420"], ["syn_impact 60.3 -6"], 1),
 ("caught", "palace", 62.6, cu(DR), {"david": [DR, 2080, 1.85]}, ["david sad 62.6 65.6", "david look 62.6 65.6 y=9"], [], ["syn_heartbeat 62.8 -12"], 0),
 ("kneel", "palace", 65.6, {"z": [1.3, 1.42], "x": [540, 540], "y": [1320, 1300]}, {"kneel": [540, 1960, 1.2]}, ["kneel sad 65.6 69", "kneel look 65.6 69 y=8"], [], ["syn_bell_low 65.9 -12"], 0),
 ("sinned", "palace", 69.0, {"z": [1.9, 2.0], "x": [540, 540], "y": [1300, 1290]}, {"kneel": [540, 1960, 1.6]}, ["kneel sad 69 72.7", "kneel look 69 72.7 y=7"], [], [], 0),
 ("grace", "glory", 72.7, cu(540), {"nathan": [540, 2080, 1.85]}, ["nathan happy 72.9 78.8", "nathan look 72.7 78.8 y=4"], ["rays 72.7 78.8 x=540 y=600", "motes 72.7 78.8 x=540 y=900 n=14 color=#fff3b0", "burst 76.95 x=540 y=420"], ["syn_sparkle 72.8 -12", "syn_bell 76.95 -10"], 0),
 ("song", "glory", 78.8, {"z": [1.2, 1.32], "x": [540, 540], "y": [1320, 1290]}, {"kneel": [540, 1960, 1.2]}, ["kneel look 78.8 84.8 y=-6", "kneel happy 81 84.8"], ["rays 78.8 84.8 x=540 y=600", "sparkle 83.2 x=540 y=420"], ["syn_whoosh 78.75 -16", "syn_bell 83.15 -10"], 0),
 ("mercy", "glory", 84.8, {"z": [1.9, 2.0], "x": [540, 540], "y": [1300, 1290]}, {"kneel": [540, 1960, 1.6]}, ["kneel look 84.8 90.6 y=-8"], ["motes 84.8 90.6 x=540 y=1000 n=10 color=#fff3b0"], [], 0),
 ("clean", "glory", 90.6, {"z": [1.35, 1.7], "x": [540, 540], "y": [1330, 1260]}, {"kneel": [540, 1960, 1.3]}, ["kneel look 90.6 97.4 y=-9", "kneel happy 94 97.4"], ["rays 90.6 97.4 x=540 y=600", "motes 90.6 97.4 x=540 y=900 n=12 color=#fff3b0"], ["syn_sparkle 92.1 -14"], 0),
 ("bring", "glory", 97.4, {"z": [1.25, 1.12], "x": [540, 540], "y": [1320, 1280]}, {"david": [520, 1980, 1.3], "crown": [790, 1985, 1.5]}, ["david happy 97.4 106", "david look 97.4 106 y=-3"], ["rays 97.4 106 x=540 y=600", "motes 97.4 106 x=540 y=900 n=14 color=#fff3b0", "sparkle 100.8 x=540 y=420"], ["syn_sparkle 100.8 -10"], 0),
]
WHO = {"david": ("david", "kneel"), "nathan": ("nathan",)}
shots, bounds = [], []
for i, (sid, scene, t0, cam, chars, do, fx, sfx, hard) in enumerate(S):
    t1 = S[i + 1][2] if i + 1 < len(S) else 999
    bounds.append((t0, t1))
    do = list(do)
    for l in L:
        for key in WHO.get(l["who"], ()):
            if key in chars and l["s"] < t1 and l["e"] > t0:
                do.append(f"{key} talk {max(l['s'], t0):.2f} {min(l['e'], t1):.2f}")
    s = {"id": sid, "scene": scene, "from": t0, "cam": cam, "chars": chars}
    if hard: s["cut"] = "hard"
    if do: s["do"] = do
    if fx: s["fx"] = fx
    if sfx: s["sfx"] = sfx
    if i == 0: del s["from"]
    shots.append(s)

C = [
 {"fx": "fade", "text": "2 SAMUEL 11–12 · PSALM 51", "from": 0.2, "to": 4.3, "y": 230, "size": 36, "color": "gold"},
 {"fx": "grow", "text": "HE HAD EVERYTHING", "from": 0.35, "to": 4.3, "y": 330, "size": 54, "color": "cream"},
 {"fx": "icons", "from": 1.6, "items": [["crown", "THRONE", 1.67], ["sword", "ARMY", 2.67], ["heart", "GOD'S FAVOUR", 3.75]], "to": 4.3, "y": 600},
 {"fx": "type", "text": "ONE EVENING…", "from": 5.0, "to": 7.8, "y": 400, "size": 66, "color": "cream"},
 {"fx": "fade", "text": "ANOTHER MAN'S WIFE", "from": 11.45, "to": 13.35, "y": 400, "size": 58, "color": "red"},
 {"fx": "grey", "from": 14.1, "to": 15.9},
 {"fx": "map", "from": 18.1, "to": 20.9, "a": "PALACE", "b": "FRONT LINE"},
 {"fx": "stamp", "text": "HIDDEN", "from": 22.0, "to": 24.5, "y": 400, "size": 96, "color": "red"},
 {"fx": "grow", "text": "BUT GOD KNEW", "from": 25.5, "to": 26.6, "y": 420, "size": 78, "color": "gold"},
 {"fx": "fade", "text": "NATHAN", "label": "the prophet", "from": 28.6, "to": 30.2, "y": 360, "size": 88, "color": "gold"},
 {"fx": "fade", "text": "RICH MAN", "label": "huge flocks", "from": 39.8, "to": 42.2, "y": 330, "size": 84, "color": "gold"},
 {"fx": "fade", "text": "POOR MAN", "label": "one little lamb", "from": 42.8, "to": 45.4, "y": 330, "size": 84, "color": "gold"},
 {"fx": "icons", "from": 45.9, "items": [["heart", "LIKE A DAUGHTER", 45.98]], "to": 47.2, "y": 520},
 {"fx": "stamp", "text": "TAKEN", "from": 49.8, "to": 51.4, "y": 400, "size": 100, "color": "red"},
 {"fx": "fade", "text": "2 SAMUEL 12:7", "from": 60.2, "to": 62.2, "y": 230, "size": 38, "color": "gold"},
 {"fx": "grow", "text": "THOU ART", "from": 60.3, "to": 62.2, "y": 380, "size": 92, "color": "red"},
 {"fx": "grow", "text": "THE MAN", "from": 61.23, "to": 62.2, "y": 490, "size": 92, "color": "red"},
 {"fx": "fade", "text": "NO MORE HIDING", "from": 65.9, "to": 68.6, "y": 400, "size": 70, "color": "cream"},
 {"fx": "grow", "text": "FORGIVEN", "from": 76.95, "to": 78.4, "y": 420, "size": 96, "color": "gold"},
 {"fx": "grow", "text": "PSALM 51", "from": 83.15, "to": 84.4, "y": 420, "size": 96, "color": "gold"},
 {"fx": "fade", "text": "PSALM 51:1", "from": 85.0, "to": 90.2, "y": 250, "size": 40, "color": "gold"},
 {"fx": "words", "text": "Have mercy upon me, O God, according to thy lovingkindness", "from": 84.99, "to": 90.2, "y": 520, "color": "#ffffff"},
 {"fx": "fade", "text": "PSALM 51:10", "from": 90.8, "to": 97.0, "y": 250, "size": 40, "color": "gold"},
 {"fx": "words", "text": "Create in me a clean heart, O God; and renew a right spirit within me", "from": 90.79, "to": 97.0, "y": 520, "color": "#ffffff"},
 {"fx": "grow", "text": "BRING IT TO HIM", "from": 100.2, "to": 101.4, "y": 420, "size": 62, "color": "gold"},
]
# guard 1: no title may leave the frame at its biggest moment (Montserrat 900 caps ~0.7 em per char)
PEAK = {"slam": 2.4, "stamp": 1.8, "grow": 1.2, "fade": 1.0, "type": 1.0}
for c in C:
    if c["fx"] in PEAK:
        w = len(c["text"]) * 0.85 * c.get("size", 80) * PEAK[c["fx"]]   # 0.85 em: Montserrat 900 caps + stroke, measured
        assert w <= 980, f"title would be clipped: {c['text']} ({w:.0f}px)"
# guard 2: a title (it fades 0.3 s after `to`) must be gone before its shot ends
for c in C:
    if "text" in c and c["fx"] != "words" and c["text"] not in ("2 SAMUEL 11–12 · PSALM 51", "HE HAD EVERYTHING"):
        t0 = c["from"]
        end = next(b for a, b in bounds if a <= t0 < b)
        assert c["to"] + 0.3 <= end + 0.01, f"title runs over a cut: {c['text']} to {c['to']} shot ends {end}"
doc = {
 "title": "Thou Art the Man (Psalm 51)", "out": "build",
 "narration": {"file": "../assets/vo.wav", "transcript": "../work/vo_tx.json", "from": 0, "to": 102.13},
 "caption_style": "story",
 "twos": False,      # characters at full frame rate: smooth, no stepping against the 30 fps camera
 "grain": False,     # clean picture, no paper texture
 "emph": ["everything", "God", "knew", "Nathan", "lamb", "die", "man", "sinned", "mercy", "clean", "LORD", "hide", "Him", "Bathsheba", "Uriah"],
 "music": {"volume": 0.45, "cap": 0.45, "duck_ratio": 2.5, "gain_db": -0.6,
           "synth": ["0 warm 0.85", "5.0 dream 0.75", "8.2 tense 0.75", "13.8 dread 0.85", "16.2 war 0.85", "21.3 sad 0.8", "25.0 prophecy 0.9",
                     "27.0 tender 0.75", "39.6 home 0.8", "47.6 tense 0.8", "51.8 dread 0.9", "60.1 silence 1.0", "62.6 tears 0.85",
                     "72.7 promise 0.9", "78.8 glory 0.9", "90.6 rise 0.85", "97.4 end 0.85"]},
 "tail": 3.6,
 "outro": {"comment": "Which line of Psalm 51 do you need today? Comment it 👇"},
 "meta": {"outcome": "David stops hiding, confesses, and God forgives: Psalm 51 is the prayer that came out of it",
          "setting": "Jerusalem: David's palace and the city, the battle front, Nathan's parable meadow, the glory light",
          "hook": "King David had everything."},
 "log": {"scripture": "2 Samuel 11:2-17 retold by the narrator; 2 Sam 12:1, 12:5, 12:7a, 12:13 spoken word for word (KJV) by Nathan and David; Psalm 51:1a and 51:10 prayed by David word for word, both labelled",
         "angle": "v3 after user feedback: smooth dissolves (hard cuts only on 'BUT GOD KNEW' and 'Thou art the man'), full-rate character motion, motion graphics (icons, map line, typed text, grey-out, bursts), score per beat that is audible under the voice",
         "cta": "comment-only: which line of Psalm 51 (no links, no brand)"},
 "cast": {"david": {"puppet": "david_king"}, "kneel": {"puppet": "david_kneel"}, "nathan": {"puppet": "nathan"},
          "shepherd": {"puppet": "shepherd"}, "lamb": {"puppet": "lost_lamb"}, "crown": {"prop": "crown", "k": 0.42},
          **{f"s{i}": {"prop": "sheep"} for i in range(1, 7)}},
 "callouts": C, "shots": shots,
}
yaml.safe_dump(doc, open(P / "svg/psalm51.yaml", "w"), sort_keys=False, allow_unicode=True, width=200, default_flow_style=None)
print(len(shots), "shots; guards passed")
