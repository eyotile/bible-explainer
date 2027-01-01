# x47-what-it-cost: stage timing (UTC, Jan 1 2027)

Spend approved by the user in the root chat (cap 30 credits, plan ~24). No approval wait in this agent.

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, FAST, LESSONS x42/x43, AN2, x42/x43 models, KJV check) | 13:26 | 13:28 | 2.0 | Isaiah 53:5 verified with verse.py |
| paid jobs (kai_back, kai_tear, Suno) in parallel | 13:28:33 | 13:29:02 | 0.5 | all 3 succeeded first try |
| scenes_x47.py (written while the jobs ran) | 13:28 | 13:30 | 2.0 | hill, cross hill, close-up, card |
| puppets (make_puppet x2, static rig.json) + music pick | 13:30 | 13:31 | 1.0 | music_b: swell lands at 8 s |
| wordless soundtrack (make_audio.py) + YAML | 13:31 | 13:32:39 | 1.5 | x28 recipe: soundtrack as "narration", tail as music |
| build + look | 13:32:39 | 13:33:30 | 0.9 | 1 build |
| ship #1 (native) | 13:33:33 | 13:35:50 | 2.3 | QA ALL PASS, parity PASS; motion median 1.39 |
| full-size check #1 + fixes | 13:35:50 | 13:38 | 2.2 | light-leak stain on hair, vtracer lost hair strands, mote on forehead |
| ship #2 | 13:38:03 | 13:45:31 | 7.5 | render 403 s (CPU shared with sibling agents) |
| motion fixes (drifting clouds, card depth) + build | 13:45:31 | 13:46:55 | 1.4 | |
| ship #3 | 13:46:55 | 13:50:47 | 3.9 | near-still 13.3% |
| full-size check #2 + reveal framing fix | 13:50:47 | 13:51:38 | 0.9 | Kai drifted out of the reveal |
| ship #4 (final) | 13:51:38 | 13:56:27 | 4.8 | QA ALL PASS, parity 0.9962 |
| full-size check #3, caption, thumbnail, social, logs | 13:56:27 | 14:01 | 4.5 | |

**Totals:** ~35 min wall clock, all active (no approval wait). Slowest stage: re-ships (4 x 2.3-7.5 min; CPU shared with siblings).

## Paid calls (kie.ai, logged in work/kie_log.jsonl)
| Item | Model | Credits |
|---|---|---|
| kai_back pose (Kai from behind, looking up) | gpt-image-2-image-to-image | 6.00 |
| kai_tear pose (head-and-shoulders close-up, one tear) | gpt-image-2-image-to-image | 6.00 |
| Suno score "What It Cost" (28 s, 2 takes) | ai-music-api/generate V6 | 12.00 |
| **Total** | | **24.00** (cap 30) |
