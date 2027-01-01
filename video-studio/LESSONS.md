# Lessons learned (read before every video; the root session adds to this after every batch)

Each entry gives the mistake or discovery, then the rule. The source is in brackets.

## User's standing rules for every post (Dec 2026, x31: "this has to be as a rule for all the ads")
- Length up to 2 minutes (~1:30–1:55 is the target), not 30 s shorts.
- Colourful, bright and pleasant to watch. No muted "cozy" grades: keep mood grades light (g ≤ .06) and use vivid sky gradients.
- Characters take part and TALK with word-shaped lip sync, and a narrator voice-over links the scenes. Lip sync needs the toon CLI at the path `compile.py` expects; if the build prints "toon not available", fix that first (it silently falls back to a loudness mouth flap that looks weird).
- Animation must look polished: no glitches or scratchy artefacts, accurate movement, nothing popping or cut off. Use soft dissolves between shots (the default; `cut: hard` only on one deliberate punch beat at most), slow camera moves on every shot, and characters that stay fully in frame (heads never cropped).
- Background music scored to the story beat by beat (synth moods), ducked under the voice and never silent.
- SFX on the key moments (reveals, turns, the name, the verse card).
- Motion graphics on top for visual polish: light motes, sunrays, sparkles, twinkles, glows, animated verse words.

## Content and accuracy
- Never state something Scripture doesn't say.
  - Simeon's "40 years" is not in Luke 2, so the title must not say it. [x09]
  - Matthew 2:11 says the wise men came to a *house* and saw a *young child*, so no manger in that scene. [x08]
- If a label says "LUKE 2:26", the text under it must be the exact KJV wording, not a paraphrase. Paraphrases get no reference label. [x09]
- Do not contradict yourself: don't say "the Bible records no words from Joseph" and then give him a spoken line. Pick one. [x06]
- Stories that are not Bible scenes (Leah, Sam and others) are parables. Never present them as events from Scripture. [e01]

## Engagement (what the user liked)
- v2 beats v1. Characters speak about 40–50% of the spoken time with lip sync, and the narrator only links scenes. The user asked for v2 on all five Christmas videos. [x06–x10]
- Score the music beat by beat: one mood per story beat (for example dread, prophecy, tense, tears, promise, rise, slowmo, glory, silent_night_full, end), with a held silence on the key line ("It's Him"). [x09, x10]
- Open on a mystery hook line in the first 2 s, with on-screen text slams on the turning points ("WRONG KING", "GONE.", "SECRETLY…").
- Show verses word by word (explainer `words` fx). While a verse is on screen, hide the captions for that stretch. [e05]
- Aim for 1:30 (the user asked for this on every Christmas video).
- End on a comment-prompt card only. No website, no Biblyn, no links (user rule for first deliveries). The question must be easy to answer: one word, a letter or an emoji.

## Characters and art
- Use only the puppet cast (`video-studio/brand/puppets/`). Never redraw a character.
- New characters: GPT Image 2 image-to-image with the Jesus B reference, then `tools/make_puppet.py` (the single puppet maker), then fix the rig landmarks by eye on a measuring grid.
- Do not copy other creators' characters or voices (for example @christthroughai). Their look and their voices are their brand. Clone a voice only with recorded consent.
- Background cut: flood fill near-white from the edges, then remove enclosed pure-white pockets outside the head. Colour-keying punches holes in white wings, lambs and beards. [x05]
- Puppets keep their drawn smile. Use `sad` / `happy` acts on emotional lines, or Joseph smiles through "GONE." [x06]
- Puppets have no legs: walking is a glide with a bob, so keep walking shots short.

## Voices (`video-studio/brand/voices/voices.md`)
- New videos use Gemini 3.8 Flash TTS on kie.ai (about 2 credits per minute), not ElevenLabs (12 per 1,000 characters).
- Jesus is always Charon. Rotate the narrator (Orus, Sadaltager, Rasalgethi) between videos.
- About 1 in 4 Gemini takes comes back nearly empty (under 1 s) or fails. Always check the duration and redo once; the redo costs only cents.
- Whisper sometimes invents words ("it.?", "running.?", a doubled "when"). Check `tx_*.md` and remove words with p < 0.1. If the words are already known, `tools/align.py` aligns them to the script. [e05, x09]

## Engine and YAML gotchas
- YAML turns `yes`, `no`, `on` and `off` into true/false. Quote them in lists, and never use them as shot ids. A shot named `yes` rendered black. [x05]
- Never use `story` as a shot id: it clashes with the composition root id and the shot renders black. [test-02]
- An `@word` cue matches the first time the word is spoken. Use `@word#n`. Repeated words ("detail", "robe", "runs", "not") anchored callouts to the wrong moment. [e05]
- Numeric times in `do:` are timeline seconds, not shot-relative.
- Hidden callouts must also be `visibility:hidden`, or the layout check reports overlaps. [e05]
- Music: keep the voice at least 15 LU over music and effects; QA measures it. Effects are levelled by peak. Louder scores are allowed with `music.gain_db` or `cap`, but check the gap. [x07, x08, x10]
- After a render, the true peak sometimes overshoots -0.5 dBFS. Re-limit the voice track or run a loudnorm pass, then re-run QA.
- Captions must sit inside y 1340–1470 (Reels/TikTok safe zone), with at most 2 lines.
- Stickers: at most one every 12 s, kept inside x 60–940.
- The end card must not cover faces. The comment card sits at y ≈ 560. [e02]

## Workflow
- Quote the credits and get a yes before every kie.ai call. Log every job in `work/kie_log.jsonl`.
- Before delivering: `story.py qa` must show ALL PASS, and look at a contact sheet of frames. The QA tile beyond the end of the video is black; that's not a bug.
- Each session works on its own branch `claude/<project>`. The root merges it.
- Delivery to Google Drive: run `vs deliver` with `video-studio/style/delivery.json` (target "bible-explainer"). [x06]
- **At the end of every session**, write `work/SESSION_LOG.md` (every user message verbatim, decisions, problems and fixes, lessons), commit, push, and message the root session. The root adds the lessons to this file.

## From the batch 1 session logs (x06–x10; full histories in each project's `work/SESSION_LOG.md`)

### Voices (Gemini TTS)
- **Cost:** about 0.27 credits per 100 characters. Quote by characters; 90 s of narration is about 2.8–3 credits. [x06, x08]
- **Requests:** one request per role. Either use one dialogue turn with all lines as paragraphs, or several turns with per-line emotion in the style ("; this line: terrified"). Six separate turns for one speaker once returned 0.01 s, so test both and check the duration. [x07, x08]
- **Very short lines** ("I'm staying.") often come back empty. Give the model a little more text and cut it. [x06]
- **Gemini reads run about 20% long.** Plan on speeding up 1.08–1.2 with `atempo` (store `tempo` in `tx_*.json` so times are scaled once). Estimate the length at 11–12 characters per second, and aim for narration ending at about 87 s for a 1:30 video. [x07, x09, x10]
- **Reuse paid audio:** re-cut lines from `plan.json` word ranges for a new version, and only pay for new lines. [x06, x07]
- **Transcribe each role separately**, with `--prompt` set to the script. Check that the word count matches. A gap over 3 s means Whisper skipped quiet speech, so re-transcribe that stretch alone. [x07, x08]
- **Fix Whisper words by index** in `tx_*.json`, not with `plan.fix` (that changes every occurrence). Re-capitalise first words. [x06, x08]
- **Let characters say the scripture they actually spoke** (Isaiah 7:14, the angel in Matthew 1:20–21). The narrator says the writer's comments. [x10]

### Picture
- **Cut to the speaker** in a close-up (puppet scale about 1.8 at y 2080) for their whole line. Split lines over 6 s into a close-up, then a wide with listeners. Use hard cuts for reactions. [x07, x08, x10]
- **On-screen text must fit at 1.2× scale:** at most about 104 px for short words, 50–68 px for phrases, under about 30 characters. Keep text off faces: where faces sit depends on the camera y, so check `qa_keyframes.jpg` after every framing change. QA does not catch text over faces. [x06, x10]
- **Check close-ups for background shapes behind heads** (thrones, windows, lamps). At phone size they read as hats or halos. [x08]
- **Puppet rigs:** the head ellipse must cover the whole beard and crown or turban. Make "holding X" poses from the character's own first image as the reference, so the face stays identical. Pass `--keep` boxes for white inside the figure (beards, eyes, swaddling, teeth). [x08, x09]
- **Replace spoken signposts with on-screen titles** ("THE PROPHET ISAIAH", "400 YEARS") to save seconds. Use hard cuts plus `syn_impact` on each name in a list. [x10]
- **Pacing:** about 14 shots a minute, with hard cuts on the hook, the bad news, the choice and the decision. [x06]

### Music and mix
- **Score each emotional beat** (a mood change about every 4–6 s at the turns), with one sound effect on each key word. The strongest single move was **cutting the music to silence on the reveal line**, then bringing in strings. [x08, x09]
- **Under constant dialogue,** the default cap of 0.14 plus ducking buries the music. Either use `volume`/`cap` around 0.45 with `duck_ratio` around 4, or pre-render the score louder (+16 dB plus `alimiter` as `music.file`). Keep the voice over music at 16–18 LU (QA needs at least 15). [x07, x09, x10]
- **Limit the peak of `assets/vo.wav`** after every `dialogue.py` run. If QA still fails the true peak, run `ffmpeg -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=11` on the post. [x06, x07]
- **Check that every `sfx:` name exists** in `library/sfx` before building. [x09]

### Process
- **Keep v1 in `v1/`** before rebuilding v2, for comparison. Commit sources while a render runs, and the build only after QA passes. [x09, x10]
- **Don't run `story.py qa` while the render is still writing.** It crashes. [x06]
- **Quote every word in YAML lists** (true/false break too, not only yes/no). [x07]
- **Drive:** the Drive connector only takes about 7 MB, so use `vs deliver plan/upload`. The Apps Script account must have Editor access to the target folder. Unescape the connector's `res_*.json` before using it. Never commit `res.json`: it holds one-time upload links. [x06]

