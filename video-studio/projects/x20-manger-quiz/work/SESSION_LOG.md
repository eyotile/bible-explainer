# x20-manger-quiz: session log (Dec 15 2026)

**Result:** `svg/build/visitors_post.mp4`, 1:32 (91.73 s), 45.6 MB, QA **ALL PASS**. Credits spent: **12.88** (ElevenLabs v4 voices). Gemini attempts: 0 credits.

## Brief
From the root session, not the user: post #5 of batch 3, "Who Came to See the Baby?" (Kids' Corner; Luke 2:8–20, Matthew 2:1–11). Pip asks, Mary and Joseph welcome the visitors, shepherds at the manger, wise men at the house, no quiz answer said aloud, emoji-pick CTA, no new art.

## User messages (verbatim) and what I did
1. **"Yes generate voices"** (reply to the script and the quote of ~3.3 credits, at most 4.5). I started the 7 Gemini TTS jobs at once. All failed on kie.ai's side with "generate task timeout" (0 credits). I retried once, then retried a single short line every 5 min until about 20:36 UTC, as the root session advised. Then I stopped, wrote the voice-free parts (scenes_x20.py props, the full YAML on word cues), and reported.
2. **"Permission granted for this exact command only, as one whole string: "git add video-studio/projects/x20-manger-quiz && git commit … script v1 draft …"** I ran that exact commit and push of the script draft.
3. **"Permission granted for this exact command only, as one whole string: "git status --short && git add tools/svgkit/scenes_x20.py video-studio/projects/x20-manger-quiz && git commit … voice requests, kie log, x20 props …"** I ran that exact commit and push.
4. **"retry voices now"**: I retried all 7 Gemini jobs at 21:27 UTC. All failed again (0 credits). I offered the user two choices: wait, or switch to ElevenLabs (~13 credits).
5. **"Switch to ElevenLabs on kie.ai."**: I chose elevenlabs/text-to-speech-v4 (multilingual-v2 had cost 12 credits per job on x05) and picked the voices (below). Auto mode blocked the run until the user approved it.
6. **"Permission granted for this exact command only, as one whole string: "cd …/x20-manger-quiz && mkdir -p work/el_v4 && python3 - <<'EOF' … elevenlabs/text-to-speech-v4 …"** I ran it, and all 7 voices succeeded first time (12.88 credits). Then transcription, assembly, build, the preview-sheet fixes and one ship (QA ALL PASS), and I sent the video.

## Decisions and why
- **Quiz design:** Q1 "Who came first?" is answered only by picture (a shepherd peeks in, bell, SHEPHERDS! stamp). Q2 "how many kinds of gifts" is answered by gifts popping in with a bell each. Nobody says "three", and the narrator never says "three wise men", because Matthew gives no number of men.
- **Angel = visitor to the shepherds, not to the stable** (Luke 2:9). Joseph welcomes only at the stable, because Matthew 2:11 names only "Mary his mother" in the house.
- **Young child in the house = golden glow** (`child_glow`, code-drawn). There is no young-child puppet and no new art was allowed, and the manger puppet must not be in the house (LESSONS, x08).
- **Pip voiced** (Gemini plan: Sulafat; final: ElevenLabs Laura), so Pip asks with lip sync, as the brief asked.
- **Whole YAML written with `@word` cues**, not numbers, so it was done during the outage and needed no retiming once the audio came. Shot cues search forward from the previous shot's start; callouts and music search from 0.
- **ElevenLabs voices:** narrator Brian (locked kids' narrator), Mary Lily and Joseph Chris (both as in x05 and x06-am), angel Daniel (x06-am), shepherd Eric (x05's narrator). New: wise man Will, Pip Laura, both stock ElevenLabs voices. Every other ElevenLabs voice used before is locked to Jesus or a modern character.
- **v4, not multilingual-v2:** v4 bills about 1.1 credits per 100 chars. multilingual-v2 billed a flat 12 per job on x05.
- Tempo ×1.05 (ElevenLabs reads near natural pace; Gemini needs 1.08–1.15).

## Problems and fixes
- **kie.ai Gemini 3.8 Flash TTS outage** (~19:59–21:27+ UTC, "generate task timeout", 0 credits; x18 and x19 hit it too). Fixed by switching to ElevenLabs v4 with the user's approval.
- **Whisper returned 1 word for the narrator with `--prompt`.** Re-ran without the prompt (76 words). Removed an invented trailing "one." and respelled "worshiped" as "worshipped".
- **`twinkle` fx needs `target=<char>`**, not x/y (KeyError 'target').
- **Global cue collisions:** `@For` hit the angel's "for, behold"; `@Which` hit "which is Christ"; `@bring` hit "I bring you", which also put quiz pause 2 inside the angel's line. Fixed with `@unto-0.25`, `@visitor-0.3` and `@bring#2.e`. A cue cannot carry two offsets (`@x-0.3-0.1` is a bad cue).
- **Caption under the verse showed "joy… Let us now go even unto".** The phrase-end rule doesn't count "…", so the open phrase jumped the hidden verse window. Fixed by writing "joy..." in tx_angel.json and vo_tx.json.
- **ElevenLabs takes are quiet (−22 LUFS), so the gap was −3 LU.** Ran loudnorm I=−16 on vo.wav and set gain_db from 9 to −5, giving a 17.5 LU gap.
- **Close-ups at cam z 1.45 / puppet scale 1.0 still showed full bodies.** Used x15's framing: puppet [540, 2080, 1.85], cam z 1.3–1.36, y 1330.
- **Pip covered the first wise man and the first shepherd.** Shifted those groups right (keep characters at x ≥ 430 while Pip is on screen at x 210).
- **"NO MANGER NOW" at size 80 was clipped.** Size 64. **"SHEPHERDS!" overlapped the quiz bubble.** Moved to y 250.
- **The stop hook kept asking to commit;** auto mode blocked commits that weren't approved one by one. The user approved two commits; the rest waited for this end-of-session commit.

## Lessons for next sessions
- **When kie.ai Gemini TTS times out for everyone, use `elevenlabs/text-to-speech-v4`** (~1.1 cr/100 chars, ~4× Gemini), never multilingual-v2 (12 cr flat per job). Input: `{"text", "voice", "stability", "similarity_boost", "language_code": "en"}`, `--ext mp3`. Get the user's yes on the new price first.
- **ElevenLabs output is ~−22 LUFS:** loudnorm vo.wav to −16 before building, then set gain_db (−5 gave 17.5 LU here).
- **Write the YAML on `@word` cues during any wait.** It survives new audio unchanged. Check every global cue word for earlier hits in *other* speakers' lines (for, which, bring), and use `#n` or a unique word.
- **`twinkle` needs `target=`.** One offset per cue.
- **Ellipsis words ("joy…") don't end a caption phrase.** Next to a `words` verse window, rewrite them as "...".
- **With Pip on screen (x ≈ 210), keep characters at x ≥ 430.**
- **Young child (Matthew 2) without a manger:** the `child_glow` prop in scenes_x20.py is reusable.

## Timing
- Setup (read docs, doctor, branch, script and quote): ~2.5 min to the script, ~14 min to the quote message.
- Voices: ~91 min of wall time, almost all of it the kie.ai Gemini outage (19:59–21:27 UTC). The ElevenLabs run took ~10 s, plus ~1.5 min for transcription and assembly.
- Building (first build to ship, 6 build iterations and 3 preview sheets): ~5.7 min.
- Final ship (build, render 156 s, QA): 177 s.
