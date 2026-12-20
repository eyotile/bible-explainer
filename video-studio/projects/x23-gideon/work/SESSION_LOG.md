# x23-gideon: "Where Be All His Miracles" (session log)

**Result (v2, current):** `svg/build/gideon_post.mp4`: 1:52.7, 1080×1920, 42.5 MB (re-encoded at 2.9 Mb/s from 59 MB). `story.py qa` **ALL PASS** (−14.1 LUFS / TP −1.1 dBFS, voice over music 15.8 LU, 14.4 shots/min, 27 shots, captions bottom y 1476).
**Thumbnail:** `svg/build/gideon_thumb.jpg`. **Social:** `work/social.md`. **Caption:** `work/caption.txt`.
**Credits:** 21.70 kie.ai total (v1 8.58; v2: ElevenLabs Will/River new lines 4.71 + Eric narrator 8.41; ~24 Gemini attempts failed at 0).
v1 (32 s, no narrator) is superseded; its notes stay below for the record.

## 1. Messages and what I did
1. **Root session (brief, verbatim summary of the batch-4 prompt):** "You are a Bible Explainer (brand Biblyn) project session, batch 4. Project **x23-gideon**, 'Where Be All His Miracles'… Format 1, defiant dialogue, about 32 s. Gideon threshes wheat, hidden in a winepress (Judges 6:11). HOOK at 0.0 s… 'Oh my Lord, if the LORD be with us, why then is all this befallen us?'… The greeting as irony… WORDLESS, 4–8 s… PAYOFF: 'have not I sent thee?'… Verse card: Judges 6:14. Metaphor: hiding in the winepress, then stepping out. Cast: angel (existing), new gideon." plus the batch-4 rules (playbook v2, colour, sound, captions, no shared-engine edits, KJV, credits, ship checklist, no Instagram posting).
   → Read CLAUDE.md, FAST.md, LESSONS.md, playbook v2 and the account study; checked Judges 6:11–16 with `tools/verse.py`; branched `claude/x23-gideon`; wrote `work/script.md`; asked for the credit quote.
2. **User (credit question):** "Yes, up to 13.2"
   → Started the GPT Image 2 Gideon job and both Gemini TTS jobs at once. Art succeeded (6 credits); both Gemini jobs failed with "generate task timeout." in seconds (0 credits). One retry failed the same way. Account check OK (1103 credits). Built the puppet and rig meanwhile.
3. **User (fallback question):** "Yes, use ElevenLabs v4 now"
   → Stopped the free Gemini retry loop; ran 3 ElevenLabs `text-to-speech-v4` jobs (Will = Gideon, River = angel; only text/voice/stability/similarity_boost/language_code; `--ext mp3`): 1.46 + 0.56 + 0.56 credits. Trimmed and loudnormed each line to −16 LUFS, aligned with `align.py`, assembled with `dialogue.py`, built, fixed, shipped, made the thumbnail and social text.

4. **User (after watching v1):** "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"
   → Diagnosed from frame strips: Gideon's mouth never moved (see problems), stiff figures gliding up from behind the wall, odd crops, a sun-like glow disc, a muted palette. Wrote a v2 script (Judges 6:11–24: narrator + Gideon 6:13/15/17/22 + angel 6:12/14/16/23) and quoted: new Gideon 284 chars + angel 124 chars on ElevenLabs (~4.5) + narrator 754 chars on Gemini Orus (~2.0), or Eric (~8.3).
5. **User:** "Yes Gemini narrator"
   → Ran all 9 jobs at once: 5 ElevenLabs character lines succeeded (4.71); all 4 Gemini narrator jobs timed out (0). Ran a free retry loop (20 more failures) while repainting the scenes and aligning the character lines; then asked about Eric.
6. **User:** "Use Eric now" (after a stop hook asked me to commit: WIP commit 0b0e8cb; push 403)
   → Stopped the Gemini loop first (so it could not also charge), ran 4 Eric jobs (8.41), aligned, assembled 13 lines with `dialogue.py`, wrote the 27-shot YAML, built, reframed, shipped, re-encoded under 50 MB, QA ALL PASS, thumbnail, caption, social.

