# Fast path: one post, start to finish

> **Before writing any script:** read playbook v2 at the top of `video-studio/research/instagram_inspiration.md`. Pick a format (defiant dialogue about 32 s, KJV confession, or wordless moment), put a voice hook at 0.0 s, and use a dipping music bed at −14 LUFS.

Read this, `CLAUDE.md` and `LESSONS.md`. That is enough. Do **not** read old SESSION_LOGs: their lessons are already in LESSONS.md. Open one only when you copy that project's YAML as a template.

## Post quality rules (user rule for ALL posts, Dec 2026)
The user wants: "perfect animation, no glitch, no scratch, accurate movement, no graphic cut, background music that goes with the story, SFX where needed, motion graphics." Every post must meet all of these before delivery. Template: `projects/x29-psalm51/work/make_yaml_v3.py`.
- **Smooth, clean picture:** set `twos: false` (no 15 fps stepping) and `grain: false` (the paper grain reads as scratches).
- **Soft cuts:** use the default 0.25 s dissolve everywhere. Use `cut: hard` only on 1–2 punch beats (a reveal, "Thou art the man").
- **No clipped titles:** for a slam/stamp/grow title, `len(text) × 0.85 × size × peak ≤ 980`, where peak is slam 2.4, stamp 1.8, grow 1.2. Split long lines into two callouts.
- **No titles over the next shot:** a callout's `to` + 0.3 s must end before its shot's cut. Check this in the generator.
- **Accurate movement:** never `move` a character without `walk`, and no gliding animals. Keep props continuous between shots (a crown on the ground stays there). Never put a throne back or a bright prop directly behind a head: offset the close-up. Keep animals and props out of the caption band (y > 1480).
- **Lip sync:** the toon CLI must be installed (`npm install --prefix /tmp/claude-0/s/931813688050/scratchpad/toon @anime-studio/cli@0.6.2`). Otherwise mouths fall back to loudness flapping.
- **Music that follows the story:** give each beat its own `synth` mood (e.g. warm → tense → dread → sad → tears → promise → glory → end). Use `duck_ratio` ~2.5 and set `gain_db` so the gap is ~15.5–16 LU, so the bed stays audible under the voice. Use `silence` right before the biggest line.
- **SFX:** whoosh/swish on scene changes; taiko/impact/toll on a punch word; heartbeat for guilt or fear; riser into a reveal; bell/sparkle on grace. Use about one SFX every 4–6 s, never on top of a quoted verse word.
- **Motion graphics in every post:** icons (list `[icon, label, time]`, needs `from`), a map line for travel, `type` for time cards, `grey` for a sin beat, a `burst`/`sparkle` on a title, and a `words` verse (white) for the KJV quote. Add new icons in the project's `scenes_<project>.py` (`explainer.ICONS.setdefault`).
- **Check before delivery:** besides QA ALL PASS, look at a dense contact sheet (3 fps over the whole video) for clipped titles, props behind heads, lingering callouts, popping props and black shots.

## 1. Setup (preinstalled by the environment; if `vs doctor` shows a gap, run this, ~35 s, safe to repeat)
```bash
bash tools/setup.sh
```

## 2. Script and quote (one message to the user)
- Copy the closest finished project's `svg/<name>.yaml` and `work/plan.json` as the template (story: x12/x13; kids quiz: x15).
- Write `work/script.md`: hook, 5–8 beats, viewer turn, comment question, about 1:30, characters ≥ 40% of speech, KJV quotes exact.
- Quote: Gemini TTS ≈ 0.27 credits per 100 characters, new puppet art 6 credits each. Ask for one yes covering everything.

## 3. Voices (one batch)
- One kie.ai request per role, all roles started together. Plan tempo 1.08–1.15 (Gemini reads ~20% long).
- Word times for each role first: `vs transcribe assets/vo_<who>.wav -o work/tx_<who>` (run all roles at once with `&` and `wait`).
- Then assemble: `python3 tools/dialogue.py video-studio/projects/<project> video-studio/projects/<project>/work/plan.json`.

