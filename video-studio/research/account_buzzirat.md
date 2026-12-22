# Account study: @buzzirat (motion, camera, transitions, narration)

Studied 2026-12-22, from the reel the user called "epic" (`DhOyqcpNkas`, the castle drums and peas).
**This file is about techniques only.** Biblyn never reuses this account's characters, art style, names, stories or lines (see "What NOT to copy").

> **Read this first: it is not a faith account.** @buzzirat posts 3D-cartoon **"strange trick, then the reason it worked"** stories: history, engineering and con tricks (castle drums, crumple zones, a welded axle, fog-signal detonators, the king's donkey).
> It also looks like a **repost/aggregator account**:
> - All 12 reels were posted in 3 days (Dec 20–22), 4–5 a day.
> - The art and caption styles differ from reel to reel, and so do the frame rates (24, 26.4, 30 and 60 fps).
> - Two reels carry other creators' marks: a "TINY HEADLINES … Subscribe" end card in `DhL_gWMtcPo`, and "STORY JUGGLE" on a prop in `DhMFqXdtaO5`.
> - The hashtags are spam (`#funnyvideos #usa #newyork #crazy #christmas`).
>
> So the craft is worth learning, but its play counts are small: the median is 4.1K and the like rate is 0.7–2.6%, against @christthroughai's 226K. **Learn the motion, camera and narration machinery here. Keep taking the format and hook evidence from playbook v2.**

## Method and limits

- **Listing:** Proxy `get_creator_videos` on Instagram, `popular` and `latest` (4 credits; 16 left). Both returned the same 12 reels, all posted Dec 20–22 2026, with a median of 4,066 plays.
- **Downloads:** all 12, with yt-dlp, one reel URL at a time and 4 s apart. There were no 429s. Videos were deleted after analysis.
- **Transcripts:** faster-whisper `small` with word timestamps (`scratchpad/ig_scripts/analyze2.py`).
- **Cuts:**
  - ffmpeg scene detection at 0.3 *under-counts* here: the palettes are similar and the camera never stops.
  - A new detector, `scratchpad/ig_scripts/motion.py`, uses histogram correlation plus frame difference at 10 fps. It *over-splits* fast in-shot moves.
  - The true count lies between the two, and was checked by eye on the 5–6 fps strips.
- **Motion (new, `motion.py`):** at 10 fps and 270×480, each frame pair gets:
  - LK feature tracks with a RANSAC similarity fit, giving camera pan, tilt, zoom and roll;
  - the 90th-percentile residual, giving *local* (character or object) motion that the camera doesn't explain;
  - the mean absolute frame difference (motion energy) and Laplacian sharpness (motion blur).
  - Each shot is then classified as push-in, pull-out, pan or truck, tilt or pedestal, or near-static.
  - **The same script was run on two Biblyn renders** (x25-jonah, x12-peter) as a baseline.
- **Pitch:** per-line F0 by autocorrelation, as a rough check for a change of voice.
- **Loudness:** ebur128. **Voice vs music:** RMS of the words against RMS in the inter-word gaps of 0.2 s or more. This is approximate: reverb tails and SFX land in the gaps.
- **Frames:** 12-frame sheets for all 12 reels, plus 5–6 fps strips around 6 moments, all looked at. Nothing was listened to; SFX are inferred from the picture.
- **Spend:** 4 Proxy credits. No kie.ai or Higgsfield credits were spent (price quotes only).

---

## 1. Per-reel table (sorted by plays)

**Columns:**
- **Plays:** at fetch time. All reels were 0–2 days old, so the counts are immature.
- **Cuts (ff):** ffmpeg scene count, a floor.
- **Shots/min (det):** the motion detector's count, a ceiling.
- **Diff:** median frame difference (0–255) at 10 fps.
- **Cam px/s:** median camera speed at 270 px width; ×4 for 1080.
- **Moving:** shots with a measurable move (zoom > 5% or ≥ 25 px of travel).
- **Push:** shots with a push-in.
- **wps:** words ÷ (last word − first word).
- **Tail:** seconds after the last word.

| Reel | Plays | Dur s | Hook (verbatim first line) | Cuts (ff) | Shots/min (det) | Diff | Cam px/s | Moving | Push | Words | wps | Tail |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [DhOMy0yTzSA](https://www.instagram.com/reel/DhOMy0yTzSA/) | 107,628 | 38.4 | "He sawed cuts into a brand new family car's frame, then hid tiny pins inside every cut." | 5 | 17 | 27.9 | 46 | 90% | 60% | 126 | 3.31 | 0.3 |
| [DhJpOtEzXTY](https://www.instagram.com/reel/DhJpOtEzXTY/) | 31,635 | 60.3 | "You'd never pull out the axle that beat the cop. Unless the cop just copied it." | 35 | 34 | 6.3 | 2 | 47% | 35% | 202 | 3.42 | 1.2 |
| [DhOr0D9zkgs](https://www.instagram.com/reel/DhOr0D9zkgs/) | 10,118 | 72.2 | "In the thickest fog of the winter, a railway worker strapped three explosives to the rail…" | 19 | 19 | 5.6 | 7 | 77% | 45% | 268 | 3.79 | 1.4 |
| [DhOg3K-TXp8](https://www.instagram.com/reel/DhOg3K-TXp8/) | 7,489 | 60.4 | "He made the strongest man in the room too weak to lift a little wooden box." | 6 | 20 | 16.7 | 10 | 100% | 63% | 236 | 3.94 | 0.5 |
| [DhMFqXdtaO5](https://www.instagram.com/reel/DhMFqXdtaO5/) | 7,268 | 53.2 | "A city dying of thirst sends its boats out to sea to drink." | 2 | 15 | 16.8 | 8 | 92% | 38% | 178 | 3.39 | 0.7 |
| [DhOyqcpNkas](https://www.instagram.com/reel/DhOyqcpNkas/) (source) | 4,870 | 59.8 | "He lined the castle cellar with drums and scattered dry peas." | 19 | 22 | 24.3 | 50 | 90% | 52% | 221 | 3.72 | 0.3 |
| [DhO7CzStM-c](https://www.instagram.com/reel/DhO7CzStM-c/) | 3,263 | 54.8 | "This spy married a man just to steal his password." | 25 | 37 | 17.9 | 11 | 79% | 56% | 225 | 4.16 | 0.7 |
| [DhMNUCBtkAq](https://www.instagram.com/reel/DhMNUCBtkAq/) | 2,568 | 77.8 | "A carpenter stood on the wing of a brand new fighter jet at midnight, sawing the corner off." | 22 | 30 | 20.2 | 18 | 69% | 59% | 293 | 3.86 | 1.8 |
| [DhMOl91t7ox](https://www.instagram.com/reel/DhMOl91t7ox/) | 2,323 | 61.8 | "He bought a vineyard, then slapped 12 little boys right across the face." | 12 | 25 | 9.1 | 4 | 65% | 35% | 228 | 3.77 | 1.2 |
| [DhL_gWMtcPo](https://www.instagram.com/reel/DhL_gWMtcPo/) | 1,978 | 57.9 | "This man just promised to teach the king's donkey to read." | 1 | 33 | 17.9 | 8 | 93% | 73% | 159 | 3.06 | 6.0* |
| [DhJpTDET_I0](https://www.instagram.com/reel/DhJpTDET_I0/) | 1,872 | 60.1 | "He bolted a tank of air under a locomotive and called it a brake." | 5 | 24 | 15.0 | 2 | 54% | 33% | 203 | 3.49 | 2.0 |
| [DhOU7VuzkBp](https://www.instagram.com/reel/DhOU7VuzkBp/) | 439 | 30.1 | "If this elevator cable snaps, how far do you fall?" | 8 | 16 | 32.8 | 32 | 100% | 75% | 101 | 3.42 | 0.5 |

\* The 6 s tail is another creator's subscribe end card.

**Constants across all 12 reels**
- **Voice:** it starts at **0.0 s** on every reel (12/12). There is one narrator throughout, with short character quotes in other voices.
- **Loudness:** −14.1 to −14.3 LUFS integrated on every reel. Format is 9:16, 1080×1920 (one reel 720p).
- **Gaps:** the longest pause between words is **0.42–0.98 s**; 7 of 12 reels never pause ≥ 0.5 s more than 3 times.
- **Pace:** **3.06–4.16 words/s** (median 3.6). That is about 1.5–3× @christthroughai's 1.2–2.6.
- **Ending:** within **0.3–2.0 s of the last word**. There is no verse card, outro, CTA or title card, and several reels cut *mid-music*, which helps the loop.
- **Shot length:** median 1.4–2.2 s. This fits AI clips of 5–10 s trimmed to their best 1.5–3 s.

## 2. Biblyn baseline vs @buzzirat (same script, same settings)

| Measure (10 fps, 270 px wide) | @buzzirat (12 reels) | Biblyn x25-jonah | Biblyn x12-peter |
|---|---|---|---|
| Median frame difference | **17** (range 5.6–32.8) | **1.3** | 3.0 |
| Near-still frames (diff < 1) | **0.2–8.6%** | **40%** | 14% |
| Median camera speed | **9 px/s** (≈ 36 px/s at 1080) | 1.2 px/s | 1.5 px/s |
| Median zoom change per shot | ×1.054 (p75 ×1.18; source reel up to ×2.2) | ×1.02 | ×1.085 |
| Shots with a measurable camera move | **76%** (203/267) | — | — |
| Local (non-camera) motion, p50 px/frame | **6.2** | **0.24** | 8.6 (water) |

**Reading:**
- In our videos the picture is nearly frozen 40% of the time. Theirs **never** stops: the camera moves about 6× faster, and things in the frame move about 25× more.
- This is the main gap the user feels as "epic and natural". Art quality matters less.
- Side-by-side frames (0.2 s apart): `buzzirat_motion_side_by_side.jpg`.

---

## 3. How they make it (evidence)

**Verdict:** AI image-to-video, high confidence (≈ 85%). They generate a stylised "3D-rendered bean character" still per shot (or use a character reference), animate it with a modern video model (Seedance/Kling/Veo/Hailuo class), trim each clip to 1.5–3 s, and cut the clips to a TTS narration in an editor (CapCut/Premiere-style captions and number overlays).
**Not** hand-made 3D (Blender/Unreal) and **not** 2D rigging.

Evidence:
1. **Identity drift inside one shot.** In `DhOyqcpNkas` (4.0–4.2 s) a long-haired figure seen from behind turns round and becomes a moustached captain in a red tunic. In the opening shot the drum mallet changes length and attachment from frame to frame.
2. **Crowds morph.** Background extras melt into each other in the factory crowd (`DhOMy0yTzSA` 19–20 s) and in the magician's audience.
3. **The 2D face boils on a 3D body.** Expression, sweat drops and eye shapes change frame to frame, with no clean pose-to-pose timing (`DhOg3K-TXp8` 28–30 s). A rig would snap; this flows.
4. **Physics-like secondary motion everywhere:**
   - dozens of peas bouncing, each with its own path;
   - dust plumes, sparks and splashes;
   - cloth and hair settling;
   - a car crumpling.
   All of it comes with no extra cost per element, which is typical of generative video and prohibitive in hand animation at 4–5 reels a day.
5. **Lens behaviour of a virtual camera:**
   - wide-angle distortion at low dutch angles (cellar floor);
   - shallow depth of field with blurred foreground props;
   - real motion blur on fast moves (whip into the crash, `DhOMy0yTzSA` 19.2–19.6 s);
   - continuous push-ins of up to ×2.2 in one shot with no loss of resolution.
   2D-layer parallax can't do this.
6. **Rendered signage is mostly legible but drifts** ("TEST LANE 2", "CAR 07 GRAND HOTEL", "GOVERNOR"), and the background details change between shots of the same set. That is the text and continuity behaviour of 2025–26 video models.
7. **Clip economics:**
   - The median shot is 1.4–2.2 s, and the in-shot moves are single smooth arcs (one push, one orbit) that start and end mid-motion, so they are trims of longer generations.
   - A few transitions are the model's own in-clip cuts: one generated clip holds a two-shot and then a close-up of the sack of peas, with lighting unbroken.
8. **Mixed frame rates and resolutions** (24, 26.4, 30, 60 fps, one 720p): different creators, apps and upscalers. Consistent with reposting AI work.

**Consistency tricks they use:**
- **One house style** carries every reel, whoever made it: a white peg or bean head with 2D-drawn features, thick dark outlines, 3D toon-shaded bodies and sets, and saturated "toy" colour.
- **One silhouette per hero:** the hat, beard or glasses do the identity work, so face drift is forgiven.
- **Short shots** (< 2.5 s) hide drift.
- **The narrator names the character before you can notice the drift.**
- **One location per reel** (cellar, factory yard, hangar), so a fixed set of reference stills serves all its shots.
- **The explainer beat changes visual mode:** an X-ray or blueprint hologram (`DhOMy0yTzSA` 35 s), a top-down diagram with coloured wheel paths (`DhJpOtEzXTY` 40 s), or a cutaway of the mechanism (the elevator governor). Viewers accept a new look as "the explanation", which also resets continuity.

---

## 4. Camera, motion and transitions (catalogue)

**Camera moves, by share of 267 detected shots** (a shot can count twice):
- push-in **51%** (136);
- pan or truck **31%**;
- tilt or pedestal **24%**;
- pull-out **17%**;
- near-static **24%**.

The source reel's shots:
- 0–1.8 s: a push-in ×1.11 on the two-shot;
- 7–11 s: a push with an arc, ×1.63;
- 11–16 s: a slow push on the face, **×2.04**;
- 25–32 s: a truck plus push along the drums, **×2.19**, 350 px.

Patterns seen in the strips:

| Move | How they use it | Biblyn equivalent today |
|---|---|---|
| **Slow push-in on every talking face** (×1.1–1.3 over 2 s) | Nearly every narrated line. The face grows while it reacts | `cam z [a,b]`. We do this, but at ×1.02 median: 5–10× too timid |
| **Truck/dolly past foreground props** (drums, cars, crowd heads) with parallax | Reveals: "two more drums start rattling…" | Parallax layers exist, but the foreground layer is rarely used and the speed is tiny |
| **Low-angle wide-lens hero shot** | Authority or threat (captain, boss, stationmaster) | None. Flat puppets read badly from low angles |
| **Top-down or "god's-eye" shot** | Explaining a route or mechanism (track spiral, pea field on the drum) | A map fx only |
| **Object macro** | Peas on leather, a candle flame, a pocket watch, a coffee cup ripple | Hand close-ups (z ≈ 3.3) |
| **Follow cam on fast action** | Car into the wall, train past the lantern | None |
| **Snap zoom / crash zoom** | On a shock line ("puts a blade to his throat") | Shake only |

**Transitions** (strips plus detector):
- **Hard cuts dominate.** About 80 one-frame cuts were found. Most cuts land **on a word boundary inside the sentence**, not at full stops: "…scattered | dry peas."
- **Cut on action / match on motion:**
  - the pea falling out of frame cuts to peas landing;
  - the car leaving frame left cuts to the car entering the wall shot;
  - the swing of the pickaxe cuts to the floor.
  This is why hard cuts feel soft.
- **Whip with real motion blur:** the camera whips with the moving car and the cut is hidden in the blur frames (`DhOMy0yTzSA` 19.2–19.6 s). There are about 12 low-sharpness boundaries. **Our `cut: whip` slides a sharp frame and has no blur.**
- **Dissolve/morph:** occasional double-exposure dissolves, 0.2–0.4 s (`DhOg3K-TXp8` 32.2 s, a turban crowd into soldiers). Often a model-generated morph where shapes flow into the next shot.
- **Mode switch** into the explanation (normal → X-ray/blueprint) works as a transition by itself.
- **Not seen:** light flashes, dips to black, zoom-throughs.

**Motion inside the frame (what makes it "natural"):**
- every character breathes and shifts weight; no frame is frozen;
- secondary motion: hair, capes, sacks, lantern sway, peas, dust, sparks, snow;
- reactions are full-body (jump, recoil, cheer with arms up, collapse), not only face swaps;
- props obey physics: they roll, bounce and settle.

---

## 5. Narration and story

**Voice:**
- One narrator: a male US voice, conversational and brisk, storyteller-on-a-podcast in tone. F0 is about 105–180 Hz and swings widely: it rises on stakes and drops on punchlines.
- Speed is **3.1–4.2 words/s** with almost no pauses (longest gap ≤ 1.0 s).
- **Character quotes are short (3–8 words) and in other voices:** stationmaster F0 ≈ 230–314 Hz, king ≈ 213 Hz, wife ≈ 260–320 Hz. They sit inside the narration ("Are you trying to blow up my train?").

**The story spine is the same every time** (measured on all 12):

| Beat | Where | Example |
|---|---|---|
| **1. Paradox cold open:** an action that looks insane or wrong, told as fact in the first sentence, 0.0 s | 0–3 s | "He sawed cuts into a brand new family car's frame…" / "…slapped 12 little boys right across the face." / "…strapped three explosives to the rail right in front of the night express" |
| **2. "You see," back-fill:** one line of context | 3–6 s | "You see, the siege outside just went dead quiet…" / "You see, back then, trains stopped by hand." |
| **3. The scoffer:** a boss, captain, king or cop laughs at or threatens the hero, giving a visible antagonist and stakes | 6–15 s | "His captain stomps down, laughing, war's over, old man." / "the boss laughed in front of the whole factory" |
| **4. Escalation with physical proof:** a test, a countdown, rising signs ("Turn one, turn two, turn three.", "Three, two, one, bang!") | 15–40 s | Peas twitch, then pop "like corn in a hot pan" |
| **5. Threat at the peak:** a blade to the throat, "you'll go to prison", "you hang at dawn" | ~60% | "Crack my foundation and you hang at dawn." |
| **6. Pivot question:** "Wait, why…?" / "Here's the trick." | 65–70% | "Wait, why are those drums shaking?" |
| **7. Second-person analogy:** "Ever feel / Ever seen / Remember…?" | 70–75% | "Ever feel a heavy truck rattle your coffee cup before you hear it outside?" / "Ever seen runners on a curve?" |
| **8. Mechanism in 2–3 short lines**, often in a new visual mode | 75–90% | "…tight leather acts like a giant eardrum and bounces the peas." |
| **9. Callback twist ending:** the scoffer's own words or action flip on him; then a hard stop | last 5 s | "Briggs was right after all. A welded axle does wreck a car. His own." / The stationmaster "dug the other two out of the snow and strapped them to the rail himself." / "I have no time to waste on fools." |

**Other language habits:**
- **Simile density:** one vivid, homely simile per 10–15 s ("pop like corn in a hot pan", "straight as a needle", "shaking like a paint mixer", "folded like paper").
- **Present tense** for action ("He grabs a pickaxe…"), past tense for back-story.
- **Numbers make it concrete:** "three peas on the fourth drum", "three steps toward the east wall", "14 turns", "200 passengers", "one arm's length".

**Captions on video:**
- 1–3 words per card, synced to the word, white heavy sans with a thin dark outline, centred at ≈ 70% of frame height.
- One creator uses yellow UPPERCASE with white keywords.
- There are no full-line cards and no verse-style cards.
- Big overlaid numbers count a sequence ("3", "4" for the turns), and small labelled gauges appear ("SHAKE").

**Music and SFX:**
- A continuous bed under the narration.
- **The voice sits only ≈ 4–15 dB over the inter-word gaps** (RMS; median ≈ 12). The gaps include SFX and reverb, so the bed is hotter than our 15–16 LU rule.
- SFX are inferred from the picture (we didn't listen), and every physical event has a visible "sound" moment: bang, crash, skid, crack, splash.

**Post captions:**
- Formula: a clickbait title with an em-dash twist ("…—The Ancient Tunnel-Detection Trick! 🏰🥁"), then "• How/Why …" with a second line of emojis.
- Then 5 spam tags, plus sometimes 5 CamelCase pseudo-tags without # (PlotTwist, MindBlown, HistoryFacts).
- No CTA.

---

## 6. Top vs bottom (plays; immature counts, so treat as weak evidence)

**Top 3:** `DhOMy0yTzSA` 107.6K, `DhJpOtEzXTY` 31.6K, `DhOr0D9zkgs` 10.1K.
**Bottom 3:** `DhOU7VuzkBp` 439, `DhJpTDET_I0` 1.9K, `DhL_gWMtcPo` 2.0K.

| | Top 3 | Bottom 3 |
|---|---|---|
| Hook | 3/3 a **human act that looks wrong or dangerous** (sawing a new car, pulling the winning axle, explosives on a track) | 1/3 (donkey bet); the worst is a **pure "how it works" question** with no person, scoffer or stakes (elevator, 439 plays) |
| Scoffer + callback ending | 3/3 | 1/3 |
| Physical danger shown (crash, train, creek) | 3/3 | 0/3 |
| Duration | 38–72 s (mean 57) | 30–60 s (mean 49) |
| Words/s | 3.5 | 3.3 |
| Motion energy (diff median) | 5.6–27.9 | 15–32.8 |

**Reading:**
- Story beats predict reach; motion energy doesn't. The *least* moving reels (`DhJpOtEzXTY`, `DhOr0D9zkgs`, diff about 6) are #2 and #3, and the busiest (the elevator, 32.8) is last.
- **Motion is table stakes; the human paradox, the scoffer and the callback carry the reach.**
- This matches @christthroughai: a conflict in the first line beats a topic.

---

## 7. What Biblyn should adopt

Numbered B1–B12 for this account. Bible characters keep KJV-only speech; the narrator may paraphrase. Techniques only.

1. **B1. Paradox cold open from Scripture.** The first narrator sentence states a strange act as fact at 0.0 s, before any context. The Bible is full of them:
   - "He told 300 men to smash their own lamps at midnight." (Judg 7)
   - "They marched round a city for seven days and never said a word." (Josh 6)
   - "He poured twelve barrels of water on his own sacrifice." (1 Kgs 18)
   - "A general was told to wash in a muddy river seven times." (2 Kgs 5)

   **Test:** `lines[0].s == 0`, the line has ≤ 18 words, and it has no "Today we'll learn" or set-up words.
2. **B2. "You see," back-fill within 6 s**, then a **scoffer with a KJV line** (Goliath 1 Sam 17:43–44, Eliab 17:28, Sanballat Neh 4:2–3, the Rabshakeh 2 Kgs 18:23, Michal 2 Sam 6:20, Naaman 2 Kgs 5:11–12). **Test:** an opposing speaker line before 35% of the runtime.
3. **B3. A callback ending.** The last narrator line turns the scoffer's own words or deed around, then stops within 1.5 s; the verse card follows (our rule). Examples: Haman hanged on his own gallows (Esth 7:10); the scoffing captains burned (2 Kgs 1). **Test:** the final narrator line reuses a noun from the scoffer's line.
4. **B4. A pivot question and a modern analogy at 65–75%.** "Wait, why…?" then "Ever…?" in the second person. This is where a Biblyn reel explains *why it mattered* (the faith point). It replaces a sermonising narrator line. **Test:** a line beginning "Ever", "Remember" or "Have you ever" in the 60–80% window.
5. **B5. Narrator pace 3.2–3.8 words/s with gaps ≤ 0.8 s.** No dead air, except one wordless beat that holds 4–10 s of action under music (from playbook v2). Character quotes are 3–10 words. **Test:** narrator wps measured from the word times; median inter-line gap 0.3–0.8 s.
6. **B6. A camera that never stops.**
   - Every shot gets a move of ≥ ×1.10 zoom or ≥ 120 px of travel at 1080, eased in-out.
   - Push-ins on faces reach ×1.15–1.3 over 2 s; puppet sharpness limits us to z ≤ 3.
   - Target a median frame difference ≥ 5 at 10 fps (we're at 1.3) and < 10% near-still frames.
   - **Test:** add `motion.py` to QA.
7. **B7. Cut on action, mid-sentence.**
   - Cut when something leaves frame or hits, on a word boundary inside the sentence, every 1.5–3 s in action beats and 3–5 s in dialogue.
   - Keep our dissolve rules (same set or same character never dissolves).
   - Prefer a matched hard cut over a 0.25 s dissolve when the motion carries across.
8. **B8. Whip transitions need blur:** 4–6 frames of directional motion blur, with the cut hidden in them. See the engine work in section 8.
9. **B9. A visual mode switch for the "why".** Show the explanation in a different look: a parchment diagram, a top-down map, or a glowing X-ray of the jar and torch (Judg 7). Allowed to be stylised, and resets the viewer's eye at 70%.
10. **B10. Every physical event is seen and heard:** a falling or bouncing object, dust, sparks or a splash, with a matching SFX. At least one particle event per 10 s.
11. **B11. One vivid simile per 15 s in the narration.** Concrete numbers instead of "many" ("three hundred", "seven times", "twelve barrels").
12. **B12. Big kinetic counters for repeated actions** ("Day 1… Day 6… Day 7" at Jericho; "seven times" for Naaman). We have `type`/slam fx; use them as overlays of numbers alone.

## 8. How Biblyn gets this level of motion

### Path A: improve the puppet engine (`tools/svgkit/engine.js`, the native renderer)

**What already exists:**
- breathing (`P.breath`) and seeded idle noise;
- blinks and eye darts;
- slow camera drift;
- parallax layers by depth;
- transitions: whip (a sharp slide), push, flash, dip and dissolve;
- shake, `fx: fire` flicker, leaks, motes and rays.

The gap is **amplitude and physics**, not the absence of features:

| Add | What exactly | Effort | Expected gain |
|---|---|---|---|
| A1. **Camera grammar presets** | `cam: push|truck|orbit-fake|crash|follow` with eased curves. Defaults: push ×1.15/2 s, truck 120–250 px, crash zoom ×1.4 in 0.15 s on shock words. The compile lint fails any shot under ×1.06 / 60 px | 0.5–1 day | Frame diff ×3–4 at no cost; the cheapest, biggest win |
| A2. **Handheld noise layer** | 2-octave Perlin on camera x/y/rot, amplitude 2–6 px, only on tension beats | 0.5 day | "Shot by a person" feel |
| A3. **Real motion blur** | Native renderer: accumulate 4–8 sub-frames on whips, crash zooms and fast moves (or a directional blur by camera velocity). HF: CSS `filter: blur` along the axis | 1–2 days | Whips stop looking like slides |
| A4. **Depth of field / rack focus** | Per-layer Gaussian blur by distance from a `focus` depth, animatable (rack from foreground prop to face) | 1 day | The biggest "3D" cue in their frames |
| A5. **Foreground occluders** | A depth > 1.2 layer (crowd heads, a jar, a doorframe) drifting fast past the lens in parallax | 0.5 day + art | Depth, plus free match-cut wipes |
| A6. **Secondary motion** | Spring-damper on hair, beard, sleeve and robe-hem parts (needs those split in `make_puppet.py`): lag behind head and body moves, settle with overshoot | 3–5 days incl. re-cutting puppets | Removes the stiff "paper doll" look |
| A7. **Weight-shift idle** | Hip sway 1–2°, shoulder rise, head bob 3–5 px on speech stress (from TTS word energy) | 1 day | Talking shots feel alive |
| A8. **Particle system** | Dust on footfalls, sparks, splash, falling grain/pebbles, embers: physics (gravity, bounce, fade) driven by fx cues | 2–3 days | B10 events |
| A9. **Light passes** | Animated light direction and rim, a flicker on firelight faces, god-rays sweeping | 1–2 days | Mood, warm-light payoffs |
| A10. **Match-cut helper** | Align the exit position and velocity of shot N with the entry of N+1 (`match: {from: obj, to: obj}`) | 1 day | B7 |

**What path A can't reach:**
- head turns and 3/4 views (the puppets are flat front or side art);
- full-body acting (jumping, cheering, collapsing naturally);
- perspective camera moves (orbit, low-angle wide lens);
- physical props (crumpling, pouring).

Even the full list (≈ 2–3 weeks) leaves us at "good motion graphics", not "epic".

### Path B: hybrid (AI image-to-video hero shots + our narration, captions, lip sync and verse cards)

**How it works:**
- Start frames come from our own art: render a still from our engine (the puppet in the scene), or use GPT Image 2 image-to-image (6 kie cr) from the puppet's `art.png` plus the scene.
- An image-to-video model animates 5 s with a camera prompt ("slow push-in, low angle, dust drifting, the man raises a lamp").
- Trim to the best 1.5–3 s and cut into the HyperFrames timeline as video layers, with our captions, narration, SFX, Suno score and verse card on top.
- **Use AI clips only for wordless or narrated action:** wides, crowds, objects, physics, reactions. Keep **speaking close-ups on the puppet engine with toon lip sync.** This keeps the KJV lines lip-synced and exact, and in a narrated format characters speak only about 20–40% of the time.

**Prices (quotes only, nothing spent, Dec 22 2026):**

| Provider / model | Price | 5 s clip | Notes |
|---|---|---|---|
| **Higgsfield** Kling 3.0 (`kling3_0`) | `estimate_video_cost`: **10 cr / 5 s** (9:16) | 10 Higgsfield cr | Start + end frame, multi-shot. Balance 5,416 (Ultra plan) |
| Higgsfield Kling 2.6 | 10 cr / 5 s | 10 | |
| Higgsfield Seedance 2.6 Flash, 720p, no audio | 7.5 cr / 5 s | 7.5 | |
| Higgsfield Seedance 2.6 (default `auto`), 720p, no audio | 35 cr / 5 s | 35 | Omni-reference: character images as references, not only a start frame |
| Higgsfield Seedance 2.5, 480p draft | 15 cr / 5 s | 15 | |
| Higgsfield Wan 2.6 | 7.5 cr / 5 s | 7.5 | |
| Higgsfield MiniMax Hailuo, 6 s, 768 | 6 cr | 6 | Cheapest |
| Higgsfield MAGI-2, 1080p | 12.5 cr / 5 s | 12.5 | Native audio (not needed) |
| **kie.ai** Kling 3.0 std 720p, no audio | **15.1 cr/s** (pro 1080p 20.2; +audio 22.7/30.2) | **75.5 kie cr ≈ $0.38** | Start/end frames; multi-shot ≤ 5 shots / 15 s |
| kie.ai Seedance 2.0 Fast | 6.8 cr/s | **34 ≈ $0.17** | |
| kie.ai Seedance 2.0 Mini / 1.0 Pro | 2.4 / 2.8 cr/s | 12 / 14 ≈ $0.06–0.07 | Cheapest test tier |
| kie.ai Seedance 2.6 | 40.5 cr/s | 202 ≈ $1.01 | |
| kie.ai Veo 3.1 Lite | 30 cr per video (720p), 35 (1080p) | ≈ $0.15–0.18 | 4/6/8 s; Fast and Quality not priced on the page |
| kie.ai Wan 3.0 / Hailuo 02 | 8 cr/s / 12 cr per video | 40 / 12 | |

- 1 kie credit ≈ $0.005; kie "from" prices come from kie.ai/pricing and the model pages.
- Higgsfield credits are plan credits, not kie credits.
- Runway was not listed on kie.ai.
- Sync Lipsync 3 (`sync_so`) exists on Higgsfield if an AI clip ever needs a mouth; not priced.

**Character-consistency risks and fixes:**
- **Face and costume drift** (seen on @buzzirat at 2–4 s):
  - start every clip from *our* frame;
  - keep clips ≤ 3 s in the edit;
  - prompt "keep exact flat 2D cel style, same outfit, no 3D, no new characters";
  - generate 2 takes per shot and pick the better one.
- **Style mismatch between AI clips and puppet shots:** the start frame must be an engine render, so palette, outlines and grade match. Grade both through our `mood`. Cut between them on action, never with a dissolve.
- **Jesus and God depiction:** no AI clip of Jesus's face without human review (models drift into caricature). God speaks off-screen (light or rays), as now.
- **Hands, extra fingers, warped text:** no signage in prompts. Verse text stays in our HTML overlays, never in AI pixels.
- **KJV and lip sync:** AI mouths must stay closed or non-speaking (prompt "mouth closed, not talking"). Any KJV line is spoken over a puppet close-up with toon lip sync, or as narration over action. Never put audio-generated speech from the video model in a Bible character's mouth.
- **QA:** our 10 fps movement check around each AI clip (morphs, limb pops), and the same QA loudness and caption rules.

### Recommendation: Path B for hero shots, plus A1–A4 now

- Path A alone can't produce the body acting and perspective the user is pointing at.
- Path B costs cents per shot and keeps everything Biblyn-specific (narrator, KJV lip sync, captions, Suno score, verse card) in our pipeline.
- Do **A1 (camera grammar plus lint), A2 (handheld) and A3/A4 (blur, DOF)** anyway, about 3–4 days, so puppet shots don't look frozen next to AI shots.

### Pilot: one video, "Gideon's 300: smash your own lamps" (Judg 7:15–22)

This reuses the x23 Gideon puppet and voice (Will on ElevenLabs).

- **Script:** buzzirat spine plus playbook v2, ~75 s.
  - **Paradox open:** "He sent 300 men into an enemy camp at midnight… armed with empty jars."
  - **"You see,"** 135,000 Midianites.
  - **Scoffer:** the narrator gives the Midianite dream (Judg 7:13–14), and Gideon's own doubt.
  - **Escalation:** a countdown of the watches.
  - **The shout:** "The sword of the LORD, and of Gideon" (Judg 7:20, KJV, Gideon lip-synced on the puppet).
  - **Pivot:** "Wait, why break the jars?" then "Ever seen a camera flash in a dark room?" The mechanism is shown in parchment-diagram mode.
  - **Callback:** "every man's sword against his fellow" (7:22): the army that scoffed defeats itself.
  - **Verse card:** Zech 4:6 or Judg 7:2.
- **AI hero shots (6):**
  1. a wide of the dark camp with tents, push-in;
  2. 300 men creeping, truck past foreground jars;
  3. a macro of a lamp hidden in a jar;
  4. jars smashing and light bursting (the hero physics shot);
  5. the enemy camp in panic, handheld;
  6. a top-down of the scattered camp at dawn.

  The other ~20 shots stay on the puppet engine with A1–A4 camera moves.
- **Cost:**

  | Item | Credits |
  |---|---|
  | 6 start frames via GPT Image 2 image-to-image | 36 kie |
  | 6 shots × 2 takes on **Higgsfield Kling 3.0** (5 s) | **120 Higgsfield cr** |
  | *or, on kie.ai, Seedance 2.0 Fast* | *408 kie (≈ $2.04)* |
  | *or, on kie.ai, Kling 3.0 std* | *906 kie (≈ $4.53)* |
  | Narrator plus Gideon TTS, ~900 characters | ≈ 10 kie |
  | Suno score | 12 kie |

  **Total ≈ 58 kie + 120 Higgsfield credits**, against our usual 10–25 kie a video. The user approves the quote before any spend.
- **Success test:**
  - QA ALL PASS;
  - median frame difference ≥ 5 and < 10% still frames (`motion.py`);
  - no visible morph at 10 fps;
  - the user compares it side by side with x23-gideon.

---

## 9. What NOT to copy

- **Their look or characters:** the white peg-head characters with drawn faces, their named heroes (Briggs, Cal, the watchman), or the toy-3D house style. Biblyn keeps its own puppets; AI clips start from *our* frames.
- **Their stories or exact lines:** "pop like corn in a hot pan", "Briggs was right after all… His own.", "Here's the trick." Use the *spine* (paradox, scoffer, pivot, analogy, callback) with Bible events and KJV words.
- **Invented history presented as true.** Several of their "facts" are embellished. Biblyn's narrator must stay within the text: the scoffer and the callback come from Scripture, never invented.
- **Reposting or watermark games**, spam hashtags (`#christmas #newyork` on unrelated content), and clickbait post captions with emoji salads. Keep our caption template (CLAUDE.md / FAST §6).
- **Wall-to-wall talk without a breath.** Their 3.6 words/s is fine for the narrator, but keep playbook v2's wordless 4–10 s action beat and the 0.6–1.2 s gaps around KJV character lines.
- **Their mix:** a bed only 4–15 dB under the voice. Ours stays at ≥ 15 LU (QA).
- **Speaking AI mouths** for Bible characters, and AI-rendered scripture text.

## 10. Rules to add (testable, for LESSONS/FAST)

1. **Camera on every shot:** each shot has a camera move of at least ×1.10 zoom or 120 px of travel at 1080, eased. Lint: `story.py build` warns below ×1.06 / 60 px.
2. **Motion floor:** the post has a median 10 fps frame difference ≥ 5 and < 10% near-still frames (`scratchpad/ig_scripts/motion.py` until it's in `tools/`; x25 measured 1.3 and 40%).
3. **Paradox open:** the narrator's first sentence starts at 0.0 s, states a strange act from the passage as fact, and is ≤ 18 words.
4. **Scoffer and callback:** an opposing character speaks (KJV) before 35% of the runtime, and the last narrator line reuses a word from that line.
5. **Pivot plus analogy:** a "Wait/why" line and an "Ever/Remember…?" second-person analogy sit in the 60–80% window.
6. **Narrator pace:** 3.2–3.8 words/s with inter-line gaps ≤ 0.8 s, except around KJV character lines (0.6–1.2 s) and one 4–10 s wordless action beat.
7. **Whips carry blur:** a `cut: whip` renders ≥ 4 frames of directional blur (engine A3); until then, use `push` or a cut on action instead of whip.
8. **AI clips (when used):**
   - the start frame is an engine render or our puppet art;
   - ≤ 3 s in the edit, mouths closed, no text in the pixels;
   - checked at 10 fps for morphs;
   - never dissolve between an AI clip and a puppet shot.
9. **One particle or physics event per 10 s,** with an SFX on it.
