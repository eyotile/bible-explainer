# x43-two-doors "Two Doors": session log

Child session of the root. Remakes the FLOW of the most-viewed reel studied (two doors: a young man demands Jesus open a shiny door,
Jesus offers a plain one). All lines, characters and drawings are ours, and Jesus speaks only exact KJV. It is the first post on rig v2.

## User messages (verbatim) and what I did
1. (Root brief arrived as the session's first message: script draft, rules, rig v2 plan.) → I read FAST, the LESSONS x42 section and the x42 project,
   checked the e-series (code-drawn only, so no modern young-man puppet existed), verified all 5 KJV refs, started TIMING.md, and quoted about 22 credits (cap 25).
2. "Yeah" → I ran all 11 kie jobs at once, made the Kai puppet and rig v2, built the voices, scenes and YAML, shipped 3 times, then made the thumbnail, caption, social text and this log.
(Stop-hook messages asked me to commit and push, and I did. Root message: rig v2 is on main (a055e24); I merged it before building.)

## Decisions and why
- **New puppet `kai`** (6 cr): an original modern young man (mustard hoodie, jeans, white sneakers), drawn in the Jesus puppet's style, arms hanging clear of the body, empty hands (root's rig v2 advice). Code-drawn e-series people would clash with the PNG Jesus.
- **Voices:** ElevenLabs v4. Liam for Kai (brisk, young; stability .45), George for Jesus. One job per line, 9 lines, 3.35 cr. "alway" was transcribed as "all way"; canon.py merges it back.
- **Timing:** 0.7-0.8 s gaps, a 2.0 s breath before John 10:9, a 1.7 s gap for the wordless point, then 4.2 s wordless door and garden and a 4.2 s verse card. Total 41.5 s.
- **Layout and staging:**
  - Gold door on Kai's right, so his native facing (three-quarter right) looks at it. Kai uses arm B to reach `gold.handle`.
  - Kai is flipped (-1) in close-ups and the two-shot, so he faces Jesus.
- **Plain door:**
  - Built as two props: the frame, with light and a green path inside, and the leaf, hinged at its right edge.
  - The new `swing` act squashes the leaf toward its hinge, so it opens with no pop.
  - Kai reaches `pleaf.handle` (arm B) and Jesus reaches `pleaf.push` (arm A) together, then the leaf swings.
