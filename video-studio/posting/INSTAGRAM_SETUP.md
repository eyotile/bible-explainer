# Instagram auto-poster: one-time setup (free)

Uses Meta's official Instagram API with Instagram Login. No paid service, no file hosting (Instagram reads the video
and cover from the public GitHub repo).

1. developers.facebook.com → **My Apps → Create app**. Use case: **"Manage messaging & content on Instagram"**.
   Name it e.g. "Biblyn Poster". Keep it in **Development** mode (that is enough to post to your own account).
2. In the app: **App roles → Roles → Add people → Instagram Tester** → enter `biblyn_story`.
   Then in the Instagram app (biblyn_story): Settings → **Website permissions → Apps and websites → Tester invites → Accept**.
3. In the app: **Instagram → API setup with Instagram login → Generate access tokens → Add account** → log in as
   biblyn_story and allow **instagram_business_basic** and **instagram_business_content_publish**. Copy the token.
4. Paste the token ONLY into the secure "network secret" form Claude opens (host `graph.instagram.com`,
   Authorization: Bearer). Never paste it into chat or a file.
5. Test: `python3 tools/ig_post.py whoami` should print biblyn_story.

The token lasts about 60 days. Generate a new one the same way and save it in the same form when it expires
(`whoami` fails with error 190).

Posting: `python3 tools/ig_post.py preview <project>` → user approves → `post <project> --approved`.
Scheduling: the root session creates one scheduled task per slot in `instagram_plan.json` after the user approves
the plan; each task runs `post <project> --approved` and logs the permalink in `instagram_log.jsonl`.
