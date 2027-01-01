# x52-chose-you-first: stage timing (UTC, Jan 1 2027)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (brief, FAST, LESSONS x42/x43, x43 model, blueprints) + KJV check | 13:26 | 13:28 | ~2 (+ earlier read-in in same agent) | script from the planning session's handoff; 3 refs verified with verse.py |
| kie jobs (5 ElevenLabs lines, Suno, embrace pose), all parallel | 13:28:30 | 13:29:17 | 0.8 | all 7 succeeded first try |
| pose: make_puppet + static rig + magenta check | 13:29:17 | 13:30 | 0.7 | clean cut-out, hands correct |
| voices: concat + loudnorm + transcribe x2 + dialogue.py + canon; music pick (RMS arc) | 13:30 | 13:31 | 1.0 | 33.4 s; Suno take B (bloom at 24-28 s = embrace) |
| scenes_x52.py (park, room, phone, bench, table, chairs, bubbles) + 4 synth SFX + make_yaml.py | 13:31 | 13:36 | 5.0 | |
| build + look loop (4 builds, 40-frame sheet, full-size snapshots) | 13:36 | 13:44:52 | 8.9 | swing is rig2-only -> bubbles slide up from behind an input-bar cover; move anticipation tilts props -> visible bubbles never move; Kai crown seam -> head ellipse enlarged |
| ship #1 (--engine hf: type callout + wipe known native bug) | 13:44:52 | 13:49:48 | 4.9 | QA ALL PASS |
| full-size check of ship #1 + fixes (card motion, embrace staging, Jesus shoulder seam) + ship #2 | 13:49:48 | 13:56:44 | 6.9 | ship #2 still showed shoulder lines (old-rig arm cut edges, not breath) and 11.3% still (card) |
| ship #3 (jesus_still, park card) + full-size check (1 fps all shots, 2 fps first 3 s) | 13:57:41 | 14:02:58 | 5.3 | QA ALL PASS, still 0.9%; phone cut off at frame edge in embrace |
| ship #4 (phone into frame) | 14:02:58 | 14:10:39 | 7.7 | QA ALL PASS (slow: siblings rendering too) |
| switch hook/close/arrive to sibling pose kai_sit on the bench, tighter Kai CU; build + snapshots | 14:10:39 | 14:12:54 | 2.3 | |
| ship #5 FINAL | 14:12:54 | 14:17:17 | 4.4 | QA ALL PASS, motion median 5.47, still 0.9% |
| thumbnail + caption + social + logs | 14:17:17 | 14:19 | ~3 | |

**Totals:** active work ~55 min (13:26 agent start -> 14:19). Wall clock ~55 min; no waiting for a yes (the build was pre-approved in the root chat up to 24 credits).
**Slowest stage:** 5 ships at 4-8 min each (~29 min, siblings share the 4 cores). Three were for glitches found only at full size (Jesus shoulder hairline, still verse card, phone off-frame) and one for the sibling's new kai_sit pose.

## Paid calls (kie.ai), all first try
| Job | Model | Credits |
|---|---|---|
| el_k1 Kai "Jesus... everybody takes me for granted. Who's ever there for me?" | ElevenLabs v4, Liam | 0.78 |
| el_k2 Kai "I keep chasing people who never choose me." | ElevenLabs v4, Liam | 0.45 |
| el_k3 Kai "You... chose me?" | ElevenLabs v4, Liam | 0.22 |
| el_j1 Jesus John 15:16 clause | ElevenLabs v4, George | 0.56 |
| el_j2 Jesus Jeremiah 31:3 clause | ElevenLabs v4, George | 0.56 |
| music (Suno V6, 36 s, 2 takes; take B used) | ai-music-api/generate | 12.00 |
| kai_jesus_embrace pose | gpt-image-2-image-to-image | 6.00 |
| **Total** | | **20.57** (cap 24) |
