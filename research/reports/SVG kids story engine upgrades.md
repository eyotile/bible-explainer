# SVG kids story engine upgrades: faster renders, richer pictures, a series kids return to

*Research date: 13 December 2026. This report builds on "Kids Bible video landscape", which covered cadence, made-for-kids compliance, narration speed, 9:16-first and monetisation. Those points are not repeated here except where they change an engine decision.*

## Executive summary

- **Render speed: a 5x cut looks reachable without changing tools.** Today a 97-second video takes about 5 minutes. The workable route keeps HyperFrames and does less work per video. Characters move 15 times a second instead of 30 (a normal cartoon technique called "animating on twos"). Three or four frame-capture jobs run side by side. The few costly visual effects (blurs and the "wobbly line" texture) are drawn once and reused instead of redrawn on every frame. Together these should plausibly bring a video down to about 45-75 seconds. That figure is an estimate. Nobody has published a test of this exact setup, so the first job is a one-day benchmark.
- **The biggest beauty gains cost almost nothing to render.** They come from art rules rather than effects: coloured (never grey) shadows, coloured outlines, one rounded shape style for the whole world, a mood palette for each scene (dawn, midday, golden hour, night), a light paper-grain texture drawn once, and soft rim lighting. Prestige preschool shows get their look this way.
- **The biggest animation gain is "life": breathing, blinking, weight shifts, eyes that follow the speaker, and loose robes and hair that lag behind the body.** Add bendy limbs, a few hand and head-angle drawings, and better mouth shapes. All of these are small changes in maths and drawing.
- **Engagement: the best-supported technique is "question, real pause, specific answer".** It works best alongside one recurring guide character, a repeated refrain, and a calm, clear story. Fast cutting matters less than once thought. A pile of random magical effects matters more, so each miracle should be one well-staged moment.
- **At 5 a day, the threat is a channel that "looks template-made".** YouTube judges the whole channel. The engine should make every video visibly different (setting, outcome, format slot, one new setpiece) and keep a short human "authored by" log. Reusing art assets is fine. Reusing the same story shape is not.
- **Assets: draw the Bible-world parts in-house, and use only public-domain (CC0) or MIT/Apache packs for generic animals, icons and fonts.** Avoid share-alike, non-commercial and "no redistribution" packs in the reusable library (see "Do not use").

---

## Prioritised upgrade plan

Effort: **S** = under a day, **M** = 1-3 days, **L** = a week or more. Impact is my judgement from the evidence below. Tags: **Speed**, **Beauty**, **Engagement**, **Scale-safety** (helps avoid the repetitive-content policy and quality slips at 5/day).

