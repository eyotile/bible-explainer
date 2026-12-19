# x31-rabboni: session log

## User messages (verbatim) and what I did
1. (answer to the cost question) "Yes, up to 8 credits" (Mary Magdalene puppet 6 + five Gemini lines)
   → made the `mary_magdalene` puppet with GPT Image 2 (6.0 credits), fixed the rig by eye, generated Mary's lines m1, m2 (Gemini, Sulafat).
2. "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"
   → found the weirdness: the toon lip-sync CLI was missing at the path compile.py expects, so mouths fell back to a loudness flap; installed `@anime-studio/cli@0.6.2` there (no engine edit). Repainted scenes_x31.py in vivid colours (violet predawn, pink/orange sunrise, blue-gold morning), lowered mood grades. Rebuilt as a narrated ~1:45 story with lip-synced Mary, Jesus and an angel. Told the root session about the new standing direction.
3. (answer to the cost question) "Yes, up to 4 more" (narrated ~1:50 version on Gemini; stop and ask before ElevenLabs)
   → generated narrator (Sadaltager), angel (Alnilam), Jesus j1/j3 (Charon), Mary m3; Gemini timed out ~90 times (free), retried in a background loop; never needed ElevenLabs.
4. "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"
   → added these as standing rules at the top of LESSONS.md and messaged the root session. In x31: removed every `cut: hard` (all shots now dissolve), slow camera push on every shot, music scored per beat, 12 SFX on key moments, motes / rays / sparkles / word-by-word verse / text slams; fixed a clipped text slam, a tomb-less stone shot, verse text over faces, and light motes crossing faces in close-ups.

## Decisions and why
- Long narrated version (105 s) instead of the brief's 32 s, no-narrator cut: the user's direct instruction overrides the batch brief.
- Narrator reads only KJV linking verses (20:1, 11-12, 14, 15b, 16b, 18); characters speak their own KJV lines (Mary 20:13, 20:15, Rabboni; angel 20:13; Jesus 20:15, 20:16, 20:17). Mary's 20:13 answer reuses the hook take (she says it to the angels).
- John 20:16 shown word by word while it is spoken (not as an end card), because the comment card must follow the last word; ends on comment card "Has He ever called YOU by name? Drop a 🙏".
- Voice over music 16.3 LU: QA requires ≥ 15, so the brief's ~11 LU was not possible.
- Caption "LORD" → "Lord" (KJV 20:13 has "Lord"), via the plan's `fix`.
- Angel shot: two angels at the head and foot of the slab (20:12), puppets stand (no sitting pose).
- j1: used the second of two takes; j2 middle of three takes; m3 second take; a1 second take.

## Problems and fixes
- Gemini "generate task timeout" on most calls (no charge): background retry loop; single short lines failed most, so j1's request got two takes and then succeeded.
- Lip sync fell back to loudness flap: the toon CLI was missing at compile.py's hard-coded path; installed it there.
- Shot `from:` cues search after the previous shot's start, so `#n` overshoots; used unique anchor words.
- QA caption FIX (3-line phrase reaching y 1544): `caption_words` 10 → 7.
- Render 54.4 MB > 50 MB: re-encoded H.264 at 3.3 Mb/s → 45.1 MB, QA ALL PASS again.
- Motes cross faces in close-ups (motes spread ±500 px): in close-ups split into two anchors at x=-220 and x=1300 so they drift only at the edges.
- "THE STONE… ROLLED AWAY" / "SHE HAD SEEN THE LORD" clipped at frame edge at size 64–68 → 54.
- Verse text over pale sky and over faces: new `x31_open_card` scene (deep-blue sky) and close-ups lowered (feet y 2330) during the verse.
- git push 403 (earlier): commit kept locally, no retry loop.

## Credits
GPT Image 2 puppet 6.00 + Gemini lines 3.35 = **9.35 credits** (approved: 8 + 4).

## Lessons for next sessions
- Check `compile.py`'s TOON path exists before building; the silent fallback is what made animation look "weird".
- Never use `cut: hard` by default; the engine's 0.25 s dissolve is the polished look. Keep motion graphics off faces (motes spread ±500 px from their anchor).
- Gemini TTS: put 2-3 takes in one request; single short lines time out far more often.
- Look at frames during verse cards and close-ups specifically; the regular 12-frame sheet can miss overlaps.
- `story.py ship` output can exceed 50 MB at ~105 s; re-encode at ~3.3 Mb/s.

## Root recipe applied (after delivery)
- Root relayed the user's approved "perfect animation" recipe (from x22): `grain: false`, `twos: false`; no puppet slides (Mary planted in arrive / reach / tell, camera pans instead); no sad/happy during a talk span (removed from hook, answer, plea, name, touch, brethren, father, tell; Mary's joy now starts after "Rabboni").
- Not done (needs a paid yes): Suno V6 composed score (12 credits). Current score is the free synth score.
- Root asked to make compile.py's TOON path configurable; I did not edit the shared engine (brief rule; root carries that fix); the CLI is installed at the existing path, so lip sync works here.
- Re-shipped: QA ALL PASS, 46.5 MB.
