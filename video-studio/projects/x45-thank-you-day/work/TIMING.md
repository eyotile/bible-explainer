# x45-thank-you-day: stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, handoff, FAST, LESSONS end, CT3, x51/x52 models) + KJV check | 14:19 | 14:21:20 | ~2.3 | script adopted from the planning handoff |
| **waiting for the user's yes** | - | - | 0 | pre-approved in the root chat (cap 44 cr) |
| kie jobs: kai_bed, kai_dumbbell, 6 Liam lines, Suno (parallel) | 14:21:20 | 14:22:45 | 1.4 | all first try |
| kai_wake (needs kai_bed's URL as reference, so second) | 14:23:00 | 14:24:10 | 1.2 | same bed, first try |
| poses: make_puppet x3, rigs, bed alignment, magenta/ellipse checks | 14:22:45 | 14:25:30 | 2.8 | overlaps the kai_wake wait |
| voices: concat + loudnorm + transcribe + dialogue.py + canon + limiter; music pick + bed | 14:24:10 | 14:26:22 | 2.2 | 21.81 s; Suno take B |
| scenes_x45.py (5 rooms, 6 props) + make_yaml.py + 3 synth SFX + italic callout key | 14:26:22 | 14:31:00 | 4.6 | |
| build loop (3 builds, 24-frame sheets) | 14:31:00 | 14:33:40 | 2.7 | desk legs showed -> solid desk front; Jesus's feet under the bed -> shade prop |
| ship #1 (hf) | 14:33:40 | 14:39:41 | 6.0 | QA ALL PASS, motion 9.13 |
| full-size check #1 + fixes | 14:39:41 | 14:43:50 | 4.2 | floating bed (floor line too low, shadow at the front leg), glows behind heads, dip to black over a caption |
| ship #2 (hf) | 14:43:50 | 14:48:16 | 4.4 | QA ALL PASS |
| full-size check #2 + fix | 14:48:16 | 14:50:04 | 1.8 | `push` into the dusk shot ghosted both faces -> wipe |
| ship #3 (hf) | 14:50:04 | 14:57:28 | 7.4 | QA ALL PASS (CPU shared with siblings) |
| full-size check #3 + fix | 14:57:28 | 14:58:22 | 0.9 | Jesus's fingertips above the blanket -> lowered 28 px |
| ship #4 FINAL (hf) | 14:58:22 | 15:00:58 | 2.6 | QA ALL PASS, motion 8.37 / 0.5% still |
| full-size check #4 + thumbnail + social + caption + logs | 15:00:58 | 15:04 | ~3 | |

**Totals:** active work ~45 min (14:19 -> 15:04), wall clock the same (no approval wait).
**Slowest:** 4 ships (20.4 min, 2.6-7.4 min each depending on sibling load) and the full-size checks (~7 min).

## Paid calls (kie.ai), cap 44 credits, all first try
| Item | Model | Credits |
|---|---|---|
| kai_bed (new shared pose) | gpt-image-2-image-to-image | 6.00 |
| kai_wake (new shared pose, kai_bed as reference) | gpt-image-2-image-to-image | 6.00 |
| kai_dumbbell (new shared pose) | gpt-image-2-image-to-image | 6.00 |
| Suno score (2 takes, take B used) | ai-music-api/generate V6 | 12.00 |
| el_k1 "Morning, Lord. Thank You." | ElevenLabs v4, Liam | 0.34 |
| el_k2 "Thank You for this." | ElevenLabs v4, Liam | 0.22 |
| el_k3 "...Still. Thank You." | ElevenLabs v4, Liam | 0.22 |
| el_k4 "Thank You for breath." | ElevenLabs v4, Liam | 0.22 |
| el_k5 "Thank You for being here." | ElevenLabs v4, Liam | 0.34 |
| el_k6 "Thank You. For all of it." | ElevenLabs v4, Liam | 0.34 |
| **Total** | | **31.68** |
