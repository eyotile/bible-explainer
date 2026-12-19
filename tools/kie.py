#!/usr/bin/env python3
"""Run one kie.ai job and save its result.

The API key is never read here: the environment's network proxy adds it to
requests to api.kie.ai. Every job is appended to <project>/work/kie_log.jsonl
with its credits, so spend can be checked against the approved quote.

usage: kie.py <project_dir> <name> <model> <input.json | -> [--ext png]
"""
import json, sys, time, urllib.request, pathlib, datetime

API = "https://api.kie.ai/api/v1/jobs"


def call(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    args = sys.argv[1:]
    ext = "png"
    if "--ext" in args:
        i = args.index("--ext"); ext = args[i + 1]; del args[i:i + 2]
    project, name, model, src = args
    project = pathlib.Path(project)
    inp = json.load(sys.stdin if src == "-" else open(src))
    r = call("POST", f"{API}/createTask", {"model": model, "input": inp})
    if r.get("code") != 200:
        sys.exit(f"{name}: createTask failed: {r}")
    tid = r["data"]["taskId"]
    print(f"{name}: task {tid}", flush=True)
    t0 = time.time()
    while True:
        time.sleep(4)
        d = call("GET", f"{API}/recordInfo?taskId={tid}")["data"]
        if d["state"] in ("success", "fail"):
            break
        if time.time() - t0 > 900:
            sys.exit(f"{name}: still {d['state']} after 15 min (task {tid})")
    log = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "name": name,
           "model": model, "task": tid, "state": d["state"],
           "credits": d.get("creditsConsumed"), "fail": d.get("failMsg")}
    out = None
    if d["state"] == "success":
        res = d.get("response") or json.loads(d.get("resultJson") or "{}")
        if res.get("resultUrls"):
            urls = [(name, res["resultUrls"][0])]
        else:   # Suno music (ai-music-api/generate): several tracks in data[].audio_url -> name_a, name_b, ...
            urls = [(f"{name}_{chr(97 + i)}", tr["audio_url"]) for i, tr in enumerate(res.get("data", []))]
        files = []
        for nm, url in urls:
            out = project / "assets" / "gen" / f"{nm}.{ext}"
            out.parent.mkdir(parents=True, exist_ok=True)
            urllib.request.urlretrieve(url, out)
            files.append(str(out.relative_to(project)))
        log["url"] = urls[0][1] if len(urls) == 1 else [u for _, u in urls]
        log["file"] = files[0] if len(files) == 1 else files
    with open(project / "work" / "kie_log.jsonl", "a") as f:
        f.write(json.dumps(log) + "\n")
    print(json.dumps(log), flush=True)
    if d["state"] != "success":
        sys.exit(1)


if __name__ == "__main__":
    main()
