# x23-gideon: "Where Be All His Miracles" (session log)

**Result:** `svg/build/gideon_post.mp4`: 31.9 s, 1080×1920, 18.9 MB. `story.py qa` **ALL PASS** (−14.2 LUFS / TP −1.5 dBFS, voice over music 15.5 LU, 22.6 shots/min, captions bottom y 1476).
**Thumbnail:** `svg/build/gideon_thumb.jpg` (Gideon looking up into the light, "WHERE BE ALL HIS MIRACLES?", tag Judges 6:13). **Social:** `work/social.md`. **Caption:** `work/caption.txt`.
**Credits:** 8.58 kie.ai (GPT Image 2 Gideon art 6.00 + ElevenLabs v4 voices 2.58; 4 Gemini TTS attempts failed at 0). Approved cap: 13.2.

## 1. Messages and what I did
1. **Root session (brief, verbatim summary of the batch-4 prompt):** "You are a Bible Explainer (brand Biblyn) project session, batch 4. Project **x23-gideon**, 'Where Be All His Miracles'… Format 1, defiant dialogue, about 32 s. Gideon threshes wheat, hidden in a winepress (Judges 6:11). HOOK at 0.0 s… 'Oh my Lord, if the LORD be with us, why then is all this befallen us?'… The greeting as irony… WORDLESS, 4–8 s… PAYOFF: 'have not I sent thee?'… Verse card: Judges 6:14. Metaphor: hiding in the winepress, then stepping out. Cast: angel (existing), new gideon." plus the batch-4 rules (playbook v2, colour, sound, captions, no shared-engine edits, KJV, credits, ship checklist, no Instagram posting).
   → Read CLAUDE.md, FAST.md, LESSONS.md, playbook v2 and the account study; checked Judges 6:11–16 with `tools/verse.py`; branched `claude/x23-gideon`; wrote `work/script.md`; asked for the credit quote.
2. **User (credit question):** "Yes, up to 13.2"
   → Started the GPT Image 2 Gideon job and both Gemini TTS jobs at once. Art succeeded (6 credits); both Gemini jobs failed with "generate task timeout." in seconds (0 credits). One retry failed the same way. Account check OK (1103 credits). Built the puppet and rig meanwhile.
3. **User (fallback question):** "Yes, use ElevenLabs v4 now"
   → Stopped the free Gemini retry loop; ran 3 ElevenLabs `text-to-speech-v4` jobs (Will = Gideon, River = angel; only text/voice/stability/similarity_boost/language_code; `--ext mp3`): 1.46 + 0.56 + 0.56 credits. Trimmed and loudnormed each line to −16 LUFS, aligned with `align.py`, assembled with `dialogue.py`, built, fixed, shipped, made the thumbnail and social text.

## 2. Decisions and why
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

## 4. Lessons for next sessions
- **Gemini outage again (Dec 19, ~11:03 UTC):** fast "generate task timeout" = outage. Ask for the ElevenLabs v4 fallback in the same message as the first failure report; v4 cost 1.46 credits for a 131-character line and 0.56 for each short line.
- **QA voice gap ≥ 15 LU overrides the playbook's "about 11 LU"** until QA changes; target 15–16.
- **After ship, a one-pass `loudnorm` on a 30 s post with a long music tail undershoots** (−15.0). Use `volume=+XdB,alimiter=limit=0.82` and re-run QA.
- **Defiant-dialogue cut-rate math:** 32 s allows at most 12 shots for QA's 24/min. Plan detail shots as camera moves inside a shot (hand → object pan, push-in to a hand), not extra cuts.
- **Hands close-up on a puppet:** cam `z 3.3, x ≈ puppet x − 120, y ≈ 1600` with the puppet at scale 1.85, y 2080.
- **Hiding metaphor:** a code-drawn front-wall prop listed after the puppet hides him from the chest down; a `move y=` up is the "stands up" beat.
- **A big glow circle in the upper corner of a close-up reads as a sun.** Keep openings and glows small until the beat where the light should arrive.
- **Thumbnail from a wordless shot:** no burned-in caption under the face, so a self-cropped `--frame` is easy.
