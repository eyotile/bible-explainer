"""Set caption words to the exact script/KJV text after dialogue.py. Run from the project dir."""
import json
CANON = [
 "I'm dating a guy who doesn't believe in you. But he's good to me. Like, really good.",
 "What seek ye?",
 "I don't know... He's kinder than half the guys at church. He listens. He never makes me feel small.",
 "Every good gift and every perfect gift is from above\u2026",
 "So... it's okay?",
 "Can two walk together, except they be agreed?",
 "Lovest thou me more than these?",
 "I do. But what if he believes later? People change.",
 "For which of you, intending to build a tower, sitteth not down first, and counteth the cost, whether he have sufficient to finish it?",
 "But seek ye first the kingdom of God, and his righteousness; and all these things shall be added unto you.",
 "That's... really hard to hear.",
 "What I do thou knowest not now; but thou shalt know hereafter.",
 "Be ye not unequally yoked together with unbelievers: for what fellowship hath righteousness with unrighteousness? and what communion hath light with darkness?",
]
tx = json.load(open("work/vo_tx.json")); lines = json.load(open("work/lines.json"))
W = tx["words"]; out = []
for ln, c in zip(lines, CANON):
    toks = c.split(); seg = [w for w in W if ln["s"] - .01 <= w["s"] <= ln["e"] + .01]
    if ln["k"] == 6 and len(seg) == len(toks) + 1:   # ASR split "Lovest" -> "Love is": merge the first two
        a, b = seg[0], seg.pop(1); a["e"] = b["e"]
    assert len(seg) == len(toks), (ln["k"], [w["w"] for w in seg], toks)
    for w, t in zip(seg, toks): w["w"] = t
    out += seg; ln["text"] = c
tx["words"] = out
json.dump(tx, open("work/vo_tx.json", "w"), indent=1); json.dump(lines, open("work/lines.json", "w"), indent=1)
print("canon ok; dur", tx["duration"])
