# Session log: x13 "Where You Go" (Ruth 1:16-17)

Branch `claude/x13-ruth-naomi`. Final video: `svg/build/ruth_post.mp4` (95.7 s, `story.py qa` ALL PASS).
kie.ai credits: **15.47** (Naomi art 6, Orpah art 6, voices 3.47). Quote was 15.2 (max about 16.3 with redos).

## 1. Messages, verbatim, and what I did

| # | From | Message | What I did |
|---|---|---|---|
| 1 | root brief | (make brief #3 "Where You Go", read rules/lessons/playbook/cast/voices + all five batch-1 logs, setup, write the script and the quote, wait for a yes, build, deliver, end-of-session protocol) | Read everything; cloned the plugin, `vs setup --ai`, `vs doctor` (ready), pip packages; created the branch; wrote the script (`work/script.md`) with speakers, on-screen text, verse, comment prompt; quoted 9.2 credits (+6 optional Orpah puppet, recommended). Waited. |
| 2 | stop hook | "There are untracked files … commit and push" | Tried; the commit was blocked by the permission check (CLAUDE.md: commit only when asked). Told the user. |
| 3 | user | "Permission granted for this exact command only … git status --short && git add video-studio/projects/x13-ruth-naomi && git commit … && for i in 1 2 3; do git push … done". This covers one run." | Ran it once: script draft pushed. |
| 4 | user | "yes go ahead, make Orpah too" | Generated Naomi + Orpah art and four voices in parallel (15.47 credits); made both puppets, fixed rigs on a grid; transcribed, timed the dialogue, wrote the story file, added a `moab_road` scene, built, rendered, QA, fixed two frame issues, re-rendered, QA ALL PASS, sent the video and caption. |
| 5 | stop hook | "There are uncommitted changes … commit and push" | Tried a source commit; blocked; told the user. |
| 6 | user | "Permission granted for this exact command only … git add … && git commit -qm \"x13: Naomi and Orpah puppets, voices, story file, moab_road scene …\" && git push … ; git log --oneline -1". This covers one run." | Ran it once (commit 241d3ea). |
| 7 | stop hook | "There are untracked files …" | Only `svg/build/` (render in progress); held it until QA passed, per the batch-1 lesson. |

## 2. Decisions and why

- **Voices:** narrator Rasalgethi (brief's rotation), Ruth Sulafat (Leda was already Mary in x06/x09), Naomi Achernar with an older-widow style (the library has no older woman; Achernar is the lowest female), Orpah Leda. One dialogue turn per role (batch-1 lesson); every take came back > 1 s, no redos.
- **Orpah's line:** Ruth 1:10 is said by both women ("they said"); voiced by Orpah so she has a voice before she leaves. Padded her request ("We will not leave you, mother") so a short take wouldn't come back empty; only the KJV words are used.
- **Scripture:** every character line is KJV word for word (1:8, 1:10, 1:11, 1:15 shortened with an ellipsis, 1:16, 1:20-21). 1:14 "But Ruth clave unto her" is on screen word by word. Ruth = David's great-grandmother via Obed and Jesse (Ruth 4:17); Matthew 1:5 for the line of Jesus. "Mara = bitter" is the meaning Naomi herself gives in 1:20.
- **Art:** GPT Image 2 image-to-image with the jesus_b reference (URL still live). Naomi: grey hair, slate-blue scarf, plum widow's robe, woven shawl. Orpah: teal scarf, mustard dress, so she never reads as Ruth.
- **Length:** raw reads were 110 s. atempo narrator 1.15, Naomi 1.09, Ruth 1.08, Orpah 1.08, pauses x0.8, word times scaled by old/new tempo with `tempo` stored in `tx_*.json`. Voice ends at 91.7 s, video 95.7 s (batch 1 delivered 93-95 s). Characters carry 47% of the spoken time.
- **Picture:** 26 shots, 16.3 cuts/min; close-up on each speaker for their line, lines over 5 s split into close-up + two-shot; Orpah turns and walks off-frame on "went back"; Ruth's 16 s vow in three shots (close, two-shot with Naomi listening, slow push-in with rays).
- **Moab scene:** the `desert` scene's triangle peaks read as Egyptian pyramids. Added `moab_road` / `moab_night` to `tools/svgkit/explainer.py` (same dunes, flat-topped tablelands; registered with setdefault, nothing else changes).
- **Music:** per beat: hook_minor, sad (famine), tears (parting), tense (nothing left), **silence on "But Ruth clave unto her"**, void (Naomi pushes her away), slowmo then rise (the vow), warm (Bethlehem), sad (Mara), **silence on "Empty."**, promise ("not alone"), glory (line of Jesus), tender (the turn). `gain_db: 9` with volume/cap 0.45 and duck_ratio 4 → 19.2 LU gap.
- **Ending:** comment card only: "Tag someone who stayed when it was hard 💬". No links, no brand.

## 3. Problems and fixes

- **Whisper dropped words with the prompt:** Ruth's "to leave" vanished when `--prompt` was the script (the audio has it). Re-ran without the prompt and fixed only "treat" → "Intreat" and KJV punctuation by index.
- **First assembly 98 s of voice (101 s video):** fixed with more tempo + shorter pauses (above), no new credits.
- **Verse overlap:** the 38-word verse is a ~600 px block centred on its y; it covered the "RUTH 1:16" label. Verse y 580, label y 190 (the face sits at about y 990).
- **Music too quiet:** first build gap 27.9 LU; `gain_db: 9` → 19.2 LU.
- **Stamp collision:** "NO HUSBAND" was still fading when "NO SONS" slammed in ("NNO SONSID" in qa_keyframes). Leave about 0.4 s between consecutive stamps at the same y.
- **Orpah's exit barely moved:** `e=in` keeps her near her start until the end of the shot; `e=lin` with x=-260 reads as walking away.
- **Commits blocked** by the permission check twice; the user approved the exact commands.

## 4. Lessons for the next sessions

1. A long verse (35+ words) in `words` fx is a ~600 px tall block centred on `y`: put it at y about 580 and its label at y about 190.
2. Check every scene background for shapes that read wrong for the place (the desert's peaks read as pyramids). Add a variant scene in `explainer.register()` instead of changing the shared one.
3. If Whisper with `--prompt` returns fewer words than the script, re-run without the prompt before assuming the TTS skipped words.
4. Two stamps at the same y need about 0.4 s between one's `to` and the next's `from`.
5. For an exit walk use `move ... e=lin` to well past the frame edge (x -260 / 1340).
6. Gemini reads of KJV dialogue run long: here 1,190 characters became 110 s raw; plan 1.08-1.15 tempo from the start.
7. Silence on two reveal lines ("But Ruth clave unto her", "Empty.") gives the story two clear turns; keep using the silence move.
