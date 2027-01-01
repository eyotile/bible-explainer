# x44-too-busy: stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, handoff, FAST, LESSONS end, CT2 blueprint, x52/x51/x46 logs + generators), KJV check, pose reuse decision | ~14:50 | 14:57 | ~7 | kept kai_sit for bed/desk/couch (phone lies on the surface); no kai_phone_sit (saved 6 cr) |
| kie jobs (6 ElevenLabs lines, Suno, kai_collapse pose), all parallel | 14:57:14 | 15:00:21 | 3.1 | all 8 first try |
| pose: make_puppet + rig (whole-figure head trick) + magenta check | 15:00 | 15:02 | 2.0 | |
| voices: concat + loudnorm + transcribe x2 + dialogue.py + canon + peak limit | 15:02 | 15:04 | 2.0 | 29.8 s of dialogue |
| scene scout build, music re-cut (make_bed.py), 5 synth SFX, scenes_x44.py, make_yaml.py | 15:04 | 15:09 | 5 | |
| build + look loop (3 builds, 12- and 40-frame sheets) | 15:09 | 15:11 | 2 | body-part KeyError (whole-figure head), black street sky, callout over header |
| ship #1 (--engine hf) | 15:11:13 | 15:15:23 | 4.2 | QA ALL PASS |
| full-size check of ship #1 (4 fps first 3 s, 1 fps all shots) + fixes | 15:15 | 15:17:39 | 2.5 | phone beside Jesus's hand, double Jesus in the room->street wipe, Kai walking across Jesus, callouts over the wall clock |
| ship #2 | 15:17:39 | 15:23:57 | 6.3 | QA ALL PASS (load avg 16: siblings rendering) |
| full-size check #2 + 2 native segment renders (door exit, dusk walk) | 15:24 | 15:25:46 | 1.8 | exit walk too late, Jesus off-frame at 18:20, clock callout lingering |
| ship #3 FINAL | 15:25:46 | 15:30:51 | 5.1 | QA ALL PASS, motion median 7.33, still 6.4% |
| full-size check #3, thumbnail (3 tries), caption, social, logs | 15:31 | 15:36 | ~5 | |

**Totals:** active work ~46 min (14:50 -> 15:36). Wall clock the same: no waiting for a yes (pre-approved in the root chat, cap 38).
**Slowest stage:** 3 ships (~15.6 min incl. HF renders with siblings on the same 4 cores).

## Paid calls (kie.ai), all first try
| Job | Model | Credits |
|---|---|---|
| el_k1 Kai "Not now, Jesus. I'm busy." | ElevenLabs v4, Liam | 0.34 |
| el_k2 Kai "Not now, Jesus. I'm late!" | ElevenLabs v4, Liam | 0.34 |
| el_k3 Kai "Not now. I'm busy." | ElevenLabs v4, Liam | 0.22 |
| el_k4 Kai "Later, Jesus. I'm tired." | ElevenLabs v4, Liam | 0.22 |
| el_k5 Kai "I can't... do this anymore." | ElevenLabs v4, Liam | 0.34 |
| el_j1 Jesus Matthew 11:28 (whole verse) | ElevenLabs v4, George | 0.90 |
| music (Suno V6, 42 s, 2 takes; take B used, re-cut) | ai-music-api/generate | 12.00 |
| kai_collapse pose | gpt-image-2-image-to-image | 6.00 |
| **Total** | | **20.36** (cap 38) |
