# x21-storm: session log

Format 1 "defiant dialogue", Mark 4:35-41, Jesus calms the storm. Final: `svg/build/storm_post.mp4` (29.67 s, 16.8 MB),
thumbnail `svg/build/storm_thumb.jpg`, `work/social.md`, `work/caption.txt`. QA: ALL PASS. Credits: 2.12 (ElevenLabs v4).
**Status: TEST ONLY, not for posting (user's decision).**

## 1. User messages (verbatim) and what I did
- (Brief from root session, not a user message): build the storm video, ~32 s, hook at 0.0, no narrator, wordless calm, gold Jesus captions, no comment ask.
  -> Checked KJV verses, wrote script.md, voice requests, scenes_x21.py (moonwarm mood, galilee_calm scene, glow/bolt/flash/rope_hands props), make_yaml.py, gold caption support; built with placeholder audio. Asked to approve Gemini voices (~0.9 credits).
- "Approve voices" -> Ran Gemini TTS (Charon / Iapetus). kie.ai Gemini was down 22:21-23:22 UTC (524 "generate task timeout", 0 credits each). Stopped retrying per LESSONS and asked: ElevenLabs v4 (~2 credits) or wait.
- "Use ElevenLabs" -> 4 per-line ElevenLabs v4 jobs (Jesus = George, Peter = Liam), 2.12 credits. Loudnormed per line, transcribed, dialogue.py, YAML, build, fixes, ship (ALL PASS), thumbnail + social.md.
- "no  we won't post this it is a test" -> Not posted to Instagram. Marked the project as a test; told the root session.

## 2. Decisions and why
- Peter voices the disciples (john puppet is John the Baptist, not in the boat).
- One ElevenLabs job per line so the shout and the hushed payoff get different stability (hook 0.3, payoff 0.75) and their own loudness (hook -16, Jesus -17, payoff -19 LUFS).
- Peter = Liam (new ElevenLabs voice; Chris is already Joseph). Jesus = George (established ElevenLabs Jesus).
- Gaps: 1.2 s before "Peace, be still", 1.0 s before the payoff; 6.0 s wordless calm stretch between Jesus's lines (4.8 s of pure calm picture).
- Caption text matched to KJV casing/punctuation by editing tx_*.json words ("Master," "carest" "Peace," "be" "how").
- No comment-prompt end card (brief + playbook v2 say share line, no comment ask). This conflicts with CLAUDE.md's "End on a comment-prompt card"; flagged to root.
- Music gain -9 dB -> 17.2 LU voice-over-music gap.
- Shared-engine change (opt-in): `gold_speakers` in YAML colours that speaker's caption gold (compile.py + engine.js).

## 3. Problems and fixes
- kie.py first arg must be the project path, not the name (crashed writing its log; tasks had failed anyway, 0 credits).
- Gemini outage ~1 h -> ElevenLabs v4 fallback after the user's yes.
- ElevenLabs v4 on kie rejects `speed` and `style` (422, no charge). Only text, voice, stability, similarity_boost, language_code.
- kie.py saved MP3s as .png without `--ext mp3`; renamed.
- Sleeping-Jesus close-up was ~0.1 s with eyes closed: re-anchored t_sleep = cut1+.75, t_wake = peace.s-.7, t_peace = peace.s-.35, and 1.2 s pause before "Peace".
- "Peace, be still" shot showed Jesus waist-deep in the sea (read as walking on water): added boatc gunwale in front at [480,1990,1.7], waves moved to y 1900.
- Earlier art fixes: pillow (read as a hat) and a shoulder-hand prop (pale disc) removed; rope hands redrawn as knuckled fists (first read as barrels).
- Music bed initially 3.6 LU over the voice at gain 11 -> gain -9.

## 4. Lessons for next sessions
- ElevenLabs v4 on kie.ai: send only text/voice/stability/similarity_boost/language_code; `speed`/`style` return 422. Use `--ext mp3`.
- For shout vs whisper on ElevenLabs, one job per line with different stability, then loudnorm each line separately.
- A cut placed by "line end minus X" can collapse to nothing when lines are close; give anchored shots a minimum length (check with snapshots at the exact times).
- When Jesus speaks in a mid-shot on a boat story, put the boat gunwale in front of him or it reads as walking on water.
- ElevenLabs Peter = Liam (reuse for Peter in later ElevenLabs posts).

## Follow-up: user feedback on the test
- "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"
  -> Found the lip-sync tool path in compile.py pointed at another session's scratchpad, so every build here fell back to loudness mouth-flapping (not synced to words). Fixed: TOON_PREFIX / ~/.cache/toon, setup.sh installs @anime-studio/cli@0.6.2. Told root the standing directions.
- Standing directions from the user (all posts): up to 2 min, narrator voice-over plus characters who speak with lip sync, bright colourful pleasant palette (not the dim navy/purple "cozy" grade).

## v2 rebuild (narrated, colourful, lip sync), 1:41
- "Rebuild storm post" -> Gemini TTS still down (3 jobs, 0 credits). Asked; user chose "ElevenLabs now". 18 per-line ElevenLabs v4 jobs (narrator Eric, Jesus George, Peter Liam): 13.55 credits (7 hit a 429 rate limit with no charge and were rerun 4 s apart).
- Final: svg/build/storm_post.mp4 (100.97 s, 45.9 MB after CRF 22), thumbnail "HE WAS ASLEEP?!" (Mark 4:38, sleeping frame), work/social.md. QA ALL PASS (-14.2 LUFS, gap 17.1 LU).
- Session credits total: 2.12 (v1 test) + 13.55 (v2) = 15.67.

### Decisions
- Script: hook (Peter, 4:38) -> narrator frame -> golden shore flashback -> 4:35-41 with Jesus and Peter speaking their lines -> "he is in the boat with you" -> comment card ("What storm do you need him to calm? One word").
- Bright palette: new code-drawn scenes galilee_shore, galilee_sunset, storm_vivid, galilee_bright and moods sunny, stormvivid (light grade only). Even the storm is saturated indigo/teal, not murky.
- One ElevenLabs job per line, loudnormed per line (shouts -15, whisper -19); words mapped to lines by time, then replaced with the known script text (KJV casing).
- Engine (shared, additive): acts `fear` (lowered brows, tremble, worried mouth when silent) and `yell` (shout pose without freezing the mouth) so lip sync keeps working; `shout` freezes the mouth open.

### Problems and fixes
- Lip sync tool path was hard-coded to another session's scratchpad -> TOON_PREFIX / ~/.cache/toon + setup.sh install. Lip sync now runs (no fallback warning).
- Peter's resting grin in storm/awe shots -> `fear` act.
- Beached boat overlapped Peter on the shore -> moved off to x 1120. "IN THE BOAT WITH YOU" ran off the frame -> size 58.
- 64.7 MB render -> CRF 22 re-encode (45.9 MB), QA re-run ALL PASS.
- First thumbnail crops cut the face / sticker -> t 50.0 (before the ASLEEP?! sticker), focus 380,900, zoom 1.2.

### Lessons
- Check the build log for "lipsync: toon not available" every time; without it, mouths flap to loudness.
- kie.ai ElevenLabs rejects bursts: start jobs ~4 s apart.
- Puppet resting mouth is a grin: for fear/awe beats use a non-grin mouth when not talking.
- Palette moods only grade; a bright look needs bright scene art.

## v3 polish pass: "perfect animation" (a standing rule for all posts)
- User: "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"
  -> Diagnosed what read as glitches and fixed each in the shared engine and compiler, then rebuilt v2 with them. No new paid calls (0 credits).

### What looked wrong, and the fix
- **"Scratches":** the default paper-grain overlay -> `grain` is now off by default (`grain: true` turns it back on).
- **Stutter:** characters animated "on twos" (15 fps) -> `twos` is now off by default.
- **Eyes pop open on cuts:** held acts (pray, lean) eased in after each cut -> any act that runs `start`→`end` is pre-rolled 0.8 s, so it's already at its full pose on the first frame.
- **Riders sliding on the deck:** the boat and its riders rocked about different pivots -> `float` takes `px`/`py`, and riders rotate about the boat's pivot. `bob(names, amp, roll, pivot)` in make_yaml.
- **Hard cuts everywhere (31 shots):**
  - The default transition is now an eased 0.45 s dissolve.
  - `cut: flash` gives a white bloom peaking on the cut; used for the lightning and for the storm-to-calm change.
  - `cut: whip` gives a 0.32 s slide; used between two close-ups of the same person, where a dissolve would show a double image.
  - `cut: hard` is still available.
- **Patchwork music:** synth mood sections -> one composed score, `work/score.py` -> `assets/score.wav`:
  - It stays in D the whole way: minor for the storm, major for the shore, the calm and the promise.
  - Sections are cued to the line times and overlap.
  - Taiko and strings build to Peter's cry; strings rise on A under "he arose".
  - **Dead silence under "Peace, be still."** Then the calm swells in and the shore theme returns for the ending.
  - In the YAML: `music: {file: ../assets/score.wav}`.
- **SFX:** `tools/svgkit/nature_sfx.py` makes nature sounds into `library/sfx`:
  - `amb_storm`, `amb_calm`, plus 12 s versions `amb_storm12` and `amb_calm12`
  - `syn_thunder` (on each lightning flash), `syn_wave` (wave hits), `syn_lap` (calm water)
  - The storm bed is timed to end exactly as Jesus says "Peace".
- **Motion graphics** (new fx; all are pure functions of t):
  - `wind`: streaks across the storm.
  - `spray`: droplets on wave hits.
  - `ripples`: rings on calm water.
  - `sweep`: a light-leak pass at the sunset crossing, the calm and the ending.
  - `bloom x y r a`: a soft glow behind Jesus on "Peace, be still". The first try at full strength washed out his face, so `a=` intensity was added and it now sits behind his head at 0.55.

### Lessons
- **Defaults are now smooth:** no grain, no twos, dissolve transitions. Ask for a hard cut only when you mean it.
- **Score:** compose one score per story (copy work/score.py), keyed to lines.json, with a silence on the key line. Don't use synth mood patchwork.
- **Ambience:** a sfx cue can't be trimmed, so pick a bed length that ends where the scene ends.
- **Riders:** whenever characters ride a prop, pass the prop's pivot to their float.
- **Screen-blend glows over faces:** keep `a` ≤ 0.6 and put the centre behind the head, not on the face.
