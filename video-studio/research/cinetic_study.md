# Cinetic study: what to take for our Bible animations (Dec 19)

Source: https://github.com/Leonxlnx/cinetic at `ba59853` (v3.0.0, 16 Dec 2026), cloned to the scratchpad. We read the
README, `docs/`, `examples/`, both skills (`skills/cinetic` = the Cinetic 2 Remotion kit, `skills/cinetic-studio` = the v3
Python studio) and the core source (`kit/src/kit/motion.ts`, `camera.tsx`, `turns.tsx`, `studio/scripts/stage.py`, `fx.py`,
`motion.py`) plus the reference docs on motion, effects, text, camera, turns, rendering and sound.

Picture: `video-studio/research/cinetic_before_after.jpg`. Side-by-side clip (not committed):
`/tmp/claude-0/s/931813688050/scratchpad/ba/sbs_x12_2.5-12s.mp4`.

## License verdict

**MIT** (`LICENSE` and `skills/cinetic-studio/LICENSE.txt`, © 2026 Leonxlnx). **Commercial use is allowed**, including our
monetised channel. The only condition is that copies or substantial portions of the *code* keep the copyright and
permission notice. The films we render are our output, not the Software, so they need no credit. Exceptions named in
the README: the **sound catalogue links to recordings under their own terms** (check each before use), and the launch
film and its third-party assets are not part of the package.

We **copied no code**. Our prototypes re-implement public, well-known ideas in our own engine: smootherstep, a
critically damped settle, a velocity-floor ease, sums of sines, and shutter sampling. If we ever paste a Cinetic
function verbatim (for example `chain()`, the monotone keyframe spline), add a header line:
`Portions © 2026 Leonxlnx, MIT License (github.com/Leonxlnx/cinetic)`.

## What Cinetic is

It is a "motion design skill for coding agents". Two parts:

- **Cinetic 2 kit:** Remotion/React components plus long direction docs.
- **Cinetic Studio v3:** renderer-agnostic Python tools for layout, compositing, sound and review, plus a taste rubric.

It is built for product launch films (16:9, 60 fps, UI and type), not character animation. Its real value is the **numbers and
rules**: a measured house style for motion.

### Animation model
- **One curve family for the whole film** (`motion.ts`). The family:
  - `out` expo for arrivals;
  - `inOut` for travel;
  - `in` for exits;
  - `back` (6 % overshoot) only for things that land with weight;
  - linear only for colour and clocks, never for position, scale or blur.
- **Physical helpers:**
  - `expo(k)`: a true exponential arrival.
  - `approach`/`settle`: critically damped, half-life in frames, no overshoot.
  - `follow`: retargeting with no speed jump.
  - `chain`: a Fritsch–Carlson monotone spline through keys, so speed carries through and nothing overshoots.
  - `carry`: velocity hand-off across a cut.
  - `accel`: an exit that ends at peak speed, so you cut on it.
  - `landBlur`, `onTwos`.
  - Spring presets by weight: ui, card, pop, heavy.
- **Zoom in log space** (`logScale`). Every zoom over 1.5× reads as one even speed.
- **Holds never freeze** (`live`):
  - slow drift (periods 5–11 s, sub-pixel to ~5 px);
  - a push of 0.6 %/s;
  - an optional breath and a 0.12° roll;
  - a different seed per layer.
