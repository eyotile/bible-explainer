# x49-unequally-yoked: stage timing (UTC, Jan 1 2027)

Approval: given in the root chat before spawn (cap 24 credits), so no wait in this child.

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, handoff, FAST, LESSONS end, AJ2, x42/x43 models) + KJV check | 13:27:30 | 13:30:00 | 2.5 | all 8 refs verified with verse.py |
| kie jobs (13 ElevenLabs lines, Suno) | 13:30:00 | 13:31:24 | 1.4 | all 14 in parallel, all succeeded first try |
| voices: concat + loudnorm + Jesus atempo 1.07 + transcribe x2 (x2) + dialogue.py + canon | 13:31:24 | 13:33:10 | 1.8 | 76.6 s of dialogue+card (plan said 55-62) |
| music bed: beat/chroma analysis, D-pedal splice to 79.4 s, dip under Leah's admission | 13:33:10 | 13:34:10 | 1.0 | no second Suno (cap) |
| scenes_x49.py (park wide/reverse/cu/cool) + make_yaml.py | 13:34:10 | 13:36:33 | 2.4 | |
| build + look loop | 13:36:33 | 13:37:50 | 1.3 | 2 builds; hook push eased (Jesus clipped), gain -14.5 -> -9 (gap 22.5 -> 16.9) |
| caption + script.md (during ship) | 13:37:50 | 13:38:14 | 0.4 | |
| ship #1 (--engine hf: type callout + wipe = known native bug) | 13:38:14 | 13:50:20 | 12.1 | HF render 683 s under load ~20 (sibling ships); QA 1 FIX (3-line caption) |
| full-size check #1 + fixes | 13:50:20 | 14:06:00 | 15.7 | first 3 s full frames, Leah/Jesus head crops, strike callout; path curl, callout over head, hand clipped in two-shots; native 0.1 s test renders; Jesus hair-tip seam investigated (3 test variants) |
| ship #2 (--engine hf) + 2 fps head crops at ~1:1 | 14:06:00 | 14:12:00 | 6.0 | QA ALL PASS; found Leah hair crescents; sibling note: jesus_still, leaks off |
| leah_still: fill head hole (work/fill_head_hole.py), 7 s segment render check, 3x crown zoom | 14:12:00 | 14:16:00 | 4.0 | free |
| ship #3 (hf) + full 1 fps pass (2x2 crops at 0.84x) + first 3 s full frames | 14:16:00 | 14:29:00 | 13.0 | QA ALL PASS; only issue: Jesus's hand touching the frame edge in the hook push |
| hook reframed (2 native segment renders) + ship #4 (hf) | 14:29:00 | 14:42:44 | 13.7 | render 700 s under load ~23; QA ALL PASS |
| strike beat had 0.15 s on screen -> card moved 0.6 s later + ship #5 (hf, final) | 14:44:00 | 15:00:18 | 16.3 | render 566 s; QA ALL PASS; motion 5.52 / 5.4 % still |
| final checks (first 3 s full, hook, strike/card), thumbnail x2, social, logs | 15:00:18 | 15:10:00 | 9.7 | |

**Totals:** active work about 1 h 43 min (13:27:30-15:10), wall clock the same (no approval wait: the yes came with the brief).
About 60 min of it was five HF ships (7-12 min each under a load average of 15-23 from sibling renders); the rest was checking.
**Slowest stage:** the ships. Native was skipped on purpose (type callout + wipe parity bug).

## Paid calls (credits)
| Item | Credits |
|---|---|
| ElevenLabs v4, Leah (Sarah) 5 lines: l1 0.90, l2 1.12, l3 0.22, l4 0.56, l5 0.34 | 3.14 |
| ElevenLabs v4, Jesus (George) 8 lines: j1 0.11, j2 0.56, j3 0.56, j4 0.34, j5 1.46, j6 1.23, j7 0.67, j8 1.79 | 6.72 |
| Suno V6 instrumental (70 s) | 12.00 |
| **Total** | **21.86** (cap 24) |
