# x46-again "Eleven Minutes": stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, handoff, FAST, LESSONS end, AN1, x51 model) + KJV check | 14:05 | 14:08:50 | ~4 | kai_sit checked: armless rig, head ellipse covers hair -> reuse, no new art |
| **waiting for the user's yes** | - | - | 0 | pre-approved in the root chat (cap 21 cr) |
| kie jobs (6 ElevenLabs Liam lines + Suno) | 14:08:50 | 14:09:41 | 0.9 | all 7 in parallel, all first try |
| voices: concat + transcribe + dialogue.py + canon + peak limiter | 14:09:41 | 14:12:30 | 2.8 | 33.64 s |
| scenes_x46.py (6 scenes) + music bed + YAML | 14:05 (in parallel) | 14:16:40 | ~6 | scene writing overlapped the kie wait |
| build + look (2 builds) | 14:16:44 | 14:18:20 | 1.6 | gap 11.5 -> 16.6 LU (music -15.5 dB) |
| ship #1 (native) | 14:18:20 | 14:25:25 | 7.1 | QA ALL PASS, parity PASS, but motion still 19.6% and SVG text missing on phone screens (native) |
| full-size check #1 + fixes | 14:25:25 | 14:27:10 | 1.8 | framing, locked shots, verse card motion, engine hf |
| ship #2 (hf) | 14:27:10 | 14:33:00 | 5.8 | QA ALL PASS, motion 6.35 / 6.8% still |
| full-size check #2 + fixes | 14:34:30 | 14:36:10 | 1.7 | clock glow blob, hook framing, Sunday overlap, flip hold |
| ship #3 (hf) | 14:36:10 | 14:43:00 | 6.7 | QA ALL PASS |
| full-size check #3 + fixes | 14:44:30 | 14:46:00 | 1.5 | room clock continuity (1:59 after the flip -> 2:04), Sunday phone size |
| ship #4 (hf, final) | 14:46:10 | 14:50:10 | 4.0 | QA ALL PASS, motion 5.34 / 7.1% still |
| full-size check #4 + thumbnail + social + logs | 14:50:10 | 14:56 | ~6 | |

**Totals:** about 51 min active and wall clock (14:05-14:56), no approval wait (pre-approved).
**Slowest:** the four ships (~24 min together, CPU shared with siblings); full-size checks + fixes ~7 min.

## Paid calls (kie.ai), cap 21 credits
| Item | Model | Credits |
|---|---|---|
| kai_sit | reused from x51 (shared pose) | 0 |
| Suno score (2 takes, take A used) | ai-music-api/generate V6 | 12.00 |
| el_1 hook line | ElevenLabs v4, Liam | 0.78 |
| el_2 promise beat | ElevenLabs v4, Liam | 1.12 |
| el_3 "I downloaded it again." | ElevenLabs v4, Liam | 0.22 |
| el_4 "I said, just a minute." | ElevenLabs v4, Liam | 0.22 |
| el_5 clock line | ElevenLabs v4, Liam | 0.56 |
| el_6 question | ElevenLabs v4, Liam | 0.90 |
| **Total** | | **15.80** |
