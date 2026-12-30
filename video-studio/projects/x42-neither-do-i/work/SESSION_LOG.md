# x42-neither-do-i "Neither Do I" (John 8:2–11): session log

Child session of the root (pilot: quality and speed timed in work/TIMING.md). Script from the root's viral study.

## User messages (verbatim) and what I did
1. "yes, go ahead with all the kie jobs" (answer to the quote: 4 puppets 24 + ElevenLabs v4 ~11.5 + Suno 12 ≈ 47.5)
   → ran all jobs at once: GPT Image 2 woman_accused_stand, jesus_sit, jesus_write, then woman_accused from the standing pose's URL;
   ElevenLabs v4 Eric (narrator), Liam (scribe 1), Will (scribe 2), George (Jesus, one job per line), Lily (woman; Aria was refused,
   0 credits); Suno V6 101 s. Built puppets, voices, scenes, YAML, shipped, fixed, thumbnail, caption, log.
(Stop-hook messages asked to commit and push: committed each time; push returned 403, see Problems.)
(Root messages arrived through the session channel: the reel-look engine patch, applied as asked.)

## Decisions and why
- Cast per brief: simon = scribe 1 (John 8:4), isaiah = scribe 2 (holds a scroll: the Law), nathan = the eldest, judah/daniel/benjamin
  accusers, x40_crowd back-view figures as the listening crowd. New puppets: woman_accused (kneeling, veil slipped to the shoulders,
  fully clothed), woman_accused_stand, jesus_sit (on a stone step), jesus_write (kneeling, finger in the dust).
- jesus_sit kept although optional: John 8:6 says he stooped only after they asked, so the hook must show him seated, not kneeling.
- Voices ElevenLabs v4 (continuity with Eric/George posts; Gemini unreliable). Woman = Lily (Aria refused by kie).
- Music: Suno take B (flatter through the trap, lifts at the payoff ~78 s), pre-dipped -8 dB under John 8:7 (work/make_bed.py), gain -10.5 → gap 17.3–17.4 LU.
- Reel look (root patch): wipes between shots (no ghosting), `type` callout "LEVITICUS 20:10 · BOTH" with gold key + sub line,
  two `strike` callouts (LET HER GO → BREAKS THE LAW, STONE HER → NO FRIEND OF SINNERS), beam + glow on the turn (8:7) and payoff (8:11)/the gate.
- "Notice who's missing": a dashed empty outline of a man (x42_ghost) beside her, instead of a second character.
- The dust: abstract strokes only, never letters; camera macro at z 2.6–2.95 on the kneeling puppet's finger (no extra art).
- Wordless 2: stones drop from the hands (thud each), each accuser turns and walks out with real walk legs, oldest first; ONE BY ONE stamp + JOHN 8:9 label.
- Captions forced to the exact script/KJV text (work/canon.py). gold_speakers: jesus.

## Problems and fixes
- Push 403: `gh api user` = Eyu-tile, push=false (same as LESSONS Dec 21–26). Commits are local; user must reconnect GitHub as eyotile.
- Engine patch delivery: artifact text recovered from this session's transcript jsonl, sha256 matched, applied cleanly (478d4ad).
- kie ElevenLabs refused voice "Aria" (Invalid voice_id), then "Internal Error" once on Lily; third try ok (0.11). No charge for failures.
- Rig preview crop was clamped at the image top, which stretched the grid → first eye/mouth fix was wrong; fixed the preview (no clamp) and re-measured.
- Frame-edge crops (woman in the title pull-out, Judah in scribe2/glance, accusers in leave, Jesus in the gate pan) → positions/camera pans adjusted.
- Sparkle landed on the woman's head in the payoff → moved sparkles off faces.
- Dip through black before "No man, Lord." looked jarring in a bright video → wipe.
- A stone floated in front of Nathan's belt: it belonged to Judah, who stands hidden behind him → only visible hands hold stones (Simon, Nathan); the opening stone moved into Simon's free hand.
- ship output 66 MB → two-pass 3.2 Mbps re-encode, 40.9 MB; QA re-run on the final file: ALL PASS.

## Final result
- `svg/build/neither_post.mp4`: 95.9 s, 40.9 MB, QA ALL PASS (−14.8 LUFS, true peak −1.3, gap 17.4 LU, flashes 0), parity PASS (SSIM 0.995),
  motion_check median diff 9.51, near-still 4.3%. 18 shots, 50 SFX, 41 captions. Character speech 35% of spoken time (script-given, below the 40% target).
- Thumbnail `svg/build/neither_thumb.jpg` ("WHO THROWS FIRST?", John 8:7, accusers with stones over the kneeling Jesus and the woman). `work/caption.txt`, `work/social.md`.
- Credits: puppets 24.00 + Suno 12.00 + ElevenLabs 11.53 = **47.53**.

## Lessons for next sessions
- A stone (or any held prop) must sit on a hand that is VISIBLE in that framing; hands of back-row puppets are hidden by the front row, so the prop floats. Check every held prop on a full-size frame.
- Puppet anchor = rig cx, not the visible figure centre: a kneeling/leaning pose extends far to one side; check edges on the 40-frame sheet (`story.py sheet <yaml> 40`), not the 12-frame preview.
- rigview-type crops must not clamp at 0 (they stretch); pad instead.
- kie ElevenLabs: "Aria" is refused; Lily works for a young woman. A 3-word line ("No man, Lord.") came back fine on v4 (1.9 s).
- Re-ships dominate the time: plan the 40-frame sheet + edge/prop check BEFORE the first ship; use segment renders for single-shot fixes.
- Reel patch keys worked first time with `motion_preset: cinematic`: strike/type/wipe/beam/glow all render natively, parity 0.995.
