# x51-new-year: stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, FAST, LESSONS x42/x43, x43 model) + KJV check | 13:26:20 | 13:28:40 | 2.3 | planning session's script arrived mid read-in and was adopted as is |
| **waiting for the user's yes** | - | - | 0 | pre-approved in the root chat (cap 23 cr) |
| kie jobs (kai_sit, 4 ElevenLabs lines, Suno) | 13:28:40 | 13:31:05 | 2.4 | all 6 in parallel, all first try; Suno was the slowest |
| new pose kai_sit: make_puppet + rig.json landmarks | 13:31:05 | 13:32:30 | 1.4 | |
| voices: concat + loudnorm + transcribe x2 + dialogue.py + canon | 13:32:30 | 13:33:30 | 1.0 | 25.35 s |
| scenes_x51.py (7 scenes) + YAML + music bed | 13:33:30 | 13:36:26 | 2.9 | |
| build + look | 13:36:26 | 13:37:14 | 0.8 | 1 build, first sheet already usable |
| ship #1 (native) | 13:37:14 | 13:44:03 | 6.8 | QA FIX loudness -16.5 LUFS; 314 s render (CPU shared with siblings) |
| full-size check #1 + fixes (voice limiter, head ellipses) + 6.4 s segment render | 13:44:03 | 13:50:00 | 6.0 | found Kai hair seam in the close-up |
| ship #2 | 13:50:00 | 13:51:39 | 1.6 | QA ALL PASS |
| full-size check #2 + fixes (jesus_still, callout timing, spacing) | 13:51:39 | 13:56:20 | 4.7 | found old-rig arm-cut hairline on Jesus, callouts over the next shot |
| ship #3 | 13:56:20 | 13:59:41 | 3.4 | QA ALL PASS; motion median 4.77 (< 5) |
| full-size check #3 + fixes (verse-card path, camera moves) | 13:59:41 | 14:00:40 | 1.0 | broken path at the verse card |
| ship #4 (final) | 14:00:40 | 14:05:01 | 4.4 | QA ALL PASS, parity PASS, motion 5.4 |
| full-size check #4 + thumbnail + social | 14:05:01 | 14:06:30 | 1.5 | first thumbnail caught a half-typed callout; re-picked |
| caption, logs | 14:06:30 | ~14:10 | ~3.5 | |

**Totals:** active work about 44 min, wall clock about 44 min (no approval wait).
**Slowest:** full-size checks + fixes (3 rounds, ~13 min) and ship #1 (6.8 min under shared CPU). Four ships of 1.6-6.8 min.

## Paid calls (kie.ai), cap 23 credits
| Item | Model | Credits |
|---|---|---|
| kai_sit (new pose, shared) | gpt-image-2-image-to-image | 6.00 |
| Suno score (2 takes, take A used) | ai-music-api/generate V6 | 12.00 |
| el_k1 Kai "Jesus... I'm scared of this new year." | ElevenLabs v4, Liam | 0.45 |
| el_k2 Kai "What if it's as hard as the last one?" | ElevenLabs v4, Liam | 0.45 |
| el_j1 Jesus Hebrews 13:5 excerpt | ElevenLabs v4, George | 0.45 |
| el_j2 Jesus Matthew 28:20 excerpt | ElevenLabs v4, George | 0.22 |
| **Total** | | **19.57** |
