#!/usr/bin/env python3
"""TikTok auto-poster (free, TikTok's official Content Posting API, direct file upload). Posts a finished video with
its caption. No token is ever in this file or in the repo: either the user saves TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET
and TIKTOK_REFRESH_TOKEN in the environment settings (each run then gets a 24 h access token kept in memory only), or a
network secret for open.tiktokapis.com is added by the proxy. Setup: video-studio/posting/TIKTOK_SETUP.md.
Nothing posts without the user's approval.

  python3 tools/tiktok_post.py whoami                       the connected creator, allowed privacy levels (read-only)
  python3 tools/tiktok_post.py preview <project>            exactly what would be posted (nothing is sent)
  python3 tools/tiktok_post.py post <project> --approved [--privacy SELF_ONLY|PUBLIC_TO_EVERYONE|...] [--draft]
  python3 tools/tiktok_post.py status <publish_id>          check a post that is still processing

Unlike Instagram, the video is uploaded from this machine (FILE_UPLOAD), so it does not have to be on GitHub.
Until TikTok audits the developer app, TikTok only allows SELF_ONLY (private) posts: --privacy defaults to the most
public level that whoami reports as allowed. --draft sends it to the TikTok inbox instead (finish posting in the app).
Each post is logged to video-studio/posting/tiktok_log.jsonl; a project already in the log is never posted twice
unless --again is given. Caption = the social.md description + up to 5 hashtags (TikTok limit 2200 characters).
"""
import argparse, datetime, json, os, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROJ = ROOT / "video-studio/projects"
LOG = ROOT / "video-studio/posting/tiktok_log.jsonl"
API = "https://open.tiktokapis.com/v2"
ORDER = ["PUBLIC_TO_EVERYONE", "FOLLOWER_OF_CREATOR", "MUTUAL_FOLLOW_FRIENDS", "SELF_ONLY"]


_TOKEN = None


