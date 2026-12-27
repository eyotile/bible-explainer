#!/usr/bin/env python3
"""Instagram auto-poster (free, official Instagram API via Meta's Unified login / system user). Posts a finished Reel with its caption
and cover. The access token is never in this file or in the repo: the cloud proxy adds it to every request to
graph.facebook.com (a never-expiring system-user token from the Biblyn business portfolio,
saved once as an environment secret). Nothing posts without the user's approval of the plan.

  python3 tools/ig_post.py whoami                         check the connected account (read-only)
  python3 tools/ig_post.py preview <project>              show exactly what would be posted (nothing is sent)
  python3 tools/ig_post.py post <project> --approved      post now (only after the user said yes to this post/plan)
  python3 tools/ig_post.py plan [plan.json]               list the approved schedule and what is already posted
  python3 tools/ig_post.py preview-carousel <project>     image carousel: out/slide*.jpg + work/caption.txt
  python3 tools/ig_post.py post-carousel <project> --approved

Video and cover are read by Instagram from the public GitHub repo (eyotile/bible-explainer: main, else this
session's branch), so the post's files must be committed and pushed first. Before posting, the tool also checks the
live account for a post with the same first caption line, so two sessions can never post the same video. Caption = description + Instagram hashtags from work/social.md.
Each post is logged to video-studio/posting/instagram_log.jsonl (permalink, media id, time); a project already in
the log is never posted twice unless --again is given.
"""
import os, argparse, datetime, json, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROJ = ROOT / "video-studio/projects"
LOG = ROOT / "video-studio/posting/instagram_log.jsonl"
PLAN = ROOT / "video-studio/posting/instagram_plan.json"
RAW = "https://raw.githubusercontent.com/eyotile/bible-explainer/"
API = "https://graph.facebook.com/v23.0"
CFG = ROOT / "video-studio/posting/ig_config.json"   # {"ig_user_id": "...", "username": "..."} (not secret)


def call(method, url, data=None):
    """curl through the session proxy; the proxy replaces the placeholder token with the saved secret."""
    cmd = ["curl", "-sS", "-g", "-X", method, url, "-H", "Authorization: Bearer PROXY_INJECTED"]
    for k, v in (data or {}).items():
        cmd += ["--data-urlencode", f"{k}={v}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        j = json.loads(r.stdout)
    except Exception:
        sys.exit(f"instagram: not JSON ({r.returncode}): {r.stdout[:300]} {r.stderr[-300:]}")
    if "error" in j:
        e = j["error"]
        sys.exit(f"instagram error {e.get('code')}/{e.get('error_subcode')}: {e.get('message')}")
    return j


def ig_user():
    """The Instagram account id: saved in ig_config.json after the first successful lookup."""
    if CFG.exists():
        return json.loads(CFG.read_text())
    pages = call("GET", f"{API}/me/accounts?fields=name,instagram_business_account{{id,username}}").get("data", [])
    hits = [p["instagram_business_account"] for p in pages if p.get("instagram_business_account")]
    if not hits:
        sys.exit("no Instagram account reachable with this token: assign the Biblyn Page and biblyn_story to the system user "
                 "(pages_show_list + instagram_basic), or write video-studio/posting/ig_config.json with its ig_user_id")
    ig = {"ig_user_id": hits[0]["id"], "username": hits[0].get("username", "")}
    CFG.parent.mkdir(parents=True, exist_ok=True); CFG.write_text(json.dumps(ig, indent=1))
    return ig


def files(project):
    p = PROJ / project
    vids = sorted([v for v in p.glob("svg/build*/*_post.mp4") if "draft" not in v.name], key=lambda f: (f.parent.name, f.name))
    if not vids:
        sys.exit(f"no *_post.mp4 in {project}")
    v = vids[-1]
    thumbs = sorted(v.parent.glob("*_thumb*.jpg"), key=lambda f: f.stat().st_mtime)
    soc = (p / "work/social.md")
    if not soc.exists():
        sys.exit(f"{project}: work/social.md missing (run tools/social.py first)")
    return v, (thumbs[-1] if thumbs else None), soc


def caption(soc):
    s = soc.read_text()
    desc = re.search(r"\*\*Description[^\n]*\n\n(.*?)\n\n\*\*", s, re.S).group(1).strip()
    tags = re.search(r"\*\*Instagram hashtags[^*]*\*\*\s*(.*)", s).group(1).strip()
    return f"{desc}\n\n{tags}"


def branch():
    b = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    return b or "main"


def tracked(path):
    """Instagram reads files from raw.githubusercontent.com, so they must be pushed: main first, else this session's branch."""
    rel = path.relative_to(ROOT).as_posix()
    # IG_REF=<branch> looks on that branch first (e.g. when the session's branch has a newer cover than main)
    refs = ([os.environ["IG_REF"]] if os.environ.get("IG_REF") else []) + ["main", branch()]
    for ref in refs:
        subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", ref], capture_output=True)
        if subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"origin/{ref}:{rel}"], capture_output=True).returncode == 0:
            return f"{ref}/{rel}", True
    return f"main/{rel}", False


