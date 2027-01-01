# x50-everyone-else: stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, handoff, FAST, LESSONS x42/x43, AJ3, x49/x51/x52 models) + KJV check | 15:03 | 15:05 | 2.0 | handoff script adopted; added "and they twain shall be one flesh?" (Matt 19:5 end) so the ONE FLESH callout is spoken |
| **waiting for the user's yes** | - | - | 0 | pre-approved in the root chat (cap 23 cr) |
| kie jobs (14 ElevenLabs lines + Suno), all in parallel | 15:05 | 15:07 | 2.0 | all first try |
| voices: concat + loudnorm + transcribe x3 + dialogue.py + canon + peak limiter | 15:07 | 15:09 | 2.0 | 75.6 s |
| music bed (take A, beat-aligned 8-beat extension) | 15:08 | 15:10 | 1.5 | |
| scenes_x50.py + make_yaml.py (15 shots) | 15:10 | 15:12 | 2.5 | reuses x52 lawn/hedge/bench |
| build + look (2 builds) | 15:12 | 15:14 | 2.0 | |
| ship #1 (hf) | 15:14 | 15:24 | 10.0 | QA ALL PASS, motion 5.88 / 0.5% still; 602 s under load ~14 on 4 cores (siblings rendering) |
| full-size check #1 + fixes | 15:24 | 15:30 | 6.0 | found: Jesus crown seam in CUs, Kai + kai_sit mouth-corner dots, kai_sit stray hair bits, broken hill path, hard-edged beams, callouts over Jesus's head, hands cut at frame edge in 3 two-shots, hook too wide for an MCU |
| ship #2 (hf) | 15:31 | 15:39 | 8.8 | QA ALL PASS, motion 5.78 / 0.9% still |
| full-size check #2 + fixes + 5 one-frame native segment checks | 15:40 | 15:43 | 3.0 | crown + mouth + kai_sit fixed; path ended in a pointed tongue -> crest lip; Jesus's hand still touched the edge in 2 two-shots |

| ship #3 FINAL (hf) | 15:43 | 15:55 | 11.3 | QA ALL PASS, motion 5.72 / 0.9% still; 680 s under shared CPU |
| full-size check #3 (first 3 s at 4 fps, 1 fps all shots, 4x crown + kai_sit head crops) + thumbnail + social + logs | 15:55 | 15:59 | 4 | clean; thumbnail re-picked twice (too tight, then duplicate on-screen label) |

**Totals:** wall clock 15:03-15:59 = 56 min, no approval wait. Active work ~26 min; ~30 min was the three HF ships (8.8-11.3 min each on 4 cores shared with siblings, load 12-24).
**Slowest:** the ships. Each fix round needed a full HF ship because of the type+wipe native bug; single-frame native segment renders (5 frames in ~1 min) were enough to verify scene/framing fixes before the last ship.

## Paid calls (kie.ai), cap 23 credits
| Item | Model | Credits |
|---|---|---|
| Suno score (2 takes, take A used) | ai-music-api/generate V6 | 12.00 |
| el_k1..k5 Kai (Liam), 5 lines | ElevenLabs v4 | 2.81 |
| el_j1, j2, j3a, j3b, j4a, j4b, j5 Jesus (George), 7 lines | ElevenLabs v4 | 5.38 |
| el_n1, n2 narrator (Eric) | ElevenLabs v4 | 1.57 |
| new art | - | 0 (reused kai, kai_sit, kai_tear; jesus_still2 is a free rig copy) |
| **Total** | | **21.76** |
