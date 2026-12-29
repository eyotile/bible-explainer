"""Set caption words to the exact script text (KJV punctuation) after dialogue.py. Run from the project dir."""
import json
CANON = [
 "Master, this woman was taken in adultery, in the very act.",
 "Now Moses in the law commanded us, that such should be stoned: but what sayest thou?",
 "Early morning at the temple. Jesus is teaching a crowd when these men push a woman into the middle of it.",
 "Notice who's missing. The law named two people for this. They brought one.",
 "Because she isn't the real target. He is. Say let her go, and he breaks the law. Say stone her, and the friend of sinners is finished.",
 "So what does Jesus do? He bends down… and writes in the dirt with his finger.",
 "They keep pushing. So he stands up, and says one sentence.",
 "He that is without sin among you, let him first cast a stone at her.",
 "Then he bends down, and goes back to writing.",
 "The oldest one first. Then the rest. Until it's just the two of them.",
 "Woman, where are those thine accusers? hath no man condemned thee?",
 "No man, Lord.",
 "Neither do I condemn thee: go, and sin no more.",
 "They came to trap him with her sin. Their own consciences sent them home. She was pushed in… and walked out free.",
]
tx = json.load(open("work/vo_tx.json")); lines = json.load(open("work/lines.json"))
W = tx["words"]; i = 0
for ln, c in zip(lines, CANON):
    toks = c.split(); seg = [w for w in W if ln["s"] - .01 <= w["s"] <= ln["e"] + .01]
    assert len(seg) == len(toks), (ln["k"], [w["w"] for w in seg], toks)
    for w, t in zip(seg, toks): w["w"] = t
    ln["text"] = c
json.dump(tx, open("work/vo_tx.json", "w"), indent=1); json.dump(lines, open("work/lines.json", "w"), indent=1)
print("canon ok; dur", tx["duration"])