def posted():
    if not LOG.exists():
        return {}
    return {json.loads(l)["project"]: json.loads(l) for l in LOG.read_text().splitlines() if l.strip()}


def preview(project):
    v, th, soc = files(project)
    cap = caption(soc)
    vr, vok = tracked(v)
    out = {"project": project, "video_url": RAW + vr, "video_on_github": vok, "caption": cap, "caption_chars": len(cap)}
    if th:
        tr, tok = tracked(th)
        out.update(cover_url=RAW + tr, cover_on_github=tok)
    return out


def live_duplicate(ig, cap):
    """Many sessions post to one account and each keeps its own log, so also check the account itself:
    a recent post whose caption starts with the same first line is treated as this post."""
    first = cap.strip().splitlines()[0][:80]
    media = call("GET", f"{API}/{ig['ig_user_id']}/media?fields=caption,permalink&limit=50").get("data", [])
    return next((m.get("permalink") for m in media if (m.get("caption") or "").strip().startswith(first)), None)


def post(project, again=False):
    if project in posted() and not again:
        sys.exit(f"{project} is already posted: {posted()[project].get('permalink')} (use --again to post it twice)")
    pv = preview(project)
    ig = ig_user()
    dup = live_duplicate(ig, pv["caption"])
    if dup and not again:
        sys.exit(f"{project} is already on the account: {dup} (use --again to post it twice)")
    if not pv["video_on_github"] or not pv.get("cover_on_github", True):
        sys.exit("video or cover is not on origin/main yet: commit and push first")
    data = {"media_type": "REELS", "video_url": pv["video_url"], "caption": pv["caption"], "share_to_feed": "true"}
    if pv.get("cover_url"):
        data["cover_url"] = pv["cover_url"]
    c = call("POST", f"{API}/{ig['ig_user_id']}/media", data)
    cid = c["id"]
    print("container", cid, "uploading...")
    for i in range(60):   # Instagram fetches and processes the video (usually 30 s to 3 min)
        st = call("GET", f"{API}/{cid}?fields=status_code,status")
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"instagram could not process the video: {st}")
        time.sleep(10)
    else:
        sys.exit(f"timed out waiting for container {cid}; check later with: curl {API}/{cid}?fields=status_code")
    pub = call("POST", f"{API}/{ig['ig_user_id']}/media_publish", {"creation_id": cid})
    mid = pub["id"]
    link = call("GET", f"{API}/{mid}?fields=permalink").get("permalink", "")
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"project": project, "media_id": mid, "permalink": link, "account": ig.get("username"),
                            "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print("posted:", link)


