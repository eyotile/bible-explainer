#!/usr/bin/env python3
"""Writes work/plan.json from work/script_lines.json (word ranges per role, in script order) with the planned pauses.
Run after the tx_<who>.json word counts are checked against the script."""
import json, pathlib
P = pathlib.Path(__file__).resolve().parent.parent
L = json.load(open(P / "work/script_lines.json"))
# pause BEFORE each line; the long ones carry the wordless beats
PAUSE = {0: 0.0, 3: 0.7, 4: 0.9, 5: 8.6, 6: 1.0, 7: 0.5, 8: 0.7, 9: 0.5, 10: 1.1, 11: 0.9, 12: 0.8, 13: 0.5, 14: 0.7, 15: 0.9, 16: 0.9, 17: 3.4}
n, plan = {}, []
for k, (who, text) in enumerate(L):
    c = len(text.split())
    a = n.get(who, 0)
    plan.append({"who": who, "w": [a, a + c - 1], "pause": PAUSE.get(k, 0.7)})
    n[who] = a + c
json.dump({"lead": 0.05, "tail": 0.6, "fix": {}, "lines": plan}, open(P / "work/plan.json", "w"), indent=1)
print("words per role:", n)
