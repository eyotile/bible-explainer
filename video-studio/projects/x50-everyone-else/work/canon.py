"""Set caption words to the exact script/KJV text after dialogue.py. Run from the project dir."""
import json
CANON = [
 "Everyone else is doing it. So why should I wait until I'm married?",
 "What is that to thee? follow thou me.",
 "But I'm missing out. My friends have all moved on. I'll be the last one left.",
 "For what shall it profit a man, if he shall gain the whole world, and lose his own soul?",
 "It's my body, though. It's my choice.",
 "So Jesus told him what it was made for.",
 "Have ye not read, that he which made them at the beginning made them male and female,",
 "For this cause shall a man leave father and mother, and shall cleave to his wife: and they twain shall be one flesh?",
 "But what if I really love her?",
 "If ye love me, keep my commandments.",
 "Blessed are the pure in heart: for they shall see God.",
 "And what if\u2026 I already failed?",
 "Neither do I condemn thee: go, and sin no more.",
 "For this is the will of God, even your sanctification, that ye should abstain from fornication:",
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
