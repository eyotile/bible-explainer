"""Set caption words to the exact script text after dialogue.py (ASR: "2 a .m." -> "two a.m.", "11" -> "eleven", "you" -> "You").
Run from the project dir."""
import json
CANON = [
 "It's two a.m. And I just did the thing I swore to You I'd never do again.",
 "Sunday, I promised.", "I deleted the app.", "I told Sam to check on me.", "Tonight,", "it took eleven minutes.",
 "I downloaded it again.", "I said,", "just a minute.", "Then I watched the clock turn from one to two.",
 "How many times can I bring You the same thing", "before You stop listening?",
]
tx = json.load(open("work/vo_tx.json")); lines = json.load(open("work/lines.json"))
W = tx["words"]; out = []
for ln, c in zip(lines, CANON):
    toks = c.split(); seg = [w for w in W if ln["s"] - .01 <= w["s"] <= ln["e"] + .01]
    for i in range(len(seg) - 1):          # ASR split "a.m." into "a" + ".m.": merge
        if i + 1 < len(seg) and seg[i + 1]["w"].startswith("."):
            seg[i]["e"] = seg[i + 1]["e"]; del seg[i + 1]
    assert len(seg) == len(toks), (ln["k"], [w["w"] for w in seg], toks)
    for w, t in zip(seg, toks): w["w"] = t
    out += seg; ln["text"] = c
tx["words"] = out
json.dump(tx, open("work/vo_tx.json", "w"), indent=1); json.dump(lines, open("work/lines.json", "w"), indent=1)
print("canon ok; dur", tx["duration"], "words", len(out))
