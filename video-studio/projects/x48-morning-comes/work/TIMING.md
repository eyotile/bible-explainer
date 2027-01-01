# x48-morning-comes: stage timing (UTC, Jan 1 2027)

Spend approved by the user in the root chat (CAP 24: Suno 12, ElevenLabs ~3.5, optional leah_sit pose 6). No approval wait in this agent.

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, handoff, FAST, LESSONS, AN3, x42/x43/x47 models, KJV check) | 13:53 | 14:00 | 7.0 | all 6 refs verified with verse.py |
| paid jobs (leah_sit, Suno, 9 ElevenLabs lines) in parallel | 14:00:38 | 14:03:02 | 2.4 | all 11 succeeded first try |
| jesus_sit_bed (free recolour: stone block -> blue quilt), leah_sit puppet + detailed trace + rig.json | 14:01 | 14:05 | 4.0 | written while the voices ran |
| scenes_x48.py (room night/sunrise/morning, sky night/dawn, card) | 14:05 | 14:08 | 3.0 | |
| voices: concat per role, transcribe, dialogue.py, canon.py, music bed (take a, offset 0.5 s) | 14:04 | 14:07 | 3.0 | overlapped with scenes |
| YAML + build loop (2 builds) | 14:08 | 14:11 | 3.0 | 2nd build reframed (z up), gain -18.5 -> gap 17.8 |
| ship #1 (--engine hf: type callout + wipe in the hook = known native bug) | 14:11:17 | 14:16:32 | 5.3 | QA ALL PASS; motion median 6.34, near-still 15.6% |
| full-size check #1 + fixes | 14:16:32 | 14:28 | 11.5 | hair seams (Leah + Jesus), mouth-corner dots, blink lids too small, a mote on her hair, suns behind her head, still sky/card; 3 native segment renders (16-21 s each) to verify |
| ship #2 (hf) | 14:28:20 | 14:35:44 | 7.4 | QA ALL PASS; near-still 10.8% |
| full-size check #2 + fixes (incl. 2 aborted ship #3 starts) | 14:35:44 | 14:43:44 | 8.0 | night->dawn dissolve ghost (xf runs before `from`), Jesus half out of frame on the last line, card/dawn motion; segment renders |
| ship #3 (hf) | 14:43:44 | 14:48:42 | 5.0 | QA ALL PASS; near-still 13.2% (dawn now still) |
| dawn motion (sky layer .55, drifting clouds, rising beam behind the hills) + 3 segment tests | 14:49 | 14:55 | 6.0 | |
| ship #4 (hf, final) | 14:55:14 | 15:00:34 | 5.3 | QA ALL PASS; motion median 6.43, near-still 7.4% |
| full-size check #3, thumbnail, social, logs | 15:00:34 | 15:06 | 5.5 | |

**Totals:** ~73 min wall clock (13:53-15:06), all active (no approval wait in this agent). Slowest stage: full-size checks +
fixes (~25 min over 3 rounds) and 4 ships of 5-7.5 min (CPU shared with siblings, load ~17-21).

## Paid calls (kie.ai, logged in work/kie_log.jsonl)
| Item | Model | Credits |
|---|---|---|
| leah_sit pose (Leah sitting, hugging her knees) | gpt-image-2-image-to-image | 6.00 |
| Suno score "Morning Comes" (43 s, 2 takes; take a used) | ai-music-api/generate V6 | 12.00 |
| ElevenLabs v4, 9 lines (Sarah x4 = 1.57, George x5 = 2.23) | elevenlabs/text-to-speech-v4 | 3.80 |
| **Total** | | **21.80** (cap 24) |
