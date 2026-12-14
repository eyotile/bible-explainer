# Visual craft playbook: beautiful, engaging flat 2D SVG cartoon animation for ages 4-10 (headless-Chrome-renderable)

Scope note: research used about 17 web calls. Sourced facts carry inline links. Engineering and craft recommendations that come from general practitioner knowledge, not from a fetched source, are kept in the **Inferences** subsections and marked as such. No existing characters or brands are copied; studio styles are described only as techniques.

---

## Q1. Which techniques give the biggest jump in perceived quality for the least rendering cost?

### Takeaway
The cheapest big wins are design decisions, not filters: a disciplined colour script with *coloured* (never grey) shadows, coloured (non-black) line art, one consistent rounded shape language, flat layered parallax backgrounds, and motion craft (easing, overlap, holds). SVG filters (feTurbulence, feDisplacementMap, blur, lighting) add a lot of texture and "hand-made" feel, but they are CPU-heavy per pixel. Bake them once (static texture overlay, pre-blurred layers) instead of recomputing them every frame. Animate transforms and opacity, and avoid animated filter parameters.

### Cited Findings
- **Filter cost scales with octaves and area.** feTurbulence "is not the fastest filter" and gets slower as `numOctaves` increases (default 1) — [Mozilla Bug 422371](https://bugzilla.mozilla.org/show_bug.cgi?id=422371). The noise algorithm's computational cost in SVG 1.1 is "fairly high" — [W3C www-svg 2012](https://lists.w3.org/Archives/Public/www-svg/2012Sep/0003.html).
- Firefox implements turbulence in software, which drives CPU/GPU-process spikes. The same SVG used a small fraction of the CPU in Chrome, so Chrome is the best case — [Mozilla Bug 1845890](https://bugzilla.mozilla.org/show_bug.cgi?id=1845890). WebKit grain made with feTurbulence was slow while scrolling, and removing it fixed the problem — [WebKit Bug 287982](https://bugs.webkit.org/show_bug.cgi?id=287982).
- Noise-based grain SVG files are tiny on disk "but they can require a lot from the CPU to render because of the way SVG filters work" — [fffuel gggrain](https://fffuel.co/gggrain/).
- Grainy-gradient recipe: a CSS/SVG gradient layered with an feTurbulence noise layer. CSS filter raises the noise's contrast and brightness, and mix-blend-mode merges the two. Noise coarseness is tuned through `baseFrequency` — [CSS-Tricks (grainy gradients)](https://css-tricks.com/?p=335760); [Frontend Masters / Ana Tudor: Grainy Gradients](https://frontendmasters.com/blog/grainy-gradients/) (separate gradient and noise layers, then blended).
- SVG filters "can hurt the performance of your site drastically". Keep the filtered region as small as practical, and take care with blurs and blend operations. Compound filters with many primitives drop frame rates. Filter `url()` values do not interpolate, so animate attributes with SMIL/JS. Displaced antialiased edges can look jagged; the fix is a slight blur plus feConvolveMatrix — [Smashing: Deep dive into SVG displacement filtering (Dirk Weber, 2021)](https://www.smashingmagazine.com/2021/09/deep-dive-wonderful-world-svg-displacement-filtering/).
- **Blur:** animating a blur radius is inefficient because cost grows with image size and radius. Chrome's recommended pattern is to pre-render several copies at fixed blur radii (1, 2, 4, 8 px), promote them with `will-change: transform`, and cross-fade their opacity, which needs no repaint. Use sparingly — [Chrome Developers: Animated blur](https://developer.chrome.com/blog/animated-blur.md.txt).
- Chromium 89+ hardware-accelerates SVG animations (transform/opacity) by default, avoiding repaint for those animations — [Chrome Developers: Hardware-accelerated animations](https://developer.chrome.com/blog/hardware-accelerated-animations).
- A Bluey-style "premium simple" look comes mostly from rules, not rendering effects. The style notes give these rules: "Do not use black lineart" (colour lines to the local object and light), "Avoid neutral shadow tones", "Always err towards more colourful choices with lighting", and when unsure, shift light or shadow warmer or cooler than the object — [Catriona Drummond, Creating Bluey ch.2](https://goodsniff.substack.com/p/creating-bluey-tales-from-the-art-891).

### Inferences (practitioner knowledge, not from a fetched source; verify by profiling)
Ranked by quality gain per cost for headless-Chrome frame rendering (frame-by-frame screenshot or capture, so real-time fps matters less than ms/frame):

| # | Technique | Visual gain | Cost per frame | How |
|---|---|---|---|---|
| 1 | Colour script + coloured shadows/lines (no black, no grey) | Very high | ~0 | Palette tokens per scene mood; shadow = hue-shifted toward cool (blue/violet), lower value, *higher* saturation than the base; line = darker same-hue of the fill. |
| 2 | Flat "cel" shadow shapes (1 tone) + 1 highlight shape | High | ~0 | Extra `<path>` clipped to the body part with `clip-path` (the same clip as the part); `mix-blend-mode:multiply` optional. |
| 3 | Easing + overlap + holds (see Q3) | Very high | ~0 | Pure JS maths on transforms. |
| 4 | Layered parallax (4-6 depth planes) + atmospheric perspective | High | Low | Each plane is a `<g>` translated at speed ∝ 1/depth. Far planes are lerped toward the sky colour (lower contrast and saturation). |
| 5 | Soft rim light | Med-high | Low | Duplicate the silhouette path, fill it with the light colour, offset it 2-4 px toward the light source, and clip it with the original silhouette (the result is a crescent inside the edge). No filter needed. |
| 6 | Fake ambient occlusion and contact shadows | Medium | Low | Ellipse under each character's feet with `radialGradient` (opacity 0.25 to 0). Darker gradient band where objects meet the ground or wall. |
| 7 | Static grain/paper texture overlay | Med-high (pulls vector out of "clip-art" look) | Low if baked, High if live | Render the feTurbulence noise ONCE to a PNG/data-URL (or an `<image>`). Overlay the full frame with `mix-blend-mode: multiply/overlay` at 4-10% opacity. Optionally shift its offset by a few px every 2-3 frames for "film" life. |
| 8 | Vignette + soft gradient sky | Medium | Very low | One `radialGradient` rect on top; `linearGradient` sky with 3-4 stops. |
| 9 | Glow and "glory light" (god rays) | High in key moments | Low-medium | Pre-blurred shapes (see Chrome pattern) or `radialGradient` blobs with `mix-blend-mode: screen`. Rays are long triangles with a linear gradient to transparent, rotated slowly. |
| 10 | Line boil (feTurbulence + feDisplacementMap, seed stepped) | Medium (hand-drawn charm) | High | Use only on small elements or on 2-4 precomputed filter variants cycled on twos. Never full frame. |
| 11 | feDiffuseLighting / feSpecularLighting embossed textures | Low-medium for this style | High | Bake to an image if wanted at all. |
| 12 | Live blur depth-of-field | Medium | High | Pre-blur the far and near planes once (static `filter` on a non-animating group usually gets cached in Chrome, but cache invalidation on transform changes is not guaranteed). Safer: rasterise the blurred background to an image. |

- Rule of thumb: any filter on a `<g>` whose contents change every frame is re-evaluated every frame. Put filters on static groups, and move those groups only by transform on a parent that has no filter.
- Raster-bake expensive layers in a preprocessing pass (headless Chrome screenshot of the static layer, then `<image href="data:...">`). This turns O(filter) per frame into O(composite).

### Gaps
- No published ms-per-frame benchmarks for each filter primitive in headless Chrome were found. The engine should measure its own (render 100 frames with and without each effect).
- Whether Chrome caches filter output for transformed-only groups was not confirmed from a source.

---

## Q2. What colour/contrast/pacing guidelines exist for young children's screen media?

### Takeaway
There is no single public "PBS/Sesame animation colour spec". The usable evidence is: preschoolers prefer bold, high-contrast, saturated colour and uncluttered backgrounds, with complexity tolerance rising by age 5. Characters and interactive or important elements must pop against calmer backgrounds. On pacing, the research is mixed. The 2011 "fast cartoon harms executive function" finding (Lillard & Peterson) is contested; later work points more at *fantastical/unrealistic event density* than at cut rate. Formal features (cuts, pans, sound effects, fast motion) capture young attention, while comprehension (dialogue, story) sustains it as children get older.

### Cited Findings
- Children aged 2-3 "generally prefer bold, primary colors and high contrasts", and this attraction lasts until about age 5. By age 5 they tolerate broader palettes, complex textures and depth, partly through exposure to 3D animation — [UXmatters: Effective Use of Color and Graphics in Applications for Children, Pt I](https://www.uxmatters.com/mt/archives/2011/10/effective-use-of-color-and-graphics-in-applications-for-children-part-i-toddlers-and-preschoolers.php).
- Keep backgrounds immersive but clean, because cluttered background detail confuses young users about where to look. Make important elements stand out using a broader palette than the background, subtle drop shadows or contour lines, or dark shades plus subtle spotlights. Contour outlines (for example, a bold white contour) separate characters from the background — [UXmatters](https://www.uxmatters.com/mt/archives/2011/10/effective-use-of-color-and-graphics-in-applications-for-children-part-i-toddlers-and-preschoolers.php).
- The PBS KIDS brand style guide has a "Contrast Guide for Screens" appendix and requires colour pairings to pass contrast guidelines for on-screen readability. It also defines a supporting palette for "subtle layering … without creating too much contrast". (The appendix thresholds were not retrieved.) — [PBS KIDS style guide PDF](https://pbs-kids-brand.pbskids.org/downloads/pbs-kids-style-guide.pdf).
- Preschool backgrounds "super simple" is an explicit priority because the audience is preschool. The world is built from "big, friendly, rounded rectangles" shared with the characters, with "cute, simplified and chunky, with doll house proportions" props. Most shots are staged straight-on and flat, with a wide, open ground plane: two-point perspective that reads as one-point, with vanishing points pushed out wide — [Drummond, Creating Bluey ch.2](https://goodsniff.substack.com/p/creating-bluey-tales-from-the-art-891).
- **Pacing evidence.** Lillard & Peterson (2011, *Pediatrics*): 60 four-year-olds who watched 9 minutes of a fast-paced cartoon showed immediate executive-function deficits compared with an educational cartoon or drawing. Persistence of the effect was not measured — [NPR summary](https://www.npr.org/sections/health-shots/2011/09/12/140401099/spongebob-may-be-too-speedy-for-preschool-brains); [NBC News](https://www.nbcnews.com/news/amp/wbna44483903).
- Later work by Lillard's group suggests that realism/fantasy, not just pace, drives the inhibitory-control effect, because earlier studies confounded pace with content. Other studies found no effect, or an opposite one (fast vs slow Sesame Street episodes showed no effect on persistence or impulsivity) — [BMC Psychology systematic review 2024](https://bmcpsychology.biomedcentral.com/counter/pdf/10.1186/s40359-024-01738-1.pdf); [UVA Early Development Lab paper](https://uva.theopenscholar.com/files/early-development-lab/files/the_immediate_impact_8.pdf).
- A 218-child study (ages 4-7, China) operationalised pace as complete scene changes per minute. "Fast" clips ran at 35-38 scene changes/min and "slow" at 7-8/min. **Pace had no significant effect** on executive function, while **high-fantasy content impaired all three EF components** immediately. The fantasy effect appeared at ages 4-6 but not at age 7 — [PMC8392582](https://pmc.ncbi.nlm.nih.gov/articles/PMC8392582).
- Huston & Wright's model: perceptually salient formal features (sound effects, fast movement, rapid pacing) draw attention in very young children. With age, children habituate and attend to informative features (dialogue, narration, story arc). Cuts, camera pans and sound effects are classed as formal features that elicit, maintain or terminate preschool looks — [Kirkorian et al., PMC3305831](https://pmc.ncbi.nlm.nih.gov/articles/PMC3305831); [SAGE Encyclopedia: Television attention](https://sk.sagepub.com/ency/edvol/embed/childmedia/chpt/television-attention).
- Sesame Street's formative research historically used lab viewing with distractor slide shows and eye-tracking to test which segments hold attention — [Wikipedia: Sesame Street research](https://Wikipedia.com/wiki/Sesame_Street_research); [APS Observer "Watch and Learn"](https://www.psychologicalscience.org/observer/watch-and-learn).

### Inferences
- Engine defaults (derived, not mandated by any guideline): keep shot changes at or below ~10-15 per minute for a 4-6 audience. This is well under the 35+/min "fast" clips, and close to the slow clips. Use sound effects and motion to *punctuate* key beats rather than as constant stimulation. Prefer cause-and-effect plausible physics over constant transformations and magic events (the fantasy-density finding), which matters for a Bible-story engine where miracles are the climax: make the miracle a single, well-staged moment, not continuous fantasy noise.
- Colour: the character's (or focal object's) silhouette should be the highest-contrast element on screen. Backgrounds get lower saturation and contrast (value range compressed toward mid), and the foreground gets full range. Check the luminance difference between character and background (for example, a WCAG-like contrast ratio of 3:1 or more for the key silhouette). The 3:1 figure is borrowed from WCAG non-text contrast, not from a kids' guideline.
- Avoid large full-screen flashes and saturated red flicker. General photosensitivity practice is fewer than 3 flashes per second; this comes from WCAG 2.3.1, which is not cited in the sources fetched here.

### Gaps
- PBS KIDS Appendix B contrast thresholds, and any internal PBS/Sesame animation-pacing documents, were not publicly retrievable.
- No recent (2024-2026) Sesame Workshop publication specifically on cut rate or camera movement was found.

---

## Q3. How do studios make cut-out (puppet) animation feel fluid and appealing rather than stiff?

### Takeaway
Stiffness comes from rigid parts rotating in lockstep on linear timing. The fixes are: (a) offset timing across the hierarchy (drag, overlap, follow-through), (b) IK or controller-driven extremities, (c) shape deformation and pose-specific drawings ("smart bones", mesh warps, swapping hand/mouth/face drawings) instead of rotating one rigid drawing, and (d) mixing frame-by-frame swaps for hard parts (hands, feet, facial expressions) into the rig.

### Cited Findings
- Use IK for hands and feet, so moving the extremity solves the shin and thigh. Hand-rotating each bone is "complex and imprecise". Keep a rest pose. Mostly key rotation only. Layer overlapping keys that start and end at different times than the existing keys. Fix draw order with z-index or RemoteTransform instead of re-parenting — [Godot docs: Cutout animation](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html).
- "In an otherwise cutout-based animation, cel animation can be used selectively for complex parts such as hands, feet, changing facial expressions" — [Godot docs](https://docs.godotengine.org/en/latest/tutorials/animation/cutout_animation.html).
- Simple bone binds "can leave deformations looking weird". Smart bones let animators "sculpt" the deformation for each pose and also act as preset-action control dials (for example, a head turn dial) — [Lesterbanks on Moho smart bones](https://lesterbanks.com/?p=42399); [Lesterbanks: body turn with Smart Warp](https://lesterbanks.com/tag/smart-warp/). Use them wisely, because they can over-constrain a rig — [Lost Marble forum](https://lostmarble.com/forum/viewtopic.php?p=173300). Even with smart bones "you are still bending one drawing", so separate drawings per pose range help — [Lost Marble forum](https://lostmarble.com/forum/viewtopic.php?p=217898).
- **Lip-sync conventions.** The classic Preston Blair set has about 9 mouth shapes. Simpler styles merge E with A/I and drop L/Th. Rule of thumb: "hold vowels, snap consonants, return to rest between phrases" — [Frameo animation mouth chart (commercial guide)](https://frameo.ai/en/learn/animation-mouth-chart). Real-time systems use 15 visemes, including silence, PP (p/b/m), FF, TH, DD, kk, CH, SS, nn, RR, aa, E, I, O, U — [Meta OVRLipSync viseme reference](https://developers.meta.com/horizon/documentation/unity/audio-ovrlipsync-viseme-reference/). Many phonemes share one viseme — [Autodesk Softimage: phonemes and visemes](https://download.autodesk.com/global/docs/softimage2014/en_us/files/face_lipsync_AboutPhonemesandVisemes.htm).
- **Line boil** traditionally came from redrawing the same frame with slight variations. In SVG it is feTurbulence feeding feDisplacementMap with the seed or baseFrequency stepped — [Camillo Visini: Simulating hand-drawn motion with SVG filters](https://hn.jakechampion.name/reader/https://camillovisini.com/coding/simulating-hand-drawn-motion-with-svg-filters). Example values: baseFrequency 0.03, numOctaves 2, displacement scale 20, channels R/G, with variations updated every ~100 ms (about 10 per second) — same source. Alternatives: SMIL `<animate attributeName="seed" values="1;2;3…" calcMode="discrete">`, or cycling 4-5 predefined filters through CSS keyframes ("Squigglevision") — [CodePen examples via search](https://codepen.io/jh3y/pen/RwvYrdP); [Codrops feTurbulence](https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/). Small parameter changes move the effect from subtle jitter to "extreme and annoying wobble" — [Visini](https://hn.jakechampion.name/reader/https://camillovisini.com/coding/simulating-hand-drawn-motion-with-svg-filters).

### Inferences (practitioner animation craft; the classic principles from Disney/Thomas & Johnston and Williams' *Animator's Survival Kit*, applied to a JS rig; not fetched this session)
**Rig structure for SVG puppets**
- Hierarchy: root (hips) → spine → chest → neck → head → (face sub-rig). Arms are shoulder → upper → lower → hand, and legs likewise. Every part is a `<g>` with a transform-origin at its pivot. Hide joints by overlapping rounded ends (circle caps), or bend with one path whose control points are computed from two bone angles. Computed paths are the biggest single fix for "paper-doll" elbows and knees.
- **Bendy limbs (rubber hose):** draw each limb as one cubic Bézier stroke (`stroke-linecap: round`, thick) from the shoulder to the hand position, with the control point offset perpendicular by an amount proportional to the bend. This is cheap, fluid and very appealing for ages 4-10.
- **Mesh-like squash and stretch:** apply `scale(sx, sy)` with sx·sy ≈ 1 (volume preservation) around a base pivot (the feet for landing, the centre for bounces). Add skewX on fast horizontal moves (smear-like lean).
- **Pose-swap drawings:** have 3-5 hand shapes (open, fist, point, wave, hold), 3 head angles (front, 3/4, profile), and eye and brow sets. Swap on a frame boundary, and hide the swap inside a fast move or a blink.

**The 12 principles as code**
- *Timing on ones vs twos:* sample the motion curve at 24 fps but hold every pose for 2 frames ("twos") for a handmade feel. Use ones for fast action and camera moves. Keep camera and parallax on ones, even with characters on twos, so the background doesn't strobe.
- *Ease in/out (slow in/out):* use cubic or back easing. Use `easeOutBack` (overshoot ~1.05-1.15) for pops and arrivals, and `easeInOutSine` for idles.
- *Anticipation:* before any action of amplitude A, move -0.15 to -0.3 A in the opposite direction over 4-8 frames, then act.
- *Follow-through and overlapping action:* drive child joints with a lagged damped spring toward their target angle. Per frame, `vel += (target - angle) * k; vel *= damping; angle += vel` (k ≈ 0.1-0.25, damping ≈ 0.7-0.85). Apply it to ears, hair, tails, sleeves, robes and hands. Alternatively, delay child keys by 2-4 frames per hierarchy level.
- *Arcs:* interpolate hand and head positions along arcs (polar interpolation about the shoulder or hips) rather than linear xy.
- *Secondary action:* add a blink, a breath or a cloth sway during the primary action.
- *Staging:* one focal action per shot, a clear silhouette (test by filling the character black: is the pose readable?), and the character placed on the rule-of-thirds or vertical-centre line.
- *Exaggeration:* push key poses 20-30% beyond realistic.
- *Solid drawing / appeal:* see the Q4 shape language.

**Idle "life" (the strongest anti-stiffness tool)**
- Breathing: chest scaleY 1.00→1.02, period 3-4 s, with the head riding it.
- Blinks: random interval 2-6 s, 3-4 frames closed (and occasionally a double blink). Blink at the start of head turns.
- Weight shift: hips x ±2-4 px, period 4-6 s.
- Micro head tilts: ±2-3°, Perlin-driven.
- Eye darts (saccades): snap the pupils 1-2 frames to a new target every 1-3 s. Keep a "look-at" target system so characters look at whoever is speaking.
- Use smooth 1D noise (value or simplex in JS), not `Math.random()` per frame, and give each character a different seed so a crowd never moves in sync.

**Faces and lip-sync**
- Use a 6-9 mouth set (rest/MBP, AI, E, O, U/W, FV, L, plus a smile-closed variant). Generate visemes from a phoneme or forced-alignment timeline (for example, Rhubarb Lip Sync-style output). Apply mouths on twos. Hold vowels, snap consonants, and always close for M/B/P. Lead the audio by about 1-2 frames, a common convention; verify by eye.
- Expressions come mostly from the brows and the eyelid line. Eyes need a large white, a large pupil and 1-2 specular highlight dots, which add life for nearly no cost. Keep highlights screen-fixed (they don't rotate with the pupil).
- Squash the head slightly on emphatic syllables (a "head accent"), and add a brow raise on stressed words.

### Gaps
- Primary-source texts of Williams and Thomas & Johnston were not fetched this session. The principles above are standard canon but are listed as inferences.
- No public Toon Boom Harmony deformer documentation was fetched. Its deformer and cut-out workflow is the industry standard for TV cut-out, but specifics are unverified here.

---

## Q4. What do contemporary kids' 2D studio/YouTube styles do visually (techniques only)?

### Takeaway
The prestige preschool 2D look in recent years (exemplified by Ludo Studio's art direction) is: simplified, vivid "real local light"; colourful shadows; coloured or no black linework; one rounded shape language across characters and world; dollhouse-chunky props; flat front-on staging with a wide ground plane. Mass-market YouTube kids' content leans on bright saturated palettes, cut-out (Moho/Toon Boom/After Effects) rigs and smooth motion. Reliable trend data for 2024-2026 YouTube specifically was not found.

### Cited Findings
- Colour is "a simplified and slightly more vivid representation of the light" of a real place (Brisbane). Use colourful lighting, no neutral shadows, no black line art, and lines coloured to local object and light — [Drummond ch.2](https://goodsniff.substack.com/p/creating-bluey-tales-from-the-art-891).
- Shape language: "big, friendly, rounded rectangles" shared by architecture, furniture and details like cupboard knobs. Flatten complex environments to their essential appeal — [Drummond ch.2](https://goodsniff.substack.com/p/creating-bluey-tales-from-the-art-891). The colour palette, shape language and outlines together create the look, which is so specific that game adaptations needed custom pipelines to reproduce it — [80.lv: Bluey's simple 2D look](https://80.lv/articles/bluey-s-simple-2d-look-required-gameloft-s-most-technically-challenging-art-pipeline); [Unreal Engine: Happy Snaps interview](https://www.unrealengine.com/developer-interviews/say-cheese-recreating-an-iconic-2d-art-style-with-ue5-in-blueys-happy-snaps).
- The palette is described as "vibrant pastel", with background characters less vivid (secondary sources) — [Blueypedia](https://blueypedia.fandom.com/wiki/File:Daddy-Putdown-screen.png); [DRHS Cord News](https://drhscordnews.com/8513/entertainment/blueys-new-video-game-sparks-an-in-depth-look-at-the-show).
- PBS Kids' own brand evolved from flat to a collage-like look (2008) and later a lineless look (about 2013). These are fan sources of uncertain reliability — [Logos wiki](https://logos.fandom.com/wiki/PBS_KIDS); [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Creator/PBSKids).
- The commercial YouTube-kids production market sells "cut-out or Moho style" smooth animation and Toon Boom Harmony/After Effects pipelines, emphasising bright colours, child-friendly characters, smooth movement, voiceover, music and sound effects. These are marketing claims only — [Fiverr listing example](https://fiverr.com/niyustudio/create-amazing-2d-cartoon-animation-video); [Upwork listing](https://www.upwork.com/services/product/video-audio-professional-2d-kids-animation-for-youtube-1969427092436773600).

### Inferences
**Character appeal recipe (generic, original designs)**
- Head about 1/3 to 1/2 of total height for ages 4-6 (2-3 heads tall). Eyes set low on the face, large and spaced apart. Small nose and mouth. Rounded, readable silhouette with one distinctive shape (a hat, hair tuft or garment colour block) so each character is identifiable in silhouette and by colour alone.
- Give each character a signature hue family, and don't share signature hues between the main cast.
- Shape language: circles and rounded rectangles for friendly characters; for "grumpy" or antagonist characters, squarer or sharper shapes, but still soft-cornered for young kids (corner radius stays above 0).

**Line weight**
- Either lineless with shading shapes, or a 2-4 px outline (at 1080 px wide) in darkened local colour. Use a thicker outer silhouette line and thinner interior lines for depth. Use `vector-effect: non-scaling-stroke` only if strokes must not scale with zoom; usually let them scale with the camera.

**Shading ladder (choose one per show and stay consistent)**
- Flat (fill only), then flat plus a one-tone cel shadow, then cel plus a rim light, then soft gradient (`radialGradient` on fills). The best cost-to-quality point for this engine is the cel shadow plus a rim highlight, with a soft gradient only on skies and large BG shapes.

**Lighting-mood colour scripts (per-scene token sets)** — apply as palette swaps or a global tint layer:
- *Dawn:* sky gradient peach to pale lilac; shadows violet; rim light warm pink-gold; low contrast.
- *Midday:* sky cyan to pale blue; shadows blue-teal; high contrast; small sharp highlights.
- *Golden hour / "glory":* sky amber to rose; rim light strong gold; long cast shadows; radial glow with `screen` blend; slow rotating ray fan.
- *Night:* sky deep indigo to navy; characters lit by a cool blue key plus a warm practical (lamp or fire) as the rim; multiply a navy overlay at 30-50% over the whole scene, excluding emissive elements, which sit above it with `screen` blend; star twinkle through opacity noise.
- *Interior / lamp:* warm key, cool fill from windows.
- Implementation: store the base art in neutral "local colours" and apply mood through (a) palette-token remap at build time (best quality), plus (b) a full-frame tint rectangle with `mix-blend-mode: multiply` (shadow tone) and a `soft-light`/`screen` layer (light tone). Both are cheap.

**Atmospheric perspective and depth**
- For a plane at depth d (0 = foreground, 1 = horizon), set colour = lerp(local, skyColour, 0.15 + 0.6·d), reduce saturation, and use lower line contrast or no lines. Parallax speed is proportional to 1/(1 + k·d). Add a foreground "framing" layer (leaves, rocks) that moves fastest and is darker, optionally pre-blurred. Fake depth of field comes from pre-blurred far and near layers.

**2.5D / pseudo-3D**
- Head turns: slide facial features horizontally across the head shape with ease (features move faster than the head outline), and swap the ear and hair sides at about 50%. Fake rotation of props with `scaleX` (cos θ) plus a colour shift on the back face. Camera dolly: scale the foreground layers more than the background layers.

**Particles and weather (JS-driven, transform and opacity only, object-pooled)**
- *Dust puffs:* 5-8 circles that scale up 0.3 to 1.2, fade out, and drift on landing; easeOut.
- *Sparkles:* 4-point star paths that scale 0 to 1 to 0 over 8-12 frames with a small rotation; spawn along the motion path; `screen` blend.
- *Rain:* 100-200 short lines in 2-3 depth layers (different speed, length and opacity), slanted, falling on ones; splash ellipses on the ground; darker cool tint.
- *Fire:* 3-4 layered flame paths (red, orange, yellow, white core), each with a noise-driven scaleY and skew. Flicker the shape and opacity on twos. Warm radial glow on the surroundings modulated by the same noise.
- *Water:* banded horizontal stripes in 3 blues that move at different speeds. Highlight "ticks" (short white dashes) appear and fade. Use sine displacement of wave path points per frame (compute the path `d` in JS), which is cheaper than a displacement filter.
- *Crowd and background life:* each extra runs a tiny idle (bob, blink, head turn) with a random phase and seed. Keep background characters less saturated, with no lip-sync.

**Camera language for short vertical (9:16) video (inferred conventions)**
- Keep faces and the key action in the centre ~60% band, clear of top and bottom UI overlays. Prefer medium close-ups (the head and shoulders fill about 40-60% of the width). Use slow push-ins (2-5% scale over 2-4 s) for emotional beats. Whip pans or snap zooms (6-10 frames, with eased overshoot) only for comedic or high-energy beats. Use a gentle handheld drift (Perlin, ±3-6 px) for life. Cut on action. Establish each new location with one wide shot before cutting in. The camera is a transform on the world root `<g>`, which is cheap.

### Gaps
- No reliable 2024-2026 data was found on which visual techniques top kids' YouTube channels use (searches returned freelance listings). A follow-up could do frame-by-frame breakdowns of sample videos with the video-breakdown tooling.
- No hex-level palettes from any studio bible are public.

---

## Q5. SVG/CSS/JS implementation cheat-sheet with relative cost

### Takeaway
Gradients, clip-paths, masks with simple shapes, pattern fills and blend modes on small layers are cheap. Filters (turbulence, displacement, lighting, large blurs) are expensive, especially when animated. Bake them.

### Cited Findings
- feTurbulence generates Perlin-type noise with `baseFrequency`, `numOctaves`, `seed` and `type` (fractalNoise or turbulence) — [MDN feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence); [Codrops: creating texture with feTurbulence](https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/).
- feDiffuseLighting and feSpecularLighting take a light-source child (feDistantLight, fePointLight or feSpotLight) — [MDN filters guide](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/Filters). Shining feDiffuseLighting on turbulence noise creates paper-like relief texture with subtle shadows — [Creative Bloq: beyond the basics with SVG filters](https://creativebloq.com/netmag/how-go-beyond-basics-svg-filters-71412280).
- feDisplacementMap: a neutral value of 127 means no shift. `scale` sets the strength and can be animated with SMIL. Channel selectors default to alpha, so set R/G or R/B. Specify the map size in pixels. A data-URL `feImage` is the most reliable — [Smashing 2021](https://www.smashingmagazine.com/2021/09/deep-dive-wonderful-world-svg-displacement-filtering/).
- Feeding feDisplacementMap from feTurbulence conforms text or graphics to surface texture — [Codrops: conforming text to surface texture](https://tympanus.net/codrops/2019/02/12/svg-filter-effects-conforming-text-to-surface-texture-with-fedisplacementmap/).

### Inferences (cost tiers are practitioner estimates; validate with per-frame timing in the target headless Chrome)
| Feature | Use | Relative cost |
|---|---|---|
| `transform` / `opacity` animation | all motion, camera, parallax | Very low |
| `linearGradient` / `radialGradient` fills | skies, soft shading, glows, contact shadows, vignette | Very low |
| `clipPath` (vector) | cel shadows and rim lights confined to a body part; masked eyes and eyelids | Low |
| `mask` with gradient | soft fades, fog bands, light falloff | Low-medium (rasterised alpha mask) |
| `pattern` fill | fabric stripes, dots, hatching, brick, grass tufts | Low (keep tile small) |
| `mix-blend-mode` (multiply, screen, overlay, soft-light) | mood tints, glows, grain overlay | Low-medium (forces an offscreen group; fine for a few full-frame layers) |
| `<image>` of a pre-baked texture | paper, grain, painted sky | Low |
| `feGaussianBlur` static, small radius | soft shadows, glows | Medium |
| `feGaussianBlur` animated radius or large area | DOF pulls | High (use cross-faded pre-blurred copies) |
| `feTurbulence` (static, numOctaves ≤ 2, small region) | texture | Medium-high |
| `feTurbulence` + `feDisplacementMap` animated | line boil, heat haze, water wobble | High (small regions only, or precompute 3-4 variants) |
| `feDiffuseLighting` / `feSpecularLighting` | embossed paper, bevel | High (bake) |
| `feDropShadow` | quick object separation | Medium (prefer an offset duplicate path with a flat colour) |

Engine tips:
- Precompute paper and grain textures once per video. Use `fractalNoise` with baseFrequency ≈ 0.6-0.9 and numOctaves 2-3 for grain, then screenshot it to a PNG. Overlay at 5-8% with multiply for "storybook". Add a second, lower-frequency (≈ 0.01-0.02) blotchy layer at 3-5% for watercolour paper unevenness.
- Watercolour-edge look for backgrounds only: a static turbulence+displacement filter (scale 3-6) on BG shapes plus a slight inner darker edge (a stroke in a darker tone at low opacity). Bake it.
- Determinism: seed all noise (JS and the feTurbulence seed) from the scene ID so re-renders are identical, which matters for frame-by-frame headless capture.

### Gaps
- No measured numbers exist here. Profile `page.screenshot` or `captureBeyondViewport` frame times with each effect toggled to rank them precisely for this engine.
