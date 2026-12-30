# x42-neither-do-i: stage timing (UTC, Dec 29 2026)

| Stage | Start | End | Minutes | Notes |
|---|---|---|---|---|
| read-in (FAST, LESSONS, x39 template) | 14:32:52 | 14:34:00 | 1.1 | |
| script check + cast + job inputs + quote | 14:34:00 | 14:36:00 | 2.0 | KJV verified with verse.py; quote sent |
| (blocked on push 403 + hook) | 14:36 | 14:38 | 2 | commit ok, push 403 (gh = Eyu-tile) |
| engine patch apply | 14:58:30 | 14:59:50 | 1.3 | artifact read, sha256 ok, git apply clean, setup.sh 49 s |
| **waiting for the user's yes** | 14:36 | 16:04:48 | (88.8) | not work time |
| puppet art + voices + music (kie) | 16:04:48 | 16:07:20 | 2.5 | all jobs in parallel; Aria refused -> Lily; 4 puppets made + rigs fixed on a grid |
| voices (loudnorm, transcribe x5 parallel, dialogue.py, canon captions) | 16:07:20 | 16:08:32 | 1.2 | 91.7 s of speech |
| scenes_x42.py + make_yaml.py + bed + clack SFX | 16:08:32 | 16:13:59 | 5.5 | |
| build + look loop | 16:13:59 | 16:18:27 | 4.5 | 3 builds (~40 s each), 1 fix pass on edge crops |
| render (ship #1, native) | 16:18:27 | 16:23:31 | 5.1 | 293 s, QA ALL PASS, parity 0.995 |
| QA / fix loops | 16:23:31 | 16:43:00 | 19.5 | keyframes + 10 fps strips at all 17 cuts; 3 re-ships (judah edge + sparkle on face; dip->wipe; floating stone), 2-pass re-encode 66 -> 41 MB |
| thumbnail + caption + social | 16:41:00 | 16:44:00 | 3.0 | caption written during ship #1 |
| session log + commit + push | 16:44:00 | see SESSION_LOG | ~3 | |

**Totals:** active work ≈ 49 min (14:32:52–14:38 + 14:58–15:00 + 16:04:48–16:47); wall clock 2 h 14 min, of which 89 min waiting for the spend approval.
**Slowest stage:** QA/fix loops (19.5 min): every fix after the first render costs a full ~5 min ship. Next time: render 10 s segments of the shots I change (`render.mjs --start/--end`) instead of re-shipping, and run a frame-edge/stone-to-hand check on the 40-frame sheet before the first ship.
