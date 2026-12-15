# x19 "The Light Came Down" (John 1:1–14, with John 8:12): session log, 15 Dec 2026

**Result:** `svg/build/light_post.mp4`, 1:26 (86.4 s), QA ALL PASS. Credits: **36** (ElevenLabs, 3 × 12). Gemini attempts: 0 credits.
**Brief:** batch 3, row 4, from the root session (not a user message): John 1 as spoken word by the narrator, Jesus only his recorded words, John the Baptist his words, cosmic dark → light → Bethlehem → today, silence on "the Word was made flesh", 🕯️ emoji CTA, no new art.

## User messages (verbatim) and what I did
1. **"Yes generate voices"** (approving the script and the Gemini quote of ~3.4 credits, max 4.5).
   - Sent the three Gemini TTS jobs (Sadaltager, Charon, Rasalgethi).
   - kie.ai returned "generate task timeout." on every job, 0 credits.
   - Retried every 3 min for 35 min (37 failures in all), then two probes at the root's request. Every failure cost 0.
   - Meanwhile: built the new scenes and the full YAML, checked against a fake timed transcript.
   - Asked whether to keep retrying.
2. **"Retry voices now"**: all three Gemini jobs failed again at 21:27 UTC (0 credits). Reported it and asked how to go on.
3. **"Switch to ElevenLabs on kie.ai."**
   - Checked earlier logs: ElevenLabs on kie.ai is a flat 12 credits per job, whatever the length.
   - Quoted 36 credits (max 48) and asked for a fresh yes, since this was ~10× the approved Gemini quote.
4. **"Yes spend 36 credits"**
   - Generated the narrator (Eric), John (Callum) and Jesus (George). George's id was refused, so I passed the name "George".
   - Assembled the dialogue (51% characters), built, shipped and fixed two title overlaps.
   - Rendered again, re-encoded to 33 MB, QA ALL PASS, and sent the video.

