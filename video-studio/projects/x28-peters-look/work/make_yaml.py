"""x28 v2: writes svg/look2.yaml from the shot plan below + work/vo_tx.json (talk windows come from the word times)."""
import json, pathlib, yaml
P = pathlib.Path(__file__).resolve().parents[1]
W = json.load(open(P / "work/vo_tx.json"))["words"]
END = round(json.load(open(P / "work/vo_tx.json"))["duration"], 2)

def talk(who, a, b):
    ws = [w for w in W if w["who"] == who and a - .05 <= w["s"] < b]
    out, cur = [], None
    for w in ws:
        if cur and w["s"] - cur[1] < .35: cur[1] = w["e"]
        else:
            if cur: out.append(cur)
            cur = [w["s"], w["e"]]
    if cur: out.append(cur)
    return [f"{who} talk {s - .03:.2f} {min(e + .06, b):.2f}" for s, e in out]

CU = dict(cam={"z": [1.42, 1.5], "y": [1270, 1255]})
TWO = dict(cam={"z": [1.0, 1.08], "y": [1100, 1085]})
def cu(who, flip=1): return {who: [540, 2080, 1.85] + ([-1] if flip < 0 else [])}

# id, from, scene, mood, cut, base(cam), chars, do, fx, sfx, speaker
S = [
 ("hook1", 0.0, "judea_home", "lamp", "hard", {"cam": {"z": [1.12, 1.26], "y": [1160, 1190]}}, {"peter": [540, 1960, 1.4]},
  ["peter hand_chest 0.3 3.1 arm=B", "peter happy 0.3 3.1"], ["motes start end x=540 y=1000 n=10 color=#ffd27a"], [], None),
 ("hook2", 3.3, "courtyard_cu", "courtdusk", "hard", CU, cu("peter"),
  ["peter look start end x=8 y=2", "peter shake_head 5.2 6.4"], ["motes start end x=540 y=1500 n=12 color=#ffb060"],
  ["syn_whoosh 3.3 -12", "syn_crackle 3.3 -16"], None),
 ("boast", 6.55, "judea_home", "lamp", "hard", CU, cu("peter"),
  ["peter hand_chest 6.7 12.2 arm=B", "peter happy 6.7 12.2", "peter look start end x=-6"], [], [], "peter"),
 ("warn", 12.45, "judea_home", "lamp", "hard", CU, cu("jesus", -1),
  ["jesus look start end x=6 y=2"], ["motes start end x=540 y=900 n=8 color=#fff3b0"], [], "jesus"),
 ("react", 16.9, "judea_home", "lamp", None, {"cam": {"z": [1.0, 1.12], "y": [1100, 1150]}},
  {"peter": [370, 1900, 1.15], "jesus": [720, 1900, 1.15, -1]}, ["peter look start end x=6 y=-2"], [], [], "jesus"),
 ("arrest", 20.7, "palace_night", "night", None, {"cam": {"z": [1.05, 1.2], "y": [1100, 1130]}}, {"jesus": [540, 1900, 1.2]},
  ["jesus pray 20.9 23.9", "jesus look start end y=7"], ["motes start end x=540 y=1200 n=12 color=#ffb060"], ["syn_taiko 22.6 -12", "syn_whoosh 20.7 -14"], None),
 ("follow", 23.95, "courtyard_fire", "courtdusk", None, {"cam": {"z": [1.0, 1.1], "x": [500, 560], "y": [1100, 1120]}},
  {"peter": [240, 1900, 1.0], "maid": [840, 1880, 0.92, -1]}, ["peter look start end x=6", "maid look start end x=-6"],
  ["fire start x=540 y=1612", "motes start end x=540 y=1500 n=12 color=#ffb060"], ["syn_crackle 24.0 -14", "syn_steps 24.4 -16"], None),
 ("maid", 29.55, "courtyard_cu", "courtdusk", "hard", CU, cu("maid", -1), ["maid point 29.8 31.3 arm=B"], [], [], "maid"),
 ("deny1", 31.45, "courtyard_cu", "courtdusk", "hard", CU, cu("peter"), ["peter shake_head 31.7 32.7", "peter look start end x=-7"], [], [], "peter"),
 ("another", 34.25, "courtyard_fire", "courtdusk", None, {"cam": {"z": [1.0, 1.12], "y": [1100, 1130]}},
  {"peter": [330, 1900, 1.05], "man": [760, 1900, 1.05, -1]}, ["man look start end x=-7", "peter look start end x=-4 y=3"],
  ["fire start x=540 y=1612", "motes start end x=540 y=1500 n=10 color=#ffb060"], [], None),
 ("man1", 36.6, "courtyard_cu", "courtdusk", "hard", CU, cu("man", -1), ["man point 36.8 38.4 arm=B"], [], [], "man"),
 ("deny2", 38.65, "courtyard_cu", "courtdusk", "hard", CU, cu("peter"), ["peter shake_head 38.9 39.8", "peter look start end x=-7"], [], [], "peter"),
 ("hour", 41.65, "courtyard_fire", "courtdusk", None, {"cam": {"z": [1.0, 1.06], "y": [1100, 1100]}},
  {"peter": [230, 1900, 1.0], "man": [860, 1900, 1.0, -1]},
  ["man look start end x=-6", "peter look start end y=6"], ["fire start x=540 y=1612", "motes start end x=540 y=1500 n=12 color=#ffb060"], [], None),
 ("man2", 44.5, "courtyard_cu", "courtdusk", "hard", CU, cu("man", -1), ["man point 44.8 50.0 arm=B"], [], [], "man"),
 ("deny3", 50.25, "courtyard_cu", "courtdusk", "hard", CU, cu("peter"), ["peter shout 50.45 52.5", "peter shake_head 51.2 52.4"],
  ["shake 50.5 a=6 d=0.3"], [], "peter"),
 ("crow", 52.95, "courtyard_fire", "firstlight", None, {"cam": {"z": [1.0, 1.16], "y": [1080, 1200]}}, {"peter": [250, 1900, 1.1]},
  ["peter look start end y=-6", "peter shiver 56.4 57.6"], ["fire start x=540 y=1612", "shake 56.42 a=8 d=0.4"], ["syn_rooster 56.35 -1"], None),
 ("look", 57.85, "courtyard_cu", "firstlight", "hard", CU, cu("jesus", -1), ["jesus look 58.3 end x=-9 y=1"],
  ["rays start end x=540 y=700", "motes start end x=540 y=900 n=10 color=#fff3b0"], ["syn_bell_low 58.43 -10"], None),
 ("remember", 60.85, "courtyard_cu", "firstlight", "hard", {"cam": {"z": [1.18, 1.3], "y": [1180, 1200]}}, {"peter": [540, 1960, 1.4]}, ["peter look start end x=-5 y=9", "peter sad 61.1 66.4", "peter pray 63.9 66.4"],
  [], ["syn_heartbeat 63.9 -12"], None),
 ("out", 66.45, "gate_night", "bluenight", None, {"cam": {"z": [1.28, 1.0], "y": [1180, 1100]}}, {"peter": [540, 1900, 1.05]},
  ["peter look start end y=10", "peter sad start end"], ["motes start end x=540 y=900 n=10 color=#cfe0ff"], ["syn_steps 66.6 -18"], None),
 ("sea", 70.3, "seashore", "dawn", None, {"cam": {"z": [1.0, 1.1], "y": [1100, 1120]}},
  {"jesus": [300, 1850, 0.95], "peter": [790, 1850, 0.95, -1]}, ["jesus welcome start end", "peter look start end x=-5"],
  ["rays start end x=540 y=640", "motes start end x=540 y=900 n=14 color=#fff3b0"], ["syn_sparkle 70.4 -12"], None),
 ("lovest", 77.5, "seashore", "dawn", "hard", CU, cu("jesus", -1), ["jesus welcome 77.7 82.3", "jesus look start end x=-6"],
  ["rays start end x=540 y=700"], [], "jesus"),
 ("love", 82.5, "seashore", "dawn", "hard", CU, cu("peter"), ["peter hand_chest 82.7 88.6 arm=B", "peter look start end x=-6 y=-3", "peter happy 87.6 88.6"], [], [], "peter"),
 ("feed", 88.65, "seashore", "dawn", "hard", CU, cu("jesus", -1), ["jesus happy start end", "jesus welcome 88.8 90.6"],
  ["rays start end x=540 y=700"], ["syn_sparkle 89.1 -12"], "jesus"),
 ("end", 90.65, "seashore", "glory", None, {"cam": {"z": [1.06, 1.2], "y": [1120, 1180]}},
  {"jesus": [330, 1870, 1.1], "peter": [760, 1870, 1.1, -1]}, ["jesus welcome start end", "peter happy start end", "peter look start end x=-5"],
  ["rays start end x=540 y=640", "motes start end x=540 y=900 n=16 color=#fff3b0"], [], None),
]
shots = []
for k, (sid, t0, scene, mood, cut, base, chars, do, fx, sfx, who) in enumerate(S):
    t1 = S[k + 1][1] if k + 1 < len(S) else END + 4
    d = {"id": sid, "scene": scene}
    if t0: d["from"] = t0
    d["mood"] = mood
    if cut: d["cut"] = cut
    d.update(json.loads(json.dumps(base))); d["chars"] = chars
    acts = list(do)
    for c in chars:
        if c in ("peter", "jesus", "maid", "man"):
            acts += talk(c, t0, t1)
    d["do"] = acts
    if fx: d["fx"] = fx
    if sfx: d["sfx"] = sfx
    shots.append(d)

