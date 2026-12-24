# TikTok auto-posting setup (free, one time)

The poster is `tools/tiktok_post.py`. It uses TikTok's official Content Posting API and uploads the video file directly,
so unlike Instagram it does not need GitHub. Nothing here costs money.

## 1. Create the TikTok app (about 15 min)
1. Go to developers.tiktok.com and log in with the **Biblyn TikTok account**. Open *Manage apps*, then *Connect an app*.
2. Fill in the app details:
   - **Name:** "Biblyn Poster"
   - **Category:** Entertainment
   - **Icon:** the Biblyn logo
   - **Description:** "Posts Biblyn's own Bible animation videos to our TikTok account."
   - **Terms of Service URL and Privacy Policy URL:** TikTok requires both. Any public page of yours works.
3. **Platform:** Web. **Website URL:** your public page.
4. **Add products:**
   - **Login Kit.** Set the Redirect URI to `https://github.com/eyotile/bible-explainer`.
   - **Content Posting API.** Turn on **Direct Post**.
5. **Scopes:** user.info.basic, video.publish, video.upload.
6. Submit the app. While it is in review, use the **Sandbox** tab and add the Biblyn account as a target user, so you can test.

## 2. Sign in once (on your own computer)
Run `python3 tools/tiktok_auth.py` and follow the prompts. Your Client key and secret are typed there, never into chat.

When it finishes, add the three values it prints as **environment variables** in this cloud environment's settings
(session title bar → environment → Edit):
- `TIKTOK_CLIENT_KEY`
- `TIKTOK_CLIENT_SECRET`
- `TIKTOK_REFRESH_TOKEN`

Then start a new session. Each post run swaps the refresh token for a 24-hour access token that stays in memory only.
The refresh token lasts 365 days.

## 3. Audit, for public posts
Until TikTok audits the app, every post is **private (SELF_ONLY)**, and only a few accounts can post per day. To go
public, request the Content Posting API audit in the developer portal. The audit is free; TikTok asks for a short demo
of the posting flow.

`whoami` shows which privacy levels are allowed right now. `post` picks the most public allowed level unless you pass
`--privacy`.

## Commands
- `python3 tools/tiktok_post.py whoami`: the connected creator and allowed privacy levels.
- `python3 tools/tiktok_post.py preview x36-bartimaeus`: shows the file, length, caption and privacy. Nothing is sent.
- `python3 tools/tiktok_post.py post x36-bartimaeus --approved`: posts, but only after the user's yes.
- Add `--draft` to send the video to the TikTok inbox instead, and finish posting in the app.

Posts are logged in `video-studio/posting/tiktok_log.jsonl`, and the same project is never posted twice.
Videos are labelled AI-generated (`is_aigc`) by default, because they use AI voices and art. Pass `--no-aigc` to turn this off.
