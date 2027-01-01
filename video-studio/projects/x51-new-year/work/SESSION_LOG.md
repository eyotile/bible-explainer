# x51-new-year "Afraid of the New Year": session log

Build agent inside the Biblyn ROOT session (batch 7, back to the x42 method: rig2: false, no arm acts). Remakes the FLOW of a fresh
@christthroughai New Year reel (fear line to Jesus at 0.0 s, wordless montage of last year's hard days, Jesus's answer, hopeful image,
verse card). All lines, characters and drawings are ours; Jesus speaks only exact KJV. Spend pre-approved by the user in the root chat (cap 23).

## Brief and script
- Brief: /tmp/.../b7/agent_common.md (no moving arms, full-size frame check, deliverables) + the coordinator's task.
- The planning session's script (handed over by the coordinator) was adopted as is: hilltop at dusk on Dec 31 with far fireworks,
  Kai's two lines, a Jesus beat, MARCH / JULY / OCTOBER montage, Jesus answers (Hebrews 13:5 excerpt, Matthew 28:20 excerpt),
  Jan 1 sunrise with "2027", verse card Deuteronomy 31:8. KJV checked with tools/verse.py (all three).

## Decisions and why
- **New pose `kai_sit`** (6 cr, shared in brand/puppets/kai_sit for siblings x45/x46): Kai's own art as the reference, seated on an
  INVISIBLE seat (no bench drawn), forearms on thighs, hands on knees painted in, head bowed, face visible. Generic: put any bench, ledge,
  chair or bed edge behind him; seat line is ~151 px above the feet at scale 1. rig.json: head ellipse covers all hair
  (cx 394, cy 170, rx 112, ry 125), eyes/mouth set by eye, height 420 (head size matches standing kai).
- **MARCH scene:** a low grey stone ledge in the park so kai_sit sits on it and jesus_sit's own painted stones read as part of it.
- **JULY:** Kai standing beside a taped box (box drawn into the floor layer, so it never floats), Jesus in a warm-lit doorway.
- **OCTOBER:** a short lateral `walk style=tired` for both (stroll is defined only inside the r2 markers, so with rig2: false it
  would fall back to the normal walk with big arm swings).
- **`jesus_still`** (new puppet dir, free): a copy of `jesus` whose rig.json has no `arms`. With the old rig the painted arms are cut
  into separate parts, and the cut edge shows as a faint vertical hairline + tick on the robe at full size. We use no arm acts, so the
  arms don't need to be parts: the copy renders the painting in one piece.
- **Voices:** ElevenLabs v4, Liam (Kai, stability .45) and George (Jesus), one job per line. Liam read "Jesus..." with a natural 0.8 s
  breath. "alway" transcribed as "all way"; canon.py merges it back.
- **Mix:** voice peaks limited before the mix (volume +10 dB, alimiter 0.45) so the final single-pass loudnorm can reach the target;
  music gain -10.5 dB. Result -15.6 LUFS, TP -5.8, gap 15.4 LU (both inside QA limits; a louder bed would break the gap check
  because it measures the whole bed stem, including the wordless stretches).
- **Music:** Suno take A (steadier arc); no dips needed.

## Problems and fixes
1. **QA FIX loudness -16.5 LUFS** (ship #1): the voice had a 14.5 LU peak-to-loudness ratio, so loudnorm hit the -1.5 TP ceiling.
   Fixed with a peak limiter on vo.wav (PLR 10.2) and +1.5 dB music. ffmpeg acompressor `makeup=10dB` did nothing useful here
   (makeup is linear); the simple gain + alimiter worked.
2. **Kai hair seam in the close-up** (ship #1, 3.8 s): a background-coloured crescent through his hair at every head move (old rig cuts
   a rigid ellipse; hair outside it stays behind). A sibling enlarged kai/rig.json's head ellipse at the same time (cx 380, cy 103,
   rx 96, ry 99 now covers all hair); I verified with a 6.4 s segment render at full size (clean) and enlarged kai_sit's ellipse too.
3. **Jesus arm-cut hairline** (ship #2): fixed with `jesus_still` (above).
4. **Callouts over the next shot:** MARCH/JULY stamps were still fading over the following shot. Rule: callout `to` + 0.3 s before the
   cut. Shortened the subs and moved every `to`; also "2027" ghosted over the verse card (to 21.0).
5. **Verse card path looked broken:** the mid-layer path piece and the near-layer path (flat top edge) drifted apart with parallax.
   Removed the mid piece, tapered the near path to a point at the horizon.
6. **Motion median 4.77 (< 5):** bigger camera moves on the montage, answer, dawn and verse shots, handheld 1.1 -> 5.4.
7. **Thumbnail:** the first pick (t=1.0) caught a half-typed "DEC 31 · 11:58 P|" and cropped Kai; re-picked t=17.4 with the tag
   matching the on-screen reference (Matthew 28:20).

## Final result
- `svg/build/newyear_post.mp4`: 25.37 s, native render. QA ALL PASS (-15.6 LUFS, TP -5.8, gap 15.4 LU, 23.7 cuts/min, 7 scenes,
  5 moods). Parity PASS (mean SSIM 0.9950, min 0.9934). motion_check: median 5.4, near-still 5.9%.
- Full size checked: the first 3 s at 4 fps, 1 fps over the whole video (every character shot), crops of Kai's head in the
  close-up (10 frames) and Jesus's sleeves.
- Thumbnail `svg/build/newyear_thumb.jpg`, caption `work/caption.txt`, social `work/social.md`. Not posted, not committed (root commits).
- Credits 19.57 of 23 (kai_sit 6.00, Suno 12.00, ElevenLabs 1.57).

## Lessons
- **Old rig + painted arms:** a puppet whose rig.json has `arms` shows a hairline at the arm cut at full size even when the arms never
  move. For no-arm-act posts, use an armless-rig copy (`jesus_still`) so the painting renders in one piece.
- **Old rig head:** the head ellipse must contain ALL hair, or every nod/look opens a crescent. Check each new pose's ellipse on a
  magenta render before the first ship (took 1 min for kai_sit).
- **Loudness on short reels with long wordless stretches:** limit voice peaks (PLR ~10) before the mix; raising the bed trips the gap check.
- **Segment renders** (`node tools/fastrender/render.mjs <build> out.mp4 --start a --end b`) took 35 s for 6.4 s and were the fastest
  way to verify a rig fix at full size.
- `rm -f "$VAR"/*` is blocked by the harness: extract check frames into a fresh directory instead.
