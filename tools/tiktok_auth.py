#!/usr/bin/env python3
"""One-time TikTok sign-in, run on YOUR OWN computer (not in a Claude session), so no secret passes through chat.

  python3 tools/tiktok_auth.py

It asks for the app's Client key and Client secret (from developers.tiktok.com, typed here, never saved), prints a
TikTok sign-in link, and asks you to paste the address your browser lands on after you approve. It then prints your
refresh token (valid 365 days). Save these three in the cloud environment's settings as environment variables:
TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN. Then start a new session; tools/tiktok_post.py uses them.
Needs only Python 3 (standard library).
"""
import getpass, json, secrets, urllib.parse, urllib.request

REDIRECT = "https://github.com/eyotile/bible-explainer"   # must match the Redirect URI saved in the TikTok app (Login Kit)
SCOPES = "user.info.basic,video.publish,video.upload"

key = input("TikTok Client key: ").strip()
sec = getpass.getpass("TikTok Client secret (hidden): ").strip()
state = secrets.token_urlsafe(16)
url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode(
    {"client_key": key, "scope": SCOPES, "response_type": "code", "redirect_uri": REDIRECT, "state": state})
print("\n1) Open this link, sign in with the Biblyn TikTok account and approve:\n\n" + url)
print("\n2) Your browser then opens the GitHub page. Copy the WHOLE address from the address bar and paste it here.")
back = input("\nAddress: ").strip()
q = urllib.parse.parse_qs(urllib.parse.urlparse(back).query)
if q.get("state", [""])[0] != state:
    raise SystemExit("that address is not from this sign-in (state does not match); run the script again")
if "code" not in q:
    raise SystemExit(f"no code in the address: {q.get('error_description') or q.get('error') or 'start again'}")
body = urllib.parse.urlencode({"client_key": key, "client_secret": sec, "code": q["code"][0],
                               "grant_type": "authorization_code", "redirect_uri": REDIRECT}).encode()
req = urllib.request.Request("https://open.tiktokapis.com/v2/oauth/token/", data=body,
                             headers={"Content-Type": "application/x-www-form-urlencoded"})
j = json.loads(urllib.request.urlopen(req).read())
if "refresh_token" not in j:
    raise SystemExit(f"TikTok refused: {j.get('error')}: {j.get('error_description')}")
print("\nSigned in. Scopes granted:", j.get("scope"))
print("\nSave these 3 as environment variables in the cloud environment settings (never paste them into chat):")
print("  TIKTOK_CLIENT_KEY      =", key)
print("  TIKTOK_CLIENT_SECRET   = (the secret you typed above)")
print("  TIKTOK_REFRESH_TOKEN   =", j["refresh_token"])
print(f"\nThe refresh token lasts {int(j.get('refresh_expires_in', 0)) // 86400} days.")
