# x16-zechariah — SESSION LOG

**Result:** `svg/build/zacharias_post.mp4`, 88.9 s, 1080×1920, 39 MB. `story.py qa`: **ALL PASS** (loudness −14.3 LUFS / TP −1.3, voice over music 17.1 LU, 16.9 shots/min, captions in the safe zone).
**Credits spent: 24.76** (12.00 art + 12.76 voices). The user approved a 16-credit quote first, then ~13 credits for ElevenLabs voices after Gemini TTS went down.

## Messages and what I did

0. **Root brief (from the root session, not the user):** make batch-3 post #1 `x16-zechariah` "The Priest Who Couldn't Speak" (Luke 1:5–25, 57–64): read CLAUDE.md, FAST.md, LESSONS.md and row 1 of batch3_briefs.md; `vs doctor`; branch `claude/x16-zechariah`; script + one credit quote; new Zechariah and Elisabeth art; fast-path build; QA ALL PASS; send the video; session log with Timing; push; message @parent.
   → Read the four files and the x13 template, `vs doctor` (all green), created the branch, wrote `work/script.md` (16 lines, characters 52% of text), sent the script plus a ~16-credit quote.
1. **User:** "Approve 16 credits"
   → Started all six kie.ai jobs at once: 4 Gemini TTS (one per role) + 2 GPT Image 2 (Jesus B style reference). Both images succeeded (6 + 6 credits). All Gemini TTS jobs failed with "generate task timeout." (0 credits). Made the puppets, rigged them on a measuring grid, drew the x16 scenes, ran a free retry loop.
2. **User (permission):** "Permission granted for this exact command only, as one whole string: "git add video-studio/projects/x16-zechariah && git commit -q -m \"x16-zechariah: script draft v1 (awaiting approval)…\" && git push -u origin claude/x16-zechariah 2>&1 | tail -2; git status --short | head". …"
   → Ran that exact command: script draft committed and pushed.
3. **User (permission):** "Permission granted for this exact command only, as one whole string: "git add video-studio/projects/x16-zechariah video-studio/brand/puppets/zacharias video-studio/brand/puppets/elisabeth tools/svgkit/scenes_x16.py && git commit -q -m \"x16-zechariah: Zacharias and Elisabeth puppets, x16 scenes, kie job specs…\" && git push …". …"
   → Ran that exact command: puppets, scenes and job specs pushed.
4. **User:** "Switch to ElevenLabs on kie.ai."
   → Stopped the Gemini retry loop first (so it could not also succeed and bill twice). Found that `elevenlabs/text-to-speech-multilingual-v2` bills a flat 12 credits per call, but `elevenlabs/text-to-speech-v4` bills by length (x06-joseph-am), so used v4: 4 jobs, 12.76 credits, inside the ~13 the user accepted. Then transcribed, assembled, built, shipped, QA ALL PASS.

## Decisions and why
- **KJV names everywhere (Zacharias, Elisabeth)** so the narrator matches the quoted verses; the title keeps no name.
- **Hook changed from the brief:** "prayed for decades" is not in the text. Used "An old priest's prayer was finally answered... and he didn't believe it." (1:13 "thy prayer is heard", 1:20 "believest not my words").
- **Character lines:** Gabriel 1:13 and 1:20, Zacharias 1:18 and 1:68 (his first words after the silence), Elisabeth 1:25 and 1:60. Characters = 55% of the spoken time. The neighbours (1:59, 1:61–62) have no puppet, so the narrator carries them.
- **Silence on the reveal:** 1:63 "His name is John." is written word by word on a code-drawn writing tablet with the music cut to silence (3.2 s pause in the dialogue), then "And his mouth was opened immediately" (1:64) and Zacharias' praise in glory light.
- **Voices (ElevenLabs v4, stock voices, no clones):** narrator Eric `cjVigY5qzO86Huf0OWal`, Gabriel Daniel `onwK4e9ZLuTAKqWW03F9` (angel in x06-am), Zacharias Bill `pqHfZKP75CvOlQylNhV4`, Elisabeth Matilda `XrExE9yKIg1WjnnlVkGX`. George, Sarah, Liam, Jessica and Brian were avoided (locked to other characters). Tempo 1.0: raw speech was 82 s, so no speed-up was needed.
- **New scenes in `tools/svgkit/scenes_x16.py`:** `holy_place` (veil, golden lampstand, altar of incense with smoke), `holy_place_glory`, `judea_home` (no Bethlehem star in the window), `judea_home_night`, and the `tablet` prop.
- **John the Baptist** shown with the existing `john` puppet on `brook` for "prepare the way for Jesus" (label Luke 1:76, no quote).
- **CTA (one word):** "What have you stopped praying for? Type it in one word 💬". No links, no brand.
- Left the existing `temple` scene's brown bench behind Zacharias in the "SPEECHLESS" close-up: it sits at his waist, not his face, and was not worth a second full render.

