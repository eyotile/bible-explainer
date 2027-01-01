# x53-lost-sheep "The One": stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, FAST, LESSONS end, x51/x52 as models, cast sheet) + KJV check | ~15:00 | 15:04:39 | ~4.5 | handoff script adopted; Luke 15:4, 15:6, 19:10 verified with verse.py |
| kie jobs (7 ElevenLabs lines + Suno), all parallel | 15:04:39 | 15:06:04 | 1.4 | all 8 succeeded first try |
| voices: per-role concat + loudnorm, transcribe x3, dialogue.py, canon, peak limiter, music pick (RMS arc) | 15:06 | 15:08 | ~2 | 44.3 s; Suno take A |
| scenes_x53.py (8 scenes, 5 moods) + make_yaml.py + make_bed.py | 15:08 | 15:11:44 | ~3.7 | |
| build + look loop (6 builds, 36-frame sheet, full-size HF snapshots) | 15:11:44 | 15:26:43 | 15.0 | bottom scene layer must be "far" (baked opaque JPG); close-up scene lacked a depth-1 layer -> Jesus blurred by DOF; Jesus hair seam -> jesus_still_fill (head underlay) |
| ship #1 (--engine hf: typed headline + wipes) | 15:26:43 | 15:35:03 | 8.3 | QA 1 FIX (3-line caption), motion median 4.84 |
| captions 8 words + bigger camera moves / more motes, ship #2 | 15:35:03 | 15:41:02 | 6.0 | QA ALL PASS, motion 5.66 |
| full-size check of ship #2 (4 fps first 3 s, 1 fps all) + wordless look-up beat (shared kai_tear) | 15:41:02 | 15:44:24 | 3.4 | |
| ship #3 FINAL + motion_check | 15:44:24 | 15:54:22 | 10.0 | QA ALL PASS, motion 5.71, still 0.4% (4 cores shared with siblings) |
| full-size check of the final (4 fps first 3 s, 1 fps all shots, head crops) + thumbnail + caption + social + logs | 15:54:22 | 15:58 | ~4 | |

**Totals:** active work ~58 min (about 15:00 -> 15:58). Wall clock the same: no waiting for a yes (pre-approved in the root chat, cap 25).
**Slowest stage:** the build/look loop (15 min), mostly two engine gotchas found on full-size snapshots (layer naming, missing near layer), then 3 ships of 6-10 min.

## Paid calls (kie.ai), all first try
| Job | Model | Credits |
|---|---|---|
| el_k1 Kai "I've gone too far. God stopped looking for me a long time ago." | ElevenLabs v4, Liam | 0.67 |
| el_k2 Kai "Nobody goes after the one who ran." | ElevenLabs v4, Liam | 0.34 |
| el_k3 Kai "...Me?" | ElevenLabs v4, Liam | 0.11 |
| el_n1 Narrator "Jesus once told a story about a hundred sheep... and the one that wandered off." | ElevenLabs v4, Eric | 0.90 |
| el_n2 Narrator "He does. Into the thorns. Into the dark. Until he finds it." | ElevenLabs v4, Eric | 0.67 |
| el_j1 Jesus Luke 15:4 (whole verse) | ElevenLabs v4, George | 1.90 |
| el_j2 Jesus Luke 15:6 clause | ElevenLabs v4, George | 0.67 |
| music (Suno V6, 48 s, 2 takes; take A used) | ai-music-api/generate | 12.00 |
| **Total** | | **17.26** (cap 25); new art 0 |
