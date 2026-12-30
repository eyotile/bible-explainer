# x43-two-doors: stage timing (UTC, Dec 30 2026)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (FAST, LESSONS x42, x42 model, cast) + KJV check + quote | 07:46:37 | 07:52:30 | 5.9 | all 5 refs verified with verse.py |
| merge rig v2 (a055e24) + read FAST rig v2 + job files + script.md | 09:16:20 | 09:22:00 | 5.7 | free prep while waiting |
| **waiting for the user's yes** | 07:52:30 | 11:06:58 | (194) | not work time (rig v2 landed 09:16 meanwhile) |
| kie jobs (Kai puppet, 9 ElevenLabs lines, Suno) | 11:06:58 | 11:07:32 | 0.6 | all 11 in parallel, all succeeded first try |
| puppet: make_puppet + rig.json + rig2.json (grid) + rig_check | 11:07:32 | 11:09:30 | 2.0 | rig v2 arms written by hand from the grid; PASS on 2nd pass (looser outer poly) |
| voices: concat + loudnorm + transcribe x2 + dialogue.py + canon | 11:09:30 | 11:10:30 | 1.0 | 41.1 s |
| scenes_x43.py + swing act + 3 SFX + make_yaml.py | 11:10:30 | 11:14:55 | 4.4 | |
| build + look loop | 11:14:55 | 11:18:34 | 3.7 | 3 builds (~45 s), 40-frame sheet |
| ship #1 (native, parity FAIL -> hf re-render) | 11:18:34 | 11:26:01 | 7.5 | native shows the next shot ~0.3 s early at 10.37 s |
| fix + ship #2 (--engine hf) | 11:26:01 | 11:30:32 | 4.5 | point arm target, open-shot framing |
| 10 fps strips + thumbnail | 11:30:32 | 11:31:16 | 0.7 | thumbnail exposed `yell` raising both arms |
| fix + ship #3 (--engine hf) + thumbnail + motion check | 11:31:16 | 11:36:30 | 5.2 | QA ALL PASS |
| caption, log, commit, push | 11:36:30 | ~11:40 | ~3.5 | |

**Totals:** active work about 39 min (07:46-07:52, 09:16-09:22, 11:07-11:40). Wall clock 3 h 54 min, of which about 3 h 14 min was spent waiting for the spend approval.
**Rig v2 stages:** Kai's rig2.json from the grid took 2.0 min including 2 rig_check runs. reach/IK worked first time (Kai to gold.handle and pleaf.handle, Jesus to a stage point and to pleaf.push).
**Slowest stage:** re-ships (3 x 4.5-7.5 min). The native parity FAIL cost an extra 3 min on ship #1.