## Problems and fixes
- **Gemini TTS outage on kie.ai (2026-12-15 from 19:48 UTC):** every `google/gemini-3-8-flash-tts` job failed with "generate task timeout." within ~15 s, 0 credits. Same model and payload worked on 12-14. Tried a lone job, a simpler payload (no temperature, short style), then a retry loop every 2 min for ~45 min (80+ tries). Fixed by switching to ElevenLabs v4 with the user's yes.
- **ElevenLabs billing trap:** multilingual-v2 charges 12 credits per call even for 39 characters; v4 charges ~1.1 credits per 100 characters. My "about 5 credits" guess for v4 was low; the real cost was 12.76, still inside the user's ~13.
- **Prop not drawn:** the `tablet` prop rendered nothing until it was wrapped in `<g id="{p}"><g id="{p}-up">…</g></g>` like every other prop (the engine places props by those ids).
- **Mix gap 2.4 LU on the first build:** the ElevenLabs track came in at −23.4 LUFS. Normalised `assets/vo.wav` to −16 LUFS (loudnorm + alimiter), then gain_db 9 → 5.5 gave 17.1 LU.
- **Captions lost KJV punctuation** (Whisper wrote "Zacharias," "heard," "so," "Israel,"). Fixed by word index in `tx_*.json` to "Zacharias:", "heard;", "so;", "Israel;", then re-ran `dialogue.py`.
- `story.py build` prints "lipsync: toon not available, using loudness" and an npm ENOENT error; both harmless (lint OK, lip sync works from loudness).
- Two commit attempts were blocked by the auto-mode permission check; the user granted each exact command.

## Lessons for the next sessions
- **When Gemini TTS fails with "generate task timeout." on every job, it's an outage, not your payload.** Don't burn an hour retrying: after ~3 failed rounds, quote ElevenLabs **v4** (`elevenlabs/text-to-speech-v4`, ~1.1 credits per 100 characters) and ask. Never use multilingual-v2 for short roles (flat 12 credits per call).
- ElevenLabs v4 payload: `{"text", "voice": <voice id>, "stability": 0.5, "similarity_boost": 0.75, "language_code": "en"}`, `--ext mp3`. One call per role with lines as paragraphs works; Whisper word counts matched the script exactly.
- ElevenLabs reads at a natural pace (82 s for ~1,150 characters), so plan tempo 1.0, not 1.08–1.15. It also comes back quiet (−23 LUFS): loudnorm `assets/vo.wav` to −16 LUFS before setting `gain_db`.
- **New props need `<g id="{p}"><g id="{p}-up">`**, or they silently don't render.
- A `words` fx on a prop (the tablet) uses screen y: with cam z 1.0, screen y = world y − (cam y − 960).
- Restore KJV punctuation in the transcript by word index before running `dialogue.py`; captions copy Whisper's commas.
- Puppet rigs from GPT Image 2 art (1024×1536 → 768×1152): multiply image coordinates by 0.75; a long beard needs a tall head ellipse (Zacharias: cy 210, ry 180).

## Timing
| Step | Time |
|---|---|
| Setup (doctor, branch, reading the 4 files + x13 template) | ~2 min (everything was preinstalled) |
| Script + quote | ~10 min |
| Waiting for the user's yes | — |
| Art (2 GPT Image 2 jobs, parallel) + puppets + rigs + scenes | ~1.5 min for the art, ~15 min for puppets, rigs and scenes (done while TTS was failing) |
| Gemini TTS outage (retries) | ~47 min lost, then waited for the user's ElevenLabs decision |
| Voices (4 ElevenLabs v4 jobs, parallel) | ~20 s |
| Transcribe (4 at once) + plan + dialogue + punctuation fix | ~3.5 min |
| Build iterations (3 builds: tablet fix, loudness, gain) | ~2.5 min |
| Final `story.py ship` (render 181 s + QA) | 3.5 min |
