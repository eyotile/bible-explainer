# Session log: x10 "Immanuel: 700 Years Early"

Branch `claude/x10-immanuel`. Final video: `svg/build/immanuel_post.mp4` (v2, 94.8 s, QA all pass). The v1 video and its files are in `work/v1/`.
kie.ai credits: 9.15 for v1 + 3.77 for v2 = **12.92 in total**.

## 1. Messages in this session, in order

The brief came from the root session, not from a user message: build script #5 from `christmas_scripts_v2.md` with the svgkit puppet engine, a new Isaiah puppet and a comment end card. Quote every kie.ai call and get a yes before running it.

- **Root brief.** Did the setup:
  - cloned the plugin and ran `vs setup --ai` and `vs doctor`, which passed (the first try was held for permission, then approved);
  - installed the Python packages;
  - read the cast, the explainer tools and the x05 and e05 projects;
  - wrote the narration and Isaiah art requests;
  - quoted 18 credits (Eric on ElevenLabs plus the art) and waited.
- **Stop hook:** "There are untracked files… commit and push." Committed the request files to the branch.
- **Root update:** the new voice library (Gemini TTS through kie.ai) replaces Eric. Rewrote the requests (narrator Sadaltager, Isaiah Algieba) and re-quoted about 9 credits.
- **User:** "lets start our post i want 1:30 ad"
  - Took this as the go-ahead.
  - Added three true beats to reach about 1:30: Ahaz's fear, the 400 silent years, and "has not forgotten you".
  - Generated the narrator (2.81), Isaiah (0.34) and the Isaiah art (6).
  - Built the puppet, the timeline effect and the story file, then rendered.
- **Stop hook** (uncommitted files): committed the sources. Left the render output out because the render was still writing to it.
- **User:** "send me the video when it's done"
  - QA passed.
  - The keyframes showed two clipped texts, so I fixed their sizes, re-rendered, passed QA again and sent the video (93.2 s).
  - Committed and reported to the root session.
- **User:** "i want to make more engainng like adding a background music that is designed in each level expression to feel it higly and make the character also engage in talking no fully narrated by the main VO so it had to be they had some part something like 40% enging the charactere synching with tiere voice"
  - Proposed a dialogue script: Isaiah, a shepherd, the angel, Mary and Joseph speaking about 40% of the time, with lip sync.
  - Proposed one music mood per emotional beat.
  - Quoted about 4 credits.
- **User:** "yes go ahead"
  - Generated six voices (3.77 credits).
  - Assembled the dialogue and added seven new music moods.
  - Added the music `cap` and `duck_ratio` settings.
  - Rewrote the story file (28 shots), rendered, passed QA, checked the lip sync on frames, and sent the video (94.8 s).
  - Committed and reported.

## 2. Decisions and why

**Isaiah art**
- Made with `gpt-image-2-image-to-image` and the jesus_b reference, using the same prompt pattern as the cast designs: "Use the reference image ONLY for the art style…".
- Look: plum robe over a cream tunic, a striped olive head cloth, a greying beard and a scroll held in both hands. The colours keep him distinct from Joseph (brown) and the shepherds (striped).

**Isaiah rig**
- `make_puppet.py` scales the art to 768×1152, like the other puppets.
- Landmarks were measured on a 2× crop of the face with a grid overlay. They are in `work/isaiah_rig.json`:
  - head ellipse (382, 148), radii 104 × 118; neck (385, 250);
  - eyes (359, 146) and (412, 146);
  - mouth (392, 196), with beard;
  - `skin_at` (395, 107) on the forehead; `cover_at` (392, 228) on the beard;
  - height 570.

**Timeline effect** (`explainer.py`, `fx: timeline`)
- The script asked for "700 BC → 0". One line spans the whole wait: a dot travels until the `until` cue, and the marks (Babylon, Persia, Greece, Rome, Silence) pop onto the line as each is spoken.
- The same effect is reused briefly as a "PROMISE KEPT" callback.

**Voices**
- The root session switched to the Gemini library: narrator Sadaltager, Isaiah Algieba, shepherd Rasalgethi, angel Orus, Mary Leda, Joseph Iapetus.
- Each request keeps the base style sentence exactly, plus "; this line: <emotion>".
- When one role says two very different things (Isaiah calming the king, then giving the prophecy), each line is its own turn with its own style.

**Length (1:30)**
- Gemini voices read slowly: v1's narration came back at 88.8 s on its own.
- Fixes, in order:
  1. Use `tools/dialogue.py` to cut lines at sentence boundaries with short pauses.
  2. Speed up with ffmpeg `atempo`: narrator 1.08–1.11 (1.10 in v2), characters 1.03–1.04.
  3. Scale the transcript word times by the same factor. Store `"tempo"` in the `tx_*.json` file so the scaling is never applied twice.
  4. Drop narrator lines that an on-screen title can carry ("THE PROPHET ISAIAH", "MATTHEW 1:23").

