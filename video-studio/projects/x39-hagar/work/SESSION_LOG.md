# x39-hagar "Thou God Seest Me": session log

Child session of the root (batch 5). Brief: Hagar in the Beersheba wilderness, the empty bottle and the hidden well,
narrator plus lip-synced KJV lines, 4 s verse card Genesis 16:13, share line "Send this to someone who feels unseen."

## User messages (verbatim) and what I did
1. "yes, go ahead with the kie jobs" (answer to the quote: 3 puppets 18 + Gemini voices ~2.96 + Suno 12)
   → ran GPT Image 2 puppets hagar, hagar_sit, ishmael (18.0 credits, all good first take) and the Suno V6 score
   (12.0 credits, two 110 s takes). All Gemini TTS jobs failed with "generate task timeout" (21 tries over ~28 min, no charge).
   Built the puppets with make_puppet.py, fixed the rigs by eye on a grid, checked the cut-outs on green.
2. "Use ElevenLabs voices" (answer to the fallback quote: ElevenLabs v4, Eric / Sarah / River, ~10.2 credits)
   → generated narrator (Eric, 6.50), Hagar (Sarah, 1.12), angel (River, 2.69) = 10.31 credits; levelled to −16 LUFS,
   transcribed, assembled with dialogue.py, built, checked, shipped.
(Stop-hook messages asked to commit and push; committed, push returned 403 as the brief said it would, not retried.)

## Decisions and why
- Cast: new Hagar (standing), Hagar seated with the empty water-skin (her weeping pose), new Ishmael (a teen "lad"), existing angel.
- Voices: ElevenLabs v4 after Gemini was down ~30 min (LESSONS: stop after ~30 min, ask). Eric = batch-3 narrator,
  River = batch-3 angel, Sarah = new voice for Hagar (record it in voices.md for reuse).
- Pacing: ElevenLabs reads faster than Gemini (dialogue 76.6 s), so beats were lengthened (wordless weeping 6.5 s,
  3 s before the well reveal, 2 s before the memory whip and before "Thou God seest me") → 88.35 s total.
- Captions forced to exact script text (`work/canon.py`) so KJV punctuation is word for word ("fear not; for", "Thou God seest me").
- Root lessons applied: `camera handheld 1.25 / handheld_cu 1.0`, `secondary {breath 1.6, sway 1.5, nod 1.3}`,
  `cut: dip xf .5` between character shots, `cut: flash xf 0` on punch cuts, root compile.py fix 165b800 (music under the verse card).
- Heaven→lift is a `flash xf 0` push-in, not a dip: a dip between two white-sky shots made 5 brightness jumps in one second.
- Music take A, `gain_db −10.5` → voice-over-music gap 17.6 LU.

## Problems and fixes
- Gemini TTS outage (generate task timeout, no charge) → ElevenLabs v4 with the user's yes.
- Transcriber invented a word ("angel", p = 0.002) in a pause → removed from tx_narr.json before dialogue.py.
- Native render had NO captions or callouts: with a relative build path, overlays.mjs stores relative sprite paths and fastraster
  joins them onto the build dir, so every overlay image fails to load silently (parity then failed at 0.958 and ship fell back to the
  slow hf render). Fix: ship with an absolute yaml path after deleting `.fastrender-cache/{ovl-*,sprites-*}`. Reported to the root.
- QA flashes (5 jumps in 1 s) at the heaven→lift dip → flash xf 0.
- `welcome` act holds the mouth open (mouth 2), so the angel looked like he kept talking after his line → welcome ends 0.2 s after his line.
- Wind streaks read as scratches → removed wind from the hook and weeping shots.
- Seated Hagar cut by the left frame edge in the rack-focus shot → moved her in, camera starts further right.
- Angel tiny under a big empty sky → heaven camera z 1.3–1.5, lift z 1.6–1.85 (a push-in across the cut).
- First ship was killed by my own 10 min background timeout (rack-focus shot is slow) → ran with a 2 h limit.
- motion_check needed OpenCV → `pip install opencv-python-headless`.
- `push` cuts blended two framings of Hagar (ghosting) → `dip xf .5` (walk→sun, fill→sight).
- Edge cuts: Hagar/Ishmael started half outside the right edge in the walk shot; the sun shot's tilt from the sky had Hagar rising
  in from the bottom edge and the water-skin cut at the right → all moved inside the frame, tilt starts lower.
- social.py wrote the thumbnail under tools/svgkit/ when `--video` was relative (it runs node with cwd tools/svgkit) → absolute path.

## Final result
- `svg/build/hagar_post.mp4`: 88.37 s, 47.9 MB. `story.py qa`: ALL PASS (flashes 2, worst 1/s; voice over music 17.6 LU;
  −14.9 LUFS). Parity PASS (mean SSIM 0.995, native render). motion_check: median diff 5.73, near-still 0.5%, 11 shots.
- Thumbnail `svg/build/hagar_thumb.jpg` ("She felt unseen", Genesis 21, the weeping close-up at 29.5 s). `work/caption.txt`, `work/social.md`.

## Credits
Puppets 18.00 + Suno 12.00 + ElevenLabs v4 10.31 = **40.31 credits** (cap 45). Gemini: 21 failed jobs, 0 credits.

## Lessons for next sessions
- **Always pass ABSOLUTE paths to `story.py build/ship`**, or native renders silently drop all captions and callouts (see above).
  If you already rendered with a relative path, delete `.fastrender-cache/ovl-*` and `sprites-*`.
- `welcome` (open hands) and `happy` set an open mouth: end them with the line on any character who stops speaking while on screen.
- A dip to black between two bright white-sky shots fails the flash check; use flash xf 0 there.
- ElevenLabs v4 voices are ~15% faster than Gemini: plan longer pauses or the post lands under 85 s.
- `tools/social.py --video` must be absolute too.
- Give `story.py ship` a long background timeout (rack-focus shots draw live at ~2 s/frame).
