#!/usr/bin/env python3
"""Facebook Page poster (free, official Graph API). Posts a finished video, or an image carousel, to the Biblyn Page
with the same caption as Instagram. Nothing posts without the user's approval of the plan.

  python3 tools/fb_post.py whoami                         the Page this token can post to (read-only)
  python3 tools/fb_post.py preview <project>              exactly what would be posted (nothing is sent)
  python3 tools/fb_post.py post <project> --approved      video: *_post.mp4 + social.md caption; carousel: out/slide*.jpg

Token: the never-expiring system-user token from the Byfluence business portfolio (permissions pages_show_list,
pages_read_engagement, pages_manage_posts, publish_video plus the Instagram ones), saved once as the network secret for
graph.facebook.com. Posting as the Page needs a Page token: it is read from /me/accounts at run time, kept in memory only,
never printed or written, and sent to graph-video.facebook.com (which has no saved secret, so the proxy leaves it alone).
Files are read by Facebook from the public GitHub repo (same as Instagram), so commit and push them first.
Each post is logged to video-studio/posting/facebook_log.jsonl; a project already in the log is never posted twice.
"""
import argparse, datetime, json, pathlib, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import ig_post  # noqa: E402  (reuses file lookup, captions and GitHub URLs)

API = "https://graph.facebook.com/v23.0"
VAPI = "https://graph-video.facebook.com/v23.0"
LOG = ROOT / "video-studio/posting/facebook_log.jsonl"
PAGE_NAME = "Biblyn"


def curl(method, url, data=None, auth=True):
    cmd = ["curl", "-sS", "-g", "-X", method, url]
    if auth:
        cmd += ["-H", "Authorization: Bearer PROXY_INJECTED"]
    for k, v in (data or {}).items():
        cmd += ["--data-urlencode", f"{k}={v}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        j = json.loads(r.stdout)
    except Exception:
        sys.exit(f"facebook: not JSON ({r.returncode}): {r.stdout[:200]}")
    if "error" in j:
        e = j["error"]
        sys.exit(f"facebook error {e.get('code')}/{e.get('error_subcode')}: {e.get('message')}")
    return j


def page():
    """The Biblyn Page and its Page token (memory only)."""
    pages = curl("GET", f"{API}/me/accounts?fields=id,name,access_token,tasks").get("data", [])
    hit = next((p for p in pages if p.get("name", "").lower().startswith(PAGE_NAME.lower())), None)
    if not hit:
        sys.exit("no Biblyn Page reachable: assign the Page to the system user (full control) and include "
                 "pages_show_list, pages_read_engagement, pages_manage_posts, publish_video in the token")
    return hit


def posted():
    if not LOG.exists():
        return {}
    return {json.loads(l)["project"]: json.loads(l) for l in LOG.read_text().splitlines() if l.strip()}


def preview(project):
    p = ig_post.PROJ / project
    if list(p.glob("out/slide*.jpg")):
        pv = ig_post.preview_carousel(project)
        return {"project": project, "type": "carousel", "files": pv["slides"], "on_github": pv["all_on_github"],
                "caption": pv["caption"]}
    pv = ig_post.preview(project)
    return {"project": project, "type": "video", "files": [pv["video_url"]], "on_github": pv["video_on_github"],
            "caption": pv["caption"]}


def post(project, again=False):
    if project in posted() and not again:
        sys.exit(f"{project} is already on the Page: {posted()[project].get('link')} (use --again to post twice)")
    pv = preview(project)
    if not pv["on_github"]:
        sys.exit("files are not on origin yet: commit and push first")
    pg = page()
    tok = pg["access_token"]
    if pv["type"] == "video":
        r = curl("POST", f"{VAPI}/{pg['id']}/videos", {"file_url": pv["files"][0], "description": pv["caption"],
                                                       "access_token": tok}, auth=False)
        pid = r.get("id")
        link = f"https://www.facebook.com/{pg['id']}/videos/{pid}"
    else:
        ids = []
        for url in pv["files"]:
            ids.append(curl("POST", f"{VAPI}/{pg['id']}/photos", {"url": url, "published": "false",
                                                                   "access_token": tok}, auth=False)["id"])
        data = {"message": pv["caption"], "access_token": tok}
        for i, x in enumerate(ids):
            data[f"attached_media[{i}]"] = json.dumps({"media_fbid": x})
        r = curl("POST", f"{VAPI}/{pg['id']}/feed", data, auth=False)
        pid = r.get("id")
        link = f"https://www.facebook.com/{pid}"
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"project": project, "id": pid, "link": link, "type": pv["type"], "page": pg.get("name"),
                            "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print("posted:", link)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("cmd", choices=["whoami", "preview", "post"]); a.add_argument("arg", nargs="?")
    a.add_argument("--approved", action="store_true"); a.add_argument("--again", action="store_true")
    x = a.parse_args()
    if x.cmd == "whoami":
        pg = page()
        print(json.dumps({"page_id": pg["id"], "name": pg.get("name"), "tasks": pg.get("tasks")}, indent=1))
    elif x.cmd == "preview":
        print(json.dumps(preview(x.arg), indent=1, ensure_ascii=False))
    elif x.cmd == "post":
        if not x.approved:
            sys.exit("refusing to post without --approved (the user must say yes to this exact post or plan first)")
        post(x.arg, x.again)


if __name__ == "__main__":
    main()