## Decisions and why
- **John 1:30 instead of 1:15 for the Baptist.** It's the same saying, but 1:30 is what he says at the Jordan right after 1:29, so the order stays right: cosmos → Bethlehem → Jordan. "YEARS LATER" title, not "30 years" (Luke 3:23 says "about thirty").
- **Jesus' four lines are all his own words.** John 8:58 (before time), 6:38 ("I came down from heaven", the title line), 8:12 (climax), 12:46 (today). The narrator carries John 1:1, 1:4, 1:5, 1:14a, 1:11, 1:12a. Characters: 52% of characters, 51% of speech time.
- **Cast and voices:** Jesus is the existing jesus puppet; John is the john puppet (arm raised, fits "Behold"). Mary, Joseph and the manger puppet are in the stable. No new art.
- **New scenes in `tools/svgkit/scenes_x19.py`:**
  - `cosmos_void`, `cosmos_first`, `cosmos_glory`, `cosmos_stars`
  - `bethlehem_light` (a beam and star over the town)
  - `bethlehem_dark` (unlit windows, for "received him not")
  - `jordan` (tan hills, reeds; sun moved away from John's head)
- **Whole YAML on `@word` cues, not numbers.** It was written before any audio existed, tested on a fake transcript, and then worked unchanged on the real audio.
- **Silence.** The music goes silent from the end of "…him that sent me" until after "…dwelt among us". The pause before "And the Word was made flesh" is 3.2 s, then silent_night strings.
- **Length.** ElevenLabs reads faster than Gemini (72 s of raw speech, not ~90). I lengthened the held pauses (1.0–3.2 s) instead of slowing the voices: 82.9 s of speech, 86.4 s with the end card.
- **Voices on ElevenLabs:**
  - Jesus = George (locked in `cast.md`)
  - Narrator = Eric (`cjVigY5qzO86Huf0OWal`, used before in x05)
  - John = Callum (`N2lVS1w4EtoT3dr4eOWO`), new to the channel: husky, suits a wilderness prophet
  - No per-line emotion with ElevenLabs; the settings are in `work/kie/el_*.json`.

## Problems and fixes
- **kie.py with a relative project path from inside the project folder** wrote the log to a nested path and crashed after the job. Fix: always run `tools/kie.py` from the repo root with `video-studio/projects/<p>`.
- **Gemini TTS outage** (~19:47 to at least 21:27 UTC, every request "generate task timeout.", 0 credits). Other batch-3 sessions saw it too. The fix was the user's switch to ElevenLabs.
- **ElevenLabs "Invalid voice_id JBFqnCBsd6RMkjVDRZzb"** (George's id, which worked in 5 earlier requests). Passing `"voice": "George"` worked. A failed request costs 0.
- **`scenes_x19.py` importing `SCENE_MOOD` from compile** was a circular import that crashed the build. Removed it; every shot sets `mood:` anyway.
- **Rays in a scene drawn inside a `translate()`** doubled the offset, because the engine sets the `rays` element's transform itself. Draw the `{p}-rays` group at 0,0.
- **Cue counting:**
  - Shot `from` and act cues count from the shot's start; callouts and music cues count from 0.
  - Repeated words bit me: "life" twice in 1:4, "me" in "After me", "but" in 6:38, "not" in 6:38.
  - Listing each word's occurrences from `vo_tx.json` before writing `#n` caught them all.
- **Mix:** with ElevenLabs, voice measured -22.6 LUFS and `gain_db: 11` gave a gap of -1.8. `gain_db: -8` gave 17.9.
- **Title overlaps** at the same y ("BEFORE BETHLEHEM" / "BEFORE THE STARS", "YEARS LATER · THE JORDAN" / "THE LAMB OF GOD"). Fixed with ≥ 0.4 s between one's `to` and the next's `from`, then a second render.
- **Post was 51.7 MB.** Re-encoded at CRF 23 to 33 MB; QA re-run, ALL PASS.

## Lessons for next sessions
- **Cost mistake (root info after delivery):** ElevenLabs `text-to-speech-v4` on kie.ai is about 1.1 credits per 100 characters, so this script (988 characters) would have cost about 11 credits. I used `multilingual-v2` (flat 12 per job), which cost 36, because that was the model in the older project logs. Never use multilingual-v2; quote v4 by characters.
- Write the YAML on `@word` cues while waiting for voices, and test it with a fake transcript: the even word timing comes from the script and `plan.json` pauses, plus a quiet sine `vo.wav`. It all carried over to the real audio unchanged.
- Before writing `@word#n`, print every occurrence of each cue word from `vo_tx.json`. Remember shot and act cues are relative to the shot start.
- ElevenLabs on kie.ai is a flat 12 credits per job (up to ~1,000 characters), so quote it per role. Voice ids can be refused; try the voice name.
- ElevenLabs runs ~20% shorter than Gemini for the same script. Plan for longer held pauses, or ~10% more script.
- After a voice provider change, re-read `mix.gap` before shipping: `gain_db` moved from 11 to -8.
- A cosmic or light scene passes the flashes check (3 jumps, worst 1 per second) when bright scenes come in with a dissolve or after a dim shot.

## Timing (UTC)
| Step | Time |
|---|---|
| Setup (read docs, `vs doctor`, branch) | 19:45 → 19:47, ~2 min |
| Script and quote | ~1 min (sent 19:47) |
| Voices | Gemini outage 19:48 → 21:27 (blocked ~1 h 40 min). ElevenLabs: 21:30:37 → 21:31:23, 46 s for all three |
| Scenes and YAML (done during the outage) | ~25 min |
| Transcription, dialogue assembly, build and preview | 21:31 → 21:34, ~3 min |
| Final ship (build + render + QA) | 178 s; a second ship after the title fix took 174 s; re-encode and QA ~1 min |
| Hands-on total, excluding the outage | about 35 min |
