# x27-thomas "I Will Not Believe" (John 20): session log

Final: `svg/build/thomas_post.mp4`, 96.6 s, QA ALL PASS (-14.6 LUFS, TP -1.4, voice over music 17.4 LU, 12.4 shots/min), 43.8 MB.
Thumbnail `svg/build/thomas_thumb.jpg`; social text `work/social.md`; caption `work/caption.txt`.
kie.ai credits: 24 (4 images) + 2.24 (ElevenLabs v1 voices) + 10.65 (ElevenLabs v2 voices) = **36.89**. 12 Gemini TTS attempts all failed with 0 credits.

## 1. User messages (verbatim) and what I did

1. *(Task from the root session: batch-4 brief, format 1 defiant dialogue ~32 s, no narrator, amber against blue-violet, verse-card ending, new Thomas puppet.)*
   I wrote the script, quoted art and voices, and generated the Thomas puppet, the kneeling Thomas, the hands insert and the upper room with GPT Image 2.
2. "Approve 25.5 credits"
   I ran the 4 image jobs (24 credits) and tried the Gemini voices, which timed out.
3. "Permission granted for this exact command only, as one whole string: "git add video-studio/projects/x27-thomas && git commit -qm …" …"
   I ran that exact command. Commit `d9535d6`; the push got a 403.
4. "Use ElevenLabs v4"
   I recorded Thomas (Roger) and Jesus (George) on v4 (2.24 credits), built the 33 s cut and fixed QA until it showed ALL PASS.
5. "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"
   I asked 3 questions. Answers: "Yes, rebuild now", narrator "Sadaltager", and the question about what looked weird was skipped. I wrote a narrated script of about 90 s (`work/script.md`) and quoted 2.9 credits for Gemini.
6. "Approve 2.9 credits"
   The classifier blocked the run because of the root's cross-session message, so meanwhile I regraded the room to be bright.
7. "Permission granted for this exact command only … (the 4 Gemini jobs) … This covers one run."
   I ran it. All 4 failed with "generate task timeout" (0 credits). The logging step also failed because I gave the tool a relative project path, so I added those log entries by hand.
8. "Retry Gemini later"
   I scheduled a retry for 11:46 UTC. All 4 failed again (0 credits).
9. "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"
   I forwarded this rule to the root session for all posts and asked 3 questions. Answers: "ElevenLabs v4 now" and "Yes, do it" to the lip-sync fix; the question about cuts was skipped. I applied the one-line TOON fix in compile.py, installed `@anime-studio/cli@0.6.2` and quoted 10.45 credits.
10. "Approve 10.5 credits"
   I recorded the narrator (Eric), a new Thomas line, Peter (Will) and Jesus's 20:27 and 20:29 (10.65 credits), then rebuilt, shipped, ran QA and made the thumbnail and caption.

## 2. Decisions and why
- **Rebuild over the batch-4 brief.** The user's direction overrides it: narrated, about 90–100 s, characters talk, bright colours. The root confirmed the same standing direction.
- **Ending.** Kept the root's verse card (John 20:29) instead of a comment card. The share line is in the caption.
- **ElevenLabs voices.** After 12 Gemini timeouts the user chose v4:
  - Narrator: Eric (narrator in batch 3).
  - Thomas: Roger. Jesus: George. Reused Thomas's hook and payoff and Jesus's "Peace be unto you" to save credits.
  - Peter: Will.
- **Smoother cuts.** Fewer, slower shots: 20 shots in 96 s, 12.4 per minute (was 23.7), mostly soft crossfades with slow camera moves.
  - Hard cuts only on the hook, Thomas's line and the door.
- **Motion graphics.** Animated callouts: "TEN SAW HIM ALIVE", "NO.", "HE SAW HIM DIE", "ONE DAY / TWO DAYS / A WHOLE WEEK", "AFTER EIGHT DAYS", "LOCKED", "MY LORD AND MY GOD", "BLESSED".
  - Also rays, floating motes, a verse revealed word by word, and reference labels.
- **Music.** The score follows the story beats: hook_minor, sad, rise, tears, dream, tense, void, rise, glory, tender, slowmo, promise, warm, tender, promise.
  - It dips 8 dB under each spoken line with 0.25 s ramps and never goes silent (`work/make_bed.py`).
- **Bright grade.** Clean, saturated room, warm lamps and a light window (`scenes_x27.py`). The payoff is still the warmest part.
- **Engine edit.** The one-line TOON path fix in `tools/svgkit/compile.py` was the root's suggestion and was made only after the user said yes. Real visemes now come out (`visemes.json`, 611 cues).

## 3. Problems and fixes
- **Gemini TTS outage (12 attempts, 11:03–11:47 UTC, 0 credits).** Switched to ElevenLabs v4 with the user's yes.
- **Silent bed.** The engine's sidechain ducking ends when the voice stream ends, so the bed was silent after the last line (25.8 s onwards in the v1 cut).
  - Fix: a pre-ducked bed file in the project with `duck: false`.
  - Then a sidechain compressor dropped the bed under -45 dB under the voice, so I replaced it with a volume envelope (−8 dB dips) built from `lines.json`.
- **Lip sync falling back to loudness flapping.** compile.py had a hard-coded TOON path from another session. Fixed with the user's approval.
- **Bad narrator transcript (ElevenLabs).**
  - Garbage prefixes ("194Thomas", "subsequThomas", "197So") and "10" for "Ten".
  - A 0.08 s ghost word "blessed," before "Then he turned". Removed it, then repaired the labels I had shifted.
- **Effects that need a target.** `twinkle` and `sparkle` stopped the build with KeyError 'target'. Replaced them with `motes`.
- **Clipped title.** "MY LORD AND MY GOD" at size 78 ran off the frame. Size 60 fits.
- **File too large.** `_post.mp4` came out at 66.9 MB, over the 50 MB limit. Re-encoded with x264 CRF 22, maxrate 4M, audio copied: 43.8 MB.
- **Thumbnail.** The first frame (74 s) caught the title callout at the top. Moved it to 72.7 s.
- **kie.py with a relative project path** fails at the log write after the job finishes. Always pass `video-studio/projects/<p>`.
- **git push 403** for `claude/x27-thomas`. Commits are kept locally.

## 4. Lessons for next sessions
- **The user's quality rule for ALL ads:**
  - Smooth, accurate movement; no glitches; no choppy cut-cut-cut. Aim for about 10–13 shots per minute with soft crossfades and slow camera moves.
  - Music that follows the story; SFX only on story moments; motion-graphic callouts.
  - Narrated, about 60–120 s, characters talk with real lip sync, bright colourful palette (no dim cozy grade).
- **Check that lip sync is real.** If the build says "lipsync: toon not available", the mouths only flap with the volume. Fix the TOON prefix and check that `svg/build/assets/visemes.json` exists.
- **The engine's ducking stops with the voice stream.** For any ending held after the last word, pre-duck the bed in the project (see `work/make_bed.py`). Use a volume envelope, not a compressor, so the bed dips 5–10 dB and never goes silent.
- **Check ElevenLabs transcripts for garbage prefixes and ghost words** before writing plan.json.
- **`twinkle` and `sparkle` fx need a `target`.** Use `motes`/`rays` for free-floating effects.
- **Callout width.** Size ≤60 for titles of about 18 characters.
- **Re-encode `_post.mp4` if it is over 50 MB.** CRF 22 gave 44 MB for 96 s.
- **ElevenLabs v4 billed 6.5 for 575 characters** (about 1.13 per 100).
