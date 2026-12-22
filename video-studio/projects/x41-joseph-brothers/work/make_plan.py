"""Map each line to transcript word indices (by time in the per-role file), put the script's exact words in, write plan.json."""
import json, runpy, re
L = runpy.run_path("work/lines_final.py")["L"]; segs = json.load(open("work/el_segs.json"))
PAUSE = runpy.run_path("work/make_yaml.py", run_name="x") if False else None
from importlib.machinery import SourceFileLoader
src = open("work/make_yaml.py").read(); PAUSE = eval(re.search(r"PAUSE = (\{.*?\})", src, re.S).group(1))
tx = {w: json.load(open(f"work/tx_{w}.json")) for w in ("narr", "joseph", "judah")}
plan, prev = [], None
for who, i, text, ref in L:
    _, a, b = segs[i]; W = tx[who]["words"]
    if W[0]["s"] < .05: W[0]["s"] = max(0, W[0]["e"] - .3)
    idx = [k for k, w in enumerate(W) if a - .4 <= w["s"] < b - .02]
    sw = text.split()
    if len(idx) == len(sw) + 1 and W[idx[-1]]["w"] == W[idx[-2]]["w"]:
        W[idx[-2]]["e"] = W[idx[-1]]["e"]; del W[idx[-1]]; idx = idx[:-1]   # ghost repeat
    if len(idx) == len(sw):
        for k, s in zip(idx, sw): W[k]["w"] = s
    else:
        print("COUNT MISMATCH", i, len(idx), len(sw), " ".join(W[k]["w"] for k in idx))
    plan.append({"who": who, "w": [idx[0], idx[-1]], "pause": .15 if prev is None else PAUSE[prev]})
    prev = i
for w, t in tx.items(): json.dump(t, open(f"work/tx_{w}.json", "w"), indent=1)
json.dump({"lines": plan, "lead": 0.0, "tail": 0.0}, open("work/plan.json", "w"), indent=1)
