# x26-job session log: "Wherefore hidest thou thy face" (Job)

**Result:** `svg/build/job_post.mp4`, 82.75 s, 1080×1920, 48.1 MB. `story.py qa`: **ALL PASS** (−14.1 LUFS / TP −0.7, voice over music 17.3 LU, 15.2 shots/min, captions max 2 lines, bottom y 1476).
**Thumbnail:** `svg/build/job_thumb.jpg` ("WHERE ARE YOU, GOD?", Job 13:24 tag). Social: `work/social.md`, caption `work/caption.txt`.
**Credits spent: 29.48**: 6.00 Job puppet art, 0.38 Gemini (first hook takes, later replaced), 11.10 ElevenLabs v4 voices, 12.00 Suno score. All failed Gemini jobs were 0 credits.
**Polish pass (v3):** `job_post.mp4` re-rendered, 82.75 s, 42.2 MB, QA ALL PASS. There are no hard cuts, the music is a Suno score, lip sync is fixed, and motion graphics are added.
**Not posted** (the root schedules posts).

## 1. User messages (verbatim) and what I did

1. *(Answer to the first credit question)* "Yes, ~7 credits"
   → Made the Job puppet (gpt-image-2, 6 cr) and started the 3 Gemini lines of the 32 s playbook-v2 plan. Built a first cut on placeholder audio.
2. "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"
   → Explained the causes:
     - silent placeholder audio, so no mouth movement
     - a dim violet palette
     - Job half-buried in the mound
     - a stiff lampshade whirlwind

   Re-planned as a ~1:30 narrated story with 14 lines (narrator, Job, the LORD) and 7 bright new scenes. Quoted ~3 credits for the new Gemini voices, plus ~8 for ElevenLabs if Gemini stayed down.
3. *(Answer)* "Yes, go (~3 credits)"
   → Wrote the 5 new voice jobs, the bright scenes and the 14-line `make_yaml.py`. Gemini timed out on every job (0 cr), so I ran a retry loop.
4. "Apply lip sync fix"
   → The root had told us that `compile.py` pointed TOON at another session's scratchpad. Auto mode blocked the change until the user said yes. I changed that one line to `~/.cache/toon` (`TOON_PREFIX`), installed `@anime-studio/cli@0.6.2` there and tested it on Job's line. Commit 800ca21.
5. "Yes switch if needed"
   → After 3 failed Gemini rounds, I stopped the loop and counted characters: 982 chars came to ~11 credits, more than my ~8 guess. I re-quoted before spending.
6. "Yes spend 11 credits"
   → Ran 6 ElevenLabs v4 jobs (11.10 cr):
     - narrator Eric
     - Job Roger (4 takes joined, the hook redone for voice match)
     - the LORD Adam

   Then I levelled each voice to −16 LUFS, transcribed, assembled with dialogue.py, built and set the music to −3 dB (gap 17.3). Shipped, fixed caption length, shipped again (ALL PASS), and made the thumbnail.

7. "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"
   → Watched frames and found five problems:
     - every shot was a hard cut
     - 5× close-ups blurred the 2× puppet rasters
     - a static paper-grain overlay over moving art
     - Job's mouth frozen in the `sad` frown (lip sync was skipped)
     - synth-only music

   I asked two questions: 12 credits for Suno (yes) and whether to change the shared engine as a rule for all ads (yes). Then I made these changes:
     - kie.py: Suno support.
     - compile.py and engine.js:
       - `transition` / `cut` / `xf` with dissolve, push and flash
       - a `motion: {leaks}` light-leak overlay
       - speech now overrides the sad frown
     - puppets.py: `RASTER_SCALE` 3.
     - Grain off by default.
     - The rule written into FAST.md and LESSONS.md.

   In the video:
     - merged the hook and the ash-heap shots into continuous push-ins (no ghosting)
     - the Suno score (track A)
     - more sound effects
     - a title card
     - light leaks

   Shipped: QA ALL PASS, 0 brightness jumps.

## 2. Decisions and why
- **Format:** the user's new direction overrode the 32 s brief. The root confirmed it as a standing rule: 60–120 s, a narrator, real lip sync, bright colour.
- **Job not shown in the prosperity and restoration shots:** his puppet wears mourning rags, so those beats show the land, flocks and camels.
- **God has no face:** the LORD is light, the whirlwind and the stars only.
- **Narrator text:** paraphrases the bridges (1:2–3, 1:13–20, 2:7–8, ch. 3–37, 38:1) and quotes 1:1a and 42:10b. All character lines are KJV word for word (verse.py checked).
- **Job's hook redone on ElevenLabs** (0.67 cr) so Job is one voice throughout.
- **Voice gaps:** a 2.8 s gap before the LORD for the wordless lift into the cosmos, and a 1.9 s gap before 42:5 for the potsherd drop.
- **Caption fixes:** `fix` map in plan.json covers Whisper misspellings (hideest, wasst, seeeth) and Lord→LORD. "mine I" became "mine eye", patched in vo_tx.json because the fix map is global.
- **Captions:** `caption_words` 14 → 8 so no phrase wraps to 3 lines.

## 3. Problems and fixes
- **Gemini TTS outage ("generate task timeout.", 0 cr):** it failed for about 40 min. Fixed by switching to ElevenLabs v4 with the user's yes.
- **The ~8 credit ElevenLabs estimate was low:** the real cost was 11.10. I counted characters first and re-asked before spending.
- **Lip sync fell back to loudness flapping:** the TOON path was hard-coded to a dead scratchpad. Fixed as described in message 4.
- **Auto mode blocked the root's fix:** it came from another session's message, so I asked the user first.
- **The first look was weird:** dim violet colours, Job hidden by the mound, a lampshade whirlwind, silent mouths.
  - Fixed with bright scenes (uz_pasture, uz_storm, ash_sunset, brighter job_cosmos and ash_dawn), a lower mound, a bending twister whirlwind with a blurred body, and real audio.
- **QA FIX on caption length** (3 lines, bottom y 1544): set `caption_words` to 8, which passed.
- **The first thumbnail showed a grey mouth-shape dot:** took a frame after the line ended instead.
- **git push returned 403 every time:** commits are kept locally; I didn't loop.

## 4. Lessons for the next sessions
- **Long-form is now the standard:** the user wants 60–120 s narrated stories with lip-synced characters and BRIGHT colour, not the 32 s playbook-v2 format or dim "cozy" grades.
- **Check lip sync:** a build that prints `lipsync: toon not available` means mouths only flap. Make sure `~/.cache/toon` has `@anime-studio/cli` before you judge the animation.
- **ElevenLabs v4 cost:** about 1.13 credits per 100 characters (x26: 982 chars = 11.10). Count characters before you quote.
- **Mixing ElevenLabs takes:** one role made of several takes works if you join them with 0.8 s of silence into `assets/vo_<who>.wav` and then use word ranges in plan.json.
- **Music level:** with ElevenLabs voices levelled to −16 LUFS, `gain_db −3` gives a gap of about 17 LU.
- **Whisper on KJV:** it misspells archaic words ("hideest", "wasst", "seeeth") and "eye" → "I". Use the plan `fix` map, and patch homophones in vo_tx.json.
- **`caption_words` 8** keeps story captions to 2 lines inside the safe zone.