## From batch 2
- **Check the brief against the verse, not just the script.** Daniel 6:10 says the windows were *already* open, so "opened his window" became "stayed open". [x14]
- **Keep heads off the palace throne** (about x 380–700) in close-ups; it reads as a hat. [x14]
- **Use a night or dim variant of the scene behind word-by-word verses,** or bright windows wash out the text. [x14]
- **Characters with no puppet can speak over a shot of the person they're talking about** (the plotters over Daniel). [x14]
- **Modern characters now have a puppet-style version too:** Leah, in `brand/puppets/leah`. Use it in puppet videos and never mix code-drawn and puppet characters in one video. [x11]
- **Whisper splits hyphenated numbers** ("ninety-eight"). Rejoin them in `tx_*.json` by index. [x11]
- **Long verse cards:** put the label at y about 215 and the verse at y about 620. [x11]
- **Set `music.gain_db` from the `mix.gap` that build prints, before rendering**, not after. [x11]
- **Jesus speaks only his own recorded words** (KJV Luke 15:4–7, 19:10); the narrator carries the rest. That keeps the dialogue faithful and still lets characters carry over 60% of the speech. [x11]
- **A real close-up needs camera zoom.** Cam z 1.0 is a full-body shot. For waist-up use cam `z 1.42–1.5, y ~1265`, and keep callouts at y ≤ 520 so they clear the head. [x12]
- **Fx draw in front of characters:** `waves` covers a puppet's lower body (walking on water, sinking with a `move` down). **A prop listed after a puppet in `chars` draws in front of it**, which is how to put someone inside a boat. [x12]
- **Draw simple props in code** (`props.py`: boat, oars, silhouettes) instead of paying for art. `props.boat` now exists. [x12]
- **Narrator carries only the bridges;** each KJV quote is spoken by whoever said it. That gave 44% character speech. Re-using an earlier take of a Jesus line makes a free callback ending. [x12]
- **Hold silence on the turning points** ("Come." / "Lord, save me!") instead of adding words. [x12]
- **`gain_db` around 11** puts a busy synth score in the 16–18 LU window under constant dialogue. [x12]
- **Check the hook against the text:** "first to sink" became "the only one who sank". [x12]
- **Keep each `_post.mp4` under 50 MB** (GitHub warns above it). If an encode comes out larger, re-encode with a higher CRF before committing. [x12, root]
- **Mood should match the moment:** puppets keep a smile, so in storm/fear beats use the close-up on Jesus or a wide shot rather than a grinning Peter close-up. [root review of x12]
- **Puppet cut-outs with teeth or eye whites:** put the `make_puppet.py --keep` box over the real head (find the head x on a grid first), then check the cut-out on green. [x15]
- **Close-ups need camera zoom** (z about 1.3–1.5). Raising the puppet scale alone still shows the whole body. [x15, x12]
- **`ask` pauses shift every later word.** After a quiz, use `@word` cues, or add the pause to numeric times. [x15]
- **Kids' quiz: never say the answer aloud.** Show it during the pause (stones plus a bell each), then ask for it on the comment card. [x15]
- **Flipped puppets mirror `fall dir`.** [x15]
- **Anything kids must count needs size:** stones at `r=30` (the stone fx now takes `r=`; default unchanged). [x15]
- **Pip the lamb (code-drawn) next to puppet David is the one allowed style mix:** Pip is the quiz mascot shown in a speech-bubble beat, not a story character. Keep other characters in one style. [root review of x15]
- **Long verse (35+ words) in `words` fx** is a ~600 px block centred on `y`: verse at y about 580, label at y about 190. [x13, x11]
- **Check every background for shapes that read wrong for the place** (desert peaks looked like pyramids). Add a variant scene in `explainer.register()` (`moab_road`, `moab_night`) instead of changing the shared one. [x13]
- **If Whisper with `--prompt` returns fewer words than the script,** re-run without the prompt before blaming the TTS. [x13]
- **Two stamps at the same y need about 0.4 s** between one's `to` and the next's `from`. [x13]
- **Exit walks:** `move ... e=lin` to well past the frame edge (x -260 / 1340). [x13]
- **Plan tempo 1.08–1.15 from the start for KJV dialogue:** 1,190 characters came back as 110 s raw. [x13]
- **Props must fit the moment in the story:** Ruth carries a wheat sheaf on the Moab road, but gleaning only happens in Ruth 2 in Bethlehem. Give a character a prop only in scenes where it belongs. [root review of x13]
- **Parallel sessions all append new scenes at the end of `explainer.py`,** so merges conflict there. Both sides are new functions plus `setdefault` lines in `register()`: keep both. Better: put a project's new scenes in its own file `tools/svgkit/scenes_<project>.py` and import it from `register()`. [root, batch 2 merge]
- **Drive delivery, faster path:** fetch the script's `res_*.json` with `download_file_content` (raw bytes, no markdown escapes to undo), not `read_file_content`. Files uploaded by the script belong to the script account, so `search_files` by folder can come back empty; check each upload with `get_file_metadata` on the ids that `vs deliver upload` prints and compare `fileSize`. [root, batch 2 delivery]

## Speed (Dec 2026, root)
- **Native render engine (Stage 1 of the fframes study).** `story.py render/ship` default to `tools/fastrender`: the scene is posed by our own `engine.js` in Node and drawn by a Rust compositor that rasterizes static layers once per shot; captions and overlays are Chrome screenshots of each look, taken once with HyperFrames' fonts. x12: render 112 s vs 228 s, ship 151 s vs 261 s; x19: 125 s vs 210 s, 156 s vs 241 s. Parity (full-frame SSIM vs HyperFrames) 0.993–0.995 per frame; `ship` re-checks 6 frames and falls back to hf on a FAIL. [fastrender]
- **Native limits:** overlays that change inside every frame (Pip guide, map/timeline draws, counters, typing) are right but re-captured each frame (slower); HF-only features (video clips, shader transitions, colour grading) aren't drawn; `fastraster` must be built per machine (`setup.sh` does it, ~45 s once). Use `--engine hf` whenever a native frame looks off and note it here. [fastrender]
- **HyperFrames seeks in whole milliseconds.** Frame f is rendered at round(f/30·1000)/1000 s; with characters on twos (`floor(t*15)`) every 6th frame poses differently from f/30. Any second renderer must use the same times. [fastrender]
- **Stage 0: no `npx` for HyperFrames.** `story.py` (lint, check, snapshot) and `vs hf render` (via `VS_HF_CMD`) call the installed `hyperframes` binary; `npx --yes` spent ~5 s per call on a registry lookup. [fastrender]
- **Don't put extra .html files in a build folder:** HyperFrames lint treats any root-level HTML with a composition id as a second composition. [fastrender]
- **Follow `video-studio/FAST.md`.** Setup is `bash tools/setup.sh`; iterate with `story.py build` (cached, ~20 s, 1 s when audio is unchanged); render once with `story.py ship` (build + render + QA, ~3.5 min for 90 s).
- **Don't read old SESSION_LOGs at the start.** Their lessons are here. Reading five logs cost more time than building.
- **Puppets render from PNG parts** (`brand/puppets/<name>/raster/`, made from art.svg at 2x). Drawing the traced vector art 3–4 times a frame through masks was the biggest render cost. `puppet_raster: false` restores vector mode if a cut ever looks wrong.
- **Expensive picture elements:** big repeated vector groups (rain was 340 strokes; now a pattern), full-frame blend modes and blur filters. Prefer patterns, PNGs and pre-baked layers for anything that repeats.
- **`hyperframes check` takes ~2.5 min;** `story.py build` now runs `lint` (~4 s). Use `story.py check` only when a layout looks wrong.
- **Root harvest is one command:** `bash tools/harvest.sh <project>` (fetch, contact sheet, lessons, merge).
- **Amharic versions work** (x06-joseph-am, 1:58, QA ALL PASS): the caption logic handles Ethiopic letters and sentence marks, and stories can set `caption_words` to override caption text. Voices used: Schedar (narrator) and Sulafat (Mary) at natural pace. Full lessons will come with that session's log. [x06-am]
- **Synthesized SFX in `library/sfx/syn_*.wav` were made twice on different branches.** On a clash keep main's copy so finished videos don't change sound; add new effects under new names. [root merge]