- **Crack:** a prop that grows from x=0 with `swing to=25`, revealing black inside. The gold door's glow flickers, with a shake, x43_crack SFX and a heartbeat.
- **Labels:** "MY PLAN" on a gold-door insert and "HIS WAY" on a plain-door insert (reel-look `type` callouts with a gold key word), plus small KJV reference labels.
- **Cuts:** 16 shots (23.2 per minute), mostly 0.35 s wipes, flash cuts into the turn and the garden, and one whip.
- **Garden:** a lateral walk along a winding path with scattered flowers and trees, rather than the top-down shot in the brief. Puppets cannot scale with depth while walking, so a top-down shot or a walk into the distance would float.
- **Thumbnail:** the hook frame (Kai's hand on the gold handle, Jesus beside him), "WHICH DOOR?". The brief's three-element composition (plain door included) doesn't exist as one frame in the video.

## Problems and fixes
- **Rig check, first pass:** PASS, but the pose sheet showed sleeve slivers left on the body in hand-to-chest, because the arm poly was too tight on the outside. I moved the outer points 16 px out and the hand 12 px down, and started `torso_edge` at y 238.
- **Arm B on big raises:** shows a gap at the shoulder (the known rig v2 limit). I kept every arm move short and mid-height.
- **Jesus `point`:** does not read on his rig, because the rest pose already has open arms. I replaced it with `reach to=60:1180 arm=A`: a target out of reach gives a straight pointing arm.
- **`yell`:** sets shA/shB to 40° and swung Kai's free arm across Jesus (the thumbnail showed it). I removed `yell` from Kai.
- **Native parity FAIL:** min SSIM 0.77 at 10.37 s. Native draws the next shot (point) about 0.3 s early, while HF still shows the gold insert at the type callout's end. The final file is the `--engine hf` render (no sub-frame motion blur). I reported this to the root.
- **Framing:**
  - Jesus was clipped at the left edge in the hook and the defiant walk: I moved him in for the hook and dropped him from the walk.
  - Jesus was clipped on the right in the door-open push-in: I eased the zoom to 1.08-1.13.
  - Captions sat over the glossy gold insert: I lowered and shrank the door so the captions sit on the floor.
- **Mix:** the first build had a gap of 10 LU. Gain -14.5 gives a 17.2 LU gap.

## Final result
- `svg/build/doors_post.mp4`: 41.5 s, 21.5 MB, HF render.
- QA: ALL PASS (-15.4 LUFS, TP -1.4, gap 17.2 LU, 23.2 cuts per minute, rig check PASS for kai and jesus).
- motion_check: median diff 7.67, near-still 9.4%.
- Character speech is 100% of speech (no narrator, per the brief).
- Thumbnail: `svg/build/doors_thumb.jpg`. Text: `work/caption.txt` and `work/social.md`. Not posted.
- **Credits:** 21.35 in total (Kai puppet 6.00, Suno 12.00, ElevenLabs 3.35).

## Lessons for next sessions
- **Rig v2:**
  - A new puppet's rig2.json takes about 2 minutes from the `--grid` image if you read the grid labels. Make the arm poly generous on the outside, or sleeve slivers stay behind on the body.
  - `point`, `welcome` and `raise` barely show on Jesus, because his rest pose is already open-armed. Use `reach to=<far point>` for a clear point (out of reach means a straight arm).
  - `yell` and `shout` move both arms on rig v2 puppets. On a character whose other arm is busy (reach) or near someone, use `talk` alone.
  - `reach … to=<prop>.<anchor>` works on props (anchors are in the prop's units, scaled by its place scale).
- **New engine act `swing`** (inside the r2 markers, so old pages stay byte-identical): `<prop> swing a b to=.12` squashes a prop toward its x=0 hinge (door opening). `to>1` from a thin start flip grows it (crack spreading).
- **Native renderer:** it showed the next shot about 0.3 s early in one place (wipe after a `type` callout). When `ship` falls back to HF once, use `--engine hf` for the re-ships: it saves about 3 minutes each.
- **Thumbnail:** look at it early. It caught an arm glitch that the 12-frame sheet hid.

## Round 2 (user feedback)
3. "No the result seems awfull the boy visuals got broken when points and all over the post check any broken visuals of the charactwr when they move or do some action"
   → **Cause:** my rig2.json arm polygons for `kai` were traced 20-40 art px off. A moving arm took only a thin strip of sleeve, it floated away from the shoulder, and the hand outline stayed painted on the jeans.
   → **Arms:** I re-traced both arms from zoomed `--grid` crops (x 150-370 and 400-620, y 150-700): shoulder, elbow, wrist and hand, a poly that follows the real sleeve and hand outline, and torso_edge on the inner sleeve line.
   → **Walk:** the walk's in-plane arm swing (±22°) made cut-out puppets flap like wings. I added `WALK.stroll` (arm .22) inside the r2 markers and used it for every walk.
   → **Checks:** a test clip of Kai's actions (rigtest/rig.yaml), checked at full size, then a full re-ship (hf). QA ALL PASS. I checked the full-size frames of every action plus 10 fps strips (the point, the door opening).
- **Lesson:** rig_check PASS is not enough. Its sheet is 260 px wide, so a broken arm still "passes". After writing rig2.json, render a 12 s test clip with reach, point, hand_chest and walk, and look at full-size frames before using the puppet in a story.
- **Lesson:** measure rig2.json points on `--grid <name> x0 y0 x1 y1` crops (2x, labelled), never by estimating from the full-body grid.
- **Lesson:** for rig v2 puppets, walk with `style=stroll` (or tired/sneak); `normal` flaps the arms.

## Round 3 (user feedback)
4. "Still bad when it stats have u looked uis hand"
   → At the start, Kai's arm was lifted almost horizontal to reach a handle at chest height. A rig v2 cut-out arm raised about 70° shows a torn sleeve edge at the shoulder, a thin pointed upper arm and an elbow bump.
   → Fixes:
     - Moved the gold door's handles down to waist height (`-h*.36`, anchor `[-41, -274]`).
     - Moved Kai next to the door (x 595), so his hand reaches the handle with about a 25° swing.
     - Replaced the "dream" point (an 82° raise) with a low open-hand `reach to=705:1425`.
   → Checked a rigtest clip at full size, re-shipped (hf, QA ALL PASS), then checked 5 fps strips of the hook and the dream gesture plus full frames across the post.
- **Lesson:** on rig v2 cut-out puppets, keep any arm within about 30° of its painted pose. Design props so they meet the hand there: handles at hip height, gestures low and forward. Never use `point`/`raise` on a hanging-arm puppet. Look at the FIRST seconds at full size, because that's what the user sees first.
