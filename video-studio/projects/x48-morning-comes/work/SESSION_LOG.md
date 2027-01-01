# x48-morning-comes "Morning Comes": session log

Build agent inside the Biblyn root session. Remakes the FLOW of blueprint AN3 "night that won't end" (323K, 15.1% likes): despair
said aloud to Jesus by name at 0.0 s with the words typed huge over the sky, a question-led Jesus, a short pushback, a Ps 30:5 quote
card as the turn, the person's small yes-question, a bookend to the opening frame, Jesus's shortest lowest line, verse card.
Our own character (Leah), our own art, scenes, lines and music. Not posted.

## Brief and decisions
- Followed the shared brief (agent_common.md, incl. the sibling lessons added mid-build) and the planning handoff (x48.md).
- **No moving arms (user rule, Jan 1):** `rig2: false`, no arm acts at all; every gesture is a drawn pose. Head life only
  (`secondary: {nod: 0.3}`), lip sync on both speakers.
- **Cast:**
  - `leah_sit` (NEW, 6 cr, approved optional pose): Leah sitting with her knees hugged to her chest, image-to-image from
    leah/art.png. Used in every Leah shot, sitting on the bed right under the window, so the hook, the despair shots and the
    bookend share one place and one pose (no standing-to-sitting jump). Traced with the detailed vtracer settings (close-ups).
  - `jesus_sit_bed` (NEW, free): a copy of `jesus_sit` with the painted stone block recoloured to the bed's blue quilt, so he
    sits on the bed edge instead of on a rock in a bedroom. Reads as a blue cushion at the bed edge (not perfect, acceptable).
  - Both rigs have no `arms` (sibling lesson: no arm-cut hairline).
- **Scene:** new free `tools/svgkit/scenes_x48.py`: one bedroom with a big window (room night / sunrise / morning), an outside
  sky (night / dawn) with her house and its one lit window, and a morning verse card; far (window view) / mid (wall, window,
  curtains, fairy lights) / near (bed, lamp, floor) layers. Moods x48_night (contains "night", so `lights: auto` lights the lamp
  and her window), x48_dawn, x48_sunrise, x48_morning: deep-blue night but bright blue-violet wall, then warm gold.
- **Voices:** ElevenLabs v4, Sarah = Leah (stab .45-.5), George = Jesus, one job per line (9 lines, 3.8 cr). Lines cut per role
  with dialogue.py; canon.py restores the exact script/KJV text ("alway" was transcribed "all way").
- **Music:** Suno V6 (12 cr), take a, started 0.5 s in so its lift lands on the turn (16.5 s) and its second rise on the bookend.
  Gain -18.5 dB -> voice gap 17.8 LU.
- **Cuts (12 shots, 17.5/min):** hard open; short light-seam wipes on speaker changes (same set, so no dissolve ghosting);
  a 0.5 s wipe into the turn (night sky); a 1.0 s MATCH dissolve night sky -> dawn sky (same camera, no handheld: the stars fade,
  the sky lightens, the house stays put); dissolve into the sunrise room; wipe into Leah close; wipe back to the hook framing
  (bookend, "MORNING COMES" typed); wipe to the two-shot for "I am with you alway"; dissolve into the card.
- **Reel look:** typed "THIS NIGHT / WON'T END" (key NIGHT gold) over the sky; lamp glow via lights auto; the Ps 30:5 clause as a
  `words` quote card lighting word by word; rays + horizon glow at dawn; beam through the window at sunrise and in the morning;
  typed "MORNING COMES"; small gold KJV reference on every Jesus line; verse card Lamentations 3:23. Light leaks off (close-ups).
- **Engine:** `--engine hf` from the start (type callout followed by a wipe = the known native parity bug), so no parity line.
  Native segment renders (render.mjs --start/--end, 8-20 s each) for every full-size check between ships.

## Problems and fixes
1. **Framing (build 1):** puppets at scale ~1 are small against a room drawn at frame scale; medium shots needed z 2.1-3.0
   (Leah .9 x z 3 = 2.7, under the 3x raster limit).
