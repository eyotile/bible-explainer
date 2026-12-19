# Session log: x22-martha, "Lord, Dost Thou Not Care" (batch 4)

Result: `svg/build/martha_post.mp4`, 32.5 s, 1080×1920, 17.8 MB. `story.py qa`: **ALL PASS** (−14.3 LUFS, TP −1.0 dBFS, 22.2 shots/min, voice 16.4 LU over music, captions 2 lines max).
Thumbnail `svg/build/martha_thumb.jpg`; `work/social.md`; `work/caption.txt`. Credits: **14.13** (2 puppets 12.00 + ElevenLabs v4 voices 2.13). Not posted (root schedules).

## 1. Messages and what I did

1. **Brief from the root session (batch 4, x22-martha):** format 1 defiant dialogue ~32 s, Martha's kitchen at dusk; hook Luke 10:40 at 0.0 s, Jesus 10:41, wordless look at the dishes, 4–8 s wordless (Jesus takes the pot, she sits, steam settles, light warms), payoff "But one thing is needful" + hand on hers, verse card Luke 10:41–42; cast jesus + new martha + new mary_bethany; all batch-4 rules (playbook v2, colour, sound, captions, no shared-engine edits, quote credits, no Instagram posting).
   → Read CLAUDE.md, FAST.md, LESSONS.md, playbook v2, the christthroughai account study; checked the verses with `tools/verse.py`; created branch `claude/x22-martha`.
2. **Question to the user:** 2 puppets (12 credits) + Gemini voices (~1.5) = ~13.5 credits. **User:** "Yes, all 13.5 (Recommended)".
   → Ran both GPT Image 2 jobs and 3 Gemini TTS jobs together. Puppets succeeded; all Gemini jobs failed "generate task timeout" (4 tries, 0 credits).
3. **Question to the user:** fall back to ElevenLabs text-to-speech-v4 (Jesus = George, Martha = Alice), ~2.5 credits. **User:** "Yes, ElevenLabs v4 (Recommended)".
   → 3 v4 jobs (0.67 + 0.34 + 1.12 = 2.13 credits), built puppets, scenes, YAML, shipped, thumbnail, caption, this log.

## 2. Decisions and why
- **Hook includes the rest of 10:40** ("bid her therefore that she help me"): still word-for-word KJV, makes the defiance land as an order, and brings the runtime to 32 s with only three lines.
- **Pushback is wordless** (as briefed): Martha's look + a close-up of the dish pile; together with the pot and sitting beats that gives a 9.97 s voice-free stretch (inside 4–10 s).
- **Payoff "But one thing is needful."** is the shortest line (5 words, 1.56 s), followed by Jesus's hand laid on Martha's floury hand (insert close-up), then the verse card over that held shot.
- **No narrator; gaps** 0.95 s after the hook; Jesus's line starts 7.45 s.
- **Voices:** Jesus = ElevenLabs George (locked Jesus voice for ElevenLabs posts); Martha = ElevenLabs **Alice** (new; reuse for Martha later). Each line its own job; each loudnormed to −16 LUFS; tempo 1.0.
- **Puppets:** `martha` (saffron robe, floury apron, terracotta head wrap) and `mary_bethany` (dusty-rose robe, sky-blue veil) **drawn seated** so she can sit at Jesus's feet; her rig `height` is 370 (not 550) so her head matches the standing cast's scale.
- **Scenes in `tools/svgkit/scenes_x22.py` only** (no shared-engine edits): `kitchen` (amber wall turning to dusky mauve, arched window with a 5-stop blue-violet → rose → amber dusk sky, lamp niche with bloom, cool window spill, the dish pile on the counter), `kitchen_warm` (payoff: wall brighter, lamp bloom bigger, cool spill gone), `counter` / `counter_warm` for inserts. Props: `pot`, `dishes`, `table` (front table to hide legs so Martha can "sit" by moving down), `glow` (Jesus's warm-white glow layer, put before jesus in `chars`), `hand_martha`, `hand_jesus`.
- **Light change:** moods go lamp → golden (pot set down, she sits) → glory (payoff + hands).
- **Captions:** engine has no `gold_speakers`, so white (story style). `caption_words: 8` keeps cards to whole clauses within the 2-line QA limit (whole 67-char sentences would be 3 lines). Small gold reference labels at y 250 while each line plays.
- **Verse card:** QA's "verse card" item only knows shot `verse:` (spoken words); the end card is two `fade` callouts (ref 66 px + full KJV Luke 10:41–42 at 46 px, wrap) from 27.8 s to the end (~4.6 s).
- **Mix:** QA requires ≥ 15 LU voice-over-music, the playbook says ~11 LU; QA wins (16.4 LU at `gain_db −1.5`). Music bed is continuous (synth moods hook_minor → tender → sad → rise → warm → tender → end).
- **Master:** the render came out at −15.9 LUFS; a two-pass linear loudnorm on the post (video copied) brought it to −14.3.
- **Caption.txt:** opens with the hook as a question, story, the verse (KJV, exact), share line "Send this to someone who is doing everything for everyone.", ✝️❤️, exactly 4 hashtags.

## 3. Problems and fixes
- **Gemini TTS outage** ("generate task timeout" at once, 0 credits): asked the user, fell back to ElevenLabs v4 (only text, voice, stability, similarity_boost, language_code; `--ext mp3`).
- **Whisper heard "doth"** for "dost" and moved the punctuation: fixed by index in `work/assemble.py` (FIX table) before writing `vo_tx.json`.
- **White crescent beside Martha's head** in close-ups (a white pocket between hair strands kept by the `--keep` box): narrowed the box and cleared near-white pixels in that area of `art.png`, re-traced `art.svg`, re-shipped.
- **Martha's feet showed under the table when she "sat":** lowered the table (y 2070, scale 0.8) so the move down (y 2050) stays hidden.
- **Wide shots too far / pile off-frame:** tighter camera (z 1.36–1.5) and the pile moved to x 780.
- **Hands insert:** at scale 1.6 Martha's hand was mostly off-frame; scale 1.2, Jesus's hand glides in from the right and covers her fingers.
- **`tools/social.py` wrote the thumbnail under `tools/svgkit/video-studio/...`** when `--video` was relative: pass an absolute `--video` path (moved the file, removed the stray folder).
- Known, accepted: Jesus close-up captions sit on his white robe and read weaker than on other shots (the shadow is light).

## 4. Lessons for the next sessions
- **A seated character** can be generated seated (GPT Image 2 "sits on the floor") and works as a puppet; set rig `height` from head size (here 370) so heads match the standing cast.
- **Sitting with standing puppets:** put a front table prop after the puppet in `chars` and `move` the puppet down behind it; keep feet above the table's bottom edge.
- **Whole-line captions vs the 2-line QA limit:** 56 px story captions hold ~48 characters; use `caption_words: 8` for KJV sentences longer than that.
- **End verse card without speech:** two `fade` callouts (ref + `wrap: true` text) work; `words` fx without spoken words reveals at 0.3 s per word, too slow for a 4 s card.
- **`story.py ship` lands around −15.9 LUFS on short dialogue reels with a long tail;** a two-pass `loudnorm ... linear=true` on the post (video copy) reaches −14.
- **`tools/social.py --video` must be an absolute path** (a relative one writes the thumbnail under `tools/svgkit/`).
- **Check `--keep` boxes for white gaps between hair strands,** not only eyes/teeth; clear them in `art.png` and re-trace.
- **White captions over Jesus's white robe** in close-ups are weak; a darker caption shadow or a gold Jesus caption (engine `gold_speakers`) would help (root/engine change).
- **ElevenLabs voices:** Martha = Alice.
