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

---

## Part 2: v2 remake after user feedback (2026-12-19)

### User messages (verbatim) and what I did
1. "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"
   - Compared frames of v1 with x18. Causes found:
     - one orange "lamp" haze on every shot
     - the glow layer plus the glory grade washed out Jesus' close-ups
     - `martha sad` while she talked locked her mouth into a frown, so there was no lip movement
     - stiff poses that only slid around
     - 32 s with no narrator
   - Wrote `work/script.md`: about 1:25, the root narrator, Martha and Jesus lines, ending at Lazarus' tomb (John 11:25, 27). Quoted about 9 credits.
2. "Generate voices"
   - Ran 4 ElevenLabs v4 jobs in parallel; all succeeded for 9.30 credits:
     - narrator, voice cjVigY5qzO86Huf0OWal (the x18/x19 narrator): 7.06
     - Jesus, George, Luke 10:42: 1.12
     - Jesus, George, John 11:25a: 0.45
     - Martha, Alice, John 11:27a: 0.67
   - Built vo.wav (73.9 s) with `tools/dialogue.py` and `work/plan.json`.
   - Added `kitchen_day` and `counter_day` scenes. Rewrote `svg/martha.yaml`: 22 shots, all midday or dawn.
   - Shipped; QA ALL PASS.
   - Made the thumbnail and social text.

### Decisions
- Narrator voice: the ElevenLabs voice used for x18/x19 ("the root narrator"). Gemini TTS timed out earlier this session.
- Story arc: busy Martha, then believing Martha (John 11:27). This adds two more character lines, so characters speak about 37% of the time.
- Colour: daylight scenes with cream and teal walls, blue sky, green hills, a teal and yellow rug; a dawn tomb.
  - Moods are midday and dawn only. No lamp, no glory, no glow over faces.
- Ending: a comment card ("Are you more of a Martha or a Mary?") like x18. The verse references are small gold labels, and the KJV words are in the captions.
- Captions: fixed to KJV punctuation in vo_tx.json ("needful:", "resurrection,", "Lord:", "bid").

### Problems and fixes
- `syn_tick` does not exist in library/sfx: used `syn_swish` instead.
- Slam text at size 84 was clipped at the frame edge: size 64.
- Jesus' arm overlapped Mary's head in the two-shot: Mary moved to x 380, Jesus to x 760.
- `sad` (and `shout`, `happy`) set a fixed mouth that overrides `talk`, so the lip sync stops:
  - Use emotions only when the character is silent.
  - Talk lines use `talk` + `look` only.
- Whisper produced a phantom duplicate "work." (p 0.15): left it out of the plan.
- Thumbnail at 23.4 s showed Martha smiling under a complaint title: used 21.2 s (her troubled face).
- git push returns 403 (as earlier): commits kept locally.

### Lessons
- Never put `sad`/`happy`/`shout` on a character during their `talk` span. Engine.js sets a fixed mouth, and the lip sync freezes (this was v1's "weird" mouth). Put the emotion just before or after the line.
- A raster puppet's resting mouth is the drawn mouth from its art. If the art has a big smile, every pause in an angry line flashes a smile. Generate future puppet art with a neutral closed mouth.
- Do not apply a glow prop plus the glory mood to close-ups: they wash out the face.
- Users want posts colourful and varied. Use a different, bright scene palette per beat, not one warm grade for the whole video.
- Default is v2: narrator plus characters, about 1:15–1:30, a comment card ending.

### Result
- Video `svg/build/martha_post.mp4`: 77.5 s, −14.3 LUFS, 22 shots (17 cuts/min), voice gap 18.4 LU. QA ALL PASS.
- Thumbnail `svg/build/martha_thumb.jpg`. Caption `work/caption.txt`, `work/social.md`.
- Credits: 9.30 this part; 23.43 session total.

---

## Part 3: v3 polish, a rule for all future ads (2026-12-19)

### User messages (verbatim) and what I did
1. "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"
   - Found the causes in the engine options:
     - `grain` (a paper-grain overlay, on by default) looked like scratches
     - `twos` (characters stepped at 15 fps, on by default) looked jerky
     - `cut: hard` on every shot
     - raster puppets "walking" with `move` slid across the floor (no leg animation)
   - Fixed in the YAML: `grain: false`, `twos: false`, no hard cuts (0.25 s dissolves), no walk/move glides (camera `x` pans and push-ins instead), and Martha starts seated rather than sinking behind the table.
   - Motion graphics (explainer callouts):
     - `type` "EVERYTHING FOR EVERYONE"
     - `slam` "NOBODY NOTICED?"
     - `icons` bread / water / dishes, timed to the words
     - `stamp` "ENOUGH!"
     - `grow` "TWICE", "ONE THING", "I BELIEVE"
     - a heart icon on "heart"
     - `type` "YEARS LATER..."
     - `slam` "BUSY → BELIEVING"
     - with sparkle and rays fx on the reveals
   - New icons (bread, water, dishes, heart) are registered into `explainer.ICONS` from `scenes_x22.register()`.
   - 25 sfx: pops on the icons, an impact on "Enough", bells and sparkles on the reveals, wind on the road, a riser before "I believe".
   - Asked about real music for 12 credits.
2. "Generate music track"
   - kie.ai `ai-music-api/generate` (Suno V6), instrumental, custom mode, duration 82, with a style prompt.
   - 12.0 credits; 2 takes of 81.6 s. kie.py could not parse this result shape, so I used a one-off script that collects the mp3 URLs.
   - Picked take 2 (`assets/music.mp3`): it dips during Jesus' answer and peaks at the tomb.
   - `music.file` with gain_db −2.5 gave a 16.8 LU gap.
   - Shipped; QA ALL PASS.

### Lessons (RULE for every future ad, per the user)
- Always set `grain: false` and `twos: false`.
- No `cut: hard`; use the default dissolves.
- Never move a raster puppet with walk/move across the ground (it skates). Keep characters planted and move the camera (`cam.x`/`z`), or cut.
- Motion graphics on every key beat: type / slam / stamp / grow / icons callouts, plus sparkle or rays.
- Background music composed for the story: Suno V6 on kie.ai, 12 credits for 2 instrumental takes, `duration` set to the video length. Quote first.
- Sound effects on every key word and graphic.
- Never put sad/happy/shout on a talking span (it freezes the lip sync).
- Suno results: `resultJson.data[].audio_url` (not `resultUrls`), so kie.py needs a small branch for music.

### Result
- Video `svg/build/martha_post.mp4`: 77.5 s, −14.3 LUFS, voice gap 16.8 LU. QA ALL PASS.
- Thumbnail refreshed.
- Credits: 12.0 this part; 35.43 session total.
