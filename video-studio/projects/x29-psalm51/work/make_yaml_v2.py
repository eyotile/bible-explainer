import json, yaml, sys
P = __import__("pathlib").Path(__file__).resolve().parents[1].as_posix() + "/"
L = json.load(open(P + "work/lines.json"))
CU = {"z": [2.0, 2.08], "y": [1160, 1150]}
CU2 = {"z": [1.95, 2.1], "y": [1170, 1150]}
BIG = [540, 2080, 1.85]
S = [  # id, scene, from, cam, chars, do, fx, sfx
 ("hook", "palace", 0, CU, {"david": BIG}, ["david happy 0 2.4", "david look 0 2.4 y=-4"], ["motes 0 2.4 x=540 y=900 n=10 color=#fff3b0"], ["syn_bell 0.35 -10"]),
 ("palace_wide", "palace", 2.4, {"z": [1.15, 1.25], "y": [1320, 1300]}, {"david": [540, 1980, 1.25]}, ["david happy 2.4 4.7"], [], []),
 ("roof_walk", "jerusalem", 4.7, {"z": [1.1, 1.18], "y": [1320, 1300]}, {"david": [300, 1960, 1.15]}, ["david walk 4.9 7.6", "david move 4.9 7.6 x=620 e=lin"], ["motes 4.7 8.2 x=540 y=1000 n=12 color=#ffe7a0"], ["syn_whoosh 4.7 -14"]),
 ("roof_look", "jerusalem", 8.2, CU, {"david": BIG}, ["david look 8.2 12.0 x=10 y=2"], [], []),
 ("took", "jerusalem", 12.0, {"z": [1.6, 1.8], "y": [1240, 1200]}, {"david": [540, 2040, 1.6]}, ["david look 12.0 16.2 x=-6 y=6"], [], ["syn_impact 14.9 -14"]),
 ("front", "valley", 16.2, {"z": [1.05, 1.15], "y": [1300, 1280]}, {}, [], ["dust 16.4 x=540 y=1700"], ["syn_taiko 16.4 -10", "syn_wind 18 -16"]),
 ("hidden", "palace", 19.6, CU, {"david": BIG}, ["david look 19.6 22.8 x=-8 y=4"], [], ["syn_impact 21.9 -12"]),
 ("nobody", "palace", 22.8, {"z": [1.4, 1.5], "y": [1260, 1240]}, {"david": [540, 2000, 1.45]}, ["david happy 22.8 25.0"], [], []),
 ("god_knew", "glory", 25.0, {"z": [1.0, 1.08], "y": [1280, 1260]}, {}, [], ["rays 25.0 27.0 x=540 y=700", "motes 25.0 27.0 x=540 y=900 n=16 color=#fff3b0"], ["syn_bell 25.1 -8"]),
 ("nathan_comes", "jerusalem", 27.0, {"z": [1.1, 1.2], "y": [1320, 1290]}, {"nathan": [200, 1960, 1.2]}, ["nathan walk 27.1 30.0", "nathan move 27.1 30.0 x=560 e=lin"], [], ["syn_whoosh 27.1 -14"]),
 ("two_shot", "palace", 30.0, {"z": [1.15, 1.22], "y": [1320, 1300]}, {"nathan": [300, 1980, 1.2], "david": [780, 1980, 1.2]}, ["david look 30 33.1 x=-8", "nathan look 30 33.1 x=6"], [], []),
 ("parable1", "palace", 33.1, CU, {"nathan": BIG}, ["nathan look 33.1 39.6 x=4 y=2"], [], []),
 ("rich", "meadow", 39.6, {"z": [1.05, 1.12], "y": [1300, 1290]}, {"s1": [250, 1900, .8], "s2": [480, 1960, .9], "s3": [720, 1900, .8], "s4": [380, 2100, 1.0], "s5": [650, 2120, 1.0], "s6": [880, 2050, .9]}, [], [], ["syn_sparkle 39.8 -14"]),
 ("poor", "meadow", 43.6, {"z": [1.45, 1.55], "y": [1250, 1230]}, {"shepherd": [540, 2000, 1.35]}, ["shepherd happy 43.6 48.4"], ["motes 43.6 48.4 x=540 y=1000 n=8 color=#fff3b0"], []),
 ("taken", "meadow", 48.4, {"z": [1.2, 1.35], "y": [1280, 1260]}, {"lamb": [480, 1980, 1.0]}, ["lamb move 49.4 51.6 x=1000 e=lin"], [], ["syn_impact 50.6 -12"]),
 ("angry", "palace", 51.8, CU2, {"david": BIG}, ["david shout 52.0 56.9", "david look 51.8 57.3 y=-4"], ["shake 52.2 a=10"], ["syn_impact 52.1 -10"]),
 ("push", "palace", 57.3, {"z": [1.15, 1.45], "y": [1320, 1240]}, {"nathan": [300, 1980, 1.2], "david": [780, 1980, 1.2]}, ["nathan look 57.3 60.1 x=8", "david look 57.3 60.1 x=-6"], [], ["syn_riser 57.6 -12"]),
 ("thou_art", "palace", 60.1, {"z": [2.1, 2.3], "y": [1150, 1130]}, {"nathan": BIG}, ["nathan look 60.1 62.6 y=2"], ["shake 60.4 a=8"], ["syn_impact 60.35 -6"]),
 ("caught", "palace", 62.6, CU, {"david": BIG}, ["david sad 62.6 65.0", "david look 62.6 65.0 y=8"], [], ["syn_heartbeat 62.7 -12"]),
 ("kneel", "palace", 65.0, {"z": [1.3, 1.4], "y": [1320, 1300]}, {"kneel": [540, 1960, 1.2]}, ["kneel sad 65 69", "kneel look 65 69 y=8"], [], ["syn_bell_low 66.5 -12"]),
 ("sinned", "palace", 69.0, {"z": [1.9, 2.0], "y": [1300, 1290]}, {"kneel": [540, 1960, 1.6]}, ["kneel sad 69 72.7", "kneel look 69 72.7 y=6"], [], []),
 ("grace", "glory", 72.7, CU, {"nathan": BIG}, ["nathan happy 72.9 78.8", "nathan look 72.7 78.8 y=4"], ["rays 72.7 78.8 x=540 y=600", "motes 72.7 78.8 x=540 y=900 n=12 color=#fff3b0"], ["syn_sparkle 72.9 -10"]),
 ("song", "glory", 78.8, {"z": [1.2, 1.3], "y": [1320, 1290]}, {"kneel": [540, 1960, 1.2]}, ["kneel look 78.8 84.8 y=-6", "kneel happy 81 84.8"], ["rays 78.8 84.8 x=540 y=600"], ["syn_bell 83.0 -10"]),
 ("mercy", "glory", 84.8, {"z": [1.9, 2.0], "y": [1300, 1290]}, {"kneel": [540, 1960, 1.6]}, ["kneel look 84.8 90.6 y=-8"], ["motes 84.8 90.6 x=540 y=1000 n=10 color=#fff3b0"], []),
 ("clean", "glory", 90.6, CU, {"david": BIG}, ["david look 90.6 97.4 y=-6", "david happy 94 97.4"], ["rays 90.6 97.4 x=540 y=600"], ["syn_sparkle 90.8 -10"]),
 ("bring", "glory", 97.4, {"z": [1.2, 1.1], "y": [1320, 1280]}, {"david": [540, 1980, 1.3]}, ["david happy 97.4 106"], ["rays 97.4 106 x=540 y=600", "motes 97.4 106 x=540 y=900 n=14 color=#fff3b0"], []),
]
WHO = {"david": ("david", "kneel"), "nathan": ("nathan",)}
shots = []
for i, (sid, scene, t0, cam, chars, do, fx, sfx) in enumerate(S):
    t1 = S[i + 1][2] if i + 1 < len(S) else 999
    do = list(do)
    for l in L:
        for key in WHO.get(l["who"], ()):
            if key in chars and l["s"] < t1 and l["e"] > t0:
                do.append(f"{key} talk {max(l['s'], t0):.2f} {min(l['e'], t1):.2f}")
    s = {"id": sid, "scene": scene, "from": t0, "cut": "hard", "cam": cam, "chars": chars}
    if do: s["do"] = do
    if fx: s["fx"] = fx
    if sfx: s["sfx"] = sfx
    if i == 0: del s["from"]
    shots.append(s)