C = lambda fx, text, a, b, y, size=None, color="gold", **kw: dict({"fx": fx, "text": text, "from": a, "to": b, "y": y, "color": color}, **({"size": size} if size else {}), **kw)
callouts = [
 C("fade", "HE SWORE", 0.4, 3.2, 430, 96, "cream"),
 C("slam", "NEVER KNEW HIM", 5.3, 6.5, 430, 76, "red"),
 C("fade", "LUKE 22:34", 12.6, 20.5, 300, 40),
 C("stamp", "ARRESTED", 22.6, 23.9, 430, 90, "red"),
 C("fade", "LUKE 22:56", 29.7, 31.3, 300, 40),
 C("slam", "DENIAL 1", 32.7, 34.2, 430, 96, "red"),
 C("slam", "DENIAL 2", 40.0, 41.6, 430, 96, "red"),
 C("fade", "ONE HOUR LATER", 42.0, 44.4, 430, 72, "cream"),
 C("slam", "DENIAL 3", 51.9, 52.9, 430, 96, "red"),
 C("stamp", "THE ROOSTER CROWED", 56.4, 57.8, 430, 64),
 C("fade", "LUKE 22:61", 57.9, 60.8, 300, 40),
 C("words", "And the Lord turned, and looked upon Peter.", 57.95, 60.8, 420, color="#ffffff"),
 C("fade", "NOT ANGRY", 61.0, 62.4, 430, 88, "cream"),
 C("fade", "NOT SURPRISED", 62.5, 63.8, 430, 80, "cream"),
 C("fade", "LUKE 22:62", 66.6, 70.2, 300, 40),
 C("words", "And Peter went out, and wept bitterly.", 66.79, 70.2, 420, color="#ffffff"),
 C("fade", "JOHN 21", 73.0, 77.3, 400, 72, label="after the resurrection"),
 C("stamp", "THREE TIMES", 76.2, 77.4, 560, 72),
 C("grow", "FEED MY SHEEP", 89.05, 90.6, 430, 74),
 C("fade", "3 DENIALS", 90.85, 92.3, 430, 88, "red"),
 C("fade", "3 QUESTIONS", 92.35, 93.8, 430, 88),
 C("grow", "NOT FINISHED WITH YOU", 95.7, END + 2.8, 430, 50),
]
Y = {
 "title": "The Look v2 (Peter's denial and restoration, Luke 22, John 21)",
 "out": "build2",
 "narration": {"file": "../assets/vo.wav", "transcript": "../work/vo_tx.json", "from": 0, "to": END},
 "caption_style": "story",
 "emph": ["die", "never", "ready", "deny", "thrice", "arrested", "fire", "Woman", "Man", "Galilaean", "cock", "crew", "Lord", "looked",
          "angry", "wept", "end", "risen", "lovest", "love", "sheep", "finished", "Three"],
 "music": {"volume": 0.45, "cap": 0.45, "duck_ratio": 4, "gain_db": 1,
           "synth": ["0 hook_minor 0.8", "6.55 tender 0.7", "12.45 prophecy 0.8", "20.7 tense 0.9", "29.55 dread 0.9", "41.65 tense 1.0",
                     "52.95 silence 1.0", "57.85 tears 0.9", "66.45 sad 0.8", "70.3 rise 0.8", "77.5 tender 0.9", "88.65 promise 0.9",
                     "90.65 glory 0.9", f"{END - .5:.2f} end 0.8"]},
 "tail": 3.2,
 "meta": {"outcome": "Peter denies Jesus three times; the Lord looks at him; Peter weeps; the risen Jesus restores him three times by the sea",
          "setting": "the upper room (lamp), the arrest, the high priest's courtyard by the fire, the gate, the Sea of Galilee at sunrise",
          "hook": "He swore he would die for Jesus. Before sunrise, he said he never knew Him."},
 "log": {"scripture": "Luke 22:33, 22:34, 22:56, 22:57, 22:58, 22:59, 22:60, 22:61, 22:62 and John 21:17 spoken word for word (KJV). Narrator lines link the scenes. 'Not angry. Not surprised.' is the narrator's reading of the look, not Scripture.",
         "angle": "three denials, three questions, one look: grace, not shame",
         "edits": "v2 remake after user feedback: colourful palette (lamp-lit supper, violet-magenta courtyard, pink first light, sunrise sea), lip-synced characters (45% of words), narrator Orus, puppets only (no code silhouettes), no tear overlay, no gliding walks, soft cuts between scenes, story-following synth score + rooster/fire/steps SFX, motion-graphic callouts",
         "cta": "none in the video (no comment card); share line in the caption"},
 "cast": {"peter": {"puppet": "peter"}, "jesus": {"puppet": "jesus"}, "maid": {"puppet": "orpah"}, "man": {"puppet": "daniel"}},
 "callouts": callouts,
 "shots": shots,
}
open(P / "svg/look2.yaml", "w").write(yaml.safe_dump(Y, sort_keys=False, width=200, allow_unicode=True))
print("shots", len(shots), "end", END)
