"""Set caption words to the exact script/KJV text after dialogue.py. Run from the project dir."""
import json
CANON = [
 "Not now, Jesus. I'm busy.",
 "Not now, Jesus. I'm late!",
 "Not now. I'm busy.",
 "Later, Jesus. I'm tired.",
 "I can't do this anymore.",
 "Come unto me, all ye that labour and are heavy laden, and I will give you rest.",
]
tx = json.load(open("work/vo_tx.json")); lines = json.load(open("work/lines.json"))
W = tx["words"]; out = []
for ln, c in zip(lines, CANON):
    toks = c.split(); seg = [w for w in W if ln["s"] - .01 <= w["s"] <= ln["e"] + .01]
    assert len(seg) == len(toks), (ln["k"], [w["w"] for w in seg], toks)
    for w, t in zip(seg, toks): w["w"] = t
    out += seg; ln["text"] = c
tx["words"] = out
json.dump(tx, open("work/vo_tx.json", "w"), indent=1); json.dump(lines, open("work/lines.json", "w"), indent=1)
print("canon ok; dur", tx["duration"])
