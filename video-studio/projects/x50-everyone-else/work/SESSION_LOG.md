# x50-everyone-else "Everyone Else": session log

Build agent inside the Biblyn ROOT session (batch 7, Jan 1 2027). Remakes the FLOW of AJ3 (viral_blueprints.md, "why should I,
when everyone..."): rule-challenge hook at 0.0 s, Jesus's probe, "missing out" in three short lines, Jesus's second question,
pushback (my body, my choice), dignity and purpose, pushback 2 (what if I love her), the firm counsel, pushback 3 (what if I
already failed), the grace line, the verse spoken, end card. Every line, character and drawing is ours; Jesus speaks only exact
KJV. Script, cast and shot plan came from the planning session's handoff (b7/handoff/x50.md); spend pre-approved in the root chat
(cap 23), so no approval wait. Built the x42 way: `rig2: false`, no arm acts, gestures only from drawn poses.

## Decisions and why
- **KJV** (all checked with tools/verse.py): John 21:22 clause "what is that to thee? follow thou me." (first letter capitalised
  as a sentence start on screen), Mark 8:36, Matthew 19:4 clause, Matthew 19:5 clause, John 14:15, Matthew 5:8, John 8:11 clause,
  1 Thessalonians 4:3 (narrator + card). **Added** the end of Matthew 19:5, "and they twain shall be one flesh?", so the planned
  ONE FLESH callout is actually spoken and the KJV question ends where the verse ends (+0.4 credits, +2.5 s).
- **Voices: ElevenLabs** (Liam = Kai as in x43/x51/x52, George = Jesus, Eric = narrator as in x42), one job per line, 14 jobs.
  Estimated from earlier logs at ~0.0112 credits/char (839 chars ≈ 9.4 + rounding) → 9.76 actual; with Suno 12 = 21.76 of 23.
  George's track got atempo 1.04. K5 (quiet) recorded at stability .6 and lowered 3 dB in the track after the peak limiter.
- **No new art** (as planned): Kai standing = `kai`, quiet beat = shared `kai_sit` on the x52 bench prop, grace reaction = shared
  `kai_tear` (close-up, eyes up, one tear) under the narrator's verse, Jesus = `jesus_still2` (see problems).
- **Length 75 s** (handoff ~65 s): the KJV lines are long and George reads slowly; gaps already 0.5-1.0 s. Within the 60-120 s rule.
- **Music:** Suno take A already had the planned arc (near-silence at 48-51.5 s, swell on the beat at 52.31 s). The dialogue ran ~6 s
  later, so make_bed.py repeats 8 beats (6.13 s, librosa beat grid 0.766 s) of the firm section: a[0:40.10] + a[33.99:end]. The dip
  now sits under K5 + the wordless hold (54-57.6 s) and the swell lands on "Neither" (58.4 s). Gain -8 dB → 17.0 LU gap.
- **Set:** new `tools/svgkit/scenes_x50.py` (free): park on a hill path with the x52 bench (sun high on the LEFT, away from heads),
  close-up backdrops with the sun on either side, a soft variant (sun behind a cloud) for the confession, a gold variant for grace,
  and a sunrise hilltop (wide, close-up, golden) for "what it was made for", the narrator wide and the card.
- **Shots (15, 12 cuts/min):** MCU punch-in hook with typed EVERYONE ELSE IS (ELSE gold); Jesus MCU push; Kai with stacked stamps
  MISSING OUT / MOVED ON / LAST ONE; wide two-shot with grow LOSE HIS OWN SOUL? (riser in, taiko on "lose"); Kai CU; whip to the
  sunrise hilltop for the narrator; Jesus on the hill (MADE ON PURPOSE); hill two-shot (ONE FLESH); Kai CU; Jesus CU with glow
  (PURE IN HEART); Kai sits on the bench in soft light (heartbeat, near-silence, 1.5 s hold); wipe to gold light, Jesus beside the
  bench, bell + sparkle on "go, and sin no more"; kai_tear CU; golden hilltop wide; verse card over the golden hill. Wipes between
  every character framing (alternating direction), no push cuts, dissolve only into the card.
- **Engine:** `--engine hf` from the start (type callout followed by a wipe = the known native early-shot bug), so no parity line.

## Problems and fixes
(see "Final result" for the last round)
1. **Full-size check #1 (ship #1, QA already ALL PASS):**
   - **Jesus crown seam in every close-up:** a notch/tuft at the top of his hair on talk nods. jesus_still's head ellipse is cut at
     0.96, whose top (y 33) is below the crown (y 31), so a sliver of crown hair stayed in the body. New puppet `jesus_still2`
     (same art, armless rig like jesus_still): head cy 150, ry 135 (0.96-cut top at y 20, holds all crown hair row by row), then
     `work/fill_head_hole.py jesus_still2` (x49's script) so tilts show hair, never background. jesus_still itself was left
     untouched because siblings may be mid-check with it.
   - **Dots at Kai's mouth corner while talking** (kai and kai_sit): the mouth cover was narrower than the painted smile line
     (kai smile x 367-408 vs cover 370-412; kai_sit 385-417 vs 388-421). Shared rigs edited in place: kai mouth cx 388 rx 20;
     kai_sit mouth cx 401 cy 268 rx 16. Backups: scratchpad/x50/rig_before/.
   - **kai_sit stray hair bits** beside the head on nods: hair was up to 8 px outside the head ellipse at rows 80-128. kai_sit head
     now cx 396 cy 165 rx 122 ry 128 (checked row by row against the alpha).
   - **Broken hill path:** a mid-layer path piece and the near path drifted apart with parallax (scroll-like curl). One near-layer
     path tapering to a point at the crest (x51's lesson, again).
   - **Hard-edged beams:** narrow beams (w0 200-240) read as flat translucent panels/columns on bright skies. Hill shots use a glow
     at the sun + rays instead; Jesus beams widened (w0 560, w1 1300, op .24-.26).
   - **Callouts over Jesus's head** (MADE ON PURPOSE, PURE IN HEART at y 330) and reference labels touching his crown: callouts moved
     to y 1190 (over the robe, above the captions) and the CU cameras lowered ~170 px of headroom.
   - **Jesus's open hand cut by the frame edge** in the three two-shots: characters moved inward, zoom end eased.
   - **Hook was a full shot, not an MCU:** z 2.25-2.7 now; headline moved to y 215 to clear his hair.
2. **Full-size check #2 (ship #2):** crown, mouth dots and kai_sit hair fixed (4x crops). Left: the tapered hill path read as a
   pointed tongue on the card, and Jesus's open hand still touched the frame edge in two two-shots. Fix: path top 60 px wide under a
   crest lip (lawn edge redrawn over it with a soft line, so the path goes over the hill); two-shots moved in again (Jesus x 760-775,
   zoom end 1.24-1.28). Verified with 5 one-frame native segment renders before the last ship.

## Final result
- `svg/build/everyone_post.mp4`: 75.14 s, HyperFrames render. QA ALL PASS: -14.2 LUFS, TP -5.8, gap 17.0 LU, 12 cuts/min, 9 scenes,
  4 moods, captions 2 lines max. motion_check: median 5.72, near-still 0.9%.
- Full size checked on the final: first 3 s at 4 fps, 1 fps over every shot (75 frames), 4x crops of Jesus's crown in both CU shots,
  kai_sit's head during the confession, Kai's mouth in the hook; earlier rounds also 10 Kai face crops.
- Thumbnail `svg/build/everyone_thumb.jpg` (kai_tear at 63.4 s, "EVERYONE ELSE IS DOING IT", tag 1 Thessalonians 4:3),
  `work/caption.txt`, `work/social.md` (social.py dropped the card verse and printed "hashtags (8)" for 4: patched by hand).
- Credits 21.76 of 23 (Suno 12, ElevenLabs 9.76; no new art). Not posted, not committed (root commits).

## Shared files changed (for the root)
- NEW `brand/puppets/jesus_still2` (free): jesus_still with head cy 150 ry 135 + filled head hole. Fixes the crown notch that
  jesus_still shows on close-up nods; recommend it over jesus_still for any Jesus close-up.
- EDITED in place: `brand/puppets/kai/rig.json` (mouth cx 388 rx 20) and `brand/puppets/kai_sit/rig.json` (head cx 396 cy 165 rx 122
  ry 128; mouth cx 401 cy 268 rx 16). Backups in scratchpad/x50/rig_before/. Strict improvements for rig2: false builds.
- NEW `tools/svgkit/scenes_x50.py` (park on a hill path, sunrise hilltop).

## Lessons
- **The old rig's 0.96 head cut:** check the ellipse at 0.96 of its radii, not at full size: a crown 2 px above the cut stays in the
  body and shows as a notch on every nod in close-ups (jesus_still). Check row by row against the art's alpha.
- **Mouth covers:** measure the painted mouth line; the cover (1.18 x rx) must reach past both smile ends or a dot shows at the
  corner whenever the mouth opens (kai, kai_sit).
- **Beams on bright skies:** a narrow beam (w0 ≈ 200) reads as a flat translucent panel; use a glow at the sun + rays, or w0 ≥ 500, op ≤ .26.
- **Paths:** one near-layer path that runs up to a crest line drawn over it; never a separate mid-layer piece, never a pointed tip.
- **Long KJV + George** runs ~15% over the blueprint timing; plan the Suno arc for the longer cut or extend it on the beat grid.