## 4. Build, look, fix (fast loop: ~20 s a build, 1 s when only the YAML changed)
```bash
python3 tools/svgkit/story.py build svg/<name>.yaml      # compile (cached) + 4 s lint + preview sheet
```
Look at `svg/build/preview_sheet.jpg`. Fix the YAML and build again. Set `music.gain_db` from the printed `mix.gap` (target 16–18) **before** rendering.
Run `story.py check` (~50 s, full layout check) only if text placement looks wrong.

## 5. Ship (one call, ~3.5 min for 90 s)
```bash
python3 tools/svgkit/story.py ship svg/<name>.yaml       # build + final render + QA + keyframes
```
Read `qa_report.md` (must be ALL PASS) and look at `qa_keyframes.jpg`. Render the full video **once**; do not render drafts to check things a preview sheet shows.

## 6. Caption
Write `work/caption.txt` for the post: the hook line, the key verse quoted exactly with "(Book c:v, KJV)" (check it with `python3 tools/verse.py "<ref>"`), one or two sentences of story, the CTA, then hashtags. No links or brand. Template: `video-studio/projects/x13-ruth-naomi/work/caption.txt`. The root uploads it to Drive with the video.

## 7. Thumbnail and social text (mandatory for every finished post)
Every post goes to Instagram Reels and YouTube Shorts, so every post ships with a 9:16 thumbnail and one short description for both:
```bash
python3 tools/social.py <project> --t <sec> --focus <x>,<y> --zoom 1.4 --title "2-5 word hook" --tag "Book 1:2" [--kids] --yt-title "Hook-style title #Shorts"
```
- Pick the frame from `qa_keyframes.jpg`: one clear face, the strongest emotion, no verse card. `--focus` is that face in the video (1080×1920 px).
- Title: 2-5 words, the hook, never a quiz answer. Kids' quizzes use `--kids`.
- Look at `svg/build/<name>_thumb.jpg` (face above the title, no stray caption text), then read `work/social.md` and fix anything that reads oddly.
- Commit both. The root uploads them to the post's Drive folder with the video.

## 8. Post to Instagram (after the user has watched it and said yes)
All Bible Explainer posts go to ONE Instagram account, **biblyn_story**, through `tools/ig_post.py` (setup and token:
`video-studio/posting/INSTAGRAM_SETUP.md`; the token is a Network secret, never ask for it).
1. Push the post, thumbnail and `work/social.md` to your branch first (Instagram reads them from GitHub).
2. `python3 tools/ig_post.py preview <project>`: show the user the caption and send them the thumbnail.
3. Ask one question: **"Post to Instagram now, or schedule it for the next 03:00 Ethiopia time (19:00 US East)?"**
   Nothing is posted without an explicit yes to this exact post. Approving the video is not approval to post.
4. Now: `python3 tools/ig_post.py post <project> --approved`. Scheduled: `send_later` a message to this session at the
   slot that runs that same command. Report the permalink.
5. If the project is already in `video-studio/posting/instagram_plan.json`, the root session schedules it: don't
   post it yourself unless the user asks. The tool refuses anything already on the account (log + live check).
6. Commit `video-studio/posting/instagram_log.jsonl` with your session log.

## 9. Finish
Write `work/SESSION_LOG.md` (CLAUDE.md format), commit, push `claude/<project>`, message `@parent`.

## What is faster now and why (Dec 2026)
| Step | Before | Now |
|---|---|---|
| Setup | ~5 min, often blocked for permission | `tools/setup.sh`, ~35 s; skipped steps cost 0 |
| Rebuild after a YAML edit | ~3 min (compile 23 s + browser check 152 s + sheet 17 s) | ~20 s; compile 0.8 s when audio is unchanged |
| Final render | ~4 min | ~3 min: raster puppets, rain pattern, headless shell |
| QA | 60 s | 23 s (parallel decodes) |
| Commands per iteration | 4–5 | 1 (`ship`) |
