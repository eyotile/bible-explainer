# x38-jacob "I Will Not Let Thee Go" — session log

Branch `claude/x38-jacob`. Child session of the root (batch 5). Brief: Jacob wrestles at the Jabbok, Gen 32, 75–110 s,
narrator + lip-synced KJV lines, bright night → warm dawn, verse card Gen 32:28, cast = new jacob puppet + angel (reused).

## 1. Messages and what I did

| # | Message (verbatim) | What I did |
|---|---|---|
| 0 | (root brief, system notification: batch-5 rules, cap 45 credits) | Installed the cinematic engine patch (957beea), read CLAUDE/FAST/LESSONS/playbook v2, x26/x30 YAMLs. Wrote scenes_x38.py, 4 synth SFX, the 18-line KJV script (verse.py-checked), make_plan/make_yaml, a fake-voice layout build. The first paid call (Jacob puppet) was refused twice by the session's permission classifier; told @parent. |
| 1 | "yes, run the kie.ai jobs" | Ran the Jacob puppet (6) and the wrestle pair (6), made both puppets, fixed rigs; Suno V6 score (12). Gemini TTS failed 12× (timeouts, 0 cr). Asked before the dearer fallback. |
| 2 | "Run ElevenLabs voices" | Ran ElevenLabs v4 for narr/jacob/angel (11.76), loudnorm −16, transcribed, built, fixed framing/mix/duration, shipped, motion fixes, re-shipped. |

## 2. Decisions
- **Wrestle pair puppet** (static, side view) for the wide/medium wrestle and the touch: two separate front-facing puppets cannot look like wrestling.
- **Voices:** narrator Sadaltager→Eric (ElevenLabs fallback), Jacob = x30 Simon voice `pqHfZKP75CvOlQylNhV4` (older man), angel = Daniel. Gemini (Algenib for Jacob, Alnilam angel) was the plan but kie's Gemini was down.
- **The touch is wordless**: bloom + burst + sparkle at the hip, shake, impact; the narrator's "could barely stand" follows.
- **Speaker-to-speaker close-ups use hard cuts**; night → first light → dawn use flash cuts; no dissolve between same-character framings.
- **Music gain −12 dB** → mix gap 17.3 LU.
- **No ripples fx** for extra motion (big white rings would read wrong on a road and on the verse card); used stronger camera moves, more motes and wind instead.

## 3. Problems and fixes
- Cue `@heel-grabber` = "bad cue": cue regex stops at `-`, and words are normalised without hyphens → `@heelgrabber`.
- "DON'T LET GO" title cued `@let` hit the first "Let" (line 6) and stayed on screen 40 s → anchored to line 17's time.
- Puppet job input file never got written before the first (refused) call → rewritten from the x30 format.
- Gemini TTS: every job (also a one-sentence probe) failed "generate task timeout", 0 credits, 12 tries → ElevenLabs v4 fallback with the user's yes.
- Suno 422: `style` longer than 1000 chars → shortened to 709 chars (no charge for the refused call).
- Transcripts: "400" for "four hundred", "daybreaketh", "Jabbaq" → split/renamed the word entries (times halved) so plan counts and captions match; "Heelgrabber" caption → "Heel-grabber".
- Wrestle cutout kept a white pocket between the arms (keep box too big) → keep box on the heads only; wings stay intact.
- Video ran 5 s past the story end with no verse card: `dur = narration window + tail`, and the window already ran to the end → narration `to` = last word + 0.3.
- Tight shots cut the wing / Jacob's shoulder at the frame edge → lower z, recentred x.
- Mix gap 7.2 → music −12 dB → 17.3.
- motion_check id is the file stem (`jacob_post`), not the YAML name (IndexError otherwise).
- First ship: diff median 4.26 (< 5) → stronger camera moves and particles on run/fear/alone/limp/verse.
- First _post.mp4 was 50.5 MB → re-encode (crf 20, maxrate 3.9M): 46.3 MB.
- Second ship: diff median 4.43 → rendered only the calm stretches (`render.mjs --start --end`), measured each, raised motes to 30–40, wind n 22–36, wider x travel; full render 5.1.
- Wind streaks crossed the verse text → no wind on the verse card.
- Jacob walked off the right edge in the opening → his walk now ends at x 980.
- 10 fps strips showed ghosting: run→fear dissolve, push into the touch, flash with xf 0.9 into Israel → dip (night), whip (same characters), flash with xf 0 (instant cut on white). A dip in the bright dawn went through black → whip instead.
- PENIEL title hung into the next shot → it ends at the line's end.

## 4. Lessons for next sessions
- **kie Gemini TTS can be down for long stretches** (12 straight timeouts, 0 credits). Probe with one sentence; if it fails, ask for the ElevenLabs v4 fallback early.
- **Suno `style` max 1000 characters.**
- **Cues cannot contain hyphens**: use the word without them (`@heelgrabber`); fix hyphens in tx words for captions.
- **A bare word cue (`@let`) hits the FIRST occurrence in the whole track**; for late lines use a time (`mid(k, f)`) or `@word#n`.
- **Duration = narration window + tail**: end the narration window at the last word, put the verse card in the tail.
- **A static two-character "pair" puppet** (GPT Image 2 with both puppet arts as references) is the cleanest way to stage a struggle/embrace.
- **motion_check: pass the file stem** (`<name>_post`). Night stories with slow pushes land under 5; give each calm shot ≥ 0.4 z change plus wide x travel and 20+ motes.
- **make_puppet `--keep`** only around faces; a big keep box leaves white pockets between limbs.
- **`cut: flash` with `xf` > 0 cross-dissolves under the white** and ghosts the same character; use `xf: 0`. `dip` goes through black: good at night, jarring in a bright scene (use whip there).
- **Test motion and transitions on segments**: `node tools/fastrender/render.mjs <build> seg.mp4 --start a --end b`, then motion_check on `seg`. Each full ship here took 12–17 min.
- **social.py takes the bare project name** (`x38-jacob`), not a path.

## 5. Result
- `svg/build/jacob_post.mp4`: 94.97 s, 46.3 MB, −14.6 LUFS, QA ALL PASS, parity SSIM 0.9956, motion_check median 5.1, 0.8% near-still.
- Thumbnail `svg/build/jacob_thumb.jpg` (t 36.2, the wrestle), `work/social.md`, `work/caption.txt` (4 hashtags, share line).
- Credits: Jacob puppet 6 + wrestle pair 6 + Suno 12 + ElevenLabs 11.76 = **35.76** of 45 (Gemini 13 failed calls, 0; Suno 422, 0).

## 6. After the root's check
- Root asked whether fixes 165b800 (music under verse card) and 38b9408 (absolute overlay paths) were in. The tail measured −59.4 dB (silent), so both were applied as given (commits a14869b, d3b3d29) and the post re-shipped (no credits).
- Re-ship: QA ALL PASS, parity 0.9956, voice gap 17.4 LU, motion 5.1 / 0.8% still, last 2 s now max −19.3 dB (music audible under the verse card).
- Lesson: measure the last 2 s (`ffmpeg -sseof -2 ... volumedetect`) before reporting; QA does not catch a silent verse card.
