# Noah's Ark vs the reference accounts (rea-video)

**How this was measured:** rea-video broke down our Noah video and 4 reference videos the same way. The references are 2 Ezra Explains Bible videos (89 s and 101 s) and 2 @unblinded_app videos (38 s and 63 s). The tool measured shots, cuts, captions, stickers, sound effects, music and voice. "References" shows the range across the 4 videos.

| metric | ours | references | |
|---|---|---|---|
| shot changes per minute | 11.4 | 4.7 .. 57.6 (median 24.1) | ok |
| median shot length, s | 3.73 | 0.77 .. 6.33 (median 2.31) | ok |
| share of hard cuts (vs dissolves) | 0.0 | 0.0 .. 0.88 (median 0.74) | ok |
| first cut, s | 2.13 | 1.13 .. 19.83 (median 3.29) | ok |
| first on-screen text, s | 0.0 | 0.0 .. 0.3 (median 0.0) | ok |
| caption lines per minute | 55.2 | 30.4 .. 89.3 (median 59.75) | ok |
| words per caption line | 2.2 | 2.1 .. 4.7 (median 3.1) | ok |
| caption text height, px | 86 | 60 .. 84 (median 79.5) | ok |
| text labels / styled text per minute | 22.2 | 5.8 .. 35.8 (median 12.95) | ok |
| sound effects per minute | 21.5 | 0.0 .. 36.3 (median 5.25) | ok |
| share of text pop-ins that have a sound | 0.32 | 0.0 .. 0.28 (median 0.0) | HIGH |
| share of the video with voice | 0.41 | 0.3 .. 0.58 (median 0.49) | ok |
| narration words per minute | 121 | 139 .. 264 (median 156.0) | LOW |
| music tempo, BPM | 103.4 | 79.5 .. 110.0 (median 94.75) | ok |
| voice above music, dB | 3.7 | 6.8 .. 42.4 (median 15.6) | LOW |
| cuts on the beat | 0.375 | 0.062 .. 0.153 (median 0.11) | ok |


## What this says

**Where we already match the references**
- **Hook:** text on screen at 0.0 s and the first cut at 2.1 s. The references sit at 0.0–0.3 s and a median of 3.3 s.
- **Captions:** 55 lines a minute, 2.2 words a line, at the bottom of the frame, 86 px tall. That's the same style as the references (59 lines a minute, 2–5 words, 60–84 px).
- **Music tempo:** 103 BPM, inside the references' 80–110.

**What to fix**
1. **Music is too loud under the voice.** Our voice sits only 3.7 dB above the music; the references keep it 7–42 dB above (median 16). Kids need to hear every word. Fix: lower the music from 0.20 to about 0.10. This is free: recompile and re-render.
2. **Narration is slower: 121 words a minute vs 139–166.** The ask pause and the voice speed of 0.9 are part of that. A gentle pace suits small kids, but we sit below every reference. Fix for future stories: voice speed 1.0 instead of 0.9 (needs a new voiceover, so it costs credits; for new stories only).
3. **Sound on text pop-ins: 32% vs 0–28%.** We're a little above the references. That's fine for kids, and the sounds are quiet pops, so no change is needed.

**Choices worth noting, not errors**
- **Pace:** 11 shots a minute vs a median of 24. The references cut faster, especially @unblinded_app at 58 a minute. YouTube's guidance for children's content asks for a calm pace, so keep ours at 10–16.
- **Cuts:** all of ours are soft dissolves; the references use mostly hard cuts (69–88% of transitions). Hard cuts on the energy beats (THUD, BANG, ROAR) would feel more like the references. I can add a `cut: hard` option per shot.

**Limits of the measurement**
- One Ezra video was detected as only 7 shots, because its slow pans and dissolves hide the cuts.
- The other Ezra video's 264 words a minute is inflated: rea-video's text reader counts each step of a word-by-word caption reveal as a new line.
- No image model was connected, so rea-video's guesses about how each shot was made (AI, 3D, code) are unreliable. They are ignored here; only the timing, caption and sound numbers are used.
