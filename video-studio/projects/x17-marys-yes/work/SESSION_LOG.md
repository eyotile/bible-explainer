# x17-marys-yes "Be It Unto Me" (Luke 1:26–38): session log

**Result:** `svg/build/marys_yes_post.mp4`: 1:29.75 (89.75 s), 1080×1920, 35.7 MB. QA ALL PASS (also after the re-encode). Keyframes checked by eye.
**Credits spent:** 36.0 (three ElevenLabs multilingual-v2 jobs at 12 each). 0 on Gemini: 53 attempts all failed with 524, 0 credits.
**Branch:** `claude/x17-marys-yes`.

## Messages and what I did
1. **Root brief** (from the root session, not the user): make batch 3 post #2 `x17-marys-yes`, "Be It Unto Me", Luke 1:26–38; read only CLAUDE.md, FAST.md, LESSONS.md and row 2 of batch3_briefs.md; script → one message with the credit quote → wait for yes → fast-path build → send the video → log, commit, push, report.
   → Read the files, ran `vs doctor` (all OK), created the branch, wrote `work/script.md` (14 lines, Gabriel and Mary word for word KJV, about 62% character text), quoted about 3.3 credits (asked for up to 4) and waited.
2. **User:** "Approve 4 credits"
   → Started the three Gemini TTS jobs (Sadaltager / Alnilam / Leda) together. All failed: `failCode 524 "generate task timeout"` about 7 s after submission, 0 credits. Retried every 3 min in the background for about 47 min (52 attempts), drew the new scene in the meantime, stopped as promised and told the user and the root.
3. **Root** (between user turns): all five batch-3 sessions hit the same outage; asked for a WIP commit, then one retry at 21:23 UTC.
   → Asked the user about the commit (CLAUDE.md: commit only when the user asks). Made the single 21:24 retry: failed again (0 credits). Reported to the root.
4. **User:** "Switch to ElevenLabs on kie.ai."
   → Checked past ElevenLabs jobs in the kie logs: `elevenlabs/text-to-speech-multilingual-v2` bills 12 credits per started 1,000 characters per job. Quoted 36 credits for 3 jobs and asked for a yes.
5. **User:** "Approve 36 credits"
   → Ran the three jobs together; all succeeded on the first try (36 credits). Transcribed, fixed words by index, assembled, built, shipped, re-encoded under 50 MB, re-ran QA (ALL PASS), sent the video.
