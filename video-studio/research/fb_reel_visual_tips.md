# Facebook reel study: "6 prompts that make a 3D scene look real" (Dec 29)

**Source:** https://www.facebook.com/share/r/1Do6GHDrWF/ → facebook.com/reel/1499917432340086, by "Virex Explains".
35.8 s, 1080×1920, about 39k plays when fetched. Downloaded with the venv yt-dlp, transcribed with faster-whisper small
(word timestamps, VAD), looked at 1 frame a second plus full-size stills. Key frames: `research/fb_reel_frames.jpg`.

**What it is:** a three.js scene made with Claude (hashtags #threejs #claude #opus). A night train in rain is shown
first, then the flat "toy" version Claude gave for "make it realistic", then six render features added one at a time
until it's back to the night train. **Promotion:** "Comment TRAIN and I'll send you the 6 prompts", a comment-to-DM lead
magnet for the creator's prompt pack. No paid tool is sold in the video; everything below is a general technique.

## Transcript (Whisper's mis-hearings fixed in brackets)
| t (s) | line |
|---|---|
| 0.0–2.8 | This is the night train you wanted, and this is what Claude gave you. |
| 3.3–5.4 | "Make it realistic" doesn't tell it what's missing. |
| 5.8–7.4 | Here are the six things to ask for. |
| 8.0–11.3 | 1/6 Procedural instancing copies one tree into a whole forest. |
| 11.9–14.8 | 2/6 PBR textures make the metal rusty and the stone wet. |
| 15.3–18.1 | 3/6 [Planar] reflections make the wet road shine like glass. |
| 18.5–23.0 | But it still looks switched off, so 4/6 [emissive] bloom makes every lamp and window glow. |
| 23.6–26.0 | 5/6 Volumetric light hangs that glow in the fog, |
| 26.4–28.0 | 6/6 and color grading sets the mood. |
| 28.5–31.5 | Same train, same track. You just said what was missing. |
| 31.9–34.4 | Comment TRAIN and I'll send you all six prompts. |

The thesis: **"realistic" or "better" is not an instruction. Name the missing ingredient.** Each one changes one thing you
can see.

## What each step changes on screen (from the frames)
| # | Technique | t (s) | Visible change |
|---|---|---|---|
| 0 | Payoff first | 0–2 | The finished shot opens the video: red head lamps, lit windows, signal lights, wet reflections. Then a light-seam wipe to the flat version. |
| 1 | Procedural instancing | 8–12 | Five low-poly cone trees become a dense forest that fills the whole frame and fades into the distance, with size and shade varied. Mountains go misty. The frame stops being sky plus empty ground. |
| 2 | PBR textures | 12–15 | Flat red boxes get real materials: worn paint, gloss on the cab, sleepers, a gravel bed, and an overhead catenary. Light now shows what each surface is made of. |
| 3 | Planar reflections | 15–19 | The road becomes a mirror: posts, lamps and the train reflect in it, and rain streaks appear. |
| 4 | Emissive bloom | 19–24 | Day turns to night. Every light source glows past its edges: head lamps, windows, the destination sign, red/green signals, street lamps. Their reflections double the glow on the wet road. "It still looks switched off" is the key line: without light sources a dark scene is dead. |
| 5 | Volumetric light | 24–26 | Each lamp gets a soft halo and cone of light in the fog. The lights separate from the background and give depth. |
| 6 | Colour grading | 26–29 | Teal shadows against warm orange and red lights, crushed blacks and a vignette. The mood is set by the contrast between warm and cool. |
| — | Loop | 29–31 | A wipe back to the flat version ("same train, same track"), then to the final one. The end matches the start, so it loops. |

## Editing and format techniques (about attention, not rendering)
- **Light-seam wipe** is the only transition used (at about 3, 10, 14, 17, 22, 27, 28, 31 s). It's a thin bright white
  vertical line with a soft glow, sweeping across the frame. The new picture is revealed behind it, the old one stays in
  front, and no frame holds two pictures at once. It reads as before/after.
- **Typewriter headline:** the heading types on letter by letter with a cursor ("M|" at 4 s), then a smaller grey subline
  types under it. One accent colour marks the keyword (night train, Claude, six things, TRAIN).
- **Strike-through:** the wrong idea, "Make it realistic", gets a red line drawn through it (5 s).
- **Progress counter:** a small "1/6 … 6/6" above each heading keeps people watching to the end.
- **Live HUD:** the km/h number changes on every frame (140–201). It's a small always-moving element, so no frame is still.
- **Constant forward camera:** a locked chase camera, never cut. All the change is in the look, not the framing.
- **Payoff first, then "before", then build:** a curiosity gap. You've seen the goal and you want to know how to get there.
- **Comment-keyword CTA:** "Comment TRAIN" (ManyChat-style DM automation).

## Mapping to our engine (svgkit + fastrender)
| Reel technique | Our status | Where | Fit |
|---|---|---|---|
| Instancing / density | **Partial.** Scenes are hand-written, and stars are copied as `_stars()` in 7 files (`scenes.py`, `scenes_x24/25/26/28/31/33/38.py`). There's no shared scatter with size-by-depth and colour jitter. | `tools/svgkit/scenes.py` | Good fit. Richer backgrounds without new art. |
| PBR materials | **Partial.** Moods give rim light and coloured shadows (`palette.py`). `boil` exists. Grain is off because static texture over motion reads as scratches (FAST.md). | `palette.py`, props | Weak fit. Per-asset work, and texture conflicts with the scratch rule. Only a "wet sheen" highlight strip is worth it. |
| Planar reflections | **Missing.** Water and wet ground are flat fills. | `compile.py` fx | Good fit as a cartoon cheat: a stretched, fading copy of each light's glow under it on water, wet stone or a polished floor. |
| Emissive bloom | **Partial.** `fx: bloom` is a pulsing screen-blend burst (2 s event, `compile.py` ~433, `engine.js` `bloom()`). `#xflash` is a cut flash. The `-bok` gradient is in `scenes._defs`. There are no *persistent* glowing light sources, and lamps and windows are flat yellow shapes. | `compile.py`, `engine.js` | **Best fit.** Night, lamp and storm scenes (Bethlehem, stable, tent, upper room, Gethsemane, Jonah) look "switched off" exactly like the reel's 20 s frame. |
| Volumetric light | **Partial.** `fx: rays` is radial rays turning about a point, only in scenes that draw a `-rays` group (glory). `fx: motes` adds floating specks, `fx: sweep` a moving light bar. There's no directional beam or cone. | `compile.py`, `engine.js` | Good fit. God-ray beats (angel, Damascus road, tomb dawn, baptism, a window shaft in a dark room). |
| Colour grade | **Partial.** One multiply rect per mood (`grade`, `g` in `palette.py`, drawn in `compile.py` ~519) plus a fixed vignette (`scenes._defs` `-vig`, 0.35). There's no contrast curve, no warm/cool split, no saturation. | `palette.py`, `story.py` post-encode | Good fit, **within the bright-palette rule**: contrast and saturation, warm highlights, cool shadows. Never darken the whole frame (USER RULE, Dec 19). |
| Light-seam wipe | **Missing.** Cuts are dissolve, dip, push, flash, whip and hard (`engine.js` `render()`, `compile.py` ~527). | `engine.js`, `compile.py`, `fastrender` | **Very good fit.** A wipe never double-exposes, so it fixes the standing "never dissolve two framings of one character" ghosting problem. It's also our before/after device (grey→colour, torn coat→royal robe, sin→grace). |
| Typewriter title | **Exists:** callout `fx: type` (`explainer.py` 177, 0.045 s per character). There's no cursor and no second line. | `explainer.py` | Small polish only. |
| Strike-through | **Missing.** | `explainer.py` | Small. Good for "SLAVE → RULER", "Saul → Paul", "myth vs truth" beats. |
| Progress counter | `fx: counter` exists (it counts numbers), but there's no "n/N" chapter tag. | `explainer.py` | Script choice, for list videos and kids' quizzes. |
| Always-moving element | Covered by `motion_preset: cinematic` (handheld, breathing, motes/rain) and checked by `motion_check`. | — | Done. |
| Payoff first, loop ending | Script choice. Our rule already puts a voice hook at 0.0 s. | `instagram_inspiration.md` playbook | Try it: a 1.5 s flash-forward of the climax frame before the hook line, and end on a frame that matches the opening. |

## Ranked proposals (biggest visual payoff for the least work)
None of these is built. All are opt-in keys, so old YAMLs render byte-identical (the same rule as `motion_preset`).

### 1. `fx: glow`: persistent emissive light sources with a wet reflection (reel steps 3 + 4), ~1.5 h
- **compile.py**, fx loop (next to `bloom`, ~line 433): `glow start [end] x= y= r= color= layer= refl= flicker=`.
  - Draw a small near-white core ellipse.
  - Add a 3-stop radialGradient halo in `color` (about 0.55 → 0.18 → 0 opacity, radius `r`). Use normal blend, not
    `mix-blend-mode:screen`: `compose.mjs` draws blend-mode nodes live on every frame (`isStatic`/`isMoving` reject
    `mix-blend-mode`), while plain alpha gradients are cached once per shot.
  - With `refl=<y>`, add a vertical streak under the light: an ellipse with rx ≈ 0.3r and ry ≈ 1.8r, and a
    linearGradient fading downward at about 0.45 opacity. That's the "planar reflection" look on water, wet road or a
    polished floor.
  - `layer=far|mid|stage` puts the glow in the layer that holds the lamp, so parallax is right. Today `stage_extra` only
    goes into the nearest layer (`extra = ... if name == layers[-1][0]`).
- **engine.js**, `FX.glow`: fades in over 0.3 s at `t0`. With `flicker=1` it gets a slow two-sine opacity wobble
  (0.85–1.0) for oil lamps, candles and fire. It changes opacity only, so the native renderer still uses the cached
  raster.
- **Scenes:** let scene functions return a `LIGHTS` list (x, y, r, colour) for their lamps and windows, so `bethlehem`,
  `stable`, `upper_room`, `city_street` and the others light up with no YAML work. `compile.py` adds these as glows when
  the shot's mood is `night`, `lamp`, `storm` or `dusk`.
- **Payoff:** every night or indoor scene gets the reel's 20 s → 24 s jump, and the frame stays bright.

### 2. `cut: wipe`: a light-seam wipe transition, ~2–3 h including native and parity
- **compile.py** ~527: add `wipe` to the allowed transition list. Per shot, add a `<clipPath id="{sid}-wc"><rect
  id="{sid}-wcr" .../></clipPath>`, plus one global seam element in the motion-graphics overlay
  (`compile.py` ~289, next to `#xflash`): a 6 px white bar with a 40 px soft glow.
- **engine.js** `render()`: for `tr === 'wipe'` while `t < sh.t0`, set the incoming shot's clip rect to
  `x = 1080 * (1 - ease(u))` (or left to right with `dir=`), opacity 1. Move the seam to the edge, its opacity
  `sin(πu)`. Default `xf` is 0.5 s. Add the matching branch in `xfade` and the dip handling.
- **fastrender:** `compose.mjs` already lists `clip-path` in `SPECIAL`. Pass `clipx: [x0, x1]` per shot in the frame JSON,
  and in `rs/src/main.rs` (the `own` canvas branch, ~line 320) copy only the columns inside `[x0, x1)`. The seam is a
  plain overlay.
- **Rules to add to FAST.md:** `wipe` is allowed between two framings of the same character or set, the case where
  dissolves ghost, and for before/after beats. Use it at most 2–3 times per video.
- **Payoff:** a cleaner soft transition than dissolve, and a ready-made before/after device that suits our grace/redemption
  stories.

### 3. Grade v2: contrast, saturation and warm/cool toning, ~30 min (post-encode) or ~2 h (scene-level)
- **Cheapest place:** `story.py` post-encode (~line 155, where `grain` is added). This one ffmpeg pass already runs for
  both engines. A story key `look: {contrast: 1.06, saturation: 1.12, warm: 0.04, vignette: 0.25}` maps to
  `eq=contrast:saturation` plus `colorbalance=rs=-w:bs=+w:rh=+w:bh=-w` (cool shadows, warm highlights) plus `vignette`.
  - Parity is untouched, because it's applied after both engines' output.
  - Caveat: it also touches captions. Pure white and the dark outline barely change, but check the coloured highlight
    words.
- **Better but slower:** a per-mood split-tone in `palette.py`. Add `hi`/`lo` colours, drawn in `compile.py` ~519 as a
  `soft-light` rect, which tints by luminance. Native draws blend rects live, so measure the per-frame cost.
- **Keep the user rule:** brighter and punchier, not darker. Default `look` only when `motion_preset: cinematic`.
- **Payoff:** every shot pops a little more. It's the reel's step 6 without its night mood.

### 4. `fx: beam`: volumetric light shafts, ~1.5 h
- **compile.py** fx loop: `beam start [end] x= y= angle= len= w0= w1= color= a=` draws a trapezoid cone from the source,
  filled with a linearGradient along its length (`color` at `a` → 0). Use two overlapping cones (narrow and wide) for a
  soft edge, so there's no live blur filter.
- **engine.js** `FX.beam`: fade in, a slow ±2° sway, and an opacity breath of about 0.8–1.0 at 0.2 Hz. Add
  `motes=n` to emit `motes` constrained to the cone, by reusing the `motes()` hash maths with an x clamp by y.
- **Payoff:** the reel's 24 → 26 s depth. It replaces the glory-only `rays` for directional light: a window shaft in the
  upper room, the angel at the tomb, Damascus road, heaven opening at the baptism.

### 5. `scenes.scatter()`: instancing with depth, ~1 h, then adopt per scene
- In `tools/svgkit/scenes.py`: `scatter(shape, n, seed, band=(y0, y1), scale=(near, far), jitter_hue=.06,
  haze=M["haze"])`.
  - It places seeded copies of a small SVG shape (tree, bush, rock, star, house, sheep), sized by y for perspective,
    colour-jittered, and blended toward the mood haze with distance.
  - It replaces the 7 copied `_stars()` functions.
- **Payoff:** fuller, deeper backgrounds (the reel's step 1). Hand-painted scenes are often sky plus three trees. It costs
  nothing at render time, because the layers are baked.

### 6. Callout polish: `fx: strike` and a typewriter cursor, ~45 min
- In `explainer.py`, add `strike`: the text appears, then a red `#ef4b3c` line draws across it with `pathLength`
  dashoffset over 0.25 s. An optional `then:` swaps in the corrected text, e.g. "SLAVE" struck → "RULER OF EGYPT".
- In `type`, add a blinking caret and an optional `sub:` second line in a smaller, lighter weight.
- **Payoff:** clearer before/after story beats for very little work.

**Not worth doing:** full PBR texturing (it fights the scratch rule and is per-asset work), and the reel's dark teal/orange
night look (it breaks the bright-palette rule). Take the light *sources* and the contrast, not the darkness.

## How to use this in prompts and scripts (no engine change)
- When asking for a scene or a fix, **name the missing ingredient**, not "make it better". For example: "add glowing
  windows with reflections on the wet street", "a light shaft from the window with dust motes", "a denser olive grove
  fading into haze".
- Try a **flash-forward hook:** 1.5 s of the most glorious frame (the climax light), then the hook line. End on a frame
  that matches the opening, so the video loops.
