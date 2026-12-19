# Fast path: one post, start to finish

> **Before writing any script:** read playbook v2 at the top of `video-studio/research/instagram_inspiration.md`. Pick a format (defiant dialogue about 32 s, KJV confession, or wordless moment), put a voice hook at 0.0 s, and use a dipping music bed at −14 LUFS.

> **User standard for EVERY post (Dec 19, set by the user, not optional):** the format is a narrator voice-over plus characters who speak with real lip sync, 60–120 s (2 min max). Bright, colourful and pleasant, never dim or "cozy" navy. On top of that:
> 1. **No glitches, no scratches:**
>    - Set `grain: false` (the paper grain reads as scratches) and `twos: false` (12 fps stepping reads as choppy).
>    - Never rotate a puppet into a sideways close-up; frame a lying puppet only in medium or wide shots.
>    - No props popping in from nowhere; no static flames: put `fx: fire` on campfires and `float` on large fire.
> 2. **Accurate movement:**
>    - Whenever a character changes place, pair the `move` with `walk` (use `style=tired` or `sneak` to suit the mood).
>    - Line positions up across a cut.
> 3. **No ugly cuts:**
>    - **Never dissolve between two shots of the same set, or between two shots that both show the same character at different sizes.** The 0.25 s dissolve ghosts two trees or two people. Use a clean cut, or merge the two shots into one continuous camera move.
>    - Dissolve only into or out of a shot without characters, or as a match dissolve with the character at the same place and size.
> 4. **Music that follows the story:** a continuous score whose mood changes on each story beat (`music.synth` cues), audible but ducked. Aim for a 15–16 LU voice gap, never silent.
> 5. **SFX where the story needs them:**
>    - Ambience under every place (desert wind, campfire crackle, dawn birds).
>    - Foley for actions (footsteps, thuds).
>    - A sting for each supernatural moment (shimmer, bell).
>    - Big hits for the key events.
> 6. **Motion graphics:**
>    - At least one per 15 s: a map route (`fx: map`), kinetic word stamps or slams, a growing key phrase, scripture labels, plus rays and motes for light.
>    - The camera always drifts (z or x change) on every shot.
> 7. **Before delivering, check movement at 10 fps** around every transition and move (ffmpeg strips), not only the 1-fps sheet.

Read this, `CLAUDE.md` and `LESSONS.md`. That is enough. Do **not** read old SESSION_LOGs: their lessons are already in LESSONS.md. Open one only when you copy that project's YAML as a template.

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
