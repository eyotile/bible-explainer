# x18 "The Night They Ran" (Matthew 2:13-23) - session log, 15 Dec 2026

Result: `svg/build/flight_post.mp4`, 1:30 (90.07 s), QA ALL PASS. Credits: 60.0 (five ElevenLabs jobs on kie.ai, 12 each). The Gemini attempts all failed and cost 0.

## Messages and what I did

0. **Root session brief** (not from the user): make batch-3 post #3 `x18-flight-egypt`, read FAST/LESSONS/brief row 3, script about 1:30 with characters ≥ 50%, Herod's order told gently, no new art, quote and wait for a yes, build with the fast path, ship once, QA ALL PASS, send the video, then log, commit, push and message `@parent`.
   - I ran `vs doctor` (all core parts present), created the branch, wrote `work/script.md` (22 lines, characters 52%) and sent the user the script plus a quote of about 3.6 credits (5 Gemini jobs).
1. **User: "Yes make the voices"**
   - I started all five Gemini jobs at once. Every one failed after about 7 s with `524 generate task timeout`, as did a one-line probe, while the kie.ai account answered normally (1389 credits).
   - I retried every 3 minutes for 45 minutes in the background and messaged `@parent`. Root confirmed the same outage on x19 and x20 and asked me to stop at 20:30 UTC and do all the no-voice work, so I stopped the loop.
   - Meanwhile I built `tools/svgkit/scenes_x18.py` (5 scenes), `work/plan.json` and `work/make_yaml.py`, and test-built with a silent placeholder track.
2. **Stop hook** (twice): it asked me to commit untracked files. The first try was blocked; per CLAUDE.md I didn't retry on my own.
3. **User: "Permission granted for this exact command only, as one whole string: "git status --short && git add tools/svgkit/scenes_x18.py video-studio/projects/x18-flight-egypt && git commit -qm \"x18 flight to Egypt: script, voice plan, kie inputs, new scenes (voices pending kie.ai outage)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YacuxQrFX7J6wjXVoXoY3Q\" && for i in 1 2 3 4; do git push -u origin claude/x18-flight-egypt && break; sleep $((2**i)); done; git log --oneline -1". This does not approve any other command, any part of this one, or running it with added options such as turning off the sandbox, extra network access, or running in the background. You may now retry this exact command if you would like. This covers one run."**
   - I ran it once. Commit 41d7311 was pushed.
4. **User: "Switch to ElevenLabs on kie.ai."**
   - I checked past ElevenLabs jobs: `elevenlabs/text-to-speech-multilingual-v2` bills 12 credits per job up to 1,000 characters, and x05's 39-character line also cost 12.
   - I quoted 60 credits for 5 voices, or 48 if the narrator also read Herod, and waited.
5. **User: "Yes 60 credits"**
   - I ran all five jobs at once; all succeeded at 12.0 each, 60 in total.
   - I converted to WAV, timed the words with `align.py` against the script, and checked them with Whisper (every word correct). Then `dialogue.py`, loudnorm on the voice, `make_yaml.py`, `story.py build` ×3 and `story.py ship` once: QA ALL PASS. I looked at the keyframes and sent the video.

