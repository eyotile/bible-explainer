# SESSION LOG: x30-alabaster, "She Loved Much" (Luke 7:36-50)

Batch 4, Format 3: a wordless moment with one spoken payoff. Branch `claude/x30-alabaster`.

**Result:** `svg/build/alabaster_post.mp4`, 25.4 s, 18 MB. QA ALL PASS: −13.7 LUFS, TP −1.2, 14.2 cuts/min, 6 shots, 2 moods.
**Thumbnail:** `svg/build/alabaster_thumb.jpg`. **Credits:** 32.07 kie.ai credits (5 jobs, all logged in `work/kie_log.jsonl`).

## 1. Messages and what I did

**Root session (task brief, delivered as a system notification, not a user turn):** Batch 4, x30-alabaster.
- Format 3, wordless with one spoken payoff, about 20 s.
- Feast at night, a woman with an alabaster box, tears, hair, perfume glow.
- Jesus's only line: "Thy sins are forgiven" (Luke 7:48). Verse card: Luke 7:47 trimmed.
- Batch-4 rules: playbook v2, no comment card, close-ups every 1–2 shots, amber/violet colour, −14 LUFS with a continuous bed that dips under the line, SFX box hit and shimmer, white captions at about 70% of frame height.
- Do not edit the shared engine; KJV only; quote credits first; Charon voice first.
- Ship checklist, commit and push, message @parent. Do not post.

What I did:
- Read FAST.md, LESSONS.md, playbook v2, the cast and voices files, and the x19 template.
- Planned 6 shots.
- Checked Luke 7:47 (trimmed) and 7:48 with verse.py.
- Wrote the 5 kie.ai job inputs.
- Quoted ≈32.2 credits, or ≈12.2 for a cheaper option.
- Flagged that Luke 7 never says she broke the box (that is Mark 14:3).

**User:** "Yes 32.2 and open it"

What I did:
- Ran all 5 jobs: two puppets at 6 credits each, two 2K painted inserts at 10 each, the Charon voice at 0.07. Total 32.07 credits.
- Built the puppets `woman_alabaster` and `woman_alabaster_kneel`, the scenes and props in `tools/svgkit/scenes_x30.py`, the score and SFX mix, and the YAML.
- Iterated on the preview sheet 4 times. Shipped, then made the thumbnail, caption and this log.

## 2. Decisions and why

- **Open, not break.** Luke 7:37–38 says only that she brought an alabaster box and anointed his feet. Breaking it is Mark 14:3 ("she brake the box"). The user chose "open it", so the SFX hit is the seal snapping, not a smash.
- **Pre-mixed soundtrack.** Music, the seal crack, the shimmer and the voice are mixed in `work/make_audio.py` into `assets/vo.wav`, with no `music:` or `sfx:` in the YAML.
  - Why: the engine's ducking assumes narration over most of the video. Here the bed has to run at full level for 14 s of a wordless moment, then dip under one 2.3 s line. Shared engine files were off limits.
  - Effect: there is no bed stem, so QA's whole-file voice-vs-bed gap check does not run. I measured it myself under the line instead: voice −14.4 LUFS, bed −25.8, **gap 11.4 LU**. That matches the playbook v2 reference (~11 LU) but is below the engine's 15 LU default. Wordless bed is at −16.2 LUFS. Numbers are in `work/audio/mixstats.json`.
- **`lipsync: loud`.** Toon text-alignment would spread 4 words across a 23 s music track. Loudness lips move only while he speaks.
- **Word times from the loudness envelope.** Whisper put "Thy" at 0.0 s. I stretched "are" to 15.72 so the caption stays one line ("Thy sins are forgiven"). The note is in `work/vo_tx.json`.
- **Captions stay white.** The engine has no `gold_speakers`. The story-style karaoke highlights the current word, which is built in.
- **Payoff puppet `woman_alabaster_lift`.** The kneeling art has downcast, nearly closed eyes and still shows her pouring, and `look` only moves the pupils, so she could not "look up". The standing art has open eyes but a closed flask at her chest, which breaks continuity after the anointing.
  - Fix: I painted the flask out of a copy of the standing art (numpy mask, rose fill, light blur, re-traced with vtracer). Her hand now rests on her heart.
  - She looks up (look y −14) and leans back slightly in the warm light. No paid regeneration was needed.
- **No comment card** (batch-4 rule). The verse card holds to the end.
- **Shot plan (6 shots / 25.4 s):** feast wide → hands and flask insert → at his feet → hair and glowing perfume insert (seal crack at 10.42 s) → Jesus close-up line → her lifted face and verse card. Close-ups alternate with the story shots.

## 3. Problems and fixes

- **First mix too quiet, dip too deep.** Global peak scaling dropped everything ~7 dB, and the dip was 17 dB deep. Fixed with per-section music levels, an 8 dB dip with 0.35 s ramps, and an alimiter instead of scaling.
- **Caption split in two** because of a 0.53 s pause before "forgiven". Fixed by stretching the end of "are" in vo_tx.json.
- **Shot 3 framing.** It was too wide, then her body was cut at the left edge. Fixed with zoom 1.75–1.85, kneel x 480, Jesus x 810, camera x 630.
- **Payoff eye line and continuity.** Fixed with the `woman_alabaster_lift` puppet (above). On the kneel puppet, the `happy` mouth drew a dark smear on the downcast face, so I dropped it.
- **vtracer** is not in the venv Python. I used the system `python3` for the trace.
- **social.py needs `work/caption.txt` first.** I wrote the caption, then reran it.

## 4. Lessons for next sessions

1. **A wordless format plus one line: pre-mix the soundtrack in a project script** (`work/make_audio.py` here) and give the engine one narration file with `lipsync: loud`. Then log the gap under the line yourself, because QA's stem-gap check is skipped without a bed stem. An engine option for "bed at full level outside narration" would make this unnecessary (suggestion for the root session).
2. **`look` cannot open closed eyes.** For an "she looks up" beat, generate or choose art with open eyes, or reuse another pose of the same character. A small prop can be painted out of a PNG with a colour mask plus re-trace, at no cost, instead of regenerating.
3. **Whisper times are unreliable on short lines over music or silence.** Read word times from the RMS envelope of the clean voice file.
4. **Luke 7 vs Mark 14:** the woman in Luke 7 does not break the box. Check the gospel before scripting the hit SFX.
5. **Write `work/caption.txt` before `social.py`**, because the tool reads it.