2. **Hair seams on both speakers (full-size check #1, 2 fps 1:1 head crops):** a dark arc at Leah's temple and a blue
   (background) crescent in her hair on talk tilts; a thin arc in Jesus's hair at the left temple. The old rig turns a head
   ellipse that was narrower than the crown hair. Fix per puppet: (a) head ellipse enlarged so it holds ALL the crown hair and
   meets the silhouette only where the side hair edge is vertical (leah_sit cx 375 cy 250 rx 175 ry 165; jesus_sit_bed cx 375
   cy 150 rx 128 ry 140; widths measured per row from the alpha), so a tilt slides the edge along itself; (b) the sibling's
   `fill_head_hole.py` (copied to work/) fills the body's head hole with nearest body colours so no background shows. NOTE: any
   rig.json edit changes the raster stamp and re-cuts body.png, so re-run ensure_rasters + the fill after EVERY rig edit.
3. **Dots at the mouth corners:** the mouth cover (rx 22) was narrower than the painted smile; rx 30.
4. **Blink lids too small:** an eye-white crescent stayed visible in blinks (both puppets); eye centres re-measured and eye_r
   raised (Leah [19,17], Jesus [15,13]).
5. **A mote on her hair in the close-up:** removed motes from close-ups.
6. **Sun behind her head** (sunrise hidden behind Leah, morning sun glowing at her crown): suns moved into the gap between the two.
7. **Night -> dawn dissolve ghosted the house:** the incoming shot's `xf` runs BEFORE its `from` (dissolve = [from - xf, from]),
   so a 1.1 s dissolve swallowed the whole 1.15 s night shot and the two cameras differed. Fix: night 15.75-17.5, dawn from 17.5
   with xf 1.0, dawn's first camera = night's last, handheld 0 + `lock: true` on both.
8. **Jesus half out of frame on "I am with you alway":** one long pull-out from the bookend framing was still mid-move when he
   spoke. Split into a 1.2 s bookend hold and a wipe to a two-shot.
9. **motion_check near-still 15.6% -> 10.8%:** the dawn sky and the card were too still; stronger pushes, handheld 1.5 on the card,
   a beam and denser motes on the card. (Final numbers below.)

## Final result
- `svg/build/morning_post.mp4`: 37.8 s, 19 MB, HyperFrames render. QA ALL PASS (-14.1 LUFS, TP -1.2, voice gap 17.8 LU,
  19.1 cuts/min, every word captioned, 4.6 s held after the last word). motion_check median 6.43, near-still 7.4%.
- Thumbnail `svg/build/morning_thumb.jpg` (Leah close under the stars, "THIS NIGHT WON'T END", Psalm 30:5 tag).
  `work/caption.txt`, `work/social.md`. Not posted.
- Full-size checks: 2 fps 1:1 head crops of the first 3 s (every ship), of both Leah close-ups, both Jesus mediums and
  the blinks (zoomed 3x); 1 fps full frames of the whole video (ship #2 and final); 4 fps strips of the night->dawn dissolve
  and of the bookend/two-shot; the thumbnail.
- Credits: 21.80 of the 24 cap (leah_sit 6.00, Suno 12.00, ElevenLabs 3.80).
- New shared puppets in brand/puppets/: `leah_sit` (raster body.png hole-filled), `jesus_sit_bed` (free recolour, hole-filled).
- Shared code touched: new `tools/svgkit/scenes_x48.py` only (no engine change).

## Lessons
- **Old-rig head ellipse for long hair:** contain the whole crown and cross the silhouette only where the hair edge is vertical
  (measure the alpha width per row), plus fill the head hole. Re-fill after any rig.json edit (stamp -> re-cut).
- **A `jesus_sit` in a modern room:** recolour the stone block (low-saturation pixels below the hands) to the set's seat colour
  for free instead of paying for a new pose.
- **Dissolve timing:** `xf` on the incoming shot runs before its `from`. Give the outgoing shot at least xf + 0.6 s, and for a
  match dissolve start the incoming camera where the outgoing one ends, handheld 0.
- **One long camera move over a reveal line** can leave the speaker half in frame when he speaks; hold, then cut.
