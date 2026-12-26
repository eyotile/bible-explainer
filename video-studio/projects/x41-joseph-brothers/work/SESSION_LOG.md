# x41-joseph-brothers: "I Am Joseph" (session log)

## Messages and what I did
- **Task brief (from the root session, not typed by the user):** make one post, "I Am Joseph" (Gen 45 + 50:20), batch-5 rules, cap 45 credits, no Instagram posting.
  - Applied the cinematic engine patch from root main de6c4c0 (2a73c6a). Checksum matched.
  - Wrote the script, verse-checked the KJV lines, scenes_x41.py, make_yaml.py and the kie inputs. Built a timing-only test with stand-in puppets (a6bca8d).
  - Paid jobs were held by this session's permission check until the user said yes.
- **User: "yes, run the kie jobs"**
  - Ran 3 GPT Image 2 puppets (joseph_egypt, judah, benjamin; 18 credits). All succeeded.
  - Ran 7 Gemini TTS jobs: all `generate task timeout`. Retried all 7 one at a time: all timed out again (0 credits).
  - Made the puppets with make_puppet.py and set the rigs by eye on a 20 px grid (f4d7587).
  - Asked the user: ElevenLabs v4 (about 14 credits) or wait for Gemini.
- **User: "Use ElevenLabs v4"**
  - Ran 17 ElevenLabs v4 jobs, one per line (13.79 credits): Eric narrator, Daniel Joseph, Roger Judah. All succeeded.
  - Levelled each line to −16 LUFS and joined them per role. Transcribed, mapped the words, ran dialogue.py, then rebuilt.
  - Ran Suno V6 (12 credits) with beat timestamps in `style`; used take A.
  - Ship ran twice: the second after redrawing the coat and fixing the washed-out payoff shot.

## Decisions
- **Hook:** Joseph's own line at 0.0 s ("I am Joseph; doth my father yet live?"); the title "I AM JOSEPH" uses `grow` on the next shot.
- **Speech split:** 44% character speech (Joseph 373, Judah 167, narrator 685 characters).
  - Judah's plea (44:33-34) earns the turn.
  - The narrator speaks plain modern English; KJV is only in the characters' mouths.
- **Trimmed KJV:**
  - 45:4 is trimmed to its two clauses; 50:20 is said as "ye thought evil against me; but God meant it unto good."
  - The verse card gives the full 50:20 verse, labelled GENESIS 50:20 · KJV.
- **Voices:** ElevenLabs v4, not multilingual-v2 (that bills a flat 12 per job). The voices are not from the library, as the user approved.
- **Length:** wordless pauses trimmed (embrace 3.7 s, flinch 2.4 s) to land at 109.9 s, under the 110 s cap.
- **Score:** take A, because its loudness peaks around 90 s (the payoff) and stays audible under the verse card. Take B drops at 95 s.
- **Mix:** `gain_db` −10 gives a 16.5 LU voice-over-music gap.

## Problems and fixes
- **Gemini TTS outage:** 14 timeouts, no charge. Fixed with the ElevenLabs v4 fallback, with the user's yes.
- **First word of every role file missing from the line windows:** the transcriber gives the first word s=0.0 because of the 0.5 s lead. Fix: move that word's start to e−0.3. Also widened the window to a−0.4.
- **Ghost repeat word** ("God? God?") in Joseph's transcript: dropped the duplicate, kept its end time. The script's exact words replace the transcript words, so captions match the KJV.
- **The background ship hit my own 10-minute limit:** restarted with a 90-minute limit. A full ship takes about 21 min, because a parity fail re-renders with HF.
- **Parity:** one sample (100.8 s) scored SSIM 0, against 0.991–0.999 for the rest. That looks like a missing frame, not a real mismatch. Ship re-rendered with HF and QA passed.
- **`_post.mp4` was 60.6 MB:** two-pass x264 at 3.2 Mbps with the audio copied gives about 47 MB.
- **motion_check.py needs cv2:** `pip install opencv-python-headless`. Its id is the file stem (`joseph_post`), not the story name.
- **Coat read as a rainbow T-shirt** (short sleeves) in the keyframes: redrawn with long sleeves to the cuffs, a hem that flares toward the ankles, narrow woven stripes and a sash.
- **Payoff close-up washed out:** `glory` mood plus a large screen-blend glow (1.7). Fixed with `golden` and glow 1.3.

## Lessons for next sessions
- **Gemini TTS can be down all session.** After two rounds of instant timeouts, ask the user about ElevenLabs v4 straight away. One job per line, about 4 s apart: 17 jobs, 1,225 characters, 13.79 credits, no 429s.
- **Per-role ElevenLabs assembly:** loudnorm each line to −16, join per role with 1 s gaps, transcribe, then map words by time windows (`work/assemble_el.py`, `work/make_plan.py`).
- **The transcriber puts the first word of a file at s=0.0** (covering the lead silence); fix it before cutting lines.
- **A Suno `style` with second-by-second beats** (taken from lines.json) gave a take whose loudness curve followed the story.
- **Run ship with `run_in_background` and a long timeout** (≥ 60 min): a parity fallback doubles the render time.
- **`motion_check.py` needs `opencv-python-headless`;** pass the mp4 stem.
- **Look at the keyframes for props, not only the preview sheet:** the coat silhouette read wrong at full size.

## Credits
- Puppets: 18.
- ElevenLabs v4: 13.79.
- Suno V6: 12.
- Gemini (failed): 0.
- **Total 43.79 of the 45 cap.**

## Result
- **Video:** `svg/build/joseph_post.mp4`, 1:50 (109.95 s), 46.8 MB, −14.5 LUFS, true peak −1.2 dBFS.
- **Checks:**
  - QA ALL PASS. Parity FAIL on one sample (SSIM 0, a missing frame), so ship fell back to HF.
  - motion_check: median diff 5.38, still 4.3%, 13 shots.
  - Lip sync seen moving in mouth crops for Joseph (0–2 s, 93 s) and Judah (40 s).
- **Thumbnail:** `svg/build/joseph_thumb.jpg` (Judah worried, "THEY DIDN'T KNOW HIM", Genesis 45).

## Update after the root's engine fixes
- **Root message:** check whether the final post has music in its last 2 s. It was silent (−91 dB): the ducking key stopped where the voice stopped.
  - Applied root fix 165b800 (pad the sidechain key, 7af13ad).
  - Applied root fix 38b9408 (absolute overlay paths, e97ccd9).
  - Cleared the overlay caches and re-shipped (no credits).
- **Result:**
  - QA ALL PASS.
  - Music now −24.8 dB under the verse card and −33.1 dB in the final 2 s fade.
  - 46.9 MB, −14.6 LUFS.
  - motion_check: diff median 5.37, still 4.3%.
- **Parity still fails on one sample** (SSIM 0 at 100.767 s) even with absolute paths, so that frame has another cause. Ship fell back to HF, as before. Worth a root look.
- **Lesson:** check the last 2 s of every post with `ffmpeg -sseof -2 -i <post> -af volumedetect -f null -`; −91 dB means the music died with the voice.
