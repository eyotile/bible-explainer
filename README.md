# Bible Explainer

Standalone video project: illustrated Bible explainer reels built in code (HyperFrames + Video Studio).
Not part of Hyperscale.

- Projects: `video-studio/projects/<name>/` (raw, work, out, assets)
- Style and brand rules: `video-studio/style/`

## Daily flow (5 stories a day)

1. Pick the next 5 rows in `video-studio/style/stories.md`.
2. `vs new sNNN-slug` per story, pull the passage with `tools/verse.py`.
3. Write `work/script.md` by `video-studio/style/script-flow.md`; quotes verbatim from KJV. Approve.
4. Storyboard stills (character sheets + one still per beat) on kie.ai GPT Image 2 via `tools/kie.py`. Quote first.
5. Narration on kie.ai ElevenLabs v4 via `tools/kie.py`. Transcribe for word timings.
6. Assemble in code (HyperFrames): push-ins, pose swaps, KJV verse box, stickers, tracker, music, SFX. Render 16:9 + 9:16.
7. Mark the story posted in `stories.md`. Spend is logged per project in `work/kie_log.jsonl`.

Data: `data/kjv` (KJV, public domain; JSON from aruljohn/Bible-kjv, MIT).