## Decisions
- **Hook:** "The first Christmas didn't end with presents. It ended with a midnight escape." (from the brief).
- **Herod:** speaks only his own KJV words (Matthew 2:8, shortened with an ellipsis). The angel speaks 2:13 and 2:20 word for word (2:20 ends at "Israel").
- **Joseph and Mary:** Matthew 2 records no words from them, so their short lines are plain dialogue with no reference label (LESSONS x06/x09).
- **Matthew 2:16 handled gently:** "Herod's fury fell on Bethlehem's little ones." plus Matthew 2:18 word for word over a dark, empty town with one candle. No people and no violence are shown.
- **Reveal:** music cuts to silence on "Out of Egypt have I called my son." (2:15), shown word by word over the new Egyptian dawn with rays.
- **Manger puppet:** used only as the baby's bed in the Egypt room. Matthew 2:11 places the family in a house in Bethlehem, so there is no manger there.
- **New scenes in their own file** (`scenes_x18.py`): `desert_moon`, `egypt_dawn` (small far pyramids are right for Egypt), `egypt_room`, `bethlehem_mourning` and `palace_night` (no throne behind Herod's close-up head, LESSONS x08/x14). They draw their own sky, so a shot's `mood:` changes only the character light.
- **`make_yaml.py`:** anchors every shot, callout and music cue to line starts and ends, so a new voice take rebuilds the YAML in one command. It was also usable with estimated times before audio existed.
- **ElevenLabs voices**, matching x05 for the family: narrator Eric, Joseph Chris, Mary Lily, plus angel River and Herod Daniel. George stays the locked Jesus voice and wasn't used. All are standard ElevenLabs voices, no clones.
- **No tempo change:** ElevenLabs reads at natural speed. 77 s of speech plus pauses gave 86.5 s, so I added 0.4 s to eight key pauses (1.9 s before the reveal) to reach 1:30.
- **CTA:** comment card "Tag someone who's far from home this Christmas 💬". No links and no brand.

## Problems and fixes
- **kie.ai Gemini TTS outage** (524 from 19:48 to at least 20:35 UTC): the retry loop failed, root confirmed the outage, and the user chose ElevenLabs. Failed jobs cost 0.
- **`register()` runs before `compile.SCENE_MOOD` exists**, so a scene file can't add default moods. Fixed with a local `_sky` that ignores the mood, and `mood:` set on every shot.
- **Brief close-up numbers** (cam z 1.45, y 1265) with puppet scale 1.85 at y 2080 still show the whole body. Real close-ups need **z 2.0, y about 1160**; the head then sits mid-low and verses fit above it at y 330-420.
- **A `words` fx must start with its line:** it lights words in the order they are spoken inside its window, so a window starting mid-line puts the light on the wrong words. I dropped the "BY NIGHT" slam so the 2:14 verse could start at the line.
- **Verse over the angel's head:** I moved that one shot's camera to y 1085.
- **Quiet ElevenLabs track** (-23.5 LUFS, gap 2 LU): I ran loudnorm on vo.wav to -16, then set `gain_db: 1` from the printed gap, giving 17.4 LU.
- **`story.py build` prints an npm ENOENT error each run:** it's harmless, lint is OK and ship works.

## Lessons for next sessions
- **If Gemini TTS on kie.ai returns `524 generate task timeout` within seconds**, it's an outage. A one-line probe tells you, and the account check (`GET /api/v1/chat/credit`) proves it's not the key. Stop after about 30 minutes and ask the user. The fallback, ElevenLabs on kie.ai, costs 12 credits per voice job (up to 1,000 characters), so 5 roles = 60 credits.
- **ElevenLabs output is quiet** (about -23 LUFS). Run loudnorm on `assets/vo.wav` to about -16 before reading `mix.gap`; then `gain_db` near 1 gives a gap around 17.
- **For a close-up, use cam z 2.0, y about 1160** with the puppet at scale 1.85, y 2080. z 1.45 is still full body.
- **Write the YAML from a generator anchored to `lines.json`** (`work/make_yaml.py` here). It makes building before audio possible, and every re-take is one command.
- **A `words` callout's `from` must be the line's first word.**
- **`align.py` works on ElevenLabs reads** (convert MP3 to WAV in `assets/gen/` first). It matched 16/16 pauses for the narrator; checking with Whisper confirmed every word.

## Timing
- **Setup and reading:** about 2 min (`vs doctor` clean, nothing to install). Script and quote followed.
- **Voices:** the Gemini attempts were lost to the outage (19:48 to 20:35, plus waiting for the user). ElevenLabs: all five jobs about 20 s, then convert, align and Whisper check in about 1 min.
- **Building:** scenes, `make_yaml.py` and a placeholder test build were done during the outage. After the audio, three `story.py build` runs at about 35 s each took 3 min from the voices to the ship call.
- **Final ship:** 196 s (`story.py ship`: render, QA and keyframes).