def token():
    """TikTok access tokens last 24 h. If the user saved TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET and TIKTOK_REFRESH_TOKEN
    as environment variables (entered by the user in the environment settings, never in chat or in the repo), get a fresh
    access token for this run only: it stays in memory and is never printed or written. Otherwise fall back to a
    placeholder the cloud proxy replaces with a network secret saved for open.tiktokapis.com."""
    global _TOKEN
    if _TOKEN:
        return _TOKEN
    k, sec, rt = (os.environ.get(n) for n in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET", "TIKTOK_REFRESH_TOKEN"))
    if not (k and sec and rt):
        _TOKEN = "PROXY_INJECTED"; return _TOKEN
    r = subprocess.run(["curl", "-sS", "-X", "POST", f"{API}/oauth/token/", "-H", "Content-Type: application/x-www-form-urlencoded",
                        "--data-urlencode", f"client_key={k}", "--data-urlencode", f"client_secret={sec}",
                        "--data-urlencode", "grant_type=refresh_token", "--data-urlencode", f"refresh_token={rt}"],
                       capture_output=True, text=True)
    try:
        j = json.loads(r.stdout)
    except Exception:
        sys.exit(f"tiktok token refresh: not JSON ({r.returncode})")
    if "access_token" not in j:
        sys.exit(f"tiktok token refresh failed: {j.get('error')}: {j.get('error_description')} "
                 "(the refresh token lasts 365 days; if TikTok issued a new one, update TIKTOK_REFRESH_TOKEN)")
    if j.get("refresh_token") and j["refresh_token"] != rt:
        print("note: TikTok issued a new refresh token; run tools/tiktok_auth.py again on your computer and update "
              "TIKTOK_REFRESH_TOKEN in the environment settings", file=sys.stderr)
    _TOKEN = j["access_token"]
    return _TOKEN


def call(method, url, body=None):
    """curl with the access token (fresh from token(), or a placeholder the session proxy replaces)."""
    cmd = ["curl", "-sS", "-X", method, url, "-H", f"Authorization: Bearer {token()}",
           "-H", "Content-Type: application/json; charset=UTF-8"]
    if body is not None:
        cmd += ["--data-binary", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        j = json.loads(r.stdout)
    except Exception:
        sys.exit(f"tiktok: not JSON ({r.returncode}): {r.stdout[:300]} {r.stderr[-300:]}")
    e = j.get("error", {})
    if e.get("code") not in (None, "ok"):
        hint = " (the access token expired: TikTok tokens last 24 h, refresh it)" if "token" in e.get("code", "") else ""
        sys.exit(f"tiktok error {e.get('code')}: {e.get('message')} [log_id {e.get('log_id')}]{hint}")
    return j.get("data", {})


def creator():
    return call("POST", f"{API}/post/publish/creator_info/query/", {})


def files(project):
    p = PROJ / project
    vids = sorted([v for v in p.glob("svg/build*/*_post.mp4") if "draft" not in v.name], key=lambda f: (f.parent.name, f.name))
    if not vids:
        sys.exit(f"no *_post.mp4 in {project}")
    soc = p / "work/social.md"
    if not soc.exists():
        sys.exit(f"{project}: work/social.md missing (run tools/social.py first)")
    return vids[-1], soc


def caption(soc):
    s = soc.read_text()
    desc = re.search(r"\*\*Description[^\n]*\n\n(.*?)\n\n\*\*", s, re.S).group(1).strip()
    desc = re.sub(r"\s*Tell us in the comments\.?", "", desc)          # house rule: no comment prompts
    tags = re.search(r"\*\*Instagram hashtags[^*]*\*\*\s*(.*)", s)
    tags = " ".join((tags.group(1).split() if tags else [])[:5])
    cap = f"{desc}\n\n{tags}".strip()
    return cap[:2200]


def duration(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def posted():
    if not LOG.exists():
        return {}
    return {json.loads(l)["project"]: json.loads(l) for l in LOG.read_text().splitlines() if l.strip()}


def preview(project, privacy=None, info=None):
    v, soc = files(project)
    cap = caption(soc)
    out = {"project": project, "video": str(v.relative_to(ROOT)), "mb": round(v.stat().st_size / 1e6, 1),
           "seconds": round(duration(v), 1), "caption": cap, "caption_chars": len(cap)}
    if info is not None:
        allowed = info.get("privacy_level_options", [])
        out.update(account=info.get("creator_username"), allowed_privacy=allowed,
                   privacy=privacy or next((p for p in ORDER if p in allowed), "SELF_ONLY"),
                   max_seconds=info.get("max_video_post_duration_sec"))
    return out


def post(project, privacy=None, draft=False, again=False, aigc=True):
    if project in posted() and not again:
        sys.exit(f"{project} is already posted: {posted()[project].get('publish_id')} (use --again to post it twice)")
    info = creator()
    pv = preview(project, privacy, info)
    if pv["privacy"] not in pv["allowed_privacy"] and not draft:
        sys.exit(f"privacy {pv['privacy']} is not allowed for this account now; allowed: {pv['allowed_privacy']}")
    if pv.get("max_seconds") and pv["seconds"] > pv["max_seconds"]:
        sys.exit(f"video is {pv['seconds']} s; this account may post at most {pv['max_seconds']} s")
    v = ROOT / pv["video"]
    size = v.stat().st_size
    src = {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": size, "total_chunk_count": 1}   # < 64 MB: one chunk
    if draft:
        init = call("POST", f"{API}/post/publish/inbox/video/init/", {"source_info": src})
    else:
        init = call("POST", f"{API}/post/publish/video/init/", {"source_info": src, "post_info": {
            "title": pv["caption"], "privacy_level": pv["privacy"], "disable_comment": bool(info.get("comment_disabled")),
            "disable_duet": bool(info.get("duet_disabled")), "disable_stitch": bool(info.get("stitch_disabled")),
            "video_cover_timestamp_ms": 1500, "is_aigc": aigc}})
    pid, up = init["publish_id"], init["upload_url"]
    print("publish", pid, "uploading", pv["mb"], "MB...")
    r = subprocess.run(["curl", "-sS", "-X", "PUT", up, "-H", "Content-Type: video/mp4",
                        "-H", f"Content-Range: bytes 0-{size - 1}/{size}", "--data-binary", f"@{v}", "-w", "%{http_code}"],
                       capture_output=True, text=True)
    if not r.stdout.strip().endswith(("200", "201", "206")):
        sys.exit(f"upload failed: {r.stdout[-300:]} {r.stderr[-300:]}")
    st = wait(pid)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"project": project, "publish_id": pid, "status": st.get("status"), "privacy": None if draft else pv["privacy"],
                            "post_ids": st.get("publicaly_available_post_id", []), "account": pv.get("account"), "draft": draft,
                            "at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}) + "\n")
    ids = st.get("publicaly_available_post_id") or []
    link = f"https://www.tiktok.com/@{pv.get('account')}/video/{ids[0]}" if ids else "(private or draft: no public link)"
    print("posted:", st.get("status"), link)


def wait(pid):
    delay = 5
    for _ in range(40):   # TikTok processes the upload (usually under 2 min)
        st = call("POST", f"{API}/post/publish/status/fetch/", {"publish_id": pid})
        s = st.get("status")
        if s in ("PUBLISH_COMPLETE", "SEND_TO_USER_INBOX"):
            return st
        if s == "FAILED":
            sys.exit(f"tiktok could not publish: {st.get('fail_reason')}")
        time.sleep(delay); delay = min(delay * 2, 20)
    sys.exit(f"still processing; check later with: python3 tools/tiktok_post.py status {pid}")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("cmd", choices=["whoami", "preview", "post", "status"]); a.add_argument("arg", nargs="?")
    a.add_argument("--approved", action="store_true"); a.add_argument("--again", action="store_true")
    a.add_argument("--draft", action="store_true"); a.add_argument("--privacy", choices=ORDER)
    a.add_argument("--no-aigc", action="store_true", help="do not label the post as AI-generated")
    a.add_argument("--offline", action="store_true", help="preview without asking TikTok for the account")
    x = a.parse_args()
    if x.cmd == "whoami":
        print(json.dumps(creator(), indent=1))
    elif x.cmd == "preview":
        print(json.dumps(preview(x.arg, x.privacy, None if x.offline else creator()), indent=1, ensure_ascii=False))
    elif x.cmd == "status":
        print(json.dumps(call("POST", f"{API}/post/publish/status/fetch/", {"publish_id": x.arg}), indent=1))
    elif x.cmd == "post":
        if not x.approved:
            sys.exit("refusing to post without --approved (the user must say yes to this exact post or plan first)")
        post(x.arg, x.privacy, x.draft, x.again, not x.no_aigc)


if __name__ == "__main__":
    main()
