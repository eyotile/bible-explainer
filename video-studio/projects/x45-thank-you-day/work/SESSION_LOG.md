# x45-thank-you-day "Thank You Day": session log

Build agent inside the Biblyn ROOT session (batch 7, Jan 1 2027). Remakes the FLOW of CT3 (DhTJ6_zN5-Y, "a whole day of thank-yous"):
an image hook (asleep, wakes smiling), six everyday moments each with a short thanks, the stressed moment labelled and STILL thanked,
Jesus present in ordinary places, a gold verse card over the opening frame so the reel loops. Every line, character and drawing is ours.
Built the x42 way: `rig2: false`, no arm acts, gestures only from drawn poses. Spend pre-approved in the root chat (cap 44).

## Messages and what I did
1. Root task: build x45 from the planning handoff (scratchpad b7/handoff/x45.md), reuse kai_sit / jesus_still / jesus_sit, 3 new poses,
   follow agent_common.md -> adopted the handoff script and shot plan as is; KJV card 1 Thessalonians 5:18 checked with tools/verse.py.
2. agent_common.md gained an x46 lesson mid-build (native draws no SVG text in scenes) -> already shipping with `--engine hf`
   (type callout + wipe = the known native bug), so nothing to change.

## Decisions and why
- **Poses (3 x 6 cr, shared in brand/puppets/):** `kai_bed` (asleep under a sage blanket, bed painted in, static, 3:2 canvas
  1152x768), `kai_wake` (sitting up in the SAME bed: generated second with kai_bed's result as reference image 1, so bed, pillow and
  blanket match), `kai_dumbbell` (mid curl, dumbbell painted in the screen-left hand). kai_wake's rig sets cx/feet/height so both beds
  line up at the front-right leg (same place in every bedroom shot). Head ellipses checked on magenta renders (contain all hair).
- **Reused:** kai (kitchen), kai_sit (desk and dinner: the bowed head reads as stress at the desk and as saying grace at dinner),
  jesus_still (park), jesus_sit_bed (dinner, and sitting on the far side of the bed at dusk; table / bed hide the seat block).
- **New engine options (opt-in, byte-identical for other stories):** callout `italic: true` (explainer.py) for the *stressed* stage
  direction; rig.json `"shadow": [cx, cy, rx, ry, opacity]` (puppets.py, static and rigged) so a bed's contact shadow sits under its
  middle instead of at the front leg.
- **Scenes (tools/svgkit/scenes_x45.py, code-drawn):** bedroom morning/dusk (x48 window + my floor, no code bed), kitchen, study, warm
  dining room; props counter (+tap, `dir`), water (shivers), desk (solid front, laptop seen from behind), dinner table, nightstand,
  shade (dark floor under the bed so Jesus's feet never show between the bed legs). Park = x52_park.
- **Voices:** ElevenLabs v4 Liam, one job per line; pauses ~1 s; voice peaks limited (+9 dB, alimiter .45) before the mix.
- **Music:** Suno take B (its 5 s dip lands near the stressed desk beat), trimmed to 21.81 s with a 1.6 s fade so the loop restarts soft;
  gain -15 dB -> 16.9 LU gap.
- **SFX (synth, free):** library/sfx/x45_tap, x45_keys, x45_clink (work/make_sfx.py) + birds, wind, tick, swish, sparkle.
- **Reel look:** cinematic preset, wipes (bed->wake, desk->park, dinner->dusk, dusk->card), whips into kitchen/desk/dinner, window beam
  in the bedroom, lamp glow at dusk, warm glow at dinner, typed italic *stressed* with a coral key colour, gold verse card.

## Problems and fixes
1. **Kai's legs and invisible seat showed under the desk** (first sheet) -> desk prop got a solid front panel to the floor.
2. **Jesus's sandals showed between the bed legs at dusk** -> `x45_shade` prop drawn between Jesus and the bed.
3. **Floating bed (full-size check #1):** the back legs stood on the wall (floor line 1780 was below them) and the static-puppet shadow sat
   under the front leg -> bedroom floor line 1690, rig `shadow` under the bed's middle.
4. **Light blobs behind heads read as halos** (wake glow, kitchen window glow, dusk sun + glow) -> glows moved to the window sun / lamp,
   dusk sun lowered between the two heads.
5. **`dip` into dusk went through black with the caption still on screen** -> tried `push`, which GHOSTED both faces (two framings of
   Kai + Jesus blended) -> `wipe` (clean, no blended frame).
6. **Jesus's fingertips peeked over the blanket line** -> jesus_sit_bed lowered 28 px (hands below the blanket, still behind the shade).
7. `stressed` callout still fading over the park -> ends 0.6 s before the cut.

## Final result
- `svg/build/thanks_post.mp4`: 21.84 s, HF render. QA ALL PASS: -15.3 LUFS, TP -5.3, gap 16.9 LU, 22.0 cuts/min, 6 scenes, 5 moods.
  motion_check: median 8.37, near-still 0.5%.
- Full size checked: first 3 s at 4 fps, 1 fps over the whole video, full-res crops of every head (Kai in bed, kitchen, desk, park,
  dinner, dusk; Jesus in park, dinner, dusk), 10 fps strips of the bed->wake wipe, the dinner->dusk wipe and the dusk->card wipe.
- Thumbnail `svg/build/thanks_thumb.jpg` ("THANK YOU ALL DAY", dusk frame with Kai and Jesus), `work/caption.txt`, `work/social.md`.
  Not posted, not committed (root commits).
- Credits 31.68 of 44 (poses 18, Suno 12, voices 1.68).

## Lessons
- **A pose that must match another (same bed):** generate it second with the first result's URL as reference image 1; then set the
  second rig's cx/feet/height so the furniture lines up (compare alpha extents at a landmark like a leg).
- **Furniture painted into a pose needs a floor line above its back legs** and a contact shadow under its middle (rig `shadow`).
- **`push` blends two framings like a dissolve** when both shots have characters: use wipe. `dip` puts the lingering caption on black.
- **Glows directly behind a head read as a halo** on modern characters: keep light sources beside heads, never behind.
- **A figure standing behind a painted bed shows through the gap under the frame:** put a dark floor shade between them.
