# Fast path: one post, start to finish

> **USER DECISION (Jan 1 2027): NO MOVING ARMS.** Build the x42 way: `rig2: false`, no `arms: vector`, no arm acts on puppets (point/wave/reach/hold/raise/welcome/pray/phone/shout…), gestures = drawn pose puppets only, gentle head motion (`secondary: {nod: 0.4}`), full-size frame check of the first 3 s and every character shot. Rig v2 and vector arms stay in the code but are OFF for posts.

> **SHARED POSES (Jan 1):** kai_sit, kai_bed, kai_wake, kai_dumbbell, kai_collapse, kai_back, kai_tear, kai_jesus_embrace, leah_sit, leah_still, jesus_still / jesus_still2 / jesus_still_fill (armless, head-filled: use for no-arm posts), jesus_sit_bed. Check these before paying for a new pose.

> **USER RULE (Dec 19):** posts run 60–120 s with a narrator VO plus characters who speak with real lip sync, in a bright, colourful, pleasant palette (no dim cozy grade). See LESSONS.md, "USER STANDING DIRECTION".

> **USER RULE #2 (Dec 19):** perfect animation. No glitches or scratches, accurate movement, smooth camera moves and soft transitions instead of hard cuts (about 8–14 a minute), music that follows the story, SFX only at story moments, and stunning motion graphics (animated verse cards, light rays, particles, parallax). Details are in LESSONS.md, "USER STANDING RULE #2". Recipe: `grain: false`, `twos: false`, no `cut: hard`, planted puppets with camera moves, callouts and fx on every beat, Suno-composed music (12 credits), SFX on every hit.

> **MOTION RULE (Dec 22, path A built): new projects use `motion_preset: cinematic`; check `motion_check` before ship.**
> Put `motion_preset: cinematic` at the top of every NEW story YAML (old YAMLs stay as they are and render unchanged). It turns on
> a handheld camera, depth of field, adaptive motion blur, whip blur and character life (breathing, eyelid blinks, nods on stressed
> words, robe-hem and beard sway). Before `ship`, render and run `python3 -I tools/motion_check.py <dir> <id>` (venv python:
> `/root/.cache/video-studio/venv/bin/python`): median frame difference ≥ 5, < 10% near-still. Keys and numbers: "Cinematic motion" below.

> **REEL LOOK RULE (Dec 29, user: "our next works or posts will be done like this"): new projects get the reel look from
> `motion_preset: cinematic`** (grade v2, glowing scene lamps in night/lamp/storm/dusk moods, a real typing caret). On top of
> it, every new post uses at least: one `fx: glow` or `fx: beam` payoff, one or two `cut: wipe` before/after beats, a typed
> headline with one coloured `key:` word, and `scatter:` on sparse backgrounds. Fast start: copy
> `video-studio/templates/reel_reveal.yaml` ("Reel look" below). Old YAMLs without the preset render byte-identical;
> `reel: false` gives the Dec 22 cinematic look exactly.

> **RIG V2 (Dec 30): puppets bend their head into the shoulders (no hair/veil seam) and rigged puppets move their arms**
> with `motion_preset: cinematic`. Use `point/raise/wave/welcome/hand_chest/pray` on puppets, `reach ... to=` for a hand on
> a target and `hold ... what=<prop>` for a prop in a hand; `rig2: false` = the old rig. `story.py qa` runs `tools/rig_check.py`
> on the cast. Keys and which puppets have arms: "Puppet rig v2" below.

> **VECTOR ARMS (Dec 31): `arms: vector` on a cast member (kai, jesus) replaces the painted arms with code-drawn sleeves
> and hands that bend at ANY angle (no 35-degree limit, no torn shoulder). Use it for every point/wave/reach/raise/hand on
> a shoulder. Details: "Vector arms" below. Proof: `research/vector_arms_before_after.jpg`.

> **Before writing any script:** read playbook v2 at the top of `video-studio/research/instagram_inspiration.md`. Pick a format (defiant dialogue about 32 s, KJV confession, or wordless moment), put a voice hook at 0.0 s, and use a dipping music bed at −14 LUFS.