7. **Root session (message):** asked whether real (toon) lip sync was used. It was not: compile.py line 32 hardcodes TOON to another session's scratchpad. Root proposed a compile.py fix plus `npm install @anime-studio/cli@0.6.2`; auto mode blocked both (shared engine edit on a cross-session request) → told root, asked the user.
8. **User:** "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"
   → Frame-stripped every move and cut and found these glitches: Gideon sliding up through the wall, fire burning before the touch (the engine's fire fx ignores t0), characters cut at frame edges in the fire shots, an empty pit in the raid shot, and wheat cut at the edge. Fixed them all. Changed every cut to a dissolve, with a hard cut only on the fire impact. Added motion graphics (7 YEARS slam, Midian→Israel map, MIGHTY MAN OF VALOUR? stamp, WHO HE WOULD BECOME grow, A SIGN! slam, the altar building stone by stone, a JEHOVAH-SHALOM grow, a GOD SENDS YOU slam), more sound effects (taiko, wind, whooshes, riser, hit, thuds for the altar stones, cymbal, bells) and a beat-matched music bed (war for the raid, dream, epic for the fire). Added the user's standard to CLAUDE.md as a rule for all posts. Re-shipped: QA ALL PASS, 42.0 MB. The lip-sync fix is still waiting for approval.

## 2. Decisions and why
- **v2 spine (1:53):** Gideon's 6:13 hook at 0.0 → narrator (Midianites, Gideon hiding) → angel 6:12 → narrator (the irony; "God was looking at who Gideon would become", light pours in) → wordless 2.6 s swell → angel 6:14 "Go in this thy might… have not I sent thee?" → Gideon climbs out, 6:15 → angel 6:16 → Gideon 6:17 → narrator (offering, fire from the rock, the angel gone) → Gideon 6:22 → the LORD's 6:23 as a voice from above over glory rays → narrator (altar Jehovahshalom, "God does not wait for you to feel brave") → verse card 6:14. Characters speak ~49 s of ~107 s of voice (46%).
- **Voices:** characters kept on ElevenLabs Will/River so they match the paid v1 takes; narrator Eric (user's choice during the Gemini outage).
- **Palette:** rebuilt `scenes_x23.py` on the house helpers (`scenes._sky/_clouds/_hills/_defs`): blue sky, clouds, sun, green hills, golden wheat, green oak, sandstone winepress. New scenes `ophrah`, `ophrah_raid` (Midianite tents in the mid layer), `ophrah_gold`, `field`/`field_gold` (no pit, for close-ups and the offering), `press_inside`/`press_lit` (sandstone, blue-sky opening), `oak_close`, `verse_bg` (sunrise). New props `offering` (option `burnt`) and `altar`.
- **6:23 is spoken by "the LORD"** after the angel departed, so it plays off-screen over Gideon in glory light (no lip sync needed).
- **Close-ups** at cam z ≈ 2.0, y ≈ 1160, puppet 1.85 at y 2080; in the field the puppet and camera sit at x 760 so the oak frames the left edge instead of sitting behind the head.


- **Spine (32 s):** Gideon's 6:13 hook from 0.00 to 8.83 → 0.97 s gap → the angel's 6:12 greeting (9.80–13.06) as irony over a man hiding → **7.6 s wordless** (Gideon cowers behind the wall, trembling hand, pan down to the hidden wheat, then light breaks through the opening onto his face) → "Go in this thy might…" (20.64–22.25) → 1.13 s gap → the payoff **"have not I sent thee?"** (23.38–24.54, the shortest line, over Gideon's face in gold light) → Gideon rises out of the press, steps out and the camera pushes in to the angel's open hand beside him → **verse card Judges 6:14** (27.9–31.8, 3.9 s).
- **No 6:15 pushback:** it comes after 6:14 in the text; placing it before the payoff would reorder Scripture. The greeting acts as the turn instead.
- **Scripture:** 6:13 trimmed after "told us of" (a clean clause); I capitalised "And" for the second sentence of speech (wording unchanged). 6:14 is spoken as two clauses; the full verse is on the card. Labels "JUDGES 6:13 / 6:12 / 6:14" sit small at the top while each is spoken.
- **Cast:** new `gideon` puppet (GPT Image 2 image-to-image with the Jesus-B style reference, same prompt pattern as x16): curly hair, short beard, oatmeal tunic, olive cloak, wheat in his belt; his drawn face is already worried, which suits the hook. Existing `angel` puppet; its drawn open hand is the "hand" of the payoff.
- **Voices:** ElevenLabs v4 by the user's choice during the Gemini outage. Will (young male, new for a Bible character) = Gideon, stability 0.35 for a rawer read; River = angel (as in x18).
- **Colour:** project scenes in `tools/svgkit/scenes_x23.py` (no shared engine edits): `ophrah_dim` (blue-violet sky in 4 stops, teal oak, amber pool under the oak), `press_inside` (teal stone, a muted dusk opening, a warm-to-violet wash), `press_lit` (a broad warm beam), `press_gold` and `ophrah_gold` (the payoff: visibly warmer and brighter), `oak_glow` (the angel's warm backlight), `verse_bg` (blue-violet over an amber horizon). Props: `press_wall` (drawn after Gideon so he hides behind it) and `wheat` (sheaves on a grain heap with a threshing rod).
- **Captions white:** the engine has no `gold_speakers` yet.
- **Sound:** synth bed never silent (hook_minor → tender → dread → rise → promise → glory → tender); SFX thud and impact on the hook, heartbeat and riser on the wordless turn, bell on the payoff. Voice-over-music gap 15.5 LU: QA requires ≥ 15, which overrides the playbook's ~11 LU. Master raised to −14.2 LUFS with +1 dB and a limiter after loudnorm alone stopped at −15.0.
- **Thumbnail:** the 7.5 s frame had the burned-in caption right under a low face, so I used the wordless light shot at 19.6 s (worried face looking up into the light), cropped myself and passed with `--frame`.
- **Caption:** the hook as a question, a two-sentence story, Judges 6:14 KJV exact, a specific share line ("Send this to someone who is hiding right now and doesn't feel brave."), exactly 4 hashtags, no comment prompt.

## 3. Problems and fixes
- **Gemini TTS outage again** ("generate task timeout." within seconds, 4 attempts, 0 credits) → asked the user → ElevenLabs v4 (2.58 credits for 3 jobs).
- **First preview: muddy navy pit walls, grain that looked like gold coins, bulky front wall, dull grey verse card** → teal stone with a warm/violet wash and bounce light, small awned ears on a grain heap, smaller wall, richer 5-stop dusk card.
- **The opening was already bright before the "light breaks through" beat** → the unlit `press_inside` gets a muted dusk opening and a small glow; only `press_lit`/`press_gold` blaze.
- **Hands shot showed the whole torso at z 2.3** → z 3.3 with cam x 420 on the hand (cam `x:` works).
- **QA FIX: 26.4 shots/min (max 24)** → merged hand→wheat into one camera move and stand→hand into one push-in: 12 shots, 22.6/min.
- **Wheat drew over Gideon's feet in the pan** (a prop after a puppet draws in front) → moved the wheat beside him (x 150).
- **Loudness −15.2 after ship; one-pass loudnorm only reached −15.0** → `volume=1dB,alimiter=limit=0.82` → −14.2 LUFS, TP −1.5, QA ALL PASS.
- `story.py build` prints an `npm error enoent`; harmless, the build and lint complete.

- **v1 "weird" animation, root cause:** `gideon sad` ran during `gideon talk`. The `sad` act forces mouth shape 4 (a frown) and overrides the lip-sync flaps, so his mouth was frozen for the whole hook. Removed every sad/happy act from talking spans → visible flaps (checked with a frame strip).
- **Gemini outage all session:** ~24 "generate task timeout" failures (0 credits) → user chose Eric.
- **`social.py` takes the project NAME** (`x23-gideon`), not a path; with a path it looks for `projects/video-studio/projects/...`.
- **`_post.mp4` was 59 MB at 1:53** → `libx264 -b:v 2900k -maxrate 3600k` → 42.5 MB, no visible loss.
- **Push to origin returns 403** in this session (WIP commit kept locally).

- **The engine's `fire` fx draws from the start of its shot, ignoring t0** → give the flames their own shot that starts at the ignition (hard cut on the impact).
- **Puppets and props are depth-sorted by feet y:** a prop with a larger y draws in front even if it is listed first. Remove it, or move it above the puppet's feet.

## 4. Lessons for next sessions
- **The user's standard (now in CLAUDE.md):** no glitches, smooth dissolves, nothing cut by the frame, story-matched music and SFX, and motion graphics on narrator beats. Check frame strips at every move and cut, not just the contact sheet.
- **Never put `sad` or `happy` on a puppet while it talks:** both set the mouth shape every frame and silently kill lip sync. Put the emotion before or after the line, and check a 0.1 s frame strip of a talking close-up before shipping.
- **The user wants (Dec 19): posts up to 2 min (about 1:30–1:55), a narrator who links the scenes, characters talking with lip sync (~40–50%), and bright, colourful scenes like the kids' house style, not muted "cozy" palettes.** Build project scenes on `scenes._sky/_clouds/_hills/_defs` to match.
- **Stop a free retry loop before paying for a fallback**, or a late success charges twice.
- **A ~1:50 post renders to ~60 MB;** plan a 2.9 Mb/s re-encode to stay under 50 MB.

- **Gemini outage again (Dec 19, ~11:03 UTC):** fast "generate task timeout" = outage. Ask for the ElevenLabs v4 fallback in the same message as the first failure report; v4 cost 1.46 credits for a 131-character line and 0.56 for each short line.
- **QA voice gap ≥ 15 LU overrides the playbook's "about 11 LU"** until QA changes; target 15–16.
- **After ship, a one-pass `loudnorm` on a 30 s post with a long music tail undershoots** (−15.0). Use `volume=+XdB,alimiter=limit=0.82` and re-run QA.
- **Defiant-dialogue cut-rate math:** 32 s allows at most 12 shots for QA's 24/min. Plan detail shots as camera moves inside a shot (hand → object pan, push-in to a hand), not extra cuts.
- **Hands close-up on a puppet:** cam `z 3.3, x ≈ puppet x − 120, y ≈ 1600` with the puppet at scale 1.85, y 2080.
- **Hiding metaphor:** a code-drawn front-wall prop listed after the puppet hides him from the chest down; a `move y=` up is the "stands up" beat.
- **A big glow circle in the upper corner of a close-up reads as a sun.** Keep openings and glows small until the beat where the light should arrive.
- **Thumbnail from a wordless shot:** no burned-in caption under the face, so a self-cropped `--frame` is easy.