## From batch 3
- **Voice outage plan:** if Gemini TTS on kie.ai returns `524 generate task timeout` within seconds, it's an outage. Confirm with a one-line probe and the free account check (`GET /api/v1/chat/credit`), stop retrying after about 30 minutes, and ask the user. Fallback: ElevenLabs on kie.ai. **Use `text-to-speech-v4`, about 1.1 credits per 100 characters** (x16: 4 roles for 12.76). **Never `multilingual-v2`**: it bills a flat 12 per job (x18: 5 roles = 60). Voices then differ from the library, so it needs the user's yes. [x18]
- **Build everything that needs no audio during a wait:** scenes, shot list and a YAML generator anchored to `lines.json` (`work/make_yaml.py`). Voices-to-ship then took 3 minutes. [x18, x19, x20]
- **ElevenLabs output is quiet** (about -23 LUFS). Loudnorm `assets/vo.wav` to about -16 before reading `mix.gap`, then `gain_db` near 1. [x18]
- **Close-up framing:** cam z 2.0, y about 1160 with the puppet at scale 1.85, y 2080 (x18). x12 used z 1.45 for waist-up; check the preview sheet. [x18]
- **A `words` callout's `from` must be the line's first word.** `align.py` works on ElevenLabs reads after converting MP3 to WAV. [x18]
- **The manger puppet belongs to the Bethlehem birth night only.** In Egypt (and in Matthew 2's house) Jesus is a "young child": show him held or sleeping on a mat, not in the manger. [root review of x18]
- **ElevenLabs reads at normal speed:** use tempo 1.0 (the Gemini 1.08–1.15 rule doesn't apply). [x16]
- **New props in a scenes file must be wrapped in `<g id="{p}"><g id="{p}-up">…</g></g>`** or they don't render. [x16]
- **ElevenLabs voices used in batch 3** (stock voices, not the Gemini library): Eric (narrator), Daniel (Gabriel / Herod), Bill (Zacharias), Matilda (Elisabeth), Chris (Joseph), Lily (Mary), River (angel). Reuse the same voice for the same character in later ElevenLabs posts. [x16, x18]
- **ElevenLabs takes come back at about -22 LUFS:** loudnorm `vo.wav` to -16 first; then `gain_db` lands between -5 and 1 depending on the score. [x20, x18]
- **`@word` cues written before audio:** check that a global cue word isn't also in another speaker's line ("for", "which", "bring"); use `@word#n` or a speaker-specific word. [x20]
- **`twinkle` fx needs `target=`.** An ellipsis ("…") doesn't end a caption phrase next to a verse window. Keep characters at x ≥ 430 while Pip is on screen. [x20]
- **More ElevenLabs voices:** Brian (kids narrator), Will (young wise man), Laura (Pip). [x20]
- **ElevenLabs on kie.ai bills per started 1,000 characters per job on multilingual-v2** (x17, x19 paid 36 each where v4 would have cost ~13). Always quote v4. [x17, x19]
- **Jesus on ElevenLabs = George:** kie now refuses the id `JBFqnCBsd6RMkjVDRZzb`; send `"voice": "George"`. John the Baptist = Callum. [x19]
- **Test the `@word` YAML with a fake transcript while waiting for voices;** it carried over unchanged. [x19]
- **Keep each `_post.mp4` under 50 MB:** re-encode at CRF 22 if larger, then re-run QA. [x17]
- **Taste:** on Mary's story, avoid blunt red stickers like "PREGNANT"; use a soft word ("A CHILD") or none. A verse label (e.g. "LUKE 1:35") should come with its verse card, not over the spoken caption alone. [root review of x17]
- **Batch 3 speed:** once voices existed, voices-to-ship took 3–6 minutes and each final ship 177–230 s. The kie.ai Gemini outage (19:48 to after 21:27 UTC) cost ~1.5–1.75 h per post. [batch 3]

## Publishing
- **Shorts and Reels thumbnails are vertical (1080×1920),** with the key image and text in the middle square (some views crop to a square). Never make a horizontal thumbnail for a Short. [root]
- **A quiz thumbnail must not show the answer** (the first Five Stones draft showed 5 stones). Same rule as the video: ask, don't tell. [root]
- **Mark kids' quiz Shorts "Not made for kids"** when the call to action is a comment; "Made for kids" turns comments off. [root]
- **Every finished post ships with a 9:16 thumbnail (`*_thumb.jpg`) and `work/social.md`,** made by `tools/social.py`. Crop in on one face (`--focus`, `--zoom` 1.25-1.6) so the face sits above the title; the tool blurs the burned-in caption band. Thumbnails with two small figures or a wide shot read poorly at feed size. [root]
- **The thumbnail face must match the title's emotion:** "The only one who sank" needs Peter worried and sinking, not laughing (the user asked for a remake). Check the expression, not just that a face is visible. [x12, user feedback]
- **When the face sits low in the frame,** `--zoom` runs past the bottom and leaves a hard edge: shift the frame up yourself and pass it with `--frame`. [x12]

### Scheduled Instagram posts (Dec 16)
- A scheduled task firing into a session other than the one where the user approved the posts is blocked by that session's permission check, because a scheduled message is not user approval. Point each scheduled post at the session where the user asked for it, and post from there.
- One-shot schedules: at most 10 created per minute. Wait 60 s, then create the rest.

## Engagement playbook v2 (Dec 18): deep study of 3 accounts, 32 reels
**Before any script, read the top section of `video-studio/research/instagram_inspiration.md`** (playbook v2). The account files under `video-studio/research/` hold the evidence. Use techniques only: never their characters, art or lines. KJV only in Bible characters' mouths.
- **Choose one format.** (1) Defiant dialogue, 28–40 s, the default. (2) KJV confession monologue, 25–35 s. (3) Wordless music moment, 12–18 s.
- **Hook.** A voice at 0.0 s, aimed at God or Jesus, defiant or charged, in KJV (Luke 10:40, Mark 4:38, Judg 6:13). Spoken does 18× better than text-only; defiant does 8× better than a lament.
- **Spine.** Hook, then a short KJV question from Jesus, then one pushback, then a 4–10 s wordless action stretch, then the shortest-line payoff, an embrace, and a 4 s verse card.
- **Picture.** One physical metaphor. Lit, painted scenes. Jesus drawn with a glow layer. Close-ups of hands and objects every 1–2 shots.
- **Timing.** A 0.6–1.2 s gap after each line, and no narrator.
- **Sound.** −14 LUFS. The music bed dips under the voice and never goes silent; the voice sits **≥ 15 LU** over it, as QA requires.
- **Captions.** Whole lines in white bold at about 70% of the frame height. Jesus and verse lines in gold.
- **Post.** Never re-upload a cut. Comment prompts don't work, so test a specific share line or no CTA.

### From x21-storm (Dec 19, first playbook v2 video: 29.7 s, QA pass, 2.12 credits)
- **ElevenLabs v4 on kie rejects `speed` and `style`.** It returns 422 and doesn't charge. Send only text, voice, stability, similarity_boost and language_code, and use `--ext mp3`. kie.py's first argument is the project path.
- **Use one ElevenLabs job per line when delivery changes** (shout vs whisper), and loudnorm each line.
- **A mid-shot of Jesus in a boat needs the gunwale in front of him.** Without it he reads as walking on water.
- **Gold captions:** YAML `gold_speakers: [jesus]` turns that speaker's captions gold (compile.py and engine.js).
- **Gemini TTS was down again** from 22:21 to 23:22 UTC on Dec 18 (524 timeouts, no charge). The ElevenLabs v4 fallback works: George for Jesus, Liam for Peter.
- **No comment card at the end.** Close on the verse card, as CLAUDE.md now says.

### Posting cadence (from Dec 19, user rule): 4 posts a day for US viewers
| UTC | US Eastern | US Pacific | Ethiopia |
|---|---|---|---|
| 13:00 | 8 am | 5 am | 16:00 |
| 17:00 | noon | 9 am | 20:00 |
| 00:00 | 7 pm | 4 pm | 03:00 |
| 02:00 | 9 pm | 6 pm | 05:00 |

- The root session schedules every post with one-shot scheduled tasks that fire into the root session.
- Project sessions never post.
- Batch 4 (x22–x31) fills the slots from Dec 21 00:00 UTC, as each video is finished and pushed.

### From x28-peters-look (Dec 19: wordless, 18 s, QA pass, 0 credits)
- **Wordless recipe, no engine edits:**
  - the soundtrack acts as the narration (`to = dur-2`), with a dummy word `{"w":"~","s":0,"e":0.01}`;
  - `captions:false`, `lipsync:none`;
  - the last 2 s go in as `music.file` at the same scale, decaying into the end so the voice/music gap stays ≥ 15;
  - run a **two-pass** loudnorm on the post file (a single pass gave −15.2 LUFS).
- **Close-ups:** a close-up scene needs a depth-1.0 layer, or the characters only zoom with the background's parallax. An eye close-up needs z ≈ 4.
- **Glow props:** light raster puppets with glow props (screen or multiply blend) listed *after* them in `chars`. Add moods at runtime with `palette.MOODS.setdefault` in `scenes_<project>.py`.
- **Hiding a pose:** put silhouettes in front of a puppet to hide its pose. A prop with a `{p}-shB` group can use the `point` act.
- **Expressions:** puppets grin by default. Set `sad` on every face in a sorrowful piece.
- **Cheap SFX:** a rooster crow synthesizes fine, as four harmonic syllables with pitch glides.
- **Free extras:** a code-drawn silhouette for a minor character costs 0 credits.

### From x30-alabaster (Dec 19: 25.4 s, QA pass, 32.07 credits = 2 puppets + 2 painted 2K inserts + TTS)
- **Wordless plus one line:** pre-mix the score, SFX and voice in a project script (`work/make_audio.py`) into a single narration file, with `lipsync: loud`.
  - QA's stem-gap check then doesn't run, so measure the voice/bed gap under the line yourself (target about 11 LU).
  - An engine option for "bed at full level outside narration" would remove this workaround.
- **Downcast eyes:** `look` only moves pupils; it can't open downcast eyes. Pick or make art with open eyes.
- **Removing a prop:** a small prop can be painted out of a PNG with a mask and re-traced, for free.
- **Short lines over music:** Whisper word times fail there. Use the RMS envelope instead.
- **Thumbnails:** `social.py` needs `work/caption.txt` written first.
- **vtracer:** only in system python3, not the venv.
- **Scripture detail:** Luke 7 doesn't say she *broke* the box; that is Mark 14:3. Match the action to the gospel you quote.
- **Painted 2K inserts cost about 10 credits each.** Use them only where a hero close-up needs them.

### From x23-gideon (Dec 19: 31.9 s, QA pass, 8.58 credits)
- **Mix target:** QA demands ≥ 15 LU voice-over-music. That overrides playbook v2's "about 11 LU" until QA changes; use 15.
- **Short posts:** one-pass loudnorm after ship undershoots (−15.0 LUFS). Fix with `volume=+1dB,alimiter=limit=0.82`, or run a two-pass loudnorm.
- **Shot count:** at 32 s, QA's 24 cuts a minute allows at most 12 shots. Get the detail shots as in-shot camera moves (a pan from hand to wheat, a push-in to a hand) instead of extra cuts.
- **Hand close-up on a puppet:** cam z 3.3, x ≈ puppet x − 120, y 1600 (puppet scale 1.85 at y 2080).
- **Hiding and standing:** a front-wall prop listed after the puppet hides him. A move with `y=` upward is the "stands" beat.
- **Glow:** big glow circles in close-up corners read as a sun. Keep them small until the light beat.
- **Gemini TTS was down again** at 11:03 UTC Dec 19. Use the ElevenLabs v4 fallback: Will for Gideon, River for the angel.

### From x29-psalm51 (Dec 19: 27.1 s, QA pass, 13.90 credits)
- **Silent verse card:** the engine's sidechain ducking ends the music where the narration stem ends, so the verse card after the last word went silent. Fix either way:
  - pre-duck the score yourself against a padded `vo.wav` and pass it as `music.file` with `duck:false`; or
  - pad `vo` and set `narration.to` past the card.
- **Aging up an existing character:** pass 2 `input_urls` to `gpt-image-2-image-to-image`: a style reference plus the puppet's `art.png` raw GitHub URL. The face carries over. That's how the adult `david_king` and `david_kneel` were made.
- **Caption orphans** ("God" alone on line 2): join with a non-breaking space in `vo_tx.json` (`"O\u00a0God."`).
- **Short, quiet reels** land at about −15.7 LUFS after the compile's single-pass loudnorm. A two-pass loudnorm brings them to −14.
- **`social.py` bug:** it labels the hashtag count wrong ("(8)" for 4). Check the label by hand.
- **Hiding a held prop:** put a code prop after the puppet (e.g. a ledge), and place a separate prop where the object now is.
- **Voice mix resolved:** QA needs ≥ 15 LU voice over music, and the playbook now says ≥ 15 too.

### From x22-martha (Dec 19: 32.5 s, QA pass, 14.13 credits)
- **Seated puppets:**
  - A puppet generated seated works; set rig height from head size.
  - To seat any puppet, list a front table prop after it in `chars` and move the puppet down behind it.
- **Caption length:** `caption_words: 8` keeps KJV clauses within 2 lines.
- **Verse card with no speech:** build it from two fade callouts, one for the reference and one for the wrapped text. The `words` fx is too slow without speech.
- **Loudness:** ship lands at about −15.9 LUFS. A **two-pass loudnorm on the post file is now standard** (x23, x28, x29 and x22 all needed it).
- **`tools/social.py --video` needs an absolute path.** A relative path writes the thumbnail under `tools/svgkit/`.
- **Raster cutouts:** check `--keep` boxes for white gaps between hair strands.
- **Captions over white robes:** white captions over Jesus's white robe are weak. Add an engine `gold_speakers` option (x21 has it, still unpushed) or a darker shadow. **Merge x21 first** when GitHub is back.
- **Voices:** Martha = ElevenLabs "Alice". Gemini TTS timed out again on Dec 19.


## ⚠️ USER STANDING DIRECTION (Dec 19), overrides playbook v2 where they differ
The user, in the x21 session: "maximum of 2 min post like we did before… don't use this cozy color… colorful… pleasant to watch… let them talk in synch style… and a voice over the root narrator thing".
- **Length:** about 60–120 s (the ~90 s format like x12, x18, x19). Don't make 30 s hook clips.
- **Voices:** a **narrator voice-over** carries the story, and **characters speak their KJV lines with real lip sync**.
- **Colour:** **bright, colourful and pleasant**. Drop the dim navy/purple "cozy" grade, including for night: use lighter, saturated blue-teal with warm accents.
- **Keep from playbook v2:**
  - the hook in the first second (a character's charged KJV line, or the narrator's question);
  - a wordless beat;
  - a share-line CTA in the caption;
  - the verse card at the end;
  - the mix: −14 LUFS, voice ≥ 15 LU over the music.
- **Lip-sync bug, fixed Dec 19:** `compile.py` had the lip-sync tool path hard-coded to the root's scratchpad, so every other session fell back to loudness flapping. It now uses `TOON_PREFIX`, defaulting to `~/.cache/toon`, and `tools/setup.sh` installs `@anime-studio/cli@0.6.2`. A build that prints "lipsync: toon not available" is a FAIL: fix it, don't ship.

### From x24-elijah v2 (Dec 19: narrated 1:48, QA pass, 24.76 credits)
- **Id clash:** a scene's `<defs>` gradient id must never equal a prop group id `{shot}-{prop}`. A scene id "cave-fire" hid the firepit prop. Prefix scene ids, e.g. `p+"-gfire"`.
- **Comment outro vs verse card:** `outro: {comment}` runs from the last spoken word to the end, so it overlaps a tail verse card. Use one or the other.
- **ElevenLabs v4 cost and limits:** one job per line, 1,149 characters cost 12.76 credits. Starting 17 jobs at once gives a 429 on about one of them; retry after 5 s.
- **Lying-puppet face close-up** (fall dir=1, scale 1.5): put the feet at x −100, with cam z 1.9, x 560, y 1540.
- **A bright night palette that works:**
  - Cave: sky #2a6ab0 → #3fa0c8 → #8ad0cc → #ffc8a8, walls #5a7aa8, grade g 0.
  - Storm: #3a6ab8 → #5a9ad0 → #8ac8d8 → #f2c8a8.
- **Voices:** narrator Eric, Elijah Bill, angel River, God Daniel (ElevenLabs).
- **Sessions won't edit shared engine files on another session's say-so.** x24 couldn't apply the lip-sync fix and shipped with loudness mouth-flap. The root re-renders such projects with lip sync after merging; that costs no extra credits, because the voices already exist.

### From x22-martha v2 (Dec 19: narrated remake, 1:17, QA pass, 9.30 credits this round)
- **⚠️ Never put `sad`, `happy` or `shout` on a character during its own talk span.** engine.js then fixes the mouth shape and the lip sync freezes; this caused v1's "weird" animation. Set the expression before or after the line, never during it.
- **Narrator voice:** reuse the x18/x19 ElevenLabs narrator for consistency.

### From x29-psalm51 v2 (Dec 19: narrated remake, 1:46, QA pass, 9.42 credits)
- **Gemini TTS timeouts:** split the text into jobs of about 200 characters and retry. That worked when long jobs kept timing out.
- **Never use the shot id `story`:** it renders black.
- **New rigged puppet:** `brand/puppets/nathan`.

### From x21-storm v2 (Dec 19: narrated test, 1:41, QA pass)
- **Shouting without breaking lip sync:** new engine acts `fear` and `yell` keep lip sync working; `shout` freezes the mouth open. These are on the unpushed x21 branch, so merge x21 first.
- **Bright scenes:** `scenes_x21.py` adds `galilee_shore`, `galilee_sunset`, `storm_vivid`, `galilee_bright`, plus moods `sunny` and `stormvivid`.
- **Moods only grade the picture:** a bright result needs bright scene art.
- **ElevenLabs on kie:** space jobs about 4 s apart, or you get 429s.
- **Voices:** narrator Eric, Jesus George, Peter Liam (ElevenLabs).

### From x25-jonah v2 (Dec 19: narrated, 1:41, QA pass, 22.18 credits)
- **TTS outages:** stop the retry loop before asking about a fallback.
- **Bright night skies:** avoid the night mood's multiply grade. Draw the bright night sky into the scene art instead.
- **Ending:** end on the verse card (current rule), not a comment outro.
- **Voices (ElevenLabs):** narrator Eric, Jonah Callum, God Bill.

### From x26-job (Dec 19: narrated, 1:23, real lip sync, QA pass, 17.48 credits)
- **ElevenLabs v4 costs about 1.13 credits per 100 characters** (982 characters = 11.10). Count the characters before you quote the user.
- **Gemini outages:** switch to the fallback after 3 rounds of timeouts.
- **Several takes for one role:** join them with 0.8 s silence into `assets/vo_<who>.wav`, then use word ranges in `plan.json`.
- **Mix level:** with ElevenLabs voices levelled to −16 LUFS, music `gain_db: -3` gives a gap of about 17 LU.
- **Whisper misspells KJV words** (hideest, wasst, seeeth) and hears "eye" as "I". Use the plan fix map, and patch homophones in `vo_tx.json`.
- **Captions:** `caption_words: 8` keeps story captions in the safe zone; 14 failed QA.
- **Wardrobe:** Job's puppet wears rags, so the prosperity and restoration shots show the land and flocks instead of him.


## ⚠️ USER STANDING RULE #2 (Dec 19, x27 session): "perfect animation", for ALL videos
User's words: "make the animation to be perfect no glitch no scratch. accurate movement no graphic cut all over the video and add a background music that goes with the story and sfx in needed part and add motion graphics to make more visually stunning".
- **No glitches.** Check the contact sheet AND scrub the actual video at key moments before shipping. Look for:
  - popping or jumping limbs, puppets sliding or floating, mismatched poses across a cut;
  - torn or white edges on raster parts (check `--keep` boxes and hair gaps);
  - scratches, flicker, frozen mouths (expressions during talk), and props hiding characters by mistake.
- **No hard cuts all over the video.** Prefer smooth camera moves (push-in, pan, drift) and soft transitions (crossfade or dip about 0.4–0.8 s, light-wipe) between beats.
  - Aim for about 8–14 shot changes a minute.
  - Use hard cuts only for a deliberate shock beat (the hook, a storm hit).
  - This replaces playbook v2's "20–25 shots/min".
- **Accurate movement:** walks land the feet, gestures follow the line, and heads turn toward whoever is speaking. The lip sync must be real (toon) on every speaking line.
- **Music that follows the story:** a scored bed that changes mood with the beats (tension, turn, warm payoff). Never a flat loop. It dips under voices, never goes silent, and the voice sits ≥15 LU over it.
- **SFX only where they mean something:** the hook, the turn, the payoff, plus real story sounds (wind, door, rooster, water). No random whooshes.
- **Motion graphics that look stunning:**
  - animated verse callouts and reference labels (fade, rise or write-on);
  - light rays and bloom on holy moments;
  - particles (dust, embers, rain, sparkles, petals) suited to the scene;
  - a gentle parallax depth on every shot;
  - an animated title card on the hook;
  - an animated verse card at the end.
- (x25) **Dissolve length:** engine.js fixes dissolves at 0.25 s. Make the duration configurable (0.4–0.8 s for the user's soft-transition rule) in a root engine change after the merges, not in project sessions.

### How to meet USER RULE #2 (from x22-martha v3, the user's approved recipe, Dec 19)
- **`grain: false` and `twos: false`.** The paper-grain overlay reads as "scratches", and 15 fps characters (animating on twos) read as glitchy.
- **No `cut: hard`.** Use the default dissolves.
- **Never walk or slide a raster puppet across the ground; it skates.** Keep characters planted and move the camera instead (`cam.x`, `cam.z` pans and push-ins).
- **Motion graphics on every key beat:**
  - explainer callouts: type, slam, stamp, grow, icons;
  - sparkle and rays fx.
  - New icons register from `scenes_<project>.register()` into `explainer.ICONS`.
- **Composed music for each story:** Suno V6 on kie.ai (`ai-music-api/generate`) costs **12 credits for 2 instrumental takes**.
  - Set `duration` to the video length and use the take as `music.file`.
  - Tune `gain_db` for a 16–18 LU voice gap.
  - **kie.py doesn't parse Suno results yet.** They sit at `resultJson.data[].audio_url`, so it needs a music branch; that's a root TODO.
- **SFX on every key word and graphic hit.**
- **Never** use sad, happy or shout during a `talk` span.
- (x23) **Fire fx ignores `t0`:** give the flames their own shot. That needs a root engine fix.

### Engine upgrades waiting on unpushed branches (merge these FIRST when GitHub works)
- **claude/x26-job (4549a54), approved by the user:**
  - Story default `transition: {type: dissolve, d: 0.6}`. Per shot: `cut: dissolve|push|flash|hard` plus `xf` seconds.
  - `motion: {leaks: 0.3}` adds light leaks.
  - **Lip sync now overrides `sad`.** Before, any sad character never moved its mouth.
  - `RASTER_SCALE` 3, for sharper close-ups. Keep cam z ≤ 3 on puppets.
  - Paper grain is off by default; `grain: true` turns it back on.
  - kie.py supports Suno (`ai-music-api/generate`, 12 credits, saves `music_a`/`music_b`).
- **claude/x21-storm:** `gold_speakers`, the lip-sync path fix, the `fear`/`yell` acts, and bright Galilee scenes.
- **Merge order:** x21 → x26 → the others. Expect conflicts in compile.py, engine.js, FAST.md and CLAUDE.md, because several sessions edited the rules sections.
- (x26) **Never dissolve between two framings of the same character in the same scene;** it ghosts a double image. Use one shot with a camera push instead.

### More of the rule #2 checklist (from x29-psalm51 v3, Dec 19; template `x29/work/make_yaml_v3.py`)
- **Titles:** guard each title's width, and make sure it ends before the next cut.
- **Close-ups:** offset them so no prop sits behind a head.
- **Continuity:** keep props consistent across shots, and no gliding.
- **Music:** a music mood per story beat, with a voice gap of about 15.5–16 LU.
- **SFX** on transitions as well as key words.
- **Motion-graphic set:** icons, map, type, grey, burst, words-verse.
- **Final check:** a 3 fps contact sheet over the whole video, to catch glitches between keyframes.
- **Hard cuts:** only on 1–2 punch beats per video.

### From x27-thomas v2 (Dec 19: narrated 1:37, real lip sync with 611 cues, QA pass, 36.89 credits)
- **Silent ending under a held shot:** the engine's sidechain ducking stops when the voice stream ends. Pre-duck the bed with a volume envelope built from `lines.json` (−8 dB, 0.25 s ramps; see `x27/work/make_bed.py`). Don't use a compressor; it dropped the bed below −45 dB. Fix this in the engine.
- **ElevenLabs transcript junk:** prefixes ("194Thomas", "subsequThomas") and ghost words. Clean them before `plan.json`.
- **`twinkle` and `sparkle` fx need `target=`,** or the build crashes.
- **Callout titles of about 18 characters need `size` ≤ 60.**
- **File size:** a 96 s `_post.mp4` came out at 66.9 MB. Re-encode at CRF 22 to get under 50 MB.
- **Paths:** kie.py needs the FULL project path, or the log write fails after a paid job.
- **Voices (ElevenLabs):** narrator Eric, Thomas Roger, Peter Will, Jesus George.
- **claude/x21-storm v3 (505854b), more engine changes. They overlap x26, so resolve by hand:**
  - grain and twos are off by default.
  - Held acts pre-roll 0.8 s, so no eyes pop open on cuts.
  - `cut:` choices are dissolve (default 0.45 s eased), flash, whip or hard. x26 has dissolve/push/flash/hard with `xf` at 0.6 s; unify them into one API that keeps all the options.
  - `float px= py=` keeps riders on a boat deck.
  - New fx: `wind`, `spray`, `ripples`, `sweep` (light leak), `bloom`.
  - `nature_sfx.py` writes `amb_storm`, `amb_calm`, `syn_thunder`, `syn_wave` and `syn_lap`.
  - **Free composed score:** `projects/x21-storm/work/score.py` writes one key per story, cued to `lines.json`. Use it with `music: {file: ../assets/score.wav}`. It's a 0-credit alternative to the 12-credit Suno score; prefer it when it sounds good.

### From x28 "The Look" v2 (Dec 19: narrated remake, 1:41, QA pass, 3.08 credits, all Gemini)
- **Gemini cast:** narrator Orus, Peter Iapetus, Jesus Charon, servant girl Leda, bystander Algieba.
- **Gemini outages:** one line per job got through during the ~30-minute outage. Rasalgethi never worked.
- **Puppet reuse:** the orpah puppet works as the servant girl and daniel as a bystander. That saves 6 credits per extra.
- **New shared assets:**
  - SFX: `syn_rooster`, `syn_crackle`, `syn_steps`
  - scenes: `courtyard_cu`, `seashore`
  - moods: `courtdusk`, `firstlight`
- **Scripture span:** Luke 22:33–62 plus John 21:17 (the restoration).

### Rule #2 reconciled (root, Dec 19, after x22, x23, x24, x26, x27, x29 and x21 reports)
- **Movement:**
  - **Default:** keep characters planted and move the camera (x22).
  - **If a character must travel:** give every `move` a matching `walk` with the same times (x24), and check it at 10 fps for skating.
  - **Never** slide a puppet without walk legs.
- **Dissolves vs ghosting (x24, x26):**
  - Dissolve when **neither shot shares a set or character**, or as a match dissolve (same place and size).
  - When the same set or person is on both sides, use a clean cut or merge the shots into one camera move.
  - "No hard cuts all over" means **few** cuts plus camera moves, not dissolving everything.
- **Motion graphics at least every 15 s, and the camera drifts on every shot (x24).**
- **SFX layers:** ambience for each place, Foley for actions, a sting for each supernatural moment.
- **Glitch check before delivery:** 10 fps ffmpeg strips around every cut and move (x24), plus a 3 fps contact sheet over the whole video (x29).
- **Fire:** the `flames` and `firepit` props are static. Add `fx: fire` to make them flicker and `float` to make them sway. A row of fx fires along a wall looks cheap.
- **Lying puppets:** no sideways close-ups of them.
- **New synthesized SFX:** `x24_steps`, `x24_crackle`, `x24_desert`, `x24_birds`, `x24_shimmer`.

### From x31-rabboni (Dec 19: narrated 1:45, QA pass, 9.35 credits)
- **Motes in close-ups:** they spread ±500 px and cross faces. Anchor them at x=−220 and x=1300.
- **Gemini TTS:** single short lines time out far more often. Put 2–3 takes in one request.
- **Shot `from:` cues:** cue #n counts from the previous shot's start, so use unique words.
- **File size:** renders of about 105 s can exceed 50 MB. Re-encode at 3.3 Mb/s (or CRF 22–23).

### Cinetic study (Dec 19, MIT license, ideas only, no code copied): new opt-in engine keys on local main
- **`fx: rise` for callouts:** the title snaps on and settles, so it's legible at once. **Use it by default** for callouts and titles.
- **`camera: {ease: carry, live}`:** the camera keeps moving through dissolves at an even zoom, with a slight drift on holds. Use it.
- **`transition: {d, ease: smooth}`, per-shot `xf`, and `cut: dip`.**
  - A 0.6 s smooth dissolve still ghosts two centred faces (seen on x12 at 7.0 s). Dissolve only between shots that don't share a subject.
  - `dip` fixes ghosting but dips to **black**. Keep it short (≤ 0.4 s), or later add a dip-to-colour (warm white) for the bright palette.
- **`motion_blur: {samples: 4, shutter: 180}`** (native renderer only): natural blur on fast moves and rain, while captions stay sharp. It costs about 3× raster time (a full ship takes about 5–6 min). Use it for final renders of action-heavy videos.
- **Gotcha:** `tools/fastrender/render.mjs` with a relative build path silently drops captions. `story.py` passes absolute paths, so it's fine through `story.py`.
- **Next ideas** (not built yet; full ranked list in `research/cinetic_study.md`):
  - drop the slam shake;
  - blur only the frames that move;
  - hue bloom on rays;
  - transitions that carry the subject;
  - keyframed camera;
  - a QA check for "dead seconds".

## Polish rule (Dec 19, x26-job, user standing rule for all ads)
- **The user calls hard cuts, ghosting and blur "glitches".** Use the engine's transitions:
  - Story default `transition: {type: dissolve, d: 0.6}`.
  - Per shot: `cut: dissolve|dip|push|flash|whip|hard` with `xf:` seconds (one API since the batch-4 merge; see FAST.md).
  - `flash` adds a warm bloom (peak 0.6); `push` eases in from a 7% zoom.
- **Never dissolve between two framings of the same character in the same scene.** It shows a double image. Use one shot with a camera push instead. [x26]
- **`sad` used to freeze the mouth.** It set the frown mouth (4), and lip sync skipped any mouth ≥ 3. Fixed in engine.js: speech now wins over the frown. Check a mouth crop during speech. [x26]
- **Old close-ups at 5× zoom blurred the 2× puppet rasters.** `RASTER_SCALE` is now 3; keep `cam z` ≤ 3 on puppets. [x26]
- **Paper grain is now off by default** (`grain: true` turns it back on). A static texture over moving art looked like scratches. [x26]
- **Suno on kie.ai:**
  - Call: `kie.py <proj> music ai-music-api/generate input.json --ext mp3`. Input: `custom_mode: true, instrumental: true, model: V6, duration, title, style, negative_tags`.
  - Cost: 12 credits for 2 tracks, saved as `music_a`/`music_b`, ~2 min.
  - Pick the track whose loudness curve follows the story beats.
  - As `music.file` with `volume`/`cap` 0.6, `duck_ratio` 4, `gain_db` −10, it gave a 17.9 LU gap. [x26]
- **Motion graphics:** `motion: {leaks: 0.3}` adds two drifting screen-blend light leaks. Pair it with an animated title card (`fx: grow`) and motes or rays. [x26]

### From x30-alabaster v2.1 (Dec 22: 1:43, QA pass, 53.2 credits; v1 was rejected)
- **Voice quotes from character count:** Gemini costs about 0.32 credits per 100 characters, ElevenLabs v4 about 1.1.
- **`burst` fx draws a hard white star.** Never put it on faces.
- **Callouts must last ≥ 0.8 s.** An `@word` start can land right on the `to`.
- **Scan the final render at 2–3 fps.** The 12-frame preview sheet misses glitches.
- **Close-up backdrops need colour in world y ≈ 700–1650.**
- (x27 v3) **Ghosting also happens between close-ups of two different speakers.** Check frames at t0−0.12 of every soft cut. On same-character reframes and on speaker close-up to speaker close-up, use `cut: hard` (or `dip` or `push`). Keep dissolves for wides, inserts and scene changes. This is the allowed exception to "no hard cuts".

## Motion study, @buzzirat (Dec 22). Full report: `research/account_buzzirat.md`
The user picked this account for its "epic, natural" motion. It's a 3D-cartoon history/engineering repost account, not faith, with small reach (median 4.1K plays). Learn its **motion craft**, not its numbers. It is AI image-to-video (about 85% sure): one still per shot, 1.5–3 s clips, a TTS narrator.

**Measured gap:** their median frame difference is 17 vs ours 1.3 (x25) to 3.0 (x12). 0.2–8.6% of their frames are near-still, vs 40% of ours. The camera moves on 76% of their shots; their push-ins median ×1.05, ours about ×1.02.

**Rules (motion), effective now:**
1. **Camera on every shot:** an eased move of at least ×1.10 zoom or 120 px of travel. Holds still drift.
2. **Motion floor:** run `python3 -I tools/motion_check.py <dir> <id>` (reads `<dir>/<id>.mp4` and writes `<id>.motion.json`) before shipping. Target a median 10 fps frame difference ≥ 5 and < 10% near-still frames. (x25 measured 1.3 and 40%; fix with bigger camera moves, idle motion, particles, wind, cloth.)
3. **Whips need blur.** Built (Dec 22): with `motion_preset: cinematic` a `cut: whip` smears horizontally by its speed. Without the preset, use `push` or a cut on action.
4. **One particle or physics event per 10 s** (dust, embers, water spray, sparks, falling leaves), each with an SFX.
5. **AI clips (only with the user's approval of a price quote):**
   - start from our engine render or puppet art;
   - ≤ 3 s in the edit, mouths closed, no text in the pixels;
   - checked at 10 fps for morphs;
   - never dissolve between an AI clip and a puppet shot.
   - Speaking KJV close-ups stay on puppets with toon lip sync.

**Story techniques to try** (optional; inspiration, not rules):
- a **paradox open** (a strange act from the passage, stated as fact, ≤ 18 words, at 0.0 s);
- a **scoffer early, then a callback** at the end that reuses the scoffer's words;
- a "Wait, why…?" pivot and an "Ever…?" analogy at 60–80% of the runtime;
- big number counters over repeated actions;
- end 0.3–2 s after the last word so it loops.

**Engine backlog (path A, about 3–4 days):**
- A1 camera-grammar lint
- A2 handheld noise
- A3 real motion blur on whips/fast moves (cinetic `motion_blur` exists on the native renderer)
- A4 depth of field
- secondary motion: hair and cloth sway, breathing, blinks

**Path B pilot (needs the user's yes on price):** "Gideon's 300" (Judg 7), 6 AI hero shots.
- Higgsfield: about 120 credits (Kling 3.0 = 10 per 5 s, Seedance 2.6 Flash = 7.5, Hailuo = 6).
- Plus about 58 kie credits for start frames, TTS and Suno.
- kie.ai video for comparison: Kling 3.0 std ≈ 75 per 5 s clip; Seedance 2.0 Fast ≈ 34.

## Motion upgrade, path A (Dec 22): `motion_preset: cinematic`
**Rule (user-approved path A): new projects use `motion_preset: cinematic`; check `motion_check` before ship** (median frame
difference ≥ 5, < 10% near-still; `/root/.cache/video-studio/venv/bin/python -I tools/motion_check.py <dir> <id>`).
Existing project YAMLs stay as they are: without the key they render byte-identical (checked: story markup/STORY JSON for 14
YAMLs, PNG frames of x12/x21/x25, and an 18 s x25 mp4).

**What it does** (keys in FAST.md, "Cinematic motion"):
- **Handheld camera:** two-octave Perlin noise on camera x/y (as camera moves, so near layers shift more), roll and zoom breath;
  seeded per shot, calmer on close-ups, captions/callouts untouched (they are screen-space HTML). A tremor octave was dropped: at
  10 fps it read as jitter.
- **Camera floor:** shots with tiny moves are stretched to ×1.10 and 2%/s (cap ×1.2, z ≤ 3). Opt out per shot with `cam: {lock: true}`.
- **Depth of field:** per-layer blur by distance from `focus`; racks with `dof: {rack: [d0, d1], at: [cue, cue]}`. The native
  renderer blurs static layers once per shot.
- **Adaptive motion blur (native):** each frame is posed at both ends of the shutter; only frames where layers or puppet parts travel
  > 4 px get sub-frames (≈1 per 4 px, ≤ 5), summed in linear light. Rain sheets don't trigger it.
- **Character life:** breathing 1.35× with chest and shoulders, eyelid-squash blinks (3–6 s, 120–150 ms, never while `sad` or
  closed), head nods/tilts from speech stress (smoothed loudness), robe-hem and beard-tip sway as a strip mesh warp that
  follows wind (`wind ... s=`) and lags behind moves. Mouth states are identical to the old engine on every frame (x12, x25).

**Measured (full videos, native):**
| | median diff | near-still | render 100 s |
|---|---|---|---|
| x25-jonah before → after | 1.49 → **5.18** | 35.6% → **0.7%** | 142 s → 143–159 s |
| x12-peter before → after | 2.94 → **4.68** | 13.3% → **0.1%** | 125 s → 165 s |
- x12 stays under 5 because of its dark, low-contrast night-prayer shots; storm shots now blur. A dark story may need
  `camera: {handheld: 0.9}` or bigger written moves.
- motion_check's "handheld-jitter" flag (> 1.2) now shows only on shots with busy fx (worm, wind dust), as before.

**Limits:**
- Hair outside the head ellipse (long hair on shoulders, veils) is not cut, so only beards (rigs with `beard: true`) and robe hems sway.
- The sub-frame blur is native-only.
- Rack focus draws that layer live every frame (slower); keep it to a few shots.
- No perspective, body acting or head turns: that is still path B (AI clips).


### Batch 5 setup lessons (Dec 22)
- **Engine to children while GitHub push is 403:** put a gzip+base64 `git diff` on a private artifact and send each child the URL plus the sha256. Each child reads it with Artifact `read`, decodes, checks the hash, runs `git apply --index`, then `setup.sh`. All 10 applied it cleanly.
- **Spending approval does not relay.** A child session's auto-mode check refuses kie.ai jobs approved only in the root ("lets go" in root ≠ yes in child). Tell the user up front: each child will ask for a yes in its own chat, and they must answer there. Children should do all free work first (script, verses, scenes, fake-audio layout), then ask once with the full quote.

### From x36-bartimaeus (Dec 22: first cinematic-engine post, 88 s, QA 15/15, motion 6.35 / 1.1% still, 40.88 credits)
- **Music must cover the verse card.** The score spans only `narration.to` + tail. With `to` at the last word, the verse card had no music. Set `narration.to` = end − 2 (pad the voice) and `tail: 2`.
- **`yell`/`fear` alone don't move lips.** Every spoken span still needs `talk` (this corrects "fear and yell keep lip sync": they keep it only alongside `talk`).
- **Clean big cut:** `cut: flash` with `xf: 0` is a clean cut under a white bloom, with no ghosting. `dip` goes through black.
- **DOF POV recipe (blind → sight):** `dof {strength 1.25, rack [3.2, 1.0], at ["@word","@word+1.3"]}`, plus fx grey from 0.45 s before the shot to the same word.
- **Prop options** are flat cast keys (`{prop: x36_cloak, heap: 1}`), not `o:`.
- **Gemini TTS was down Dec 22 from 18:38 UTC.** Switch to ElevenLabs v4 after one failed round; don't burn retries.
- **Artifact patch delivery:** Artifact `read` may not save a file. The base64 can be recovered from the session's own transcript jsonl; check the sha256.

### From x35-lazarus (Dec 22: 98.9 s, QA pass, motion 5.66 / 2.7% still, 41.53 credits)
- **The cinematic defaults fall short on dialogue-heavy stories** (median diff about 4.2). Fix: `camera: {handheld: 1.25, handheld_cu: 1.0}`, `secondary: {breath: 1.6, sway: 1.5, nod: 1.3}` and wider push-ins gave 5.7. Consider these as defaults when more than 50% of the runtime is dialogue.
- **`cut: flash` with any length**, or under a story-wide `transition d`, is a crossfade and ghosts faces. Use `xf: 0`. For soft joins between character shots, `cut: dip` with `xf: 0.5` is safe.
- **`motion_check` reads `<id>.mp4`,** so pass `<name>_post` for the shipped file.
- **Long verses** in a `fade` callout need `wrap: true`.
- **Rolling stone:** a prop drawn about its centre rolls with `move x=` plus `fall dir=1`. SFX: library/sfx/x35_roll.wav.
- **File size:** a ~99 s cinematic ship came out at 51 MB. Re-encode at CRF 22 with `-c:a copy` (36 MB). Engine to-do: make ship's CRF adaptive to the 50 MB limit.
- **social.py bug:** it labels 4 hashtags as "(8)" (cosmetic; engine to-do).

### Engine fix (Dec 22, root 165b800): music now runs under the verse card
- **Bug:** `sidechaincompress` output ends where its key (the voice) ends, so every ducked score went silent for the last 2 s or more, including under the verse card. Padding the VO didn't help, because the video grew by the same amount.
- **Fix:** in compile.py, `[vk0]apad=whole_dur={dur}[vk]` before the sidechain. Tested on an x25 copy: the last 1.8 s went from −91 dB to −24.8 dB, and lint is OK. Diagnosed by the x35 session.

### From x40-hem (Dec 22: 84.1 s, QA pass, motion 5.32 / 0.1% still, gap 17.6 LU, 33.17 credits)
- **Second pose of a new character:** pass the first pose's fresh kie URL as `input_urls[0]` so the face matches (woman_hem → woman_hem_reach).
- **motion_check** needs `opencv-python-headless`; add it to setup.sh (engine to-do).
- **social.py** takes the project name, not a path.
- **ElevenLabs cast used:** narrator Eric, Jesus George, Peter Liam, woman Matilda.

### From x33-hannah (Dec 22: 94.0 s, QA pass, motion 5.25 / 5.9% still, gap 17.7 LU, 36.55 credits)
- **`cut: push` cross-fades like a dissolve and ghosts.** Between two sizes of the same character, use `whip` or `dip`.
- **Narration timing:** set `narration.to` = last word + 0.3 and let the tail carry the card. Setting `to` = the video's end doubles the verse card. With root fix 165b800, the music runs under the tail anyway.
- **kie ElevenLabs refuses the voice "Charlotte".** "Laura" works (used for Hannah). v4 bills about 1.12 per 100 characters.
- **Don't map "lord" → "LORD" globally** when a line has "my lord" addressed to a man (1 Sam 1:15). Fix the words in the tx json instead.
- **Dusk gradients and flat verse cards score low on motion.** `camera: {handheld: 1.05}` plus denser motes on the card took it from 4.53 to 5.25.
- **Characters:** new puppets hannah and hannah_samuel (toddler on her hip). Eli = simeon.

### Engine fix (Dec 22, root, found by x39): a relative ship path dropped every overlay
- **Bug:** `story.py ship <relative yaml>` let overlays.mjs write relative sprite paths. fastraster joins them onto the build dir, so the load failed silently: no captions, callouts or verse card. Parity then failed and ship fell back to the slow hf render.
- **Fix:** story.py resolves the spec path, and buildOverlays does `path.resolve(build)`. Tested: frames.jsonl now holds absolute sprite paths.
- **For builds already affected:** delete `build/.fastrender-cache/{ovl-*,sprites-*}` once.

### From x41-joseph-brothers (Dec 22: 1:50, QA pass, motion 5.38 / 4.3% still, 43.79 credits)
- **Gemini outage handling:** ask about ElevenLabs v4 after 2 rounds of instant timeouts. Run one job per line, 4 s apart (no 429s). Cast: Eric narrator, Daniel Joseph, Roger Judah.
- **The transcriber gives a file's first word `s=0.0`** over the lead silence. Fix it before cutting lines (x41 work/assemble_el.py, make_plan.py).
- **Run ship in the background** with a ≥ 60 min timeout: an hf parity fallback makes it about 22 min.
- **Posts over ~100 s exceed 50 MB** at ship's default (60.6 MB at 110 s). Re-encode two-pass at about 3.2 Mbps. This is now the 3rd session to hit it; ENGINE TO-DO: make ship size-aware.
- **Check props in qa_keyframes, not just the preview:** the coat read as a T-shirt and needed a redraw.
- **Glory mood plus a large screen glow** washes out a close-up.
- **New characters:** joseph_egypt, judah, benjamin.

### From x32-zacchaeus (Dec 22: 96.4 s, QA pass, motion 6.39 / 0.1% still, gap 17.4 LU, 36.66 credits)
- **Cue lookup:** callout cues are global (`@name#2`), but shot do/fx/sfx cues search from the shot's start. For a word said just before the cut, use start+x.
- **Never put quotes inside flow-list cues.**
- **Suno `style` must be under 1000 characters.** A 422 costs nothing.
- **Two face close-ups at the same screen spot ghost** with both dissolve AND push. Use dip, or a hard cut on the punch beat.
- **Layering:** a tree a puppet climbs is ordered tree → puppet → leaves. A seated table's base sits lower than the feet.
- **social.py derives the thumbnail name from `_post.mp4`,** so a copy with another name gets overwritten.
- **Ship time:** native ship took about 15 min for a 96 s cinematic video.
- **Voices:** Eric narrator, George Jesus, Chris Zacchaeus, Bill crowd. New characters: zacchaeus, zacchaeus_give.

### From x38-jacob (Dec 22: 95.0 s, QA pass, motion 5.1 / 0.8% still, gap 17.3 LU, 35.76 credits)
- **Bright scenes:** `dip` goes through black, so use `whip` there. `flash` needs `xf: 0` (confirmed again).
- **Test motion and transitions on segments** with `render.mjs --start/--end` plus motion_check. A full ship takes 12–17 min.
- **Night shots** need motes `n` 30–40 plus wind to reach diff 5.
- **motion_check id must be the file stem** (`jacob_post`); the story id raises an IndexError. ENGINE TO-DO: accept either.
- **x41 parity:** SSIM 0.0000 at 100.767 s, during a `dip` (through black), even with absolute paths; the other samples were 0.991–0.999. Likely a near-black frame where SSIM's structure term breaks down (both frames almost flat), not a real render difference. Ship fell back to hf (output fine, 22 min). ENGINE TO-DO: have parity skip or re-sample frames whose mean luma is under about 3.

### From x39-hagar (Dec 22: 88.4 s, QA pass, motion 5.73 / 0.5% still, gap 17.6 LU, 40.31 credits)
- **Use absolute paths for `social.py --video` too;** a relative path puts the thumbnail under tools/svgkit/. (story.py is fixed in 38b9408.)
- **`welcome`/`happy` hold an open mouth.** End them with the line, or the character looks like it keeps talking.
- **A dip between two white-sky shots fails the flash check.** Use `flash xf: 0` there.
- **ElevenLabs v4 reads about 15% faster than Gemini,** so lengthen beat pauses.
- **The transcriber can invent a word in a pause** (p 0.002). Check low-probability words.
- **New characters:** hagar, hagar_sit, ishmael. Voices: Eric narrator, Sarah = Hagar (add to voices.md), River angel.

### TikTok auto-poster (Dec 24): tools/tiktok_post.py, our own, free
- **How it posts:** official Content Posting API with FILE_UPLOAD (direct upload, no GitHub needed). Commands: whoami, preview, post --approved, status. Logs to video-studio/posting/tiktok_log.jsonl.
- **Token:** TikTok access tokens last 24 h. The user saves TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET and TIKTOK_REFRESH_TOKEN (365 days) as environment variables themselves. Each run refreshes in memory and never prints or writes the token. The first sign-in is `tools/tiktok_auth.py`, run on the user's own computer.
- **Until TikTok audits the app,** posts are SELF_ONLY (private). Setup: video-studio/posting/TIKTOK_SETUP.md.
- **YouTube:** the user chose Composio's free plan (about 10k actions/month; we need about 500).

### GitHub 403, Dec 21–26: root cause and fix
- **Cause:** claude.ai was connected to GitHub as **Eyu-tile**, which only had read access to eyotile/bible-explainer (the repo is public). Pushes failed in every session, old and new. Installing the Claude app didn't help: the app can only do what the connected account may do.
- **Diagnosis:** `gh api user --jq .login` shows the connected account. `gh api repos/eyotile/bible-explainer --jq .permissions.push` must be true.
- **Fix:** connect claude.ai GitHub as **eyotile**, the owner. Pushes work right away, with no new session needed.

### Image carousels (Dec 27): ig01-newyear-2027
- **Recipe:** GPT Image 2 image-to-image from our puppet `art.png` (raw GitHub URL) paints a full scene in our flat cartoon style, 6 credits each, 2:3 at 1K. Then design/slideN.html adds the layout (Fraunces + Montserrat, green #2F5D50, orange #E2672A, cream verse card at the bottom), rendered to 1080×1350 JPG with Playwright.
- **AI paints, we typeset:** verse text is never in the AI image, so the KJV stays exact.
- **Posting:** `tools/ig_post.py preview-carousel / post-carousel <project> --approved` reads out/slide*.jpg and work/caption.txt.
- **`out/` is gitignored:** `git add -f` the slide JPGs, or Instagram can't fetch them.
- **The Claude GitHub connection can silently switch back to Eyu-tile:** check `gh api user --jq .login` before posting new files.

### Instagram access lost and restored (Dec 27–29)
- **Cause:** the Biblyn Page and biblyn_story moved into the **Byfluence** portfolio, and the old "Biblyn" portfolio disappeared. Its "Biblyn Poster System User" token stayed valid but lost every asset: `/me/accounts` returned [], and the IG id gave error 100/33.
- **What didn't work:** new system user in Byfluence (the Biblyn Poster app couldn't be connected, "unexpected technical issue"; Videoadz showed "No permissions available").
- **What worked:** developers.facebook.com → Biblyn Poster app → Instagram use case → **API setup with Unified login → 2. Generate access tokens → Generate token** for biblyn_story. It gives an **EAA…** token, saved as the network secret for **graph.facebook.com**, and ig_post.py works unchanged. (An EAA token on graph.instagram.com fails with "Cannot parse access token".)
- **This token is probably long-lived (~60 days),** not never-expiring. Set a renewal reminder.

### Reel look (Dec 29): glow, wipe, beam, grade v2, scatter, strike/type (from the FB "6 prompts" reel study)
**Rule (user: "our next works or posts will be done like this"): new projects get the reel look via `motion_preset: cinematic`.**
Keys and examples: FAST.md, "Reel look". Template for fast delivery: `video-studio/templates/reel_reveal.yaml`.
- **What the preset now adds:** `look` (grade v2 in the delivery encode: contrast 1.06, saturation 1.12, warm 0.04 split, vignette
  0.18, +0.012 brightness; mean luma goes UP about 3/255, saturation +12-25%; coloured caption words still read), `lights: auto`
  (scene lamps/windows glow in night/lamp/storm/dusk moods) and `type_cursor` (a real caret on `fx: type`).
- **Opt-in per shot:** `fx: glow` (halo + hot core, `refl=` streak, `flicker=1`, `layer=`), `fx: beam` (two soft cones, sway, breath,
  motes inside), `cut: wipe` (light seam, both engines), `scatter:` (seeded instancing with depth and haze), callouts `fx: strike`,
  `type` with `key:`/`sub:`, and `step:` "n/N" tags.
- **Old projects:** the 16 compiling YAMLs without the preset (x12, x19-x31) build byte-identical pages (sha1 of story.html) and
  byte-identical native RGBA frames (x12, x21, x25, x36 checked, 6 frames each, old vs new compose.mjs + fastraster). Already posted
  cinematic projects (x32-x41) pick up the grade on a re-render (x33/x38/x39/x41 also lamp glows or the caret); `reel: false`
  restores their pages exactly (11/11 checked). Two YAMLs that were already broken (x30 alabaster cue, x33 test_scenes) still fail.
- **Lit shots get a 40% lighter mood grade** (`lights` on): the night multiply grade was muting the new glows; lamps make a frame
  brighter, never dimmer.
- **Why no ghosting:** the wipe draws the incoming shot opaque and clips it to the columns the seam has passed (HF: SVG clipPath;
  native: `clipx` per shot, column copy in fastraster). The outgoing shot stays whole underneath, so no frame blends two pictures.
- **Cache-friendly by design:** glows/beams are plain alpha gradients that only change opacity/transform, so compose.mjs caches each
  as a moving raster; never `mix-blend-mode` (blend nodes draw live every frame). The reel JS (`tools/svgkit/reel.js`,
  `explainer.REEL_JS`) is appended only when a story uses it, which is what keeps old pages byte-identical.
- **Bright stories:** on a blue/white day sky a white beam needs `op` .5-.65 to read; glows read best on night, lamp and dusk scenes,
  which is where `lights: auto` puts them. Take the light *sources* and contrast from the reel, never its dark teal night.
- **fastraster "Illegal instruction" (rc 132) after `cargo build`:** the target dir held dependencies compiled with
  `target-cpu=native` on another host. A fresh `--target-dir` (or `cargo clean`) rebuilt with native flags runs fine.
- **`@word` cues find the FIRST time a word is said:** "Thrown" at 0.4 s, not 56.2 s; use `@Thrown#2` (the strike callout sat over
  the whole video in the first demo build).

## x42 pilot "Neither Do I" (Dec 29): first video in the reel look, timed
- Speed: ~49 min of active work, 2h14 wall clock (89 min of that was waiting for the user's yes in the child). Stages: kie jobs 2.5 min, voices 1.2, scenes+YAML 5.5, build loop 4.5, first ship 5.1, QA/fix loops 19.5 (slowest: 3 re-ships of ~5 min), thumbnail 3.
- Faster next time: ask for the credit yes in the child's FIRST reply (quote before reading in), and fix single shots with segment renders instead of full re-ships.
- Quality: QA all pass (-14.8 LUFS, gap 17.4 LU), parity SSIM 0.995, motion median 9.51 (batch 5 was ~5.7–6.2). 47.53 credits.
- The reel patch (strike/type/wipe/beam/glow) worked first time from the artifact `git apply`.
- A held prop must sit on a hand that is visible in that framing (a stone floated in front of another puppet).
- Kneeling and leaning puppets reach far from rig cx: check frame edges on a 40-frame contact sheet before the first ship. Rig-preview crops must not clamp.
- kie ElevenLabs refuses the voice "Aria"; Lily worked for the woman.

## Puppet rig v2 (Dec 30): bending head, jointed arms, reach/hold, rig check
**On with `motion_preset: cinematic`; `rig2: false` restores the old rig exactly.** Keys: FAST.md, "Puppet rig v2".
Before/after: `research/rig2_before_after.jpg`; all rigs at their extremes: `research/rig_check_2026-12-30.jpg`.
- **Why the old head broke:** the rig cut a rigid ELLIPSE out of the body (hole at 0.96) and turned it; hair/veil outside the
  ellipse stayed behind, so every nod opened a background crescent and a broken hair edge (`research/head_seam_proof.jpg`).
- **The fix is geometric, not per-colour:** per row, the run of opaque pixels through the neck column (small gaps joined, so
  curls and strands come along) is the head down to `bend[0]`; from there to `bend[1]` the rows bend in 10 bands that turn by
  tilt x w (smoothstep). No hair segmentation needed, so it works on all 78 puppets without hand data. Colour flood-fill
  was tried first and leaked into robes of the same colour (cream veil vs cream tunic).
- **Bands must overlap:** neighbouring bands turn by different angles, so their ends drift apart by about dw x tilt x width.
  Each band tucks under the one above by exactly that (3-14 art px), including the first band under the rigid head (a 1 px
  background line across the chin otherwise).
- **Fill behind every cut:** push-pull colour diffusion from the kept body pixels (bilinear upsampling: nearest gave blocks;
  the pyramid must go to 1x1 or far pixels come out black). Head holes: solid within 6 art px of the body, fading by 14 (the
  top of the head stays open: background is right there). Arm holes: solid on the torso side of `torso_edge`, plus a shoulder
  cap (0.7 x upper-arm length) so a raised arm leaves a shoulder, not a notch under the veil.
- **Arms:** only arms with a traceable outline. Good: arms hanging at the side or held out against the background (jesus,
  hagar, zacchaeus, ishmael, joseph B, nathan B, peter B). Bad: clasped hands (mary, woman_hem, daniel, simeon), a hand in a
  pouch (joseph A), an arm on a staff (nathan A), an arm in front of a mantle (elijah: the poly must be exact everywhere and
  the fill behind becomes a brown smear). The `poly` is loose only where it borders background.
- **Measuring landmarks:** `rig_check.py --grid` crops are scaled (2x) and labelled in art px every 50; read the LABELS, not
  the pixel position (my first joseph/nathan landmarks were 80 px off and the cut took only a sliver of the arm).
- **IK convention:** engine angles are the code rig's (0 = hanging down, + = toward screen-left). Puppets start every pose
  from the painted angles, so `point`/`raise`/`welcome` blend from the art to the code targets; `hand_chest`/`pray`/`phone`
  use IK to a body point (the code rig's elbow numbers point outward on a frontal puppet).
- **Flow lists split on commas:** `do: [a reach 1 2 to=640,900]` breaks the YAML item; write `to=640:900`.
- **Byte-identical guarantee:** rig v2 hooks in engine.js sit between `/*<r2>*/ ... /*</r2>*/` markers that compile.py strips
  when rig v2 is off (rig2.js appended only when on); v2 rasters live in `raster/v2/` with their own stamp, landmarks in
  `rig2.json`, so the old raster stamp never changes. Checked: 51/51 compiling non-cinematic YAMLs + 13/13 cinematic YAMLs
  with `rig2: false` give the same story.html sha1; 36/36 native RGBA frames identical (x12, x21, x25, x31, x36, x39).
- **Demo (x39 copy):** head tilts, `reach` to a brow point, to a prop anchor (`waterskin.grip`) and to another character's
  hand (ishmael -> hagar.handB), `hold` (skin rides the hand), `hand_chest` in two shots, walking with swinging arms.
  QA ALL PASS incl. the new rig-check line; parity mean 0.9951 (6 even frames) and 0.9942, min 0.9909, on 8 frames at the
  rig moments; motion_check median 5.96 (same as rig2: false); lip sync identical (same mouth shapes per talk window).
- **Cost:** native render 515 s -> 537-541 s (+4-5%, 88 s video, 4 cores); ship 566 s -> 593-610 s (+~15 s of that is the rig
  check in qa). First use of a puppet bakes and cuts its v2 parts once (~5-8 s), cached after.
- **All 78 puppets checked (auto head bend):** 73 pass at the default tilt (8 deg, 5 for long bend zones). hannah_samuel,
  john, simeon, woman_hem_reach pass with `{"tilt": 5}`; woman_alabaster_kneel (leaning, head beside the back) has
  `{"tilt": 0}`: the row-run head cut assumes an upright figure, so leaning/lying puppets need a low tilt or a `hair` polygon.
- **rig_check false positives fixed on the way:** gaps the painting already has (between arm and body, between hair strands,
  also after turning with the head) don't count; big enclosed areas are real (an arm moved away); PIL's bicubic resampling
  draws a faint line at part edges in the check sheet that the real renderers don't.
- **Next video (modern young man vs Jesus, two doors):** there is NO modern young man puppet (only `leah`, a modern woman).
  Make one with make_puppet.py (paid art: arms hanging at the sides, clear of the body, no props in hand), then write his
  rig2.json from a `--grid` crop and run `rig_check.py <name>`. There is no door PROP yet (only scene-drawn doors, e.g. scenes_x35.door):
  draw the doors as a cast prop in props.py (so it has x/y and acts), give it `anchors: {handle: [x, y]}` (prop units) and
  use `man reach a b to=door.handle arm=B`; two hands opening together = `man reach ... to=door.handle` plus
  `jesus reach ... to=door.handle` (or to two anchors) in the same window, then swing the door leaf (e.g. `fx: door` style
  scale, or a new act). A point in a scene layer can be reached with `to=X:Y` (stage px). Jesus has both arms rigged.

## x43 Two Doors: first video on rig v2 (2026-12-30, harvested by the root)
- **Result:** 41.5 s, QA ALL PASS (-15.4 LUFS, TP -1.4, gap 17.2 LU), 16 shots / 23.2 cuts per min, motion median 7.67, near-still 9.4%,
  rig check PASS (kai, jesus). 21.35 credits (new puppet `kai` 6, Suno 12, ElevenLabs Liam/George 3.35), all first try.
- **Speed:** ~39 min active work, but 3 h 54 min wall clock, 3 h 14 min of it waiting for the credit yes. After the yes:
  kie jobs 0.6 min, new puppet + rig2.json + rig_check 2.0 min, voices 1.0, scenes/YAML 4.4, build loop 3.7, 3 ships of 4.5-7.5 min.
  The bottleneck is the approval wait, not the engine: quote credits in the FIRST reply and tell the root, so the root can remind the user.
- **Flow remake rule held:** copy the viral flow (shouted hook, two choices, pushback, a pause, shortest line = payoff, wordless reveal,
  verse card) and write our own lines + KJV; no other creator's characters or words.
- **New puppet for rig v2:** ask for arms hanging at the sides, clear of the body, empty hands. Even after rig_check PASS, LOOK at the
  hand-to-chest sheet: sleeve slivers stayed on the torso until the outer arm poly was moved 16 px out.
- **Rig v2 action notes:**
  - `point`/`welcome` barely read on puppets whose rest pose is already open-armed (Jesus). Use `reach to=<far stage point> arm=A`:
    an out-of-reach target gives a straight pointing arm.
  - `yell`/`shout` swing BOTH arms on rig v2 puppets (shA/shB 40°): a free arm can cross another character. Don't use them in two-shots.
  - Keep arm moves short and mid-height; big raises on arm B open a shoulder gap (known Stage A limit, Stage B fixes).
  - Two hands on one object: `reach to=leaf.handle` + `reach to=leaf.push` in the same window, then the new `swing` act.
- **New act `swing` (engine.js, inside /*<r2>*/):** `<prop> swing a b to=.12` squashes a prop toward its x=0 hinge (door opening);
  `to>1` grows it from thin (a crack spreading). Props with handle anchors: tools/svgkit/scenes_x43.py (gold door, crack, plain door frame + leaf).
- **Staging:** puppets can't scale with depth while walking, so walks are lateral (no top-down or walking-into-the-distance shots).
  Put the target object on the side the puppet's art already faces; flip the puppet in two-shots.
- **OPEN BUG (native renderer):** after a `type` callout followed by `cut: wipe`, native shows the next shot ~0.3 s early
  (parity min SSIM 0.77 at 10.37 s); HyperFrames is correct. Until fixed, ship such videos with `--engine hf`.
- **Round 2 (user saw Kai's arm break when he points and walks):** kai's rig2.json arm polygons were traced 20-40 art px off, so a
  moving arm carried a thin sleeve strip off the shoulder and left the hand outline on the jeans. rig_check said PASS because its
  ~260 px tiles are too small to show it. RULES now:
  - Trace arms from 2x `rig_check.py --grid <name> x0 y0 x1 y1` crops, reading the labels.
  - Before the first ship of a new rig, render a short rig test clip (reach, point A/B, hand_chest, walk) and LOOK at FULL-SIZE frames.
  - Walk rig v2 puppets with `style: stroll` (arm .22): the normal ±22° in-plane arm swing makes cut-out arms flap like wings.
  - TODO (Stage B): rig_check tiles at ≥600 px or full-size per-arm crops so a mis-traced arm fails; make stroll the rig v2 default walk.
- **Round 3 (user still saw a broken hand/arm at the start):** a rig v2 cut-out arm raised ~70° (reach to a chest-high handle,
  `point`) tears at the shoulder: a jagged sleeve edge, a thin pointed upper arm, an elbow bump. Fix: put handles at waist height
  and stand the puppet close, so the arm moves ≤ ~25-35° from its painted pose; a point becomes a low open-hand reach.
  HARD RULE until Stage B (mesh skin): rig v2 arms stay within ~35° of the painted pose. TODO: make the linter/rig_check warn
  when a reach/point drives an arm past 35°. The user caught this problem twice before we did, so the full-size frame check must
  cover the FIRST 3 SECONDS and every arm action.

## Vector arms (2026-12-31): code-drawn arms + hands end the torn-shoulder glitch, free
- **Why:** a painted puppet is one flat picture; a cut-out arm rotated past ~35 degrees tears at the shoulder and stretches
  (x43 rounds 1-3, `research/hands_audit_arms.jpg`). `arms: vector` erases the painted arms once and draws sleeves + hands
  in code every frame, on rig v2's bones, so point/wave/raise/reach/hold/hand on a shoulder work at any angle, 0 credits.
  Before/after on the same YAML: `research/vector_arms_before_after.jpg`. How to use and limits: FAST.md "Vector arms".
- **What made it look painted and not pasted on:** colours sampled from the art (base, shade, fold, skin, lining) and the
  art's ink colour/width; ONE outline per part (draw every shape grown by the line width in ink, then fill on top: the
  shoulder disc, upper arm, elbow disc and forearm merge with no seams); a fixed shoulder cap over the joint (outline only on
  its top arc); and a SOCKET: the torso around the shoulder (with its redrawn side line) drawn again over the arm's root, so a
  raised arm comes out from behind the torso instead of showing a ball joint on the chest. Snap the torso `edge` to the
  painted line (scan dark pixels per row): a few px off gives a double line or a stray tail at the hem.
- **Bell sleeves:** let each lip of the opening drop by how much it faces down, with a fixed per-arm "armpit side"; choosing
  the "upper" lip by the forearm's angle flips the drape when the forearm passes vertical (a pop). A raised forearm slides
  the sleeve back to the elbow and shows the bare forearm (drawn UNDER the sleeve so it comes out of the opening).
- **Hand on a shoulder:** clamp the flat hand's angle so the fingers never point higher than ~60 degrees from down,
  otherwise the hand sticks up into the air above the shoulder.
- **Check at full size or it lies:** `rig_check.py --vector <puppet>` renders 18 poses at 1.5 px per art px with the native
  rasterizer and fails on background at a shoulder; proven by shrinking Kai's shoulder radius (FAIL on 4 poses).
- **Still open:** arms are flatter/cleaner than the painted body; seam arc at a raised shoulder; robe sleeves on arms hanging
  down or folded across the chest are narrow with a small drape sliver; hands are simpler than the art. Only kai and jesus
  have rig3.json; every other puppet needs its rig3.json (~15 min with the dark-pixel scan) before `arms: vector` works.
- **Polish round (Dec 31, same day):** (1) robe sleeves: keep cloth VOLUME on the armpit side of both bones and hang a
  curtain from the forearm's lower edge (depth ~ how level the forearm is); cap a lip's drop at that curtain depth, else a
  lone vertical flap shows on a forearm across the chest; a raised forearm bunches and hangs the cloth from the elbow, a
  hanging arm flares the opening. A full rewrite as a swept polyline curtain looked worse at rest (straight hem, no lining):
  keep the shape that matches the painting at rest and ADD volume pieces for the poses where it collapsed. (2) Fingers as
  tapered offset outlines zig-zag when they curl: build each finger as a chain of tapered capsules (union) instead.
  (3) Hide the shoulder-cap line wherever it lies over the upper arm: the raised arm then flows into the shoulder line.
  (4) `.shoulder` = 60% of the way from the neck to the shoulder joint, raised a little, with a `lay` hand (fingers within
  20 degrees of straight down): the hand sits on top of the shoulder, not on the upper arm.
  Proof: `research/vector_arms_before_after.jpg` (old | v1 | polished), `research/vector_arms_polish_closeups.jpg`.


## Batch 7 (2027-01-01): 10 viral-flow remakes built in the ROOT, the x42 way (no moving arms)
- **Why in the root:** the user's "yes" kept landing in the root chat, not the child chats, and child approval can't be relayed. The user then approved "build all 10 here"; the children stood down (0 spent) and sent their scripts, and the root ran 4 build agents at a time in one container. It worked: 10 reels in ~5.5 h wall clock, 214.66 credits total, every job first try. Shared poses were reused between builds (kai_sit in 5 reels, kai_tear in 3, kai_jesus_embrace in 2), which cut ~60 credits from the quoted caps.
- **Old rig + no arm acts is clean when:** (1) an ARMLESS copy of the puppet is used (jesus_still / leah_still), so the old arm cut leaves no hairline on the clothes; (2) the head ellipse contains ALL the hair (the cut is at 0.96 of the ellipse) and the mouth cover reaches past both ends of the painted smile; (3) long hair gets the hole behind the head filled (x49 fill_head_hole.py, or x53 underlay_head.py → jesus_still_fill), because small random head tilts are always on, even at nod 0.
- **Drawn poses carry the gestures:** seated, in bed, waking, dumbbell, collapse, back view, tear close-up, hug. Two poses sharing furniture: generate the 2nd with the 1st as reference, align rigs at a bed leg. Close-up poses need a high-detail trace (color_precision 8, layer_difference 6, filter_speckle 2).
- **Renderer:** the native engine draws NO SVG text inside scenes (phones, clocks, signs) and parity samples can miss it; a `type` callout followed by a wipe also breaks native parity. Most batch-7 reels shipped with `--engine hf`.
- **Cuts:** `push` blends two character shots like a dissolve → use wipes; never wipe between two shots with a character in the same screen spot (two half-characters) → whip; a dissolve's `xf` runs before the shot's `from`; end callouts before the cut; a walk out of frame starts on the last word.
- **Motion check:** verse cards over plain gradients and far-layer-only skies are near-still; put cards over a scene, add mid layers, drifting clouds and beams. Wordless held-wide formats (x47) can score low (1.8) by design.
- **Look:** a light right behind a modern character's head reads as a halo; light leaks read as stains on dark hair in close-ups; narrow beams look like flat panels on bright skies; never `move` a visible prop (it tilts ~6°); props sit on surfaces.
- **Length:** full KJV verses run long: the AJ-flow reels came out 75-77 s (planned 55-65).
- **Open:** native renderer text-in-scene bug; the x44 montage shot with Jesus cut at the frame edge and a "7:00" label over the phone text (user to decide).
