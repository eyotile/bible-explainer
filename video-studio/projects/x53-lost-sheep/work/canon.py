"""Set caption words to the exact script/KJV text after dialogue.py. Run from the project dir."""
import json
CANON = [
 "I've gone too far. God stopped looking for me a long time ago.",
 "Jesus once told a story about a hundred sheep... and the one that wandered off.",
 "What man of you, having an hundred sheep, if he lose one of them, doth not leave the ninety and nine in the wilderness, and go after that which is lost, until he find it?",
 "Nobody goes after the one who ran.",
 "He does. Into the thorns. Into the dark. Until he finds it.",
 "Rejoice with me; for I have found my sheep which was lost.",
 "...Me?",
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
