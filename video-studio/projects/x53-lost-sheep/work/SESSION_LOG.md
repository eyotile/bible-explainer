# x53-lost-sheep "The One": session log

Build agent inside the Biblyn ROOT session (batch 7, Jan 1 2027). A young man alone at night believes he has gone too far for God;
Jesus tells the parable of the hundred sheep (Luke 15:4-6); the shepherd goes into the thorns and the dark until he finds the one
and carries it home; Kai looks up: "...Me?"; card Luke 19:10. Built the x42 way: `rig2: false`, no arm acts, gestures only from
drawn poses, reel look. Every line, character and drawing is ours; Jesus speaks only exact KJV.

## Messages and what I did
1. Coordinator: "Build reel x53-lost-sheep ... handoff x53.md ... REUSE kai_sit ... jesus_still ... make sure the shepherd reads as Jesus ...
   or frame it as 'Jesus's story' with the narrator" + sibling lessons (push blends like a dissolve -> wipes; no light straight behind
   a modern head; a dissolve's xf runs before `from`; smooth skies barely register in motion_check).
   -> Read agent_common.md, FAST.md, the end of LESSONS.md, x51/x52 (same-day models), adopted the handoff script as written.
2. agent_common.md changed mid-build (x49 lesson: long hair shows crescents on the old rig even at nod 0) -> hit it on Jesus's close-up
   and fixed it (below).

## Decisions and why
- **The shepherd is NOT drawn as our Jesus** (headcloth, brown vest, lantern). So the parable is framed as Jesus's story, four ways:
  the narrator says "Jesus once told a story..."; the typed headline THE ONE carries the sub "A STORY JESUS TOLD"; Jesus is on screen
  (lip sync) for the whole of Luke 15:4; a gold label "JESUS'S STORY · THE SHEPHERD" sits on the search shot. For Luke 15:6 the
  shepherd walks home while Jesus's voice says "Rejoice with me;" (the shepherd does not lip sync George's voice), then a wipe to
  Jesus himself saying "for I have found my sheep which was lost" - so the claim lands on Jesus without pretending the shepherd is him.
- **Reuse, 0 new art:** kai_sit on a stone ledge (ledge top 1549; feet = 1549 + 151*scale), jesus_still -> jesus_still_fill (below),
  shepherd_search, shepherd_shoulders, lost_lamb, plus the shared x47 bust `kai_tear` (face up, a tear) for a 1.5 s WORDLESS look-up
  beat after "...Me?" (kai_sit's painted head is bowed, so `look y=-6` could not make him look up; kai_tear is static, so it gets no words).
- **Lost lamb in the wide hills** is drawn into the mid layer (a small white sheep alone on the rocks, with a glow), not a stage puppet,
  so it doesn't slide against the hills during the camera move.
- **Insert while Jesus speaks:** the flock on the hills during "doth not leave the ninety and nine in the wilderness," then a wipe back to a
  closer Jesus - two framings of Jesus separated by an insert, no same-character dissolve.
- **Transitions:** wipes between framings, a whip into the search, a flash (xf 0) from the dark thicket into the golden road home.
- **Light:** beams come from the upper left/right, never straight behind a head; the glow on Kai's look-up sits at his cheek side.
- **Voices:** ElevenLabs v4, Eric narrator, George Jesus, Liam Kai; one job per line, all in parallel. Voice peaks limited before the mix
  (+10 dB, alimiter 0.45). Music: Suno take A (quiet hook, rise under the card), +5 dB over the card, gain -9 dB -> 16.7 LU gap.
- **Engine:** `--engine hf` from the start (typed headline followed by a wipe = known native bug).

## Problems and fixes
1. **Scene layer naming:** I first gave scenes a bottom "sky" layer under "far"; compile.py bakes the layer NAMED "far" as an opaque JPG,
   which would have covered the sky. Renamed: far (sky, .15), back (.3), mid, near.
2. **Jesus close-ups blurred and drifting:** the close-up scene x53_teach_cu had no depth-1.0 layer; characters are put in the LAST layer,
   so Jesus sat in "mid" (depth .6): DOF blurred him and he parallaxed with the hills (camera y moves also did almost nothing to him).
   Added a near layer; the framing then behaved as expected.
3. **Jesus hair seam at 2x close-up:** pale crescent/white line at the hair edge on talk nods (old rig head ellipse vs long hair). The x49
   fill (nearest colours inside art.png's silhouette) left a ragged stair-step fringe on this traced puppet (art.png silhouette != traced
   art.svg). Better fix, free: `work/underlay_head.py` bakes a static copy of the puppet's OWN head.png under body.png, so a tilt shows
   matching hair/outline at the rim. New shared puppet `jesus_still_fill` (copy of jesus_still + underlay). Clean at 1:1 on 9 talk frames.
4. **QA FIX: 3-line caption** (53 chars) -> caption_words 8.
5. **motion median 4.84** -> bigger camera moves on the quiet shots (hook, Kai CUs, lamb, Jesus CU, card), more night motes: 5.71.
6. **Kai bust bottom edge visible** in the look-up shot -> bigger scale (1.5) with feet below frame.
7. **social.py dropped the Luke 19:10 paragraph and miscounted hashtags (8)** in social.md -> fixed by hand (re-applied after each thumbnail run).
8. **Thumbnail:** first crop put the title over his mouth -> zoom 1.15 focused lower so the face sits above the title.

## Final result
- `svg/build/lostsheep_post.mp4`, 44.9 s, HF render. QA ALL PASS: -14.6 LUFS, TP -5.5, gap 16.7 LU, 17.4 cuts/min, 9 scenes, 5 moods.
- motion_check: median diff 5.71, near-still 0.4%.
- Thumbnail `svg/build/lostsheep_thumb.jpg` ("TOO FAR GONE?", Kai looking up with a tear, Luke 15:4 tag); `work/caption.txt`, `work/social.md`.
- Credits 17.26 of 25 (ElevenLabs 5.26, Suno 12.00, art 0). Not posted, not committed.
- Full-size checks on the final file: 4 fps over the first 3 s, 1 fps over the whole video (every character shot), 1:1 crops of Jesus's
  head on 9 talk frames (pre-ship snapshots of the same build), Kai's head in the hook, both shepherd heads.

## Lessons
- In a scene module, the bottom layer must be named "far" (it is baked opaque), and EVERY scene that holds characters needs a depth-1.0
  layer as its last layer, or the characters join the last layer's depth (blur + parallax). Close-up backdrops are where this slips.
- Old-rig hair seam: baking the puppet's own head raster under the body (work/underlay_head.py) beats the art.png nearest-colour fill on
  traced puppets (no fringe). Candidate for a raster option.
- A wordless reaction pose (kai_tear) right after a one-word line is a cheap way to get a look-up the bowed seated pose can't do.
