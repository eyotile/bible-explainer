# Lessons learned (read before every video; the root session adds to this after every batch)

Each entry gives the mistake or discovery, then the rule. The source is in brackets.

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