| # | Upgrade | Impact | Effort | Tags | Files |
|---|---|---|---|---|---|
| 1 | **Benchmark harness.** Time 20 sample frames with each effect on and off, plus Chrome vs resvg. Everything else is ranked on guesses until this runs. | High (unblocks all speed work) | S | Speed | story.py (new `bench` command) |
| 2 | **Characters on twos.** Sample poses at 15 fps and hold each for 2 frames. Camera, parallax and captions stay at 30 fps. | High (~2x fewer unique frames) | S-M | Speed, Beauty | engine.js (quantise `t` in `poseChar`), story.py (render flags) |
| 3 | **Parallel capture workers (3, plus 1 core for ffmpeg).** Mux audio once at the end. | High (~2-3x) | S | Speed | story.py (HyperFrames worker setting), compile.py (single audio mux) |
| 4 | **Bake the blur filters.** Background hills, smear and DOF layers use live `feGaussianBlur` on groups that move every frame. Pre-render them to PNG `<image>`s, or use cross-faded pre-blurred copies. | High | M | Speed | scenes.py (`-blur`, `-blur2` groups), compile.py (`#smear` filter) |
| 5 | **Line boil: precompute 3-4 variants, apply on small elements only, cycle on twos.** Today the turbulence seed is re-stepped 12x/sec on whole art groups. | Med-high | S-M | Speed, Beauty | compile.py (`#boil` def), engine.js (`boil-turb` seed) |
| 6 | **Colour script + palette tokens.** Coloured shadows and lines, a mood per scene (dawn/midday/golden/night/lamp), a far-plane fade toward the sky colour. | Very high | M | Beauty, Scale-safety (visible variety) | scenes.py, chars.py, compile.py (scene `mood:` key) |
| 7 | **Idle-life system.** Seeded noise for breathing, blink timing (2-6 s, random double blinks), weight shift, micro tilts, eye darts, and look-at-speaker. Replaces today's fixed 3.4 s blink and sine sway. | Very high | M | Beauty, Engagement | engine.js (`poseChar` life block) |
| 8 | **Follow-through springs** on robes, sleeves, hair, beards, tails and hands. Children lag their parents by a damped spring. | High | M | Beauty | engine.js, chars.py (split robe hem/sleeve groups) |
| 9 | **Cel shadow + rim light shapes** per body part, clipped to the part. Uses no filter. | High | M | Beauty | chars.py, props.py |
| 10 | **Baked grain/paper overlay** (one PNG per video, 4-8% multiply) plus vignette. | Med-high | S | Beauty | compile.py (overlay layer) |
| 11 | **"Ask & answer" beat.** Story-YAML action: the guide asks, holds a 2-3 s pause (with a visual cue), then the narrator gives a specific modelled answer. | High | S-M | Engagement | compile.py (new cue type), engine.js (pause cue FX) |
| 12 | **Recurring guide/mascot character + series stings.** One locked design and voice. Five series slots, each with its own opening sting and colour accent. | High | M | Engagement, Scale-safety | chars.py (mascot), compile.py (series template), synth.py (stings) |
| 13 | **Variation guard + authoring log.** At build time, check recent episodes for repeated setting, outcome, title pattern and format slot. Write a per-episode human log (scripture, angle, edits). | High (channel-level risk) | M | Scale-safety | story.py (`build` pre-check), compile.py (log export) |
| 14 | **Automated QA pass.** Deterministic checks (asset ids, safe-frame, text fit, black/frozen frames, loudness, KJV verbatim), then a VLM check on 2-3 keyframes per shot. | High | M | Scale-safety | story.py (`qa` command), compile.py |
| 15 | **Mouth set 6 to 9 shapes + lip rules.** Hold vowels, snap consonants, close on M/B/P, lead the audio by 1-2 frames, apply on twos. | Medium | M | Beauty | chars.py (mouths), compile.py (Rhubarb cue mapping), engine.js |
| 16 | **Bendy (rubber-hose) limbs** drawn as one curved stroke from two bone angles, replacing rigid segments at elbows and knees. | Medium-high | M-L | Beauty | chars.py, engine.js |
| 17 | **Pose-swap drawings.** 3-5 hands, 3 head angles, and a head turn that slides features across the head. | Medium-high | L | Beauty | chars.py, engine.js |
| 18 | **FX library.** Rain, fire, water bands, sparkles, dust and "glory" rays, using transforms and opacity only, with pooled objects. | Medium | M | Beauty, Scale-safety | engine.js (`FX`), scenes.py |
| 19 | **Background plate split.** Render static scene layers once, capture characters on transparent, composite in ffmpeg. | Medium (uncertain) | L | Speed | story.py, compile.py |
| 20 | **Native resvg renderer** (Plan C). Only if the benchmark shows a big win. | Unknown | L | Speed | new renderer; engine.js logic ported |

**Suggested order:** 1 → 2, 3, 4, 5 (speed week) → 6, 7, 10, 11 (look-and-feel week) → 12, 13, 14 (series and safety) → the rest.

---

## 1. Render speed

**Baseline:** 1080x1920 at 30 fps, about 100 ms/frame. A 97 s story is 2,910 frames, about 291 s of capture. Under 60 s needs about 20 ms per output frame.

