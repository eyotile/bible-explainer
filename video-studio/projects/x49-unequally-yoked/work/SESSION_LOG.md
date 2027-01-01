# x49-unequally-yoked "But He's Good": session log

Build agent inside the Biblyn root session (Jan 1 2027). Remakes the FLOW of AJ2 "the dating dilemma" (viral_blueprints.md):
dilemma hook with a built-in defence, probe, context, Jesus grants a point, pushback, two reframing questions, second pushback,
the firm line, the admission, the verse as the verdict, end card. Lines, character and art are ours; Jesus speaks only exact KJV.
Script, cast, voices and shot plan came from the planning session's handoff (b7/handoff/x49.md). Spend was approved in the root
chat (cap 24 credits), so there was no approval wait.

## Decisions and why
- **Cast:** `leah_still` (new, free: a copy of `leah` with its head hole filled, see Problems) + `jesus_still` (sibling's armless-rig
  copy of `jesus`). `rig2: false`, no arm acts at all (user rule Jan 1). Life comes from the camera, wipes, reel look, beam/glow,
  gentle head life (`nod: 0.35`) and lip sync.
- **Voices:** ElevenLabs v4, Sarah = Leah (stability .45), George = Jesus, one job per line (13 jobs). George's KJV was slow, so
  the Jesus track got `atempo 1.07` before transcription. ASR heard "Lovest" as "Love is"; canon.py merges it back.
- **Length 76.6 s, not the planned 55-62 s:** the script's KJV (Luke 14:28, Matthew 6:33, 2 Cor 6:14) is long. Gaps are already
  0.8-1.4 s. The user's standing rule is 60-120 s, so I kept every line instead of cutting scripture.
- **Music:** Suno take A (69.6 s) already dips at 55 s and resolves on a D pedal from 56 s. The cut is 7 s longer, so make_bed.py
  repeats the D-pedal swell on the beat grid (librosa beat period 0.488 s, chroma confirms D): a[0:62.46] + a[56.12:62.46] +
  a[59.05:end] with 0.25 s crossfades, plus a 7 dB dip under "That's... really hard to hear." No second Suno (cap).
- **Set:** new code-drawn park at golden hour (tools/svgkit/scenes_x49.py): wide, mirrored reverse angle, soft close-up backdrops
  (sun on either side), a cool variant with the sun behind a cloud for the admission. Verse card reuses x42_card.
- **Shots (14):** wide two-shot hook with a push to Leah; Jesus/Leah close-ups cut on each change of speaker with 0.35 s wipes
  (alternating direction); a reverse two-shot for "lovest thou me more than these?"; a wider sunlit shot with a beam for Matthew
  6:33; Leah's admission on the cool backdrop; a tender two-shot for John 13:7; a flash cut into the verdict close-up with beam +
  glow; a wipe to the card. 11 cuts per minute.
- **Graphics:** small gold reference labels on every KJV line; typed "CAN TWO WALK TOGETHER?" (key word gold) on Amos 3:3; stamp
  "COUNT THE COST" on Luke 14:28; rise "SEEK YE FIRST"; strike "LIGHT + DARKNESS" -> "NO COMMUNION" on 2 Cor 6:14; verse card.
- **Engine:** `--engine hf` from the start (type callout followed by a wipe = the known native parity bug), so no parity line.

## Problems and fixes
1. **Ship #1 QA FIX:** a 61-char caption phrase wrapped to 3 lines -> `caption_words: 6`.
2. **Full-size check #1:** the path in the wide park ended in a curl sticking up above the lawn (fixed: tapered path that ends
   behind a low hedge drawn with one merged outline); the strike callout sat on Jesus's head (y 360 -> 265); Jesus's open hand
   touched the frame edge in both two-shots (characters moved left, zoom eased to 1.22-1.34).
