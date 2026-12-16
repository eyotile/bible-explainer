# Instagram auto-poster: setup (free, done Dec 2026)

Meta app "Biblyn Poster" (use case: Manage messaging & content on Instagram, API setup with **Unified login**),
business portfolio **Biblyn** (free), Instagram account **biblyn_story** as Instagram Tester.
Token: a **system-user access token** (never expires) from business.facebook.com/settings → Users → System users →
Generate new token (app Biblyn Poster; instagram_basic, instagram_content_publish, pages_show_list,
pages_read_engagement). Assets assigned to the system user: biblyn_story (+ the Biblyn Page).

## Where the token lives
Never in chat or files. Cloud environment settings → **Network secrets**:
- Host: `graph.facebook.com`
- Header: `Authorization`
- Value: `Bearer <token>`
A new session picks it up; the proxy adds it to every request the tool sends to graph.facebook.com.

## Use
1. `python3 tools/ig_post.py whoami` → must print biblyn_story (saves the account id in `ig_config.json`).
2. `python3 tools/ig_post.py preview <project>` → show the user the caption, video and cover.
3. After the user's yes: `python3 tools/ig_post.py post <project> --approved` → logs the permalink in `instagram_log.jsonl`.
4. Schedule: after the user approves `instagram_plan.json`, create one scheduled task per slot (post_at_utc) that runs
   step 3 for that project. Video and cover must be pushed to main first (Instagram reads them from raw GitHub URLs).
If Instagram rejects the raw GitHub video URL (content type), switch the tool to the resumable upload
(rupload.facebook.com, same token) before posting.