### Findings (evidence)
- About 100 ms/frame is normal for headless Chrome at 1080p on a CPU. Measured runs: 100-118 ms/frame on Windows ([HyperFrames issue #8888](https://github.com/heygen-com/hyperframes/issues/8888)), and about 86 ms/frame on a 4-core Linux box ([computingforgeeks](https://computingforgeeks.com/install-hyperframes-linux/)). No source shows a flag that drops one Chrome worker well below this.
- HyperFrames already supports parallel chunking (N Chrome processes, then ffmpeg concat). Each `beginFrame` returns `hasDamage`, so unchanged frames can be detected ([HeyGen research](https://www.heygen.com/research/html-to-video)). How much `hasDamage` skipping saves on cartoons is unmeasured.
- Too many workers slow things down. Remotion's default is about half the threads, and it recommends benchmarking ([Remotion performance](https://www.remotion.dev/docs/performance)).
- Layer caching cut one browser renderer from 518-1,024 ms to 87-165 ms per frame ([dev.to case study](https://dev.to/ilovevideoeditor/how-we-cut-our-browser-video-renderers-frame-time-by-80-3db1)).
- Blur, drop-shadow, gradients and filters are software-rendered without a GPU, with a "significant slowdown" ([Remotion GPU docs](https://www.remotion.dev/docs/gpu)). Chrome's own advice is to pre-render a few blur strengths and cross-fade them rather than animate the radius ([Chrome: animated blur](https://developer.chrome.com/blog/animated-blur/)).
- Animating on twos halves the unique drawings, and anime often uses threes ([iD Tech](https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean); [Wikipedia: Limited animation](https://www.wikipedia.org/wiki/Limited_animation)).
- Encoding is not the bottleneck. x264 veryfast takes about 9 s for a 1080p test clip on a desktop CPU ([x264-benchmark](https://github.com/cmoore1776/x264-benchmark)).
- Native rasterisers (resvg) are much faster on small SVGs. Example: the W3C suite took about 42 s in resvg vs about 13 min in librsvg ([Inkscape issue via Phabricator](https://phabricator.wikimedia.org/T40010)). But resvg has no animation, no JS and no HTML text layout ([resvg README](https://github.com/linebender/resvg)). **No full 1080x1920 cartoon-frame benchmark exists.** The resvg-js speed table is a vendor README ([resvg-js](https://github.com/thx/resvg-js)).
- Cloud fan-out: Remotion Lambda renders 1 min of 1080p in about 16-19 s for about $0.02 ([Remotion cost example](https://www.remotion.dev/docs/lambda/cost-example)). That is a vendor figure, and it requires a React rewrite plus Remotion's company licence above 3 staff.

### What it means for svgkit (inference)
| Step | Unique frames | Capture (estimate) |
|---|---|---|
| Today | 2,910 | ~291 s |
| Characters on twos | 1,455 | ~145 s |
| + 3 workers | 1,455 | ~50-75 s |
| + bake blurs and boil | 1,455 | under 60 s plausible |

- **Specific svgkit hot spots** (from reading the code): scenes.py wraps large background shapes in live `feGaussianBlur` groups that move with parallax each frame. compile.py's `#boil` filter (feTurbulence + displacement) is re-seeded 12x/sec on whole art groups in engine.js. The `#smear` blur is toggled on arms. All three are prime candidates for baking.
- Keep the camera, parallax and captions at 30 fps so pans don't strobe. Lip sync on twos is normal practice.
- Render picture silent on a frame grid. Mix narration, music and SFX once, then mux with `-c:v copy`. Concatenate chunks *before* adding audio to avoid gaps at chunk joins.
- Determinism stays a dependency risk. HyperFrames' BeginFrame path relies on the experimental `HeadlessExperimental` CDP domain and chrome-headless-shell ([puppeteer-capture](https://github.com/alexey-pelykh/puppeteer-capture); [CDP docs](https://chromedevtools.github.io/devtools-protocol/tot/HeadlessExperimental/)). Pin the Chrome version.
- **5/day load:** at about 1 min each after the upgrades, render time stops being a constraint. Even today's 5 min x 5 is under half an hour.

---

## 2. Visual craft (the look)

### Findings (evidence)
- The prestige preschool look is built from rules, not effects: "Do not use black lineart", "Avoid neutral shadow tones", "Always err towards more colourful choices with lighting". It uses "big, friendly, rounded rectangles" shared by characters and world, "chunky, doll house proportions" props, and flat front-on staging with a wide ground plane ([Drummond, Creating Bluey ch.2](https://goodsniff.substack.com/p/creating-bluey-tales-from-the-art-891)). These are described here as techniques only. Do not copy that show's designs.
- Ages 2-5 prefer bold, high-contrast colour. From about 5, children tolerate richer palettes and textures. Keep backgrounds clean so children know where to look, and make the key element pop through colour, outline or spotlight ([UXmatters](https://www.uxmatters.com/mt/archives/2011/10/effective-use-of-color-and-graphics-in-applications-for-children-part-i-toddlers-and-preschoolers.php)).
- The PBS KIDS style guide requires on-screen colour pairs to pass contrast checks, but its thresholds were not retrievable ([PBS KIDS style guide](https://pbs-kids-brand.pbskids.org/downloads/pbs-kids-style-guide.pdf)).
- feTurbulence is "not the fastest filter", and its cost grows with octaves and area ([Mozilla 422371](https://bugzilla.mozilla.org/show_bug.cgi?id=422371)). Grain SVGs are tiny files "but they can require a lot from the CPU" ([fffuel](https://fffuel.co/gggrain/)). Recipe for grainy gradients: [CSS-Tricks](https://css-tricks.com/?p=335760); [Frontend Masters](https://frontendmasters.com/blog/grainy-gradients/).
- Line-boil parameters that look good: baseFrequency 0.03, numOctaves 2, scale 20, updated about 10x/sec. Small changes tip it into "extreme and annoying wobble" ([Visini](https://hn.jakechampion.name/reader/https://camillovisini.com/coding/simulating-hand-drawn-motion-with-svg-filters)). Cycling 4-5 fixed filters gives the same effect ([Codrops](https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/)).

### Recommendations (inference, ranked by gain per render cost)
1. **Palette tokens and mood colour scripts** (cost ~0). Shadows shift toward cool hues and get *more* saturated. Lines are a darker shade of the fill colour. Moods for dawn, midday, golden/"glory", night (navy multiply plus glowing lamps) and lamp-lit interior. Store art in neutral local colours and remap per scene.
2. **One-tone cel shadow plus one highlight**, clipped to each body part (cost ~0).
3. **4-6 parallax planes with atmospheric fade.** Far planes blend toward the sky colour and lose saturation and line contrast. svgkit already has parallax, so this adds the colour fade.
4. **Rim light** from a duplicated silhouette, offset 2-4 px and clipped. No filter.
5. **Contact shadows**: a radial-gradient ellipse under the feet.
6. **Baked grain/paper overlay** at 4-8%, optionally nudged every 2-3 frames.
7. **Glory light** for miracle beats: gradient ray triangles plus a radial glow with `screen` blend. engine.js already has `rays`, so restyle it.
8. Avoid live lighting filters and live blur depth of field. Bake them if wanted at all.

**Kids-specific guardrails (inference):** the character silhouette should be the highest-contrast thing on screen. Aim for at least 3:1 luminance contrast against the background (borrowed from WCAG, not a kids' standard). No more than 3 flashes per second, and no full-screen red flicker.

---

## 3. Character animation

### Findings (evidence)
- Cut-out stiffness is fixed by offset timing (overlap), IK on hands and feet, and swapping drawings for hard parts: "cel animation can be used selectively for… hands, feet, changing facial expressions" ([Godot cutout docs](https://docs.godotengine.org/en/latest/tutorials/animation/cutout_animation.html)).
- Simple bone binds "can leave deformations looking weird". Pose-specific drawings beat bending one drawing ([Lesterbanks on Moho smart bones](https://lesterbanks.com/?p=42399); [Lost Marble forum](https://lostmarble.com/forum/viewtopic.php?p=217898)).
- Lip sync: the classic set is about 9 mouths. "Hold vowels, snap consonants, return to rest between phrases" ([Frameo mouth chart](https://frameo.ai/en/learn/animation-mouth-chart), a commercial guide). Real-time systems use 15 visemes ([Meta OVRLipSync](https://developers.meta.com/horizon/documentation/unity/audio-ovrlipsync-viseme-reference/)). Rhubarb outputs 9 shapes as cues, not drawings ([Rhubarb mirror](https://github.com/wzpan/rhubarb-lip-sync); the licence is listed as MIT on mirrors but unverified).
- For word timing, Montreal Forced Aligner beat WhisperX and MMS on word-boundary accuracy ([arXiv 2406.19363](https://arxiv.org/html/2406.19363v1)). Useful if caption or lip timing drifts.

### Recommendations (inference: standard animation craft applied to svgkit's rig)
- **Idle life (biggest anti-stiffness tool).** Breathing (chest scaleY 1.00 to 1.02 every 3-4 s), blinks at 2-6 s random intervals and at the start of head turns, hip weight shift of ±2-4 px, micro tilts of ±2-3°, eye darts every 1-3 s, and look-at-speaker. Use **seeded smooth noise, one seed per character**, so crowds never move in sync. Today engine.js uses a fixed 3.4 s blink and pure sines.
- **Follow-through.** Drive robes, sleeves, beards, hair and hands with a damped spring toward their target angle (k ≈ 0.1-0.25, damping ≈ 0.7-0.85), or delay child keys by 2-4 frames per level.
- **Arcs.** Move hands and head along arcs around the shoulder or hip, not in straight lines.
- **Squash and stretch** that preserves volume (sx·sy ≈ 1) on landings and bounces. Skew on fast horizontal moves. svgkit already has anticipation, overshoot and smears.
- **Bendy limbs.** One thick, round-capped curve per limb whose bend comes from the two bone angles. This removes "paper-doll" elbows and knees.
- **Pose swaps.** 3-5 hands (open, fist, point, wave, hold) and 3 head angles. Hide each swap inside a fast move or a blink.
- **Faces.** Expression mostly comes from the brows and eyelid line. Use big eye whites and 1-2 highlight dots that don't rotate with the pupil. Add a head accent and brow raise on stressed words.
- **Appeal.** 2-3 heads tall, low-set big eyes, one signature shape and hue family per main character, and rounded corners even on villains.
- **Do not let the LLM draw new characters per video.** LLM-drawn SVG characters have inconsistent proportions and floating limbs because they are drawn "blind" ([Simon Willison pelican test](https://simonwillison.net/2024/oct/25/pelicans-on-a-bicycle/); [HN](https://news.ycombinator.com/item?id=50791502); [SVGenius](https://arxiv.org/abs/2506.03139v1)). Keep the human-approved rigged cast in chars.py. The agent only poses it.

---

## 4. Asset library and licences

### Findings (evidence)
- **Clean for monetised video, no credit needed:**
  - Open Peeps, CC0 and modular ([openpeeps.com](https://www.openpeeps.com/))
  - Humaaans, CC0 ([humaaans.com](https://www.humaaans.com/))
  - Kenney, CC0 ([kenney.nl/support](https://kenney.nl/support))
  - CC0 DiceBear styles such as Lorelei, Notionists, Bears, Cats, Dogs and Jonna Kids ([DiceBear licences](https://www.dicebear.com/licenses/))
  - Fluent Emoji Flat, MIT ([npm](https://www.npmjs.com/package/@iconify-json/fluent-emoji-flat))
  - Noto Emoji, Apache-2.0 ([npm](https://www.npmjs.com/package/@iconify-json/noto))
  - Tabler (MIT) and Lucide (ISC) icons ([Tabler](https://www.npmjs.com/package/@tabler/icons); [Lucide](https://www.npmjs.com/package/lucide))
- **Allowed with credit:** Twemoji graphics, CC-BY 4.0 ([LICENSE-GRAPHICS](https://raw.githubusercontent.com/jdecked/twemoji/main/LICENSE-GRAPHICS)); game-icons.net, CC-BY 3.0 ([npm](https://www.npmjs.com/package/@iconify-json/game-icons)); CC-BY DiceBear styles.
- **Lottie effects:** LottieFiles' free files allow commercial use with no attribution, but redistributed or modified files must carry the same terms ([LottieFiles licence](https://lottiefiles.com/page/license)). Renderers: lottie-web (MIT, slowing) ([npm](https://www.npmjs.com/package/lottie-web)) and ThorVG/dotLottie (MIT, very active) ([ThorVG](https://raw.githubusercontent.com/thorvg/thorvg/main/README.md)).
- **Tweening helpers:** flubber, MIT, for mouth and blink morphs (stale but stable) ([npm](https://www.npmjs.com/package/flubber)); anime.js v5, MIT ([npm](https://www.npmjs.com/package/animejs)). Note that **GSAP, which svgkit uses, is under GSAP's own "no charge" licence, not MIT** ([npm gsap](https://www.npmjs.com/package/gsap)). It is fine for this use, but it is not open source.
- **Fonts (all OFL or Apache):** Fredoka and Baloo 2 for titles. Andika (designed for beginning readers) and Atkinson Hyperlegible for captions ([Fontsource Andika](https://www.npmjs.com/package/@fontsource/andika); [Fredoka](https://www.npmjs.com/package/@fontsource/fredoka)).
- **No open-licence vector pack of ancient Near East props or scenery was found.** The main Bible illustration set (Sweet Publishing) is raster and CC BY-SA, which is share-alike ([Orature readme](https://content.bibletranslationtools.org/WA_Training/Orature_Illustrations/src/branch/master/sweet_publishing/readme.md)).
- **No maintained open "kids cartoon from code" engine exists.** Scriptimate (MIT) is worth mining for ideas ([npm](https://www.npmjs.com/package/scriptimate)). Meta AnimatedDrawings (MIT) auto-rigs child drawings, but it is archived and outputs raster ([README](https://raw.githubusercontent.com/facebookresearch/AnimatedDrawings/main/README.md)).

### Recommendations (inference)
- Keep chars.py, scenes.py and props.py as the **house art**, original and in one palette. Draw the Bible-world kit in-house: tents, clay jars, sandals, camels, palms, robes, headwear, walls, boats and city gates.
- Use CC0 and MIT packs only for generic animals, plants and icons, recoloured to the palette tokens. Keep a `LICENSES.md` per imported asset folder.
- Lottie clips (sparkles, rain) are optional overlays. Recolour them, and prefer engine-native FX so the look stays consistent.
- Grow the library offline. Neural SVG and Lottie models (OmniSVG, OmniLottie, AnimTOON) need CUDA GPUs and have unclear weight licences ([OmniSVG](https://huggingface.co/OmniSVG/OmniSVG1.1_4B); [arXiv OmniLottie](https://arxiv.org/abs/2603.02138); [AnimTOON](https://github.com/srk0102/animtoon)), so they are not a per-video step under the CPU-only rule. Claude drawing props from a reference, then a human approving each once, fits the constraints.
- **Token-efficient authoring.** The story YAML is already the right idea. AnimTOON's terse keyframe syntax (`rot 0->-67 0.04->46`) uses about 98% fewer tokens than raw Lottie JSON (self-reported) ([AnimTOON](https://github.com/srk0102/animtoon)). It is a good model for adding custom motion lines to the YAML.

---

## 5. Engagement and series format

### Findings (evidence)
- **Contingent questions help.** Comprehension scores were 63% when the character responded contingently, 61% for pause-plus-generic-praise, and 56% for plain broadcast. Pseudo-interaction "may discourage children from answering" ([U-Michigan Marsal](https://marsal.umich.edu/magazine/could-ai-help-children-get-more-out-educational-television-programs); [NSF PAR](https://par.nsf.gov/servlets/purl/10346101)).
- **Recurring trusted characters help learning.** Children aged 3-6 who were more attached to a character learned maths faster and more accurately ([Georgetown](https://college.georgetown.edu/news-story/study-finds-childrens-math-learning-improves-by-interacting-with-intelligent-characters/); [Springer, 2024](https://link.springer.com/chapter/10.1007/978-3-031-69362-5_33)).
- **Repetition and songs.** Repetition is core to *Blue's Clues* (older research) ([APS Observer](https://www.psychologicalscience.org/observer/watch-and-learn)). Sung words are mostly but not always better retained, especially after a delay, and samples are small ([Princeton](https://collaborate.princeton.edu/en/publications/child-word-learning-in-song-and-speech/)).
- **Pace vs fantasy.** In 218 children aged 4-7, scene-change rate had no significant effect on executive function. High-fantasy content impaired it at ages 4-6 ([PMC8392582](https://pmc.ncbi.nlm.nih.gov/articles/PMC8392582)). The 2024 review agrees that the pacing evidence is "inconsistent" ([PMC11044375](https://pmc.ncbi.nlm.nih.gov/articles/PMC11044375)).
- **YouTube's made-for-kids Shorts guide** [platform guidance]: a welcoming opening with context, no "hyper" visuals or rapid cuts, repeat key information, an outro breath, standalone stories, visuals that work without audio, minimal text for non-readers, and consistent characters across Shorts ([YouTube Shorts PDF](https://services.google.com/fh/files/helpcenter/best_practices_for_made_for_kids_youtube_shorts.pdf)).
- **Hook advice:** "sound effect + a close-up of the… face" in the first 1-2 s. This is a **vendor/agency claim** ([AIR](https://air.io/en/youtube-hacks/how-to-make-viral-shorts-for-youtube-kids); [vidIQ](https://vidiq.com/blog/post/viral-video-hooks-youtube-shorts/)).
- **Captions:** Year 1 children (ages 5-6) ignored about 59% of subtitles. Captions did not teach reading ([Royal Holloway / Psychological Science 2025](https://www.psychologicalscience.org/journals/psychological-science/09567976251325789/)). They still help muted parents and readers aged 7+.
- **Curriculum skeleton:** one Big Picture Question, a "Christ Connection", head-heart-hands ([Lifeway](https://kidsministry.lifeway.com/2025/07/07/6-hallmarks-that-shape-the-gospel-project-for-kids/)).

### What to build into svgkit (inference)
- **Episode skeleton as a compile.py template.** A guide close-up, a signature sound and a one-line question (0-3 s). Then three beats with one **refrain** the child can repeat. Then one **ask-pause-answer** with a specific answer ("Did you say a SLING? Yes!"), never generic praise. Then a one-sentence takeaway, the KJV verse card, and a 2-3 s outro breath.
- **Guide/mascot**: a locked design in chars.py with a fixed voice and a fixed opening and closing.
- **Five series slots** (this suits 5/day): *Story Time*, *Brave/Kind in the Bible*, *Memory Verse Song*, *Who Am I? quiz*, *Big Question*. Each gets its own sting (synth.py), colour accent and title card.
- **Miracles as one staged moment** (glory light, a hush in the music), not constant sparkle. This follows the fantasy-density finding, though as a weak inference because the studies did not test religious stories.
- **Shot rate** at or below about 10-15 changes per minute for under-7s. Slow push-ins for emotion. Whip pans only for comic beats.
- **Captions** of 1-3 words, large Andika or Atkinson type, kept in the centre safe band. svgkit's kinetic caption already highlights words.

---

## 6. Avoiding YouTube "repetitive content" at 5/day

### Findings (evidence)
- YPP disallows content from "a template with little to no variation across videos", "narrated stories with only superficial differences" and "slideshows that all have the same narration". It is judged at the **channel** level ([YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en)).
- The July 2026 clarification names "characters put in the same situation over and over again with the same outcome". AI characters are allowed with a "transformative take and original perspective" ([Tubefilter](https://www.tubefilter.com/2026-07-13/youtube-inauthentic-content-monetization-policy-update/); [TechCrunch](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)).
- The kids' quality principles call "jumbled" content "often the result of mass production or autogeneration" ([YouTube Help 10774223](https://support.google.com/youtube/answer/10774223?hl=en)).
- Moonbug (CoComelon) reportedly allows AI for generic textures but requires prompt logs and a documented human transformation. This is a press report of internal guidance ([404 Media](https://404media.co/cocomelons-studio-tells-its-artists-to-start-experimenting-with-ai)).
- **No public threshold exists for upload frequency.** The earlier report found views per post stay flat as frequency rises, and recommended starting at 1/day.

### Engine-level defences (inference)
- **Reuse assets, never story shapes.** Shared rigs and backgrounds are normal. The same beats, outcome, narration pattern or title template are the risk.
- **Variation guard in story.py build.** Keep a manifest of the last ~30 episodes (setting, mood, series slot, outcome type, title pattern, setpiece). Warn when a new story repeats too many of them. Require **one bespoke setpiece or prop per episode**.
- **Per-episode authoring log** (compile.py export): scripture passage, theological check, the chosen angle or lesson, and the human edits. This mirrors Moonbug's practice and supports a "transformative input" case.
- **Procedural variety that is visible:** mood palettes, weather, time of day, camera language and cast wardrobe variants all change the screen without new drawing work.

---

## 7. QA loop

### Findings (evidence)
- Code2Video's Planner, Coder and Critic loop (a VLM critic looks at rendered frames) reports a 40% improvement over direct code generation ([arXiv 2510.01174](https://arxiv.org/abs/2510.01174)).
- SVGEval scores renders with a VLM rubric (pass/fail plus a 1-5 scale) and notes that raster metrics miss layout defects ([arXiv 2608.01977](https://arxiv.org/pdf/2608.01977)).
- **There is no data on how often VLM critics catch real cartoon defects, or how often they raise false alarms.**

### Proposed `story.py qa` (inference)
1. **Free deterministic checks:**
   - every referenced id exists
   - nothing important sits outside the 9:16 safe band
   - caption and verse text fits
   - the KJV verse is verbatim (already done)
   - no black or frozen frames (ffmpeg)
   - narration ends inside its shot
   - loudness target met
   - voice sits well above music
   - fewer than 3 flashes per second
   - shot count per minute under the cap
2. **Contact sheet + VLM pass** on 2-3 keyframes per shot, with a rubric: characters complete and not overlapping, right expression, readable text, nothing frightening for a 4-year-old, and the story beat is clear without audio. story.py already has `sheet`.
3. **Human review only of flagged items** plus a 10-second skim of the contact sheet, logged in the authoring log.

---

## Do not use

| Item | Why |
|---|---|
| **Spine runtimes** | Each user needs a paid Spine Editor licence ([Spine Runtimes License](https://esotericsoftware.com/spine-runtimes-license)) |
| **Remotion** (as a switch target) | Free only up to 3 employees in a for-profit company. It also means a React rewrite ([LICENSE.md](https://raw.githubusercontent.com/remotion-dev/remotion/main/LICENSE.md)) |
| **python-lottie** | AGPL-3.0, copyleft risk ([PyPI](https://pypi.org/project/lottie/)) |
| **OpenMoji, Sweet Publishing** (in the reusable rig library) | CC-BY-SA share-alike can spread to derived rigs ([npm openmoji](https://www.npmjs.com/package/openmoji)) |
| **Most FreeBibleImages sets** | Non-commercial; LUMO images banned in video ([reuse terms](https://www.freebibleimages.org/help/reuse/)) |
| **unDraw, Blush, Multiavatar** (in any asset repo) | No redistribution or repackaging; unDraw also bans AI training ([unDraw](https://undraw.co/license); [Blush](https://blush.design/license); [Multiavatar](https://raw.githubusercontent.com/multiavatar/Multiavatar/main/LICENSE)) |
| **Stable Audio Open 1.0** (for music) | Released under a non-commercial research licence ([TechCrunch](https://techcrunch.com/2024/06/05/stability-ai-releases-a-sound-generator/)) |
| **Neural SVG/Lottie models per video** (OmniSVG, StarVector, OmniLottie, Chat2SVG) | GPU-only. About 12% of OmniLottie output is invalid. Weight licences are unclear, and OmniSVG's dataset is NC ([HF OmniSVG](https://huggingface.co/OmniSVG/OmniSVG1.1_4B); [AnimTOON comparison](https://github.com/srk0102/animtoon)) |
| **Meta AnimatedDrawings, DragonBones, Motion Canvas** | Archived or stale ([AnimatedDrawings](https://raw.githubusercontent.com/facebookresearch/AnimatedDrawings/main/README.md); [dragonbones.js](https://www.npmjs.com/package/dragonbones.js); [Motion Canvas](https://www.npmjs.com/package/@motion-canvas/core)) |
| **Live animated blur / full-frame feTurbulence** | The biggest per-frame CPU cost. Bake it instead |
| **"Pause + generic praise"** interactivity | Research shows little gain and possible harm |
| **Piper TTS** (if the pipeline is ever redistributed) | The maintained fork is GPL-3.0 ([piper1-gpl](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/README.md)). This is moot while voice stays on ElevenLabs |

---

## Open questions and gaps

- **The resvg vs Chrome benchmark on svgkit's own frames.** No public 1080x1920 cartoon benchmark exists. This decides whether Plan C (native renderer) is worth a rewrite.
- **Per-filter cost in headless Chrome** (feTurbulence, displacement, blur), and whether Chrome caches filter output on groups that only transform. Nothing was found, so measure it.
- **Savings from `hasDamage` frame-skipping** on cartoon content are unmeasured.
- **How reliable VLM critics are** on cartoon frames (catch rate and false positives) is unknown.
- **No vector pack of ancient Near East props** under a CC0 or MIT licence was found. Openclipart and Wikimedia Commons SVG were not checked.
- **No research on kids' short-form specifics**: cliffhangers, humour types, word-highlight caption styles for ages 4-10, or which Bible format (song vs quiz vs story) performs best.
- **Licences still unverified:** Rhubarb (listed as MIT on mirrors), HyperFrames (reported as Apache-2.0), Fluent Emoji (MIT per Iconify metadata only), and Sweet Publishing (CC BY-SA per mirrors only).
- **Hebrew or Arabic glyph coverage** of the recommended caption fonts, for name overlays, was not checked.