def carousel_files(project):
    """Image carousel: <project>/out/slide1.jpg..slideN.jpg (JPEG, 4:5) and <project>/work/caption.txt."""
    p = PROJ / project
    imgs = sorted(p.glob("out/slide*.jpg"), key=lambda f: int(re.sub(r"\D", "", f.stem) or 0))
    cap = p / "work/caption.txt"
    if not 2 <= len(imgs) <= 10:
        sys.exit(f"{project}: a carousel needs 2-10 out/slide*.jpg, found {len(imgs)}")
    if not cap.exists():
        sys.exit(f"{project}: work/caption.txt missing")
    return imgs, cap.read_text().strip()


def preview_carousel(project):
    imgs, cap = carousel_files(project)
    urls = [tracked(i) for i in imgs]
    return {"project": project, "slides": [RAW + u for u, _ in urls], "all_on_github": all(ok for _, ok in urls),
            "caption": cap, "caption_chars": len(cap)}


def post_carousel(project, again=False):
    if project in posted() and not again:
        sys.exit(f"{project} is already posted: {posted()[project].get('permalink')} (use --again to post it twice)")
    pv = preview_carousel(project)
    if not pv["all_on_github"]:
        sys.exit("some slides are not on origin yet: commit and push first")
    ig = ig_user()
    dup = live_duplicate(ig, pv["caption"])
    if dup and not again:
        sys.exit(f"{project} is already on the account: {dup} (use --again to post it twice)")
    kids = []
    for url in pv["slides"]:
        kids.append(call("POST", f"{API}/{ig['ig_user_id']}/media", {"image_url": url, "is_carousel_item": "true"})["id"])
    c = call("POST", f"{API}/{ig['ig_user_id']}/media", {"media_type": "CAROUSEL", "children": ",".join(kids), "caption": pv["caption"]})
    cid = c["id"]
    print("carousel container", cid, "with", len(kids), "slides")
    for _ in range(30):
        st = call("GET", f"{API}/{cid}?fields=status_code")
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"instagram could not process the carousel: {st}")
        time.sleep(5)
    pub = call("POST", f"{API}/{ig['ig_user_id']}/media_publish", {"creation_id": cid})
    mid = pub["id"]
    link = call("GET", f"{API}/{mid}?fields=permalink").get("permalink", "")
    with LOG.open("a") as f:
        f.write(json.dumps({"project": project, "media_id": mid, "permalink": link, "account": ig.get("username"), "type": "carousel",
                            "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print("posted:", link)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("cmd", choices=["whoami", "preview", "post", "plan", "preview-carousel", "post-carousel"]); a.add_argument("arg", nargs="?")
    a.add_argument("--approved", action="store_true"); a.add_argument("--again", action="store_true")
    x = a.parse_args()
    if x.cmd == "whoami":
        ig = ig_user()
        print(json.dumps(call("GET", f"{API}/{ig['ig_user_id']}?fields=id,username,name,followers_count,media_count"), indent=1))
    elif x.cmd == "preview":
        print(json.dumps(preview(x.arg), indent=1, ensure_ascii=False))
    elif x.cmd == "post":
        if not x.approved:
            sys.exit("refusing to post without --approved (the user must say yes to this exact post or plan first)")
        post(x.arg, x.again)
    elif x.cmd == "preview-carousel":
        print(json.dumps(preview_carousel(x.arg), indent=1, ensure_ascii=False))
    elif x.cmd == "post-carousel":
        if not x.approved:
            sys.exit("refusing to post without --approved (the user must say yes to this exact post or plan first)")
        post_carousel(x.arg, x.again)
    elif x.cmd == "plan":
        plan = json.loads(pathlib.Path(x.arg or PLAN).read_text()); done = posted()
        for e in plan["posts"]:
            print(f"{e['post_at_utc']}  {e['project']:20s} {'POSTED ' + done[e['project']]['permalink'] if e['project'] in done else 'scheduled'}")


if __name__ == "__main__":
    main()
