# Hands & arms: deep-dive audit + research + fix plan (2026-12-31)

## Root cause (audit of x30-x43, frames verified on x42/x43)
Every arm/hand/prop glitch comes from moving a cut-out of ONE flat painting further than the painting allows:
there is no painted torso behind the arm, no shoulder/elbow overlap, and the hand exists only in its hanging pose.
Second cause: props/targets placed where no painted hand is. The "35°" rule lived only in LESSONS, nothing enforced it.
Proof: hands_audit_arms.jpg, hands_audit_head_props.jpg.

| # | Glitch | Cause | Status |
|---|---|---|---|
| A | arm torn off, hand left on jeans (x43 r1) | kai rig2.json arm poly off 20-40 px; rig_check tiles 260 px | fixed for kai; check gap open |
| B | torn shoulder, thin stretched sleeve (x43 r2) | rig2.js pose() has no shoulder clamp; engine actions use absolute angles (point 82°, raise 165°) | OPEN (fundamental) |
| C | elbow nick, hard torso line | rig2.py cut() joint disc + solid fill | open, minor |
| D | hand stops ~110 px short of handle (x43 34 s) | ik() straightens silently when out of reach | open |
| E | old-rig crown seam on nod (pre-Dec-30, x42 50.9 s) | ellipse head cut | fixed by rig v2 (cinematic) |
| F | dark crown sliver above Jesus on nod (x43 16.8 s) | rig2.py gives crown rows to body; rig_check never tests headY | OPEN |
| G | prop on an open painted palm / floating (x42 5 s) | no painted closed hand; hold falls back to a chest point | partly (manual rule) |
| H | arms frozen on 70/78 puppets | only 8 puppets have cuttable arms | fundamental |
| I | arms flap like wings on walks | WALK.normal ±22° | partly (stroll exists, not default) |
| J | yell/shout swing a free arm across others | both arms to absolute 40° | workaround |
| K | kneeling/leaning puppets cut at frame / head bend | rig centre ≠ visible figure | partly |
| L | props baked into art | one painting per pose | fundamental |

Risky acts on painted puppets: point, welcome, hammer, wave, cheer, raise, throw/whirl, flap, run, walk normal/happy/march,
shout/yell, unbounded reach, hold without a rigged hand, pray/phone, fall/lean on kneelers, cinematic nod on Jesus.
Safe: talk, look, happy, sad, fear, laugh, nod (not Jesus until F), shake_head, shiver, hop, float, dizzy, walk stroll/tired,
hand_chest (fixed poly), reach ≤ ~25-35°, swing (props).

## What the professionals do (research, sources in the report)
Toon Boom Harmony (hand drawing libraries + patch articulations), Adobe Character Animator (arm groups with ~10 arm/hand
positions, auto-swap), Live2D (separate parts per arm pose), Spine (limbs split at joints + patches + mesh), Moho (switch
layers + smart bones). Shared rule: **SWAP DRAWINGS for big pose changes; rotate/mesh-deform only for small moves inside a pose.**
Ruled out: Meta AnimatedDrawings (tears arms touching the body), ToonCrafter (512x320), diffusion animators (drop hands, slow),
image-to-video for every shot (hand wobble, identity drift, breaks lip sync) — at most 1 hero shot.

## Plan
1. **Guardrails (free, code):** clamp rig v2 arms to painted angle ±35° and make action targets relative to the painted pose;
   lint warning/fail for reach out of range, hold without a rigged hand, big arm acts on cut-out arms; stroll = default walk
   for rig v2; fix Jesus crown sliver and add the nod to rig_check; rig_check tiles ≥600 px + full-size per-arm crops; QA
   frame check of the first 3 s and every arm act at full size.
2. **Pose library (the real fix):** once per character, AI image edit of the base painting, "same character, same canvas,
   change ONLY the arms to <pose>" (point, reach, wave A/B, blessing, arms open, pray, arm out at shoulder height, hold).
   Python aligns each to the base (ECC), keeps torso+arms from the variant, keeps our rigged head (lip sync, head bend
   unchanged), auto-rejects drift (SSIM on legs, colour on clothes). Engine: `pose: point` swaps with a 1-2 frame soft
   blend/anticipation. Hand-shape sheet (open, point, fist, grip) for props held in a real hand.
3. **Small life motion:** ±8-15° skinned sway inside each pose (mesh skin, later), never big rotations.
4. **Optional:** one image-to-video hero gesture per reel.

## Prototype (needs the user's yes on credits)
One character (Kai, then Jesus), 6 poses via Nano Banana edit (~4 credits each), auto-align + drift score, a 10 s test clip
(idle -> point -> wave A/B -> walk up + hand on a shoulder -> idle) side-by-side with the current rig. Pass = no shoulder seams,
correct hand in every pose, ≤1 regeneration per pose, lip sync unchanged.
