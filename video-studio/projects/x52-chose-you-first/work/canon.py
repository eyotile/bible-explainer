"""Set caption words to the exact script/KJV text after dialogue.py. Run from the project dir."""
import json
CANON = [
 "Jesus... everybody takes me for granted. Who's ever there for me?",
 "I keep chasing people who never choose me.",
 "Ye have not chosen me, but I have chosen you.",
 "You... chose me?",
 "Yea, I have loved thee with an everlasting love.",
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
