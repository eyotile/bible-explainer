# x44-too-busy "Too Busy": session log

Build agent inside the Biblyn ROOT session (batch 7, Jan 1 2027). Remakes the FLOW of viral blueprint CT2 ("the excuse, four
times": a refusal to Jesus at 0.0 s, repeated four times, a wordless montage of the day piling up, a collapse, the person gives up,
Jesus's short invitation, a hug, the verse card). Lines, characters and drawings are ours; Jesus speaks only Matthew 11:28 (KJV, exact,
checked with tools/verse.py). Built the x42 way: `rig2: false`, no arm acts, gestures only from drawn poses. Spend pre-approved (cap 38).

## Brief and script
- Coordinator task + shared brief (agent_common.md incl. sibling lessons) + planning handoff x44.md. Script adopted as written; only
  change: Kai's 5th line is read "I can't... do this anymore." (caption shows "I can't do this anymore.").

## Decisions and why
- **Poses:** reused `kai_sit` (bed edge, desk chair, couch; phones lie on the bed/couch, never in a hand, so no `kai_phone_sit`:
  saved 6 cr), `kai`, `jesus_still`, `jesus_sit` (on a stone planter ledge whose blocks match its painted stones), `jesus_sit_bed`
  (on the x48 bed edge) and `kai_jesus_embrace` (x52) for the hug. One new pose: **`kai_collapse`** (6 cr, shared): sitting on the
  floor, knees up, head in both hands, eyes closed.
- **kai_collapse lip sync without a seam:** the old rig always tilts the head a little (noise), and here the hands are ON the head, so a
  normal head ellipse would tear at the wrists. Its rig.json head ellipse covers the WHOLE figure and the neck pivot is near the floor,
  so head tilts gently rock the whole pose (like the existing lean) and the mouth overlays still lip-sync. The raster cutter needs a
  non-empty body part, so art.svg ends with a 4x4 px rect at 1% opacity at (0,0), outside the ellipse. Checked at full size: clean.
- **Story staging:** Jesus is in EVERY scene waiting (bedroom by the nightstand, street, bus-stop ledge, desk, couch, and in the
  montage), which makes the payoff typed line "HE WAITED / all day long" land over the hug. Same bedroom morning -> 23:40 -> night
  floor -> sunrise hug (x48 room phases), so the day closes where it opened.
- **Set (tools/svgkit/scenes_x44.py, code-drawn, free):** morning/dusk street with Kai's front door, bus-stop sign and a stone planter
  ledge; x45 study with an analog wall clock re-drawn at 9:30 / 12:45 (continuity with the typed times); x45 dining room as the living
  room; props `x44_couch`, `x44_chair`. Montage phone = x52 phone + bubbles (notifications slide up from behind the input bar).
- **Reel look:** cinematic preset, wipes between framings (montage every 1.48 s), a whip into the street, a hard punch cut into the
  collapse, a wipe that reveals Jesus sitting beside him on the same set, beam + glows, typed clocks 7:00 / 12:45 / 18:20 / 23:40,
  typed "HE WAITED" (gold key word), flash into the hug, verse card over the x48 morning sky (mid layer, so the push reads).
- **Music:** Suno take B re-cut (work/make_bed.py): as composed to the punch (18.9 s), hard drop to -22 dB under the collapse line,
  the take's warm entrance re-enters at 22.3 s so its bloom lands on the hug. Gain -13.5 dB -> gap 16.6 LU.
- **SFX (synth, free, library/sfx/x44_*):** door slam, traffic bed, phone alarm, accelerating clock ticking, notification pop; plus
  library heartbeat, riser, impact, shimmer, bell on "rest", cymbal/sparkle into the hug.
- **Engine:** `--engine hf` (phone text inside scenes + typed callouts followed by wipes).

## Problems and fixes
1. Build KeyError 'body' for kai_collapse (whole-figure head leaves the body empty) -> invisible 1% speck in art.svg.
2. Street sky black: X48._grad returns only the gradient def -> added the rect.
3. 7:00 typed over the phone header -> moved to y 700 (empty screen area); 9:30 / 12:45 over the wall clock -> y 800.
4. Ship #1 full-size: phone on the bed sat right beside Jesus's hand in the close-up (read as floating) -> moved it left on the quilt;
   the room -> street wipe showed two half-Jesuses (same screen position) -> whip instead; at 18:20 Kai walked across Jesus -> Kai
   starts left of Jesus and exits left.
5. Ship #2 full-size + segment renders: Kai's "I'm late!" exit only started at the wipe -> exit from the last word, shot 0.35 s longer;
   Jesus cut off at 18:20 -> camera right; montage clocks still fading at the next wipe -> end 0.5 s before the cut.

## Final result
- `svg/build/busy_post.mp4`, 37.3 s, HF render. QA ALL PASS: -15.5 LUFS, TP -4.0, gap 16.6 LU, 22.5 cuts/min, 10 scenes / 6 moods.
- motion_check: median diff 7.33, near-still 6.4%.
- Thumbnail `svg/build/busy_thumb.jpg` ("NOT NOW, JESUS", Matthew 11:28, collapse two-shot); `work/caption.txt`, `work/social.md`. Not posted.
- Credits 20.36 of 38 (voices 2.36, Suno 12, kai_collapse 6).
- Full-size checks: first 3 s at 4 fps, 1 fps over every shot (ship #1 and #2), the changed shots again on ship #3, 5 fps segment
  renders of the door exit and the dusk walk, crops of Kai's head in the collapse (lip sync, no seam) and Jesus's robe/hair.

## Lessons
- A pose with hands on the head can still lip-sync on the old rig: make the head ellipse the whole figure with the pivot near the
  floor (the tilt becomes a gentle rock), plus a 1% speck so the body part exists.
- A wipe between two shots where a character stands at the same screen position shows two half-characters: use a whip/dissolve there.
- A phone lying on a bed can read as floating when it sits level with a seated character's hand; keep props clear of hands in close-ups.
- Walks out of frame must start on the last word, not near the cut.
