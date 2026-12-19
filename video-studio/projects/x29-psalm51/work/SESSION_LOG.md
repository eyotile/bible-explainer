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
