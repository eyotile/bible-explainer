"""Set caption words to the exact script text (KJV punctuation) after dialogue.py. Run from the project dir."""
import json
CANON = [
 "She was thrown out with a bottle of water and a child.",
 "Her name was Hagar. Abraham sent her away with her son, Ishmael, into the wilderness of Beersheba.",
 "She wandered under a burning sun, until the water in the bottle was gone.",
 "She laid the boy under a bush, and walked away, as far as an arrow flies.",
 "Let me not see the death of the child.",
 "What aileth thee, Hagar? fear not; for God hath heard the voice of the lad where he is.",
 "Arise, lift up the lad, and hold him in thine hand; for I will make him a great nation.",
 "Then God opened her eyes, and she saw a well of water.",
 "She filled the empty bottle, and gave the boy a drink.",
 "Thrown out by people. Never out of God's sight.",
 "Years before, she had run away alone, and an angel found her by a spring of water.",
 "Hagar, Sarai's maid, whence camest thou? and whither wilt thou go?",
 "I flee from the face of my mistress Sarai.",
 "That day, she gave God a name.",
 "Thou God seest me.",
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