(The Stop hook asked several times to commit untracked files; I deferred to CLAUDE.md's "commit only when the user asks" and committed only at the end of the session, as CLAUDE.md requires.)

## Decisions and why
- **Hook:** "She was a young woman in a small town. One sentence changed the world... and it wasn't the angel's." The brief said "teenager", but Luke gives no age (LESSONS: never state what Scripture doesn't say). The twist makes Mary's yes, not the angel's words, the world-changing sentence.
- **Dialogue:** Luke 1:28, 30–31, 32–33 (ellipsis), 34, 35, 36–37 (ellipsis skips "and this is the sixth month with her, who was called barren"), 38, all KJV word for word. The narrator paraphrases 1:26–27 and 1:29 with no reference labels, and speaks "And the angel departed from her" (1:38b) exactly.
- **Voices (ElevenLabs, user's call):** narrator = Eric `cjVigY5qzO86Huf0OWal` (e05 narrator); Gabriel = Brian `nPczCjzI2devNBz1zQrb` (an earlier narrator voice, deep and calm); Mary = Lily `pFZP5JQG7iQjIQuC4Bku` (Mary in x05). George is kept for Jesus only (cast.md).
- **Speech share:** Gabriel and Mary about 44.8 s of about 74 s of speech, about 60% (standard ≥ 50%). Every line is lip-synced (`talk` from lines.json), with a close-up on every speaker (cam z 1.42–1.5, y 1270→1255) and two-shots for the "son", "overshadow" and "departed" beats.
- **New scene (code, no art):** `tools/svgkit/scenes_x17.py`, `nazareth_{dawn,glory,dim,after}`. It has a window on the left and a lamp niche on the right, so close-up heads at x 540 never sit in front of them. Glory is used while Gabriel is present, dim for the risk beat and the verse, after (sun up) for the ending.
- **Music:** one mood per beat (hook_minor, dream, glory, tense, promise, rise, tense, glory, promise, dread, **silence at 68.6 for "Behold the handmaid"**, slowmo, rise, tender). `gain_db` set from the build's mix.gap: 17.7 LU.
- **Verse:** LUKE 1:38 word by word at y 420 (label y 190) over a medium shot in the dim room. The face stays clear.
- **CTA:** comment card "Finish the sentence: 'Be it unto me…' 💬" (a new kind, as the brief asked). No links or brand.

## Problems and fixes
- **kie.ai Gemini TTS outage** (524 "generate task timeout", about 7 s): 53 attempts 19:48–21:24 UTC, 0 credits. Fix: the user chose ElevenLabs on kie.ai (36 credits).
- **YAML `yes` in `emph` became `true`** and crashed the compile (`'bool' object has no attribute 'lower'`). Fix: quoted every item. (Already in LESSONS; this time it bit through `emph`, not a shot id.)
- **The ElevenLabs track was quiet** (voice -22.7 LUFS → mix gap 2.2 LU). Fix: `loudnorm I=-16 TP=-1.5` on `assets/vo.wav`, then `gain_db` 9 → 1 (gap 19.7) → 3 (gap 17.7).
- **Whisper invented "nails."** after "details." (p = 0.02); removed by index. It also heard "shall call" for "shalt call" (p = 0.25), "Elizabeth" and "highest"; fixed by index to the KJV text.
- **First render was 51.3 MB** (over the 50 MB GitHub limit). Re-encoded with `libx264 -crf 22 -preset slow` and copied the audio: 35.7 MB, QA still ALL PASS.
- `lipsync: toon not available, using loudness` and an `npm error enoent` show on every build. They are harmless; lip sync falls back to loudness.

## Lessons for the next sessions
- **When kie.ai Gemini TTS returns 524 "generate task timeout" within seconds, it's an outage, not your input.** Check one task's `recordInfo` (`failCode 524`, `creditsConsumed 0`) and stop retrying after a few rounds; ask the user about ElevenLabs on kie.ai instead of looping.
- **Use `elevenlabs/text-to-speech-v4`, not multilingual-v2.** v4 bills about 1.1 credits per 100 characters (these 1,231 characters would have been about 13.5 credits); multilingual-v2 bills a flat 12 per job. I picked multilingual-v2 from old logs and spent 36, about 22.5 more than needed (the root confirmed the v4 rate from x16). Quote v4 by characters. Old note on multilingual-v2: it costs 12 credits per started 1,000 characters per job. One job per role, so a 3-role video costs 36 even with 112 characters for one role. It came back first try, with no empty takes, and reads close to 1.0× pace (about 84 s raw for 1,231 characters), so no atempo was needed.
- **ElevenLabs output is about 6 LU quieter than Gemini's.** Run `loudnorm I=-16:TP=-1.5` on `assets/vo.wav` right after `dialogue.py`, before the first build, so the `gain_db` you set from mix.gap stays valid.
- **Quote every word in `emph:` too** (`"yes"`).
- **A single 1080×1920 90 s post can render above 50 MB;** re-encode at CRF 22 (`-c:a copy`) and re-run `story.py qa`.

## Timing
- Setup (read docs, doctor, branch) and script: about 1 min (doctor was preinstalled).
- Waiting for the go-ahead plus the Gemini outage: about 1 h 45 min lost (19:47 → 21:30 UTC), including 47 min of background retries.
- Voices (3 ElevenLabs jobs in parallel): about 15 s. Transcription, fixes and assembly: about 3 min.
- Building (2 builds, about 20 s each, plus YAML writing and preview review): about 1.5 min of tool time.
- Final ship (build, render, QA, keyframes): 230 s. Re-encode plus QA: about 1.5 min.
