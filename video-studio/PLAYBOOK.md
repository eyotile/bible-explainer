# Playbook: making a Bible Explainer video (the Christmas v2 standard)

The reference projects are `x06-joseph`, `x07-night-shift`, `x08-gifts`, `x09-simeon` and `x10-immanuel` (all at v2) and `x05-no-room`. Copy the one closest to your idea.

## 1. Script (get the user's approval before anything paid)
- **Length:** about 1:30. Spoken text runs about 230–260 words at the narrator's pace, plus silent beats.
- **Hook (0–3 s):** a mystery line or a question ("One of the three gifts was used to bury the dead…").
- **Structure:** hook, then the story in 5–8 beats, then the turn to the viewer ("Maybe you…"), then the comment question.
- **Speech:** characters carry about 40–50% of it, each in a short line (2–10 words) in their own voice. The narrator only links scenes.
- **Scripture:** at least one KJV verse, shown word by word with its reference label. Check every factual claim against the text (see LESSONS).
- **Comment card:** one easy action ("Type ME", "one word", "first letter", an emoji). No links and no brand.
- **Post caption:** goes in `work/caption.txt` with the verse, the question and hashtags.

## 2. Cast
- Use the puppets that exist: `ls video-studio/brand/puppets`.
- **A new character:** quote 6 credits per image, then:
  - generate with `gpt-image-2-image-to-image` using the Jesus B style reference (its URL is in `brand/jesus_design/work/kie_log.jsonl`, name `jesus_b`)
  - run `python3 tools/make_puppet.py <png> <name> [--size WxH] [--keep head box]`
  - fix `rig.json` (head ellipse, neck, eyes, mouth) on a measuring grid
  - check it in a short test build

## 3. Voices (`brand/voices/voices.md`)
- **Model:** Gemini 3.8 Flash TTS on kie.ai, run with `tools/kie.py <proj> vo_<who> google/gemini-3-8-flash-tts <json> --ext wav`.
- **Requests:** one request per role, with every line of that role as its own paragraph. Keep the base style sentence and add the emotion for the line.
- **Check every take:** anything under 1 s failed, so redo it once.
- **Transcribe:** `vs transcribe assets/vo_<who>.wav -o work/tx_<who>`. Remove Whisper's invented words, or use `tools/align.py`.
- **Assemble:** `python3 -I tools/dialogue.py . work/plan.json` (lines in script order, each with its pause). Fix wording in `work/vo_tx.json`.

## 4. Story file (`svg/<name>.yaml`)
- **Settings:** `caption_style: story`, an `emph` list (quote yes/no), `tail: 3.6`, and `outro: {comment: "..."}`.
- **Music:** `music: synth:` with one mood per beat. The moods are in `tools/svgkit/synth.py`, for example tears, sad, warm, tense, promise, rise, slowmo, epic, triumph, end, silent_night, silent_night_full, dread, prophecy, war, void, dream, glory and tender. Use `gain_db` / `cap` only if the voice gap stays at least 15 LU.
- **Callouts:** `words` (verse), `slam`, `stamp`, `fade`, `grow`, `type`, `icons`, `counter`, `map`, `timeline` and `grey`. Use `@word#n` cues.
- **Shots:**
  - a `talk` act on whoever speaks, plus `happy`/`sad`/`look`/`nod` and, for Jesus only, arm gestures such as `welcome`
  - fx: `rays`, `motes`, `twinkle`, `rain`
  - `cut: hard` on punchy beats
  - shot ids must not be yes/no/story

## 5. Build, look, ship (see FAST.md)
- `python3 tools/svgkit/story.py build <name>.yaml`: lint must show 0 errors. Look at `preview_sheet.jpg`, fix, rebuild (cached, seconds).
- `story.py ship <name>.yaml`: final render + QA in one call, until ALL PASS. Render the full video once.
- Then look at a contact sheet of the finished video, a frame every 8 s, as a person would.

## 6. Deliver
- Send the video to the user, with what's in it, the credits spent and any accuracy notes.
- If the user wants it on Google Drive: run `vs deliver` with `video-studio/style/delivery.json`.
- Write `work/SESSION_LOG.md`, commit, push your branch and message `@parent` (see CLAUDE.md).
