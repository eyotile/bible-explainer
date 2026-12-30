"""Set caption words to the exact script/KJV text after dialogue.py. Run from the project dir."""
import json
CANON = [
 "Jesus! Open this door. Now.",
 "What seek ye?",
 "My dream. My big break. Everything I planned is behind it.",
 "That one? It's plain. It's small. It's boring.",
 "Follow me.",
 "It's my life. My choice.",
 "I am the door: by me if any man enter in, he shall be saved.",
 "What if I'm scared it won't work out?",
 "I am with you alway.",
]
tx = json.load(open("work/vo_tx.json")); lines = json.load(open("work/lines.json"))
W = tx["words"]; out = []
for ln, c in zip(lines, CANON):
    toks = c.split(); seg = [w for w in W if ln["s"] - .01 <= w["s"] <= ln["e"] + .01]
    while len(seg) > len(toks):            # ASR split one word ("alway" -> "all way"): merge the last two
        a, b = seg[-2], seg.pop(); a["e"] = b["e"]
    assert len(seg) == len(toks), (ln["k"], [w["w"] for w in seg], toks)
    for w, t in zip(seg, toks): w["w"] = t
    out += seg; ln["text"] = c
tx["words"] = out
json.dump(tx, open("work/vo_tx.json", "w"), indent=1); json.dump(lines, open("work/lines.json", "w"), indent=1)
print("canon ok; dur", tx["duration"])