lt = {l["k"]: l for l in L}
C = [
 {"fx": "fade", "text": "2 SAMUEL 11–12 · PSALM 51", "from": 0.2, "to": 4.6, "y": 250, "size": 38, "color": "gold"},
 {"fx": "slam", "text": "HE HAD EVERYTHING", "from": 0.4, "to": 2.4, "y": 420, "size": 72, "color": "cream"},
 {"fx": "stamp", "text": "PALACE ✔", "from": 2.6, "to": 4.6, "y": 380, "size": 70, "color": "gold"},
 {"fx": "stamp", "text": "ARMY ✔", "from": 3.2, "to": 4.6, "y": 490, "size": 70, "color": "gold"},
 {"fx": "fade", "text": "ONE EVENING…", "from": 5.0, "to": 8.0, "y": 420, "size": 70, "color": "cream"},
 {"fx": "stamp", "text": "ANOTHER MAN'S WIFE", "from": 9.6, "to": 12.0, "y": 420, "size": 62, "color": "red"},
 {"fx": "fade", "text": "THE FRONT LINE", "from": 16.6, "to": 19.5, "y": 420, "size": 74, "color": "cream"},
 {"fx": "stamp", "text": "HIDDEN", "from": 21.6, "to": 22.8, "y": 420, "size": 104, "color": "red"},
 {"fx": "slam", "text": "BUT GOD KNEW", "from": 25.2, "to": 27.0, "y": 420, "size": 90, "color": "gold"},
 {"fx": "fade", "text": "NATHAN", "label": "the prophet", "from": 28.2, "to": 32.0, "y": 360, "size": 88, "color": "gold"},
 {"fx": "fade", "text": "A STORY", "from": 33.4, "to": 35.6, "y": 380, "size": 72, "color": "cream"},
 {"fx": "fade", "text": "RICH MAN", "label": "huge flocks", "from": 39.8, "to": 43.4, "y": 360, "size": 84, "color": "gold"},
 {"fx": "fade", "text": "POOR MAN", "label": "one little lamb", "from": 43.8, "to": 48.2, "y": 360, "size": 84, "color": "cream"},
 {"fx": "stamp", "text": "TAKEN", "from": 50.6, "to": 51.8, "y": 420, "size": 104, "color": "red"},
 {"fx": "fade", "text": "2 SAMUEL 12:7", "from": 60.2, "to": 62.6, "y": 250, "size": 40, "color": "gold"},
 {"fx": "slam", "text": "THOU ART THE MAN", "from": 60.35, "to": 62.6, "y": 420, "size": 84, "color": "red"},
 {"fx": "fade", "text": "NO MORE HIDING", "from": 65.4, "to": 68.8, "y": 420, "size": 74, "color": "cream"},
 {"fx": "grow", "text": "FORGIVEN", "from": 76.0, "to": 78.7, "y": 420, "size": 96, "color": "gold"},
 {"fx": "fade", "text": "PSALM 51", "from": 82.6, "to": 84.7, "y": 420, "size": 96, "color": "gold"},
 {"fx": "fade", "text": "PSALM 51:1", "from": 85.0, "to": 90.4, "y": 250, "size": 40, "color": "gold"},
 {"fx": "words", "text": "Have mercy upon me, O God, according to thy lovingkindness", "from": lt[15]["s"], "to": 90.4, "y": 520, "color": "#ffffff"},
 {"fx": "fade", "text": "PSALM 51:10", "from": 90.7, "to": 97.3, "y": 250, "size": 40, "color": "gold"},
 {"fx": "words", "text": "Create in me a clean heart, O God; and renew a right spirit within me", "from": lt[16]["s"], "to": 97.3, "y": 520, "color": "#ffffff"},
 {"fx": "grow", "text": "BRING IT TO HIM", "from": 99.6, "to": 102.0, "y": 420, "size": 70, "color": "gold"},
]
doc = {
 "title": "Thou Art the Man (Psalm 51)", "out": "build",
 "narration": {"file": "../assets/vo.wav", "transcript": "../work/vo_tx.json", "from": 0, "to": 102.13},
 "caption_style": "story",
 "emph": ["everything", "God", "knew", "Nathan", "lamb", "die", "man", "sinned", "mercy", "clean", "LORD", "hide", "Him", "Bathsheba", "Uriah"],
 "music": {"volume": 0.45, "cap": 0.45, "duck_ratio": 4, "gain_db": -2,
           "synth": ["0 hook_lite 0.8", "8.2 tense 0.7", "16.2 dread 0.9", "25.0 glory 0.8", "27.0 warm 0.7", "39.6 tender 0.7", "48.4 sad 0.8",
                     "51.8 dread 0.9", "60.1 silence 1.0", "62.6 tears 0.8", "72.7 promise 0.85", "78.8 glory 0.9", "97.4 end 0.8"]},
 "tail": 3.6,
 "outro": {"comment": "Which line of Psalm 51 do you need today? Comment it 👇"},
 "meta": {"outcome": "David stops hiding, confesses, and God forgives: Psalm 51 is the prayer that came out of it",
          "setting": "Jerusalem: David's palace and roof, the battle front, Nathan's parable meadow, the glory light",
          "hook": "King David had everything."},
 "log": {"scripture": "2 Samuel 11:2-17 retold by the narrator; 2 Sam 12:1, 12:5, 12:7a, 12:13 spoken word for word (KJV) by Nathan and David; Psalm 51:1a and 51:10 prayed by David word for word, both labelled",
         "angle": "v2 after user feedback: narrator + lip-synced characters, ~1:45, bright colourful palette (no dim cozy look)",
         "cta": "comment-only: which line of Psalm 51 (no links, no brand)"},
 "cast": {"david": {"puppet": "david_king"}, "kneel": {"puppet": "david_kneel"}, "nathan": {"puppet": "nathan"},
          "shepherd": {"puppet": "shepherd"}, "lamb": {"puppet": "lost_lamb"},
          **{f"s{i}": {"prop": "sheep"} for i in range(1, 7)}},
 "callouts": C, "shots": shots,
}
yaml.safe_dump(doc, open(P + "svg/psalm51.yaml", "w"), sort_keys=False, allow_unicode=True, width=200, default_flow_style=None)
print(len(shots), "shots")
