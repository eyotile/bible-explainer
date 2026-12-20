# SESSION_LOG: x29-psalm51 "Have Mercy Upon Me" (batch 4)

## 1. Messages and what I did
1. **Root session brief** (arrived as the session's first message, from the parent session): "Project x29-psalm51, 'Have Mercy Upon Me'. Format 2, CONFESSION monologue, about 30 s… HOOK at 0.0 s, whispered and broken: 'Have mercy upon me, O God' (Psalm 51:1). Then 'For I acknowledge my transgressions: and my sin is ever before me' (51:3). WORDLESS, 4–8 s: David kneels and lays the crown down. Rain begins and washes the roof. Then 'Create in me a clean heart, O God; and renew a right spirit within me' (51:10). The colour moves to dawn on this last line. Verse card: Psalm 51:10. 10–18 shots/min. Hold the first shot 3–8 s. Cast: david (existing; use the adult king version if one exists, otherwise ask the user before generating one)…" plus the batch-4 rules (no narrator, 0.6–1.2 s gaps, 4 s verse card and no comment card, colour rules, −14 LUFS, a continuous dipping bed, rain SFX, SFX on hook/turn/payoff, whole-line captions at ~70%, a "Psalm 51" label, no shared engine edits, KJV checked, quote credits, Gemini first and then ElevenLabs v4 after asking, caption rules, no Instagram posting).
   → Read CLAUDE.md, FAST.md, LESSONS.md, playbook v2 and the anchornsoul study. Checked the verses with `tools/verse.py` (51:1, 51:3, 51:10 exact). Found that only the boy-shepherd `david` puppet exists, so I asked the user.
2. **User (question answer):** "Standing + kneeling (Recommended)", approving two GPT Image 2 puppets (12 cr) + Gemini voice (≤1 cr), ≈13 credits.
   → Generated `david_king` (standing, sorrowful, no crown) and `david_kneel` (kneeling, holding the crown) from two references: the Jesus-B style ref and the boy David art via its raw GitHub URL (same face, aged up). Both came out first time. Gemini TTS (Algieba) failed twice with "generate task timeout" (0 credits).
3. **User (question answer):** "Yes, ElevenLabs v4 (Recommended)", switching David's 3 lines to ElevenLabs text-to-speech-v4, voice Roger, ~2 credits.
   → Three v4 jobs in parallel (0.34 + 0.78 + 0.78). Built the scenes, YAML and mix, shipped, and made the thumbnail and social text.

## 2. Decisions and why
- **Adult David as two new puppets** (standing and kneeling-with-crown): the kneel pose carries the wordless "lays the crown down" beat; one standing puppet lowered behind a wall would not read.
- **Crown staging:** the kneeling art holds the crown, so after the kneel shot David is framed behind a code-drawn stone `ledge` prop (listed after him in `chars`, so it draws in front and hides his hands) with a separate `crown` prop resting on the ledge. kneel shot → crown close-up on the ledge → wide → close-up → dawn reads as "he laid it down".
- **Voice:** ElevenLabs "Roger" at stability 0.3 for a broken, intimate whisper. Each line is its own job (cleaner cuts), trimmed and loudnormed to −16 LUFS, then placed at 0.05 / 3.6 / 16.6 s (gaps 1.2 s and an 8.2 s wordless stretch).
- **Format timing:** 27.1 s total, 8 shots (17.7/min), first shot held 4.6 s, verse card 22.8–27.1 (4.3 s).
- **Colour:** four project moods registered from `scenes_x29.py` (violet_night, rain_night, predawn, royal_dawn) with lighter grades than the stock "night" (0.30 → 0.14), a warm lamp rim, lit windows, lamp and moon glows, gold puddle reflections. The dawn is clearly warmer and brighter. No shared palette edit.
- **Captions:** the story style (white bold, stroke, y 1340). The engine splits on commas, so the transcript words carry non-breaking tokens ("O God.", "before me.") and drop two inner commas. Captions then show clean clauses with no orphan word. Lines 2 and 3 are too long for 2 caption lines at 56 px, so each shows as two clauses.
- **Mix:** the engine's sidechain duck stops the music where the voice stem ends (22.3 s), which left the verse card silent. I rendered the synth score (tears → sad → promise → glory → tender), pre-ducked it myself against a padded voice (ratio 2.2, about 5–12 dB dips), and used it as `music.file` with `duck: false`. The bed runs to the final 0.5 s fade.
- **Voice over music 17.0 LU, not the brief's ~11 LU:** QA requires ≥ 15 LU, and ALL PASS is a hard rule, so I kept it at 17.0.
- **Loudness:** the engine's single-pass loudnorm gave −15.7 LUFS; a two-pass loudnorm (video copied) brought it to −14.2. QA re-run: ALL PASS.
- **Rain SFX:** none existed, so I synthesized `library/sfx/syn_rain.wav` (pink + white noise, 12 s, fades) under a new name.

## 3. Problems and fixes
- Gemini TTS "generate task timeout" twice → asked the user → ElevenLabs v4.
- Whisper put "Create" 0.4 s early → fixed by index in `vo_tx.json`; KJV punctuation restored ("transgressions:", "God;").
- Held crown tips peeked over the ledge, and the ledge crown covered his chin → lowered the ledge to y 2000 and moved the crown prop to x 720.
- Orphan caption words ("God", "O", "me") → non-breaking merged tokens.
- Music silent under the verse card → pre-ducked bed (above).
- `social.py` needs `work/caption.txt` first; it also labels 4 hashtags as "(8)", fixed by hand in social.md.

## 4. Lessons for next sessions
- **The engine's ducking ends the music where the narration stem ends** (sidechaincompress stops with its key input). For any verse card or tail after the last word, either set `narration.to` past the card (with vo.wav padded) or pre-duck the score yourself and pass it as `music.file` with `duck: false`.
- **A face for a new age of an existing character:** pass two `input_urls` to gpt-image-2-image-to-image: the style ref, plus the character's own `art.png` via `raw.githubusercontent.com/eyotile/bible-explainer/main/...` (the repo is public). The face carried over exactly.
- **Hide what a puppet holds** with a code prop listed after it in `chars` (a wall or ledge), and put a separate prop where the object "now" is.
- **Projects can add moods** by `palette.MOODS.setdefault(...)` in `scenes_<project>.py`'s `register()`; lighter grades (g 0.10–0.16) keep night scenes from going muddy.
- **Caption orphans:** join short tail words to their neighbour with a non-breaking space in `vo_tx.json` ("O\u00a0God."). The engine strips trailing punctuation anyway.
- **The playbook's "voice ~11 LU over music" conflicts with QA's ≥ 15 LU.** QA wins until the root changes the threshold; 15.5–17 sounds fine with a pre-ducked bed.
- **The story compile's single-pass loudnorm lands ~−15.7 on short, quiet confession reels;** a two-pass loudnorm with `-c:v copy` brings it to −14.

## Credits
- david_king 6.0, david_kneel 6.0 (GPT Image 2), L1 0.34, L2 0.78, L3 0.78 (ElevenLabs v4), Gemini 0 (2 failed). **Total 13.90.**

---

# Part 2: v2 remake after user feedback

## User messages (verbatim) and what I did
| # | Message | What I did |
|---|---------|------------|
| 5 | "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing" | Diagnosed v1 from a 12-frame grid and compared it with x15 (Five Stones). Found the lip-sync tool missing and installed it. Wrote a ~1:30 narrator + Nathan + David script (2 Sam 11–12 → Psalm 51) and quoted ~10 credits. |
| 6 | (after the stop-hook commit) Answer button "Yes make the remake" | Generated Nathan art and Gemini voices (9.42 credits). Built the Nathan puppet, assembled the dialogue and wrote the v2 YAML (26 shots, bright scenes). Shipped with QA ALL PASS (105.7 s) and remade the thumbnail, caption and social text. |

## Diagnosis of v1 ("weird")
1. **Lip sync fell back to loudness on every build.** `compile.py` looks for the toon CLI at a hard-coded scratchpad path from an old session (`/tmp/claude-0/s/931813688050/scratchpad/toon`). In any new container it's missing, so mouths flapped with volume. This is probably true for other recent posts too.
2. The puppet stood small and stiff in wide shots, the crown prop floated on the floor, and the lamp and harp were cut off at the frame edge.
3. The rain and dawn shots had a ledge prop covering two-thirds of the screen, so David looked sunk into a wall.
4. The captions sat over the crown and body.
5. The palette was dim violet night, with one voice and long silences.

## Decisions
- **Format:** back to the batch-1/3 story format at about 1:45 (user: max 2 min). A narrator (Orus, the root narrator family) plus lip-synced David (Iapetus) and Nathan (Algieba), all Gemini library voices with fixed style sentences.
- **Bright palette for all posts (user direction):** palace (red/gold throne), jerusalem (blue sky), valley, meadow (green), glory (gold rays). city_gold was rejected because it's modern skyscrapers.
- **Scripture:** 2 Sam 12:1, 12:5, 12:7a and 12:13 (both halves), and Ps 51:1a and 51:10 spoken word for word. KJV punctuation was restored in the transcripts ("city;", "rich,", "sin; thou", "God;"). The narrator retells 2 Sam 11 gently; Bathsheba is never shown.
- The YAML is generated by `work/make_yaml_v2.py`, which adds `talk` acts per shot from `work/lines.json`, so mouths only move on the speaker's lines.
- v1 is kept in `v1/` (story file, vo.wav, transcript).
- music gain_db −2 gives a gap of 17.4 LU (the narrator voice is quieter than in x15, so gain_db 9 gave only 5.6).

## Problems and fixes
- **Gemini TTS timed out again** (0 credits each time). Smaller jobs and retries worked: the narrator was split into 4 pieces, and one piece needed about 6 tries. Successful costs were 0.5–0.75 each.
- **kie.py retry forgot the model argument:** the first retry passed the JSON as the model. I fixed it and re-ran.
- **make_puppet `--keep` takes `x0,y0,x1,y1`, not "box":** I used 300,90,470,260 for Nathan's head.
- **Transcriber dropped "There" at Nathan's line start:** I merged it into one token "There\u00a0were".
- **A shot id `story` rendered fully black:** it probably clashes with an engine id. Renamed to `parable1`.
- **Dark-brown words fx turned into a blob with its dark outline:** I kept white.
- **Thumbnail `--focus` y is in video pixels:** David's CU face is at about y 1000, not 600.

## Result
- `svg/build/psalm51_post.mp4`: 105.7 s, QA ALL PASS (−14.5 LUFS, TP −0.9, 14.8 shots/min, gap 17.4 LU).
- Thumbnail `svg/build/psalm51_thumb.jpg` ("Thou Art the Man", David angry CU at 53.2 s).
- Credits: v2 9.42 (Nathan art 6.00, voices 3.42). Session total 23.32.

## Lessons for next sessions
- **Lip sync:** run `npm install --prefix /tmp/claude-0/s/931813688050/scratchpad/toon @anime-studio/cli@0.6.2` at setup (or fix the TOON path in compile.py/setup.sh). Without it, every video's lip sync is loudness-only, which the user notices as "weird".
- **The user wants:** max 2 min, narrator plus characters talking in sync, bright colourful scenes for ALL posts, no dim "cozy" palette.
- **Gemini timeouts:** split long narrator text into ~200-character jobs and retry; failures are free.
- **Avoid shot id names** that may clash with engine ids (e.g. `story`).

---
# Part 3: v3 "perfect animation" pass

## User message (verbatim)
> "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"

**What I did:**
- Checked v2 densely at 3 fps and fixed every defect I found.
- Rebuilt the video from the new generator `work/make_yaml_v3.py`.
- Wrote the rules into `video-studio/FAST.md` ("Post quality rules") so they apply to all posts.

## Defects found in v2 and decisions
- **"Scratch":** the paper grain overlay → `grain: false`.
- **Choppy/"glitchy" movement:** `twos` (characters stepped at 15 fps) → `twos: false`.
- **Hard cuts everywhere:** went back to the default 0.25 s dissolves. Hard cuts remain only on "BUT GOD KNEW" (25.0) and "THOU ART THE MAN" (60.1).
- **Slam titles clipped at the edges:** added a width guard to the generator (0.85 em × size × peak scale ≤ 980). Long titles were resized or split (THOU ART / THE MAN).
- **Callouts lingering into the next shot:** a guard checks that `to` + 0.3 s is before the cut.
- **The throne's yellow back looked like a halo behind heads:** offset close-ups (`cu()` helper, David x 700, Nathan x 380).
- **The crown vanished between kneel and stand:** a crown prop now lies on the ground in the final shot.
- **The lamb glided without walking:** it now only uses look actions.
- **Sheep sat in the caption band:** moved them up to y 1520–1650.
- **Music was too quiet** (bed −34 LUFS after ducking):
  - each story beat now has its own mood (17 mood changes, with silence before "Thou art the man");
  - duck_ratio is 2.5 and gain_db −0.6, for a gap of 15.7 LU.
- **SFX added** on transitions and key words: whoosh, swish, taiko, toll, impact, heartbeat, riser, bell, sparkle, bell_low.
- **Motion graphics added:**
  - opening icons (crown THRONE, sword ARMY, heart GOD'S FAVOUR);
  - a "ONE EVENING…" type card;
  - a grey desaturation on the sin beat;
  - a map PALACE → FRONT LINE;
  - stamps HIDDEN and TAKEN, and a heart icon "LIKE A DAUGHTER";
  - bursts on BUT GOD KNEW and FORGIVEN;
  - word-by-word KJV verses for 51:1 and 51:10;
  - a closing "BRING IT TO HIM".
- The new icons (crown, sword, heart, sheep) are in `tools/svgkit/scenes_x29.py`. The shared engine was not edited.

## Problems and fixes
- **Icons callout KeyError:** it needs a `from` key; I added it.
- **Width factor 0.7 still let titles touch the edges:** changed it to 0.85 with a 980 limit.
- **Mix gap fell to 14.0 at gain_db +1:** set gain_db to −0.6, which gives 15.7.
- **"HE HAD EVERYTHING" crosses a cut on purpose** (it sits over the dissolve). I exempted it in the guard.
- **Thumbnail focus for an offset close-up:** the camera follows the character, so the face is still at about x 540, y 1000.
- **Push:** `git push` returns 403 every time, so the commits stay local, per the brief.

## Result
- `svg/build/psalm51_post.mp4`: 105.75 s, QA ALL PASS. Loudness −14.5 LUFS, TP −1.2, gap 15.7 LU, 14.2 shots/min, 1 flash.
- Thumbnail `svg/build/psalm51_thumb.jpg` (David close-up at 53.2 s, "Thou Art the Man").
- Credits: v3 0. Session total 23.32.

## Lessons for next sessions
- Follow the "Post quality rules" in FAST.md for every post. Start from `work/make_yaml_v3.py`, which has the width guard, the cut guard, the offset close-up and the automatic talk acts.
- Always check a 3 fps contact sheet; the 12-frame preview misses clipped titles and lingering callouts.
- Music: set a mood per beat and aim for a gap of ~15.5–16 LU. A gap of 17+ makes the bed inaudible on a phone.