3. **Jesus hairline:** a faint dashed line across his hair tips at both shoulders in every frame, independent of breath/look
   (tested with 3 native variants). Cause: the old rig cuts the painted arms into separate parts. Fixed with the sibling's
   `jesus_still` (no `arms` in rig.json).
4. **Leah hair crescents (caught at ~1:1 on 2 fps head crops, ship #2):** thin pale arcs through her long hair on some talk
   nods. The old rig turns a rigid head ellipse; her hair runs far outside any ellipse (to y 390 on the left), and the engine's
   micro tilts (2.6 deg noise) happen even at `nod: 0`, so turning the head off was not possible. A bigger ellipse would have put
   the seam on the sweater. Fix: new puppet `leah_still` whose `raster/body.png` has the head hole filled with the nearest body
   colours inside the painted silhouette (alpha = the art's antialiased alpha), so a tilt shows hair, never background.
   Script: `work/fill_head_hole.py <puppet>` (run after ensure_rasters, before the sway strips are cut). Verified with a 7 s
   native segment render at 2 fps and a 3x zoom of the crown.
5. **Light leaks off** (`leaks: 0`): sibling lesson, they read as stains over hair in close-ups.

6. **Hook push clipped Jesus's open hand at the right edge (3-5.5 s), seen on the full 1 fps pass of ship #3:** characters moved
   left (Leah 330, Jesus 700) and the push eased to z 1.04-1.16; verified with native segment renders before ship #4.
7. **The strike beat was invisible (ship #4):** the strike fired at the END of "darkness", 0.15 s before the callout ended at the
   card. Now it strikes at the start of "darkness", NO COMMUNION shows for ~0.7 s, and the card starts 0.6 s later (77.1 s total).

## Final result
- `svg/build/yoked_post.mp4`: 77.1 s, HF render (ship #5).
- QA ALL PASS: -14.4 LUFS, TP -1.4 dBFS, voice gap 17.0 LU, 11.0 cuts/min, captions max 2 lines, complete ending.
- motion_check: median diff 5.52, near-still 5.4 %.
- Full-size checks: first 3 s as full frames (ship #3, #4, #5); the whole video at 1 fps as 2x2 crops at 0.84x (ship #3, same
  build as the final except the hook framing and the last 2 s); 2 fps head crops of Leah and Jesus close-ups; the hook at 6 frames
  after the reframe; the strike/card frames of the final file.
- Thumbnail `svg/build/yoked_thumb.jpg` (Leah, "BUT HE'S GOOD", 2 Corinthians 6:14 tag). Caption `work/caption.txt`, `work/social.md`.
- Credits 21.86 of 24 (ElevenLabs 9.86, Suno 12.00); no art. Not posted, not committed (root does both).

## Lessons for next sessions
- **Long-haired puppets on the old rig show pale crescents in the hair even at `nod: 0`** (the engine's micro tilts are always
  on). A bigger head ellipse only moves the seam onto the clothes. Filling the body's head hole with nearest body colours
  (work/fill_head_hole.py on a copy of the puppet) fixes it for free; use the art's antialiased alpha or the crown gets jaggy.
  Candidates: any long-hair/veil puppet used with rig2 false (mary, hagar, ruth, woman_*). It could become a raster option.
- **KJV runs long:** a 13-line AJ2 script with Luke 14:28, Matthew 6:33 and 2 Cor 6:14 lands at ~77 s, not 55-62 s. Plan
  length from the character count (~14 chars/s for George at 1.07, ~15 for Sarah) plus gaps, and size the Suno duration from that.
- **Too-short Suno bed:** extend it on the beat grid (librosa beat_track + chroma to find a tonic pedal) with 0.25 s crossfades.
- **Strike callouts:** `at:` the START of the struck word, and leave >= 0.7 s for the `then` line before the cut.
- **Open-armed Jesus in a two-shot or a push:** his hands reach ~170 stage px right of his x at scale 1.15-1.25; keep
  x + 170 inside cam.x + 540/z at the END of the push.