> **QUALITY RULE FOR EVERY AD (user, Dec 19, standing):** perfect, smooth animation with no glitches, scratches or jarring cuts.
> - **Format:** 60–120 s. A narrator carries the story, the characters speak their KJV lines with real lip sync, and the colours are bright.
> - **No hard cuts.** Set `transition: {type: dissolve, d: 0.6}` in the YAML. Use `cut: push`, `cut: flash`, `cut: whip` or `cut: dip` (with `xf:` seconds) at big moments. Only the first shot is `hard`.
> - **Same character, same scene:** never dissolve between two framings of one character (it ghosts a double image). Make it ONE shot with a camera move (`cam z [1.1, 2.4]`).
> - **Sharp puppets:** keep the camera at `z` ≤ 3 on a puppet. Rasters are 3x now; at 5x they blur. Grain is now off by default (a static texture over motion reads as scratches).
> - **Lip sync must move.** Check that `~/.cache/toon` has `@anime-studio/cli` and that the build does not print "toon not available". Look at a mouth crop while someone speaks.
> - **Real score:** a Suno instrumental (`ai-music-api/generate`, model V6, `duration` = video length + 8 s, 12 credits, needs the user's yes) as `music.file`, ducked under the voice. Write the story's emotional arc with timestamps in `style`. Set `gain_db` so `mix.gap` is 16–18.
> - **Sound effects on every beat:** a swish into big transitions, impact or taiko on shocks, wind or a drone under grief, a cymbal or riser into reveals, a bell or sparkle on grace.
> - **Motion graphics:** `motion: {leaks: 0.3}` (drifting light leaks), an animated title card (`fx: grow`) after the hook, motes and rays in light scenes, and the verse card at the end.
>
> **User standard for EVERY post (Dec 19, set by the user, not optional):** the format is a narrator voice-over plus characters who speak with real lip sync, 60–120 s (2 min max). Bright, colourful and pleasant, never dim or "cozy" navy. On top of that:
> 1. **No glitches, no scratches:**
>    - Set `grain: false` (the paper grain reads as scratches) and `twos: false` (12 fps stepping reads as choppy).
>    - Never rotate a puppet into a sideways close-up; frame a lying puppet only in medium or wide shots.
>    - No props popping in from nowhere; no static flames: put `fx: fire` on campfires and `float` on large fire.
> 2. **Accurate movement:**
>    - Whenever a character changes place, pair the `move` with `walk` (use `style=tired` or `sneak` to suit the mood).
>    - Line positions up across a cut.
> 3. **No ugly cuts:**
>    - **Never dissolve between two shots of the same set, or between two shots that both show the same character at different sizes.** The 0.25 s dissolve ghosts two trees or two people. Use a clean cut, or merge the two shots into one continuous camera move.
>    - Dissolve only into or out of a shot without characters, or as a match dissolve with the character at the same place and size.
> 4. **Music that follows the story:** a continuous score whose mood changes on each story beat (`music.synth` cues), audible but ducked. Aim for a 15–16 LU voice gap, never silent.
> 5. **SFX where the story needs them:**
>    - Ambience under every place (desert wind, campfire crackle, dawn birds).
>    - Foley for actions (footsteps, thuds).
>    - A sting for each supernatural moment (shimmer, bell).
>    - Big hits for the key events.
> 6. **Motion graphics:**
>    - At least one per 15 s: a map route (`fx: map`), kinetic word stamps or slams, a growing key phrase, scripture labels, plus rays and motes for light.
>    - The camera always drifts (z or x change) on every shot.
> 7. **Before delivering, check movement at 10 fps** around every transition and move (ffmpeg strips), not only the 1-fps sheet.

Read this, `CLAUDE.md` and `LESSONS.md`. That is enough. Do **not** read old SESSION_LOGs: their lessons are already in LESSONS.md. Open one only when you copy that project's YAML as a template.

## Post quality rules (user rule for ALL posts, Dec 2026)
The user wants: "perfect animation, no glitch, no scratch, accurate movement, no graphic cut, background music that goes with the story, SFX where needed, motion graphics." Every post must meet all of these before delivery. Template: `projects/x29-psalm51/work/make_yaml_v3.py`.
- **Smooth, clean picture:** set `twos: false` (no 15 fps stepping) and `grain: false` (the paper grain reads as scratches).
- **Soft cuts:** use the default 0.25 s dissolve everywhere. Use `cut: hard` only on 1–2 punch beats (a reveal, "Thou art the man").
- **No clipped titles:** for a slam/stamp/grow title, `len(text) × 0.85 × size × peak ≤ 980`, where peak is slam 2.4, stamp 1.8, grow 1.2. Split long lines into two callouts.
- **No titles over the next shot:** a callout's `to` + 0.3 s must end before its shot's cut. Check this in the generator.
- **Accurate movement:** never `move` a character without `walk`, and no gliding animals. Keep props continuous between shots (a crown on the ground stays there). Never put a throne back or a bright prop directly behind a head: offset the close-up. Keep animals and props out of the caption band (y > 1480).
- **Lip sync:** the toon CLI must be installed (`npm install --prefix /tmp/claude-0/s/931813688050/scratchpad/toon @anime-studio/cli@0.6.2`). Otherwise mouths fall back to loudness flapping.
- **Music that follows the story:** give each beat its own `synth` mood (e.g. warm → tense → dread → sad → tears → promise → glory → end). Use `duck_ratio` ~2.5 and set `gain_db` so the gap is ~15.5–16 LU, so the bed stays audible under the voice. Use `silence` right before the biggest line.
- **SFX:** whoosh/swish on scene changes; taiko/impact/toll on a punch word; heartbeat for guilt or fear; riser into a reveal; bell/sparkle on grace. Use about one SFX every 4–6 s, never on top of a quoted verse word.
- **Motion graphics in every post:** icons (list `[icon, label, time]`, needs `from`), a map line for travel, `type` for time cards, `grey` for a sin beat, a `burst`/`sparkle` on a title, and a `words` verse (white) for the KJV quote. Add new icons in the project's `scenes_<project>.py` (`explainer.ICONS.setdefault`).
- **Check before delivery:** besides QA ALL PASS, look at a dense contact sheet (3 fps over the whole video) for clipped titles, props behind heads, lingering callouts, popping props and black shots.

## 1. Setup (preinstalled by the environment; if `vs doctor` shows a gap, run this, ~35 s, safe to repeat)
```bash
bash tools/setup.sh
```

## 2. Script and quote (one message to the user)
- Copy the closest finished project's `svg/<name>.yaml` and `work/plan.json` as the template (story: x12/x13; kids quiz: x15).
- Write `work/script.md`: hook, 5–8 beats, viewer turn, comment question, about 1:30, characters ≥ 40% of speech, KJV quotes exact.
- Quote: Gemini TTS ≈ 0.27 credits per 100 characters, new puppet art 6 credits each. Ask for one yes covering everything.

## 3. Voices (one batch)
- One kie.ai request per role, all roles started together. Plan tempo 1.08–1.15 (Gemini reads ~20% long).
- Word times for each role first: `vs transcribe assets/vo_<who>.wav -o work/tx_<who>` (run all roles at once with `&` and `wait`).
- Then assemble: `python3 tools/dialogue.py video-studio/projects/<project> video-studio/projects/<project>/work/plan.json`.

## 4. Build, look, fix (fast loop: ~20 s a build, 1 s when only the YAML changed)
```bash
python3 tools/svgkit/story.py build svg/<name>.yaml      # compile (cached) + 4 s lint + preview sheet
```
Look at `svg/build/preview_sheet.jpg`. Fix the YAML and build again. Set `music.gain_db` from the printed `mix.gap` (target 16–18) **before** rendering.
Run `story.py check` (~50 s, full layout check) only if text placement looks wrong.

## 5. Ship (one call, ~2.5 min for 90 s)
```bash
python3 tools/svgkit/story.py ship svg/<name>.yaml       # build + final render + QA + keyframes (+ parity check)
```
Read `qa_report.md` (must be ALL PASS) and look at `qa_keyframes.jpg`. Render the full video **once**; do not render drafts to check things a preview sheet shows.

**Render engine.** `ship`/`render` use the **native** engine (`tools/fastrender`, built by `tools/setup.sh`) and fall back to
HyperFrames on their own when it isn't built or fails. Native draws the scene without a browser and the captions/overlays from
Chrome screenshots taken once per look, with HyperFrames' own fonts. `ship` then compares 6 frames with HyperFrames
(`parity: PASS`, full-frame SSIM ≥ 0.98, worst frame in `svg/build/parity_worst.jpg`) and re-renders with HyperFrames on a FAIL.
- Force an engine: `--engine hf` (the reference; use it if a native frame ever looks wrong) or `--engine native`.
- Check by hand: `python3 tools/svgkit/story.py parity svg/<name>.yaml [n]`.

## Cinematic motion (`motion_preset: cinematic`, Dec 22)
One line turns it all on; any key below overrides the preset one key at a time (the story wins). Before/after:
`research/motion_upgrade_before_after.jpg`.
```yaml
motion_preset: cinematic          # new projects: always
camera: {handheld: 0.8}           # preset: ease carry, live 3, handheld 0.8 (std ~22 px sway at ~0.7 Hz, roll ~0.2 deg, zoom breath),
                                  #   min_move 0.10 + min_rate 0.02/s (tiny camera moves are stretched, up to x1.2, z <= 3);
                                  #   handheld_cu 0.7 (calmer on close-ups, z >= 1.7); 0 = locked
dof: {focus: 1.0, strength: 1.0}  # far layers blur by distance from the focus depth (stage = 1.0); `dof: false` turns it off
motion_blur: {samples: 5, shutter: 0.5, adaptive: true, threshold: 4, step: 4}   # native only; only frames that move get sub-frames
secondary: {breath: 1.35, blink: true, sway: 1.0, nod: 1.0}                      # character life; lip sync is untouched
whip_blur: true                   # `cut: whip` smears horizontally (both engines)
shots:
  - cam: {z: [1.0, 1.2], handheld: 0.3}       # per shot: calmer (or 0); `lock: true` skips the min_move stretch
    dof: {rack: [1.0, 0.35], at: ["@word", "@word+1"]}   # per shot: rack focus from the stage to the far layer
    fx: [wind 0 end s=1.5]                     # robe hems sway harder in wind (s = strength)
```
- **Cost (native, 4 cores):** x25 full 100 s render 142 s → 143–159 s; x12 (storm, falls) 125 s → 165 s. Rain alone never triggers
  sub-frames; falls, whips and fast camera do. HF renders skip the sub-frame blur (handheld, DOF, sway and whip blur still apply).
- **Parity:** cinematic x25/x12/x19/e05 PASS (min SSIM 0.9946–0.9968). Whip frames were already ~0.90–0.97 before this change (HF hides the
  outgoing shot's puppets mid-whip); `ship` samples 6 even frames, so it rarely lands on one.

## Reel look (Dec 29): glow, wipe, beam, grade v2, scatter, strike/type (`research/fb_reel_visual_tips.md`)
Name the missing ingredient instead of "make it better". Before/after: `research/reel_style_before_after.jpg`.
```yaml
motion_preset: cinematic          # turns on look + lights: auto + type_cursor (reel: false = Dec 22 look exactly)
look: {contrast: 1.06, saturation: 1.12, warm: 0.04, vignette: 0.18, brightness: 0.012}   # grade v2 (preset default);
                                  #   applied in the delivery encode (native and hf), never darker; `look: false` = off
lights: auto                      # scenes' own lamps/windows glow in night/lamp/storm/dusk moods; shot `lights: false|true`
shots:
  - cut: wipe                     # light-seam wipe: thin glowing line sweeps, new shot uncovered behind it (no blended frame)
    xf: 0.5                       #   seconds, default 0.5; `wipe_dir: -1` sweeps right to left; both engines + parity
    fx:
      - glow start end x=780 y=1222 r=170 color=#c8f4ff layer=mid     # lamp/window/halo that really glows (core + halo)
      - glow start end x=700 y=1548 r=110 refl=1552 rl=.55 core=.6     #   refl=<y>: streak on water/wet ground (rl = length)
      - glow start end x=300 y=705 r=150 flicker=1                     #   flicker=1: oil lamp/fire; layer=far|mid|near|stage|front
      - beam start end x=540 y=-160 len=2300 w0=260 w1=1000 angle=0 op=.6 motes=16 color=#fff3c8   # light shaft, sways +-2 deg
    scatter:                      # seeded instancing, sized by depth, hazed with distance; baked into the layer (free)
      - {kind: flower, n: 26, seed: 11, band: [1480, 1980], scale: [.7, 1.4], layer: near}   # tree pine palm bush rock flower grass star
callouts:
  - {fx: type, text: "YEARS BEFORE...", key: "BEFORE", key_color: gold, sub: "smaller second line", from: .., to: ..}
  - {fx: strike, text: "THROWN OUT", at: "@people", then: "NEVER OUT OF GOD'S SIGHT", then_at: "@Never", from: "@Thrown#2", to: ..}
  - {fx: rise, step: "1/6", text: "..."}         # `step:` puts a small n/N tag above any text callout; `fx: step, n: 1, of: 6` alone
```
- **Scenes declare their lights** with `scenes.light(x, y, r, color, refl=None, flicker=False)` inside the layer markup (it adds
  nothing unless `lights` is on). Done for `tent`, `stable`, `bethlehem_night` and `house_star` (every lit `_house` window),
  `fields_night`, `bedroom_night`, `house_inside`. Add them to new night/indoor scenes.
- **Wipe rules:** use it between two framings of the same set or character (where a dissolve ghosts) and for before/after beats;
  2–3 per normal story. In the reel-reveal format the wipe is the main transition. The first shot can't wipe.
- **Cost:** glows and beams are plain alpha gradients that move only by transform/opacity, so the native renderer caches each one
  once per shot. A wipe draws the seam live only during the wipe. Grade v2 is one ffmpeg filter in the encode.
- **Template (fast delivery):** `video-studio/templates/reel_reveal.yaml` is a complete "flat → fully lit" reveal: payoff first
  (1.6 s), wipe to the flat version, struck-out wrong idea, steps 1/4..4/4 that each add one ingredient (stars and scatter, lit
  windows, the star's beam, glory grade), a loop-back wipe to the opening frame, and a 4 s KJV verse card. Copy it, record the VO,
  swap the second cues for `@word` cues, build, ship.

## Puppet rig v2 (Dec 30): bending head, jointed arms, `reach`, `hold` (`motion_preset: cinematic`)
On by default with `motion_preset: cinematic`; `rig2: false` gives the old rigid-ellipse head and stiff art arms exactly.
Before/after: `research/rig2_before_after.jpg`. Code: `tools/svgkit/rig2.py` (cutter), `rig2.js` (runtime), `tools/rig_check.py`.
- **Head:** every puppet's head and ALL its hair/veil/headwear turn together; below the chin the neck, hanging hair and
  shoulders bend in 10 bands (full turn at `bend[0]`, none at `bend[1]`). Holes behind every cut are filled, so tilts never
  show the background. Tilt is clamped to the rig's `tilt` (5 deg for long hair/veils, else 8). Lip sync and blinks unchanged.
- **Arms (rigs with `arms` in rig2.json):** jesus, hagar, zacchaeus, ishmael (A+B); joseph, nathan, peter (B only: their
  other hand holds a pouch/staff/net). Head-only rig2.json (tuned bend/tilt): mary, woman_hem, mary_magdalene, simon, angel,
  elijah. Every other puppet gets the automatic head bend. A = the arm on the screen-left of the art, B = screen-right
  (a flipped puppet mirrors both). No modern young man puppet exists yet (`leah` is the only modern puppet, a woman).
- **Arm actions drive puppet arms:** `point raise wave welcome cheer throw whirl shout yell walk run hammer flap` use the
  code rig's angles; `hand_chest`, `pray`, `phone` aim the hand with IK. At rest the arm is the painted pose.
```yaml
do:
  - man reach 2.0 4.5 to=640:1180 arm=B            # stage px (X:Y; X,Y works outside a [flow, list]); eases in/out, holds
  - man reach 6.0 8.0 to=jesus.hand                # another character: .hand (nearer one) .handA .handB .head .chest
  - man reach 9.0 12 to=skin.grip elbow=out        # a prop anchor: cast `skin: {prop: waterskin, anchors: {grip: [0, -70]}}`
  - man hold 11.8 end what=skin arm=B dy=40        # the prop rides the hand (then reach somewhere to lift/carry it)
```
- `elbow=down|up|out|in` picks which way the elbow bends (rig default in rig2.json `elbow_side`); the elbow bends at most
  `emax` (150) degrees; a target out of reach is met with a straight arm.
- **New puppet (e.g. a modern young man):** `python3 tools/rig_check.py --grid <name> [x0 y0 x1 y1]` writes a gridded crop of
  art.png (labels are art px; at scale 2 one grid square = 25 art px). Write `brand/puppets/<name>/rig2.json` (format in
  `tools/svgkit/rig2.py`): per arm `shoulder`, `elbow`, `wrist`, `hand` (palm centre), `poly` (loose outside, exact against
  the torso), `torso_edge` (the torso's side line under the arm: filled solid), optional `bend`, `tilt`. Arms in front
  of the body, hands in pockets or holding a prop are hard: rig only arms whose outline you can trace.
- **Check:** `python3 tools/rig_check.py <puppet...> | --all-rigged | --cast story.yaml` poses every puppet at its extremes
  over magenta, fails on holes/cracks/rest seams and writes `research/rig_check_<date>.jpg`. `story.py qa`/`ship` run it for
  the cast automatically (qa_report line "rig check").

## Vector arms (Dec 31): code-drawn arms + hands for painted puppets (`arms: vector`, needs rig v2)
Painted arms can only be cut out and rotated; past ~35 degrees they tear at the shoulder. With `arms: vector` the puppet's
painted arms are erased once (torso inpainted behind them, its outline redrawn; cached in `raster/v3/`) and the engine
draws the arms every frame: a sleeve tube with a round elbow (hoodie: fitted + ribbed cuff; robe: WIDE bell sleeve with
cloth volume on the armpit side, a curtain hanging with gravity under a level forearm, a bell flare on a hanging arm, and
on a raised forearm the sleeve falls back to the elbow and hangs from it, bare forearm with a fold line), the torso's
shoulder "socket" drawn over the arm's root, a fixed shoulder cap whose line hides where the arm passes under it (a raised
arm flows into the shoulder line, no seam arc), and a hand from 8 drawings (+ `lay`, a flat hand draped over a shoulder).
Hands: tapered fingers built as capsule chains, cel shading on the side away from the light (face shadow tone), knuckle and
separation lines in thin ink, skin sampled from the painted FACE. Sleeve colours sampled from the painting, outline = the
art's ink and width.
Rig v2's bones, angles and IK are reused, so every arm action works at any angle. Free (no generation). Code:
`tools/svgkit/arms3.py` (removal pass, colours, markup), `arms3.js` (runtime), `tools/fastrender/arms3_pose.mjs` (check).
```yaml
cast:
  kai: {puppet: kai, arms: vector}           # without `arms: vector` the same YAML renders the rig v2 cut-out arms
  jesus: {puppet: jesus, arms: vector}
do:
  - kai point 0.8 3.0 arm=A                  # full 82-degree point, pointing hand
  - jesus wave 2.8 4.6 arm=B                 # arm up, open hand
  - kai reach 4.8 7.8 to=door.handle arm=A elbow=down   # prop anchor -> gripping hand
  - jesus reach 7 9.6 to=kai.shoulder arm=A  # NEW target .shoulder (.shoulderA/.shoulderB): top of the shoulder line
                                             # (60% from neck to shoulder joint), `lay` hand draped over, fingers down the front
  - jesus raise 9.8 12 arm=A hand=palm       # hand=rest|open|palm|point|fist|grip|flat|pray overrides the automatic one
```
- **Hands, chosen automatically:** point -> point; wave/raise/cheer -> open; welcome -> palm (up); reach to a prop anchor or a
  hand -> grip; reach to .shoulder -> lay; .head/.chest -> flat; hand_chest -> flat; pray -> pray; throw/whirl/hammer/
  run/shout/yell -> fist; `hold` -> grip; else the rig3 `rest_hand` (Jesus: palm, as painted). `hand=` on the act wins.
- **New puppet:** write `brand/puppets/<name>/rig3.json` beside rig2.json (format in `arms3.py`): per arm `style`
  (fitted|bell), sleeve half-widths `r` [shoulder, elbow, wrist], sleeve `end` point, `cuff`, `hand` [length, width], the torso
  `edge` polyline under the arm (snap it to the painted line: read dark pixels or a 2x `rig_check.py --grid` crop), and colour
  sample boxes. Bell sleeves add `hang/flare/sag/lip`, `stroke` (outline only the lower part of the edge), `pin`, `rest_hand`.
  Then `python3 tools/rig_check.py --vector <name>`: poses both arms at 18 extreme poses at FULL size (600 px tiles) and fails on
  background at a shoulder. `story.py qa` runs it for every vector-armed puppet in the cast.
- **Cost:** removal pass once per puppet (~10 s, cached). Render: about the same as rig v2 cut-out arms (14 s test clip,
  4 cores: native 32.5-33.4 s vs 34.4-39.2 s, HyperFrames 58 s vs 55 s). Parity HF vs native mean SSIM 0.997 (min 0.9965).
  Stories without `arms: vector` compile to a byte-identical story.html (13/13 checked, 7 cinematic).
- **Test clip:** `projects/_tests/vector_arms/vecarms.yaml` (+ `vecarms_post.mp4`): point, wave, walk + grip a handle,
  hand on a shoulder, blessing. Builds into the scratchpad (`out:`); delete `, arms: vector` for the before version.
- **Close-ups:** `research/vector_arms_polish_closeups.jpg` (every hand and every Jesus sleeve pose at ~2x).
- **Limits (after the Dec 31 polish):** arms are flatter/cleaner than the painted body (no brush texture); the robe's
  curtain under a forearm folded across the chest is a straight-edged panel (reads as cloth, but boxy); with both arms
  straight up the robe sleeves become long panels down the torso sides (plausible, not elegant); a few short broken line
  bits on Jesus's torso side when an arm crosses the chest; hands are cleaner than the painted ones. Only kai and jesus
  have rig3.json.

## 6. Caption
Write `work/caption.txt` for the post: the hook line, the key verse quoted exactly with "(Book c:v, KJV)" (check it with `python3 tools/verse.py "<ref>"`), one or two sentences of story, the CTA, then hashtags. No links or brand. Template: `video-studio/projects/x13-ruth-naomi/work/caption.txt`. The root uploads it to Drive with the video.

## 7. Thumbnail and social text (mandatory for every finished post)
Every post goes to Instagram Reels and YouTube Shorts, so every post ships with a 9:16 thumbnail and one short description for both:
```bash
python3 tools/social.py <project> --t <sec> --focus <x>,<y> --zoom 1.4 --title "2-5 word hook" --tag "Book 1:2" [--kids] --yt-title "Hook-style title #Shorts"
```
- Pick the frame from `qa_keyframes.jpg`: one clear face, the strongest emotion, no verse card. `--focus` is that face in the video (1080×1920 px).
- Title: 2-5 words, the hook, never a quiz answer. Kids' quizzes use `--kids`.
- Look at `svg/build/<name>_thumb.jpg` (face above the title, no stray caption text), then read `work/social.md` and fix anything that reads oddly.
- Commit both. The root uploads them to the post's Drive folder with the video.

## 8. Post to Instagram (after the user has watched it and said yes)
All Bible Explainer posts go to ONE Instagram account, **biblyn_story**, through `tools/ig_post.py` (setup and token:
`video-studio/posting/INSTAGRAM_SETUP.md`; the token is a Network secret, never ask for it).
1. Push the post, thumbnail and `work/social.md` to your branch first (Instagram reads them from GitHub).
2. `python3 tools/ig_post.py preview <project>`: show the user the caption and send them the thumbnail.
3. Ask one question: **"Post to Instagram now, or schedule it for the next 03:00 Ethiopia time (19:00 US East)?"**
   Nothing is posted without an explicit yes to this exact post. Approving the video is not approval to post.
4. Now: `python3 tools/ig_post.py post <project> --approved`. Scheduled: `send_later` a message to this session at the
   slot that runs that same command. Report the permalink.
5. If the project is already in `video-studio/posting/instagram_plan.json`, the root session schedules it: don't
   post it yourself unless the user asks. The tool refuses anything already on the account (log + live check).
6. Commit `video-studio/posting/instagram_log.jsonl` with your session log.

## 9. Finish
Write `work/SESSION_LOG.md` (CLAUDE.md format), commit, push `claude/<project>`, message `@parent`.

## What is faster now and why (Dec 2026)
| Step | Before | Now |
|---|---|---|
| Setup | ~5 min, often blocked for permission | `tools/setup.sh`, ~35 s; skipped steps cost 0 |
| Rebuild after a YAML edit | ~3 min (compile 23 s + browser check 152 s + sheet 17 s) | ~20 s; compile 0.8 s when audio is unchanged |
| Final render | ~4 min | ~3 min with HyperFrames; **~1.9 min native** (x12 112 s vs 228 s, x19 125 s vs 210 s) |
| Ship (build + render + QA) | ~4.5 min | **~2.5 min native** (x12 151 s vs 261 s, x19 156 s vs 241 s) |
| QA | 60 s | 23 s (parallel decodes) |
| Commands per iteration | 4–5 | 1 (`ship`) |