- **Camera** (`camera.tsx`):
  - keyframed pan, zoom and orbit on a CSS 3D stage, with separate curves for pan, zoom and rotation;
  - `toScreen` to anchor screen-space things to world points;
  - `camSmear` (blur from the camera's own speed);
  - `safeBox` (vertical: top 12 %, bottom 20 % reserved for platform UI).
  - Screen shake is **deprecated**: "give a landing weight by the object's own settle".
- **Transitions ("turns"):**
  - The join carries the subject; otherwise use a hard cut on a musical event.
  - Library: Iris (log-space growth, the old shot scales up and blurs), Tiles, Push with smear, ZoomThrough (log zoom into
    an element, then a landing blur), Flood (a ground grown from an object), TileFlip.
  - **Never a cross-fade, never a flash.** At the switch frame the whole frame is covered.

### Motion graphics and effects
- **"Effects with a job."** Each world gets one texture family.
- **Glow/bloom** only on a nameable light source, in its own hue (a blurred screen copy at 0.30–0.45).
- **No vignette, no grain on flat grounds, no soft-bloom grounds.**
- **Studio `fx.py` compositor** (NumPy/OpenCV, premultiplied):
  - `coarse_cut`: a resolution cut;
  - `Front`: an advancing matte;
  - `split`: open a seam;
  - `bands`;
  - `Transfer`: ink particles moving from one shape to another;
  - `rack`: focus;
  - `stamp`: images passing with a shutter;
  - `spill`: light on contact, spread in linear light.
- **Library catalogue** (TSX): LightSweep, Bloom, DotScreen, ChromaHit, MorphBox, GradeResolve, ShimmerText, GlyphSheen,
  PenMarks and more.

### Text
- **Type is an event:** one or two arrival styles per film.
- **Never fade text alone.** Words cut on, or combine opacity with a move, blur or mask.
- **Front-load every move:** 50–80 % of the travel in the first 1–2 frames, then a critically damped re-centre.
- **Reading time:** words/3 + 0.5 s.
- **Not allowed:** tracking that closes, punctuation animations, a typing burst, blurred ghost copies.
- **Exits leave on motion,** not by fading while rising.
- **Studio tools:** `lettering.py` and `kinetic.py` (Skia/HarfBuzz measured baselines, word/image exchanges).

### Audio
- **Sound design doc** with measured numbers:
  - dry events decay in 60–180 ms;
  - effects sit +3 to +9 dB over the bed;
  - the main hit is at most +12 dB, and nothing goes over +14 dB;
  - a breath gap before the hit;
  - a designed silence at the opener, the turn and the ending.
- **Master:** −14 to −19 LUFS, true peak ≤ −1 dBTP.
- **Studio tools:**
  - `rhythm.py`: pulse and onset landmarks for cutting to music;
  - `listen.py`: an equal-loudness A/B listening room;
  - `sound.py`: a cue grid and credits.

### Rendering and quality tricks
- **Sub-frame motion blur** (`stage.py`):
  - `shutter_times`: a 0.42 shutter, opening on a cut's first frame so there is no double image;
  - `sample_count`: the number of exposures follows the pixel travel;
  - `expose`: accumulation in **linear light**;
  - discrete edits are latched to the integer frame.
- **Review tools:**
  - `tempo.py`: finds the weak, static seconds;
  - `review.py`: export cadence, loudness and peaks;
  - `study.py`: motion and scale studies of a reference.
- **Remotion master:** CRF 16, BT.709. One render at a time, half size while iterating.
- **Rubric checks** (`taste.md`): no stray slivers after a turn, no one-frame pops, nothing left over from the old scene,
  motion blur only on the thing that moves.

## Ours vs theirs (the gaps that matter for the user's bar)

| Area | Ours (main, before this study) | Cinetic | Gap |
|---|---|---|---|
| Shot change | 0.25 s **linear** opacity ramp on the incoming shot, fixed (`engine.js render`) | covered-frame turns, never a cross-fade | short and abrupt; ghosts when subjects overlap |
| Camera | one cubic in-out over the whole shot, **clamped**, linear zoom | keyed, log zoom, `live` idle, `carry` | camera parks at both ends, so the incoming shot is **frozen during its dissolve** and holds look dead |
| Fast motion | sharp frames: rain sheets jump 50 px/frame, sinks and throws strobe | shutter blur on fast moves only | strobing reads as "glitch" |
| Callout text | `fade` = 0.35 s opacity + 24 px rise; `slam` = shake | cut-on, front-loaded settle, exit on motion | text looks faint for the first 0.3 s; shake is cheap |
| Grounds | a `-vig` vignette rect on every shot; grain now off | no vignette, flat clean grounds | review the vignette against the bright-palette rule |
| Idle life | characters: seeded noise ✔; camera: none | `live` on every hold | add camera idle |

## Adopt list (ranked by visual impact ÷ effort)

| # | Technique | Impact | Effort | Where it plugs in | Status |
|---|---|---|---|---|---|
| 1 | **Soft transitions:** eased (smootherstep), longer (0.6 s) dissolves; a **dip** for joins where the same character or position sits on both sides (no double image) | high | low | `engine.js` `xfade()` + `render()`; `compile.py` `transition`/`xf`/`cut: dip`; `fastrender/compose.mjs` `planShot` | **built (opt-in)** |
| 2 | **Camera that never parks:** a velocity-floor ease that keeps moving through dissolves (`carry`), log-space zoom, `live` idle drift | high | low | `engine.js` `camU()`/`camLive()`; `compile.py` `camera:` | **built (opt-in)** |
| 3 | **Sub-frame motion blur:** n exposures over a 180° shutter, linear-light average, never across a hard cut, overlays sharp | high on storms, throws, falls, rain, whirl | low code; 4× raster time | `fastrender/render.mjs` chunk worker (`subTimes`, ffmpeg `tmix`); `story.py render` (`motion_blur:`) | **built (opt-in, native only)** |
| 4 | **Text that lands:** `rise` callout (cut on in 0.1 s, critically damped rise with half-life 0.09 s, exits accelerating up) | med–high | low | `explainer.py` `renderX` | **built (opt-in `fx: rise`)** |
| 5 | Replace `slam` shake and shot `shake` fx with weight from the object's own settle plus `back` overshoot; keep shake only for storm hits | med | low | `explainer.py` slam branch; `engine.js` shakes | todo |
| 6 | Adaptive shutter: samples from per-frame travel (`sample_count` idea). Render 1 sample when nothing moves fast, which cuts the 4× cost to ~1.3× | med (speed) | med | `render.mjs`: compare sub-frame plans, skip identical | todo |
| 7 | Bloom / light in its own hue on holy moments (blurred screen copy at 0.35–0.45, never white on colour); god-ray `rays` gets a soft bloom | med | low–med | `engine.js` FX.rays, `compile.py` defs | todo (check native filter support) |
| 8 | Turns that carry the subject: iris from a light source, zoom-through into a window or door, a log-space Flood from a verse card | high | med–high (needs a mask/clip in native) | new `engine.js` turn types + `fastrender` clip support | later |
| 9 | Keyframed camera (`cam: {keys: [[t, x, y, z], ...]}` with a monotone `chain` spline) instead of only start→end | med | med | `compile.py` shot cam + `engine.js` | later |
| 10 | QA: `tempo.py`-style weak-seconds report (changed pixels at 200 ms spacing), plus a 10 fps join strip around every shot change | med (catches dead holds) | low | `story.py qa` | later |
| 11 | Audio numbers: SFX +3 to +9 dB over the bed (hits ≤ +12 dB), tails < 400 ms, a breath gap before the hit, true peak ≤ −1 dBTP | med | low | `compile.py` sfx mix, `story.py qa` | later |
| 12 | Drop or soften the per-shot vignette rect (Cinetic: never), in line with the bright-palette rule | low–med | trivial | `compile.py` `{sid}-vig` | needs the user's eye |

Philosophy clash, noted on purpose: Cinetic bans cross-fades; our user asked for soft transitions. The reconciliation:

- use smooth dissolves only where the two pictures don't overlap a subject;
- use a dip (or, later, a subject-carrying turn) where they do;
- keep camera motion running through every join so it never reads as a slideshow.

## What we built (commits a2be32f, 88c29ac, 5d1cdba)

All opt-in. **With no new keys, output is pixel-identical:**

- 9 x12 frames rendered natively with the old and the new code matched byte for byte;
- `story.py build` on x19 (copy): lint OK;
- the new-key variant passes parity with HyperFrames (SSIM ≥ 0.995 on dip, dissolve, rise and camera frames).

```yaml
transition: {d: 0.6, ease: smooth}          # dissolve length + smootherstep (default 0.25 s linear); type: dip makes all soft cuts dips
camera: {ease: carry, live: 4}              # never-parking camera (log zoom on), 4 px idle drift
motion_blur: {samples: 4, shutter: 0.5}     # native renderer only; ~4x raster time
shots:
  - {id: x, cut: dip, xf: 0.5, ...}         # per shot: dip and/or own dissolve length
callouts:
  - {fx: rise, text: "MATTHEW 14", ...}     # new text preset
```

**Before/after: x12-peter-water, 2.5–12 s.** "Before" is today's rule #2 recipe: `grain: false`, `twos: false`, default
dissolve into the mountain shot. "After" adds the keys above, `cut: dip` on hook→sinkhook (both Peter), and `rise` instead of `fade`.

- **Callout (7.65 s):** before, "MATTHEW 14" is still ghost-faint 50 ms after it starts. After, it is fully legible and already
  landing. This is the clearest win.
- **Fast sink plus rain (6.5 s, full-res crop):** before, the rain dashes are crisp and Peter is razor sharp while dropping
  ~10 px/frame, which strobes in playback. After, the rain streaks and Peter's vertical travel carry natural blur, and the
  captions stay sharp. Static areas are unchanged.
  - Cost: 7.5 s window, raster 9.7 s → 30.5 s.
  - A full 90 s ship would go from ~2.5 to ~5–6 min until adaptive sampling (#6) lands.
- **Same-character join (3.3 s):** the hard cut becomes a 0.6 s dip, so no double Peter. It dips to the **black** stage. In
  the bright palette, keep dips short (0.4 s) or add a stage colour later.
- **Scene change (7.0 s):** the 0.6 s smooth dissolve is softer, but it **doubles the time two centred faces overlap**
  (Peter and Jesus). Use `cut: dip` (or a camera offset) when subjects share the frame centre.
- **Camera:** with `carry`, both shots move during the dissolve, and the camera no longer stalls at shot ends.
  It is subtle in stills; watch the clip.

Side finding: `render.mjs` given a **relative** build path writes overlay sprite paths fastraster can't open, so captions
and callouts silently vanish. `story.py` always passes absolute paths, so production is fine. Fix: `path.resolve(build)`.

## Integration plan
1. **Next project (no engine risk):** set `transition: {d: 0.5, ease: smooth}`, `camera: {ease: carry, live: 3}`, use `fx: rise`
   for reference and title callouts, and `cut: dip` (0.4 s) on joins where the same character or centre framing sits on
   both sides. Check with the usual preview sheet and the 10 fps join strips.
2. **Motion blur on storm or action stories only** (x12-type), `motion_blur: {samples: 4, shutter: 0.5}`. Watch the ship
   time, and use `shutter: 0.35` if faces look soft.
3. When the x21/x26 branches are merged: unify the transition API. Use x26's `transition: {type, d}` + `xf`, which these
   prototypes already follow; add `dip` and `smooth` to x21's `cut:` set (dissolve, flash, whip, hard).
4. After 2–3 posts with no complaints, **make them the defaults**:
   - Change the `xfade`/`camU` defaults and the `fade` → `rise` mapping in one commit.
   - Re-ship one old project to compare.
   - Update FAST.md's rule #2 recipe and LESSONS.
5. Build #6 (adaptive shutter), then #5 (no shake), #7 (hue bloom on rays) and #10 (weak-seconds QA).
6. Later: #8 subject-carrying turns (an iris from the light source, a dive through a door). These need clip/mask support in
   fastraster and a parity check.