**v1 → v2**
- Characters carry about 39% of the spoken time.
- Scripture faithfulness:
  - The angel says "Jesus" (Matthew 1:21), not "Immanuel". "God with us" is Matthew's own comment in 1:23, so the narrator says it.
  - Mary's and Joseph's lines are labelled as written for the video, in the authoring log.

**Music** (`synth.py`, new moods, one per beat)

| Mood | What it does | Where |
|---|---|---|
| `dread` | drone, a heartbeat that speeds up, taiko, a riser | the armies |
| `prophecy` | airy pad (Dm Bb F C) with random bells, swelling | Isaiah |
| `war` | taiko and brass stabs, a low string ostinato | the empires |
| `void` | wind, drone, a sparse low piano | 400 years of silence |
| `dream` | string tremolo and a celesta arpeggio in D, rising | the angel |
| `glory` | cymbal, strings, brass and taiko (G D Em C) | GOD WITH US |
| `tender` | solo piano at 66 bpm | the ending |

- Silent Night (public domain) is kept for the birth.

**Music level** (`compile.py`)
- The music volume was hard-capped at 0.14 and ducked at ratio 20, so the music sat about 24 LU under the voice and was barely felt.
- Added optional `music.cap` and `music.duck_ratio`. The defaults are unchanged, so old videos are untouched.
- v2 uses volume 0.45, cap 0.45 and duck_ratio 4, giving a gap of 16.6 LU. QA needs at least 15.

**Ending:** an `outro: {comment: …}` card only. No website, brand or links.

## 3. Problems and fixes

- **`vs setup` blocked:** the first run was held for a permission check. Kept reading files meanwhile, then retried once as the last call. It was approved and passed.
- **vtracer API changed:** the installed version has no `convert_image_to_svg_py`, and `vtracer.Config()` takes no keyword arguments. `make_puppet.py` now tries the old function and otherwise builds a `Config()` and sets attributes one by one (it has no `colormode`).
- **Clipped text:** `grow` scales to 1.2× and `stamp` is rotated, so 140 px "GOD WITH US" and 84 px "YOU ARE NOT ALONE" ran past the frame edge. Keep 10–12 characters at no more than 104 px, and longer lines at 54–68 px.
- **Verse text touched its label:** a 3-line `words` callout at y 470 collided with the reference label at y 330. Fix: verse at y 540, label at y 360.
- **YAML:** writing `volume: 0.3, cap: 0.3` with sed on one line broke the file. Keep one key per line.
- **Whisper noise:**
  - an extra word ("it.") was transcribed after "waited". Leave such words out of the dialogue line ranges.
  - Whisper writes "Emmanuel" and "Prophet". Fix them with the `fix` map in `plan.json`.
  - The `fix` map applies to every speaker, so "just" → "Just" changes both Joseph's line and the call to action.
- **Long TTS takes:** see section 2, Length.
- **No TTS failures:** no take came back under 1 s, so nothing was regenerated.
- **Repeated npm "enoent" during `build`:** harmless, the check still reports OK.
- **Stop hook during the render:** committed the sources only. The build output was committed after QA.

## 4. Lessons for the next sessions

1. Before quoting a Gemini TTS job, estimate the duration at about 11–12 characters per second. Plan to speed it up 1.08–1.11 and to cut lines at sentence boundaries with `dialogue.py`, or a "1:30" video comes out at 1:45.
2. Store `tempo` in `tx_*.json` when you speed up audio, so the word times are scaled exactly once.
3. Let the characters say the scripture they actually spoke in the Bible (Isaiah 7:4 and 7:14; the angel in Matthew 1:20–21). Let the narrator say the writer's comments (Matthew 1:23). This keeps it faithful and gives the characters real lines.
4. Give a talking character a close-up (puppet scale 1.8 at y 2080) while they speak, and a two-shot when someone else reacts. Check the lip sync by cropping the face from two frames about 0.4 s apart.
5. Score the music per emotional beat, not one bed for the whole video. Set music `volume`/`cap` around 0.45 and `duck_ratio` around 4 so the music is felt, and aim for a voice-over-music gap of 16–18 LU.
6. Every `slam`, `grow` and `stamp` text must fit at 1.2× scale: at most 104 px for short words and 54–68 px for phrases. Check `preview_sheet.jpg` before rendering and `qa_keyframes.jpg` after.
7. Put on-screen titles in place of spoken signposts ("THE PROPHET ISAIAH", "MATTHEW 1:23", "400 YEARS"). It saves seconds without losing information.
8. Use hard cuts plus a `syn_impact` sound on each name in a list (the empires). It reads like a beat drop and keeps the cut rate in QA's range.
9. New puppet: run `make_puppet.py`, measure the landmarks on a gridded 2× face crop, and check the cut-out against a green background before building.
10. Keep v1 when making v2 (`work/v1/`). Commit sources while a render runs; commit the build output only after QA passes.
