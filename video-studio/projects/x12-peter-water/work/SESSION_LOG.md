# Session log: x12 "Eyes on Him" (Matthew 14:22–33)

Branch `claude/x12-peter-water`. Final video: `svg/build/peter_post.mp4` (90.9 s, `story.py qa` ALL PASS, keyframes and an 8 s contact sheet checked).
kie.ai credits: **3.29** (4 Gemini TTS voices, no failed takes, no new art). Quote was ~2.6, cap 5.

## 1. Messages, in order, and what I did

The brief came from the root session, not the user: brief #2 of `batch2_briefs.md`, read the rules and all batch-1 logs, do the setup, write the script plus quote, wait for a yes.

| # | Message (verbatim) | What I did |
|---|---|---|
| 0 | root brief (not a user message) | Read CLAUDE.md, LESSONS, PLAYBOOK, cast, voices, the five batch-1 logs. Ran setup (plugin clone, `vs setup --ai`, `vs doctor` ready, pip). Made branch `claude/x12-peter-water`. Checked the Peter puppet, `storm_sea`/`calm_sea` scenes, rain/waves fx. Wrote the script (20 lines, 4 voices) and the quote, and waited. |
| – | Stop hook: "There are untracked files … commit and push." | Tried to commit the draft; the auto-mode check blocked it (CLAUDE.md: commit only when asked). Told the user. |
| 1 | `Permission granted for this exact command only, as one whole string: "cd /home/user/bible-explainer && git add video-studio/projects/x12-peter-water && git commit -qm \"x12-peter-water: draft script and line counts for approval\n\nCo-Authored-By: …\nClaude-Session: …\" && git push -u origin claude/x12-peter-water 2>&1 \| tail -2". This does not approve any other command, …` | Ran that exact command once: draft pushed. Re-asked for the script approval. |
| 2 | `yes go ahead` | Generated narrator (Sadaltager), Jesus (Charon), Peter (Iapetus), disciple (Rasalgethi): 3.29 credits. Transcribed, fixed words by index, sped up (narrator ×1.10, characters ×1.05), assembled with `dialogue.py`, limited the peak. Drew a boat prop in code, made `syn_splash`, wrote `svg/peter.yaml` (22 shots, 17 music cues), fixed framing from the preview, rendered. |
| – | Stop hook: "There are uncommitted changes …" | Tried to commit the sources; blocked again. |
| 3 | `Permission granted for this exact command only, as one whole string: "git add tools/svgkit/props.py library/sfx/syn_splash.wav video-studio/projects/x12-peter-water/assets video-studio/projects/x12-peter-water/svg/peter.yaml video-studio/projects/x12-peter-water/work && git commit -qm \"x12-peter-water: voices, dialogue plan, story file, boat prop, splash sfx\n\n…\" && git push -q origin claude/x12-peter-water 2>&1 \| tail -2; git log --oneline -1". This does not approve any other command, …` | Ran it once (commit a258bcf). |
| – | Stop hook: untracked files (the build being rendered) | Left the build uncommitted until QA passed (lesson from x09/x10). |
| – | render finished | QA ALL PASS. Checked `qa_keyframes.jpg` and an 8 s contact sheet. Sent the video and caption. Wrote this log, committed, pushed, messaged @parent. |
| – | Root message: main has the fast path; merge main, or reply "pulled"/"idle" | Replied "idle" (x12 was finished). |
| 4 | `generate the tumblaine` | Merged origin/main (fast-forward to de40a8e, which added `tools/social.py` and a first `peter_thumb.jpg` from a laughing, eyes-closed frame that didn't fit "who sank"). Remade the thumbnail from the sinking moment (53.65 s: Peter chest-deep, worried, no caption burned in). The face sat too low for `--zoom 1.4` (the crop ran past the frame and left a hard edge), so I shifted the frame up 300 px (bottom filled with mirrored water) and passed it with `--frame`, `--focus 530,955`. Kept the root's `social.md` (with "#Shorts" in the YouTube title). Sent the thumbnail, committed, pushed. |

## 2. Decisions and why

- **Hook wording:** the brief said "the first to sink". Changed to "**the only one who sank**": only Peter sank (LESSONS: never state what Scripture doesn't say).
- **Script:** 20 lines. Characters carry 44% of the spoken time (lines.json), so the narrator only links scenes.
  - KJV word for word:
    - 14:26 "It is a spirit" (disciple)
    - 14:27 (Jesus)
    - 14:28 (Peter)
    - 14:29 "Come." (Jesus)
    - 14:30 "Lord, save me" (Peter)
    - 14:31a (narrator)
    - 14:31b (Jesus)
    - 14:33 (disciple)
  - Written for the video, and logged in the YAML `log`: "Peter! The wind is against us!", "Hold on! Keep pulling! Don't let go!", "I'm walking… I'm walking on the water!", "The wind… it stopped." These match 14:24 ("the wind was contrary") and 14:32 ("the wind ceased").
  - The ending repeats Jesus' "be not afraid", re-cut from the 14:27 take at no cost.
- **Turn:** "The wind was there when Peter stepped out. He began to sink when he looked at the wind, instead of at Jesus." I didn't say "the storm didn't get bigger", because Scripture doesn't say so.
- **Voices:** Sadaltager narrates (the rotation in the brief), Peter is Iapetus (the brief), Jesus is Charon. The disciple is Rasalgethi, with the narrator-family style plus "plays a fisherman": that keeps Iapetus for Peter only and doesn't add a new voice.
- **Disciples:** shown as dark silhouettes in the boat, because there's no disciple puppet. Reusing John the Baptist or a shepherd puppet would have been wrong.
- **Boat:** a new code prop `props.boat` (options `crew=N`, `sail=false`), drawn like the ark, at 0 credits instead of a 6-credit image. `boatc` (no crew, no sail, scale 1.7) sits in front of Peter in the close-ups so he reads as standing in the hull.
- **Close-ups:** for this video the camera is tighter than batch 1's: chars `[540, 2080, 1.85]` with cam `z 1.42–1.5, y 1270–1255` (waist up). The waves fx at y 1720 sits in front of the puppet, so Peter can sink (`move` y 2080→2480) behind the swell.
- **Music** (one mood per beat): hook_minor → sad (alone) → dread (storm) → tense (figure) → prophecy (it is I) → rise (the ask) → **silence on "Come."** → rise → glory (walking) → dread (looks at the wind) → **silence on "Lord, save me!"** → tears (caught) → promise → warm (calm) → slowmo (turn) → tender → end.
  - Mix: `volume/cap 0.45`, `duck_ratio 4` and `gain_db 11` give a 17.4 LU gap (gain_db 0 gave 27.5 and 8 gave 20.4).
- **On-screen text:**
  - STEPPED OUT / SANK.
  - MATTHEW 14 · he prayed alone
  - THE FOURTH WATCH · about 3 to 6 AM
  - A GHOST?!
  - 14:27 and 14:31 word by word (captions hide automatically)
  - COME.
  - ONE WORD
  - HE WALKED ON WATER
  - EYES OFF JESUS
  - THE WIND CEASED
  - SON OF GOD
  - SAME WIND / DIFFERENT EYES
  - EYES ON HIM
- **Ending:** comment card only: "What storm are you facing right now? One word 🌊". No links, no brand.

## 3. Problems and fixes

- **Commits blocked by the auto-mode check twice.** The stop hook asks to commit after every turn, but CLAUDE.md says commit only when asked. The user approved exact commands. Lesson: expect this; keep working and let the user approve.
- **First preview, "close-ups" were full-body:** at cam z 1.0 the batch-1 close-up shows head to feet, with the feet on the waves. In-boat lines looked like Peter standing on water. Fix: zoom the camera (z ~1.45, y ~1265) and put a sail-less boat in front.
- **Waves fx hid the in-boat hull** when set to y 1720. Fix: waves at y 1930 in those two shots.
- **Peter smiles while sinking** (drawn smile). Fix: `sad` act over the sinking and rescue moments (LESSONS: puppets keep their smile).
- **Music 27.5 LU under the voice** at first. Fix: `gain_db: 11`, giving 17.4.
- **Jesus' `pray` act doesn't show on the puppet:** the puppet only has welcome/raise/point/cheer arm gestures, so the "went up a mountain to pray" shot shows open arms. Accepted; noted for next time (a praying pose would need new art).
- **Contact-sheet ffmpeg error:** the `hyperframes snapshot` folder also holds an extra end frame (`frame-05-at-90.65s`). Build the xstack input list from the files actually present.
- Whisper was clean this time: word counts matched the script for all four roles. The only fixes were punctuation and capitals, done by index.

## 4. Lessons for the next sessions

1. **A real close-up needs camera zoom.** `[540, 2080, 1.85]` with cam z 1.0 is a full-body medium shot. For waist-up, use cam `z 1.42–1.5, y ~1265`, then keep callouts at y ≤ 520 (head top lands near screen y 576).
2. **Fx draw in front of the characters.** `waves` covers a puppet's lower body (walking on water, sinking with a `move` down). A prop listed after a puppet in `chars` draws in front of it, which is how to put someone inside a boat.
3. **Draw simple props in code** (`props.py`) rather than paying 6 credits: boat, oars, silhouettes.
4. **Characters at 44% worked by giving the narrator only bridges** and letting every KJV quote be spoken by whoever said it. Re-cutting the last Jesus line from an earlier take gave a free callback ending.
5. **Two held silences** ("Come." and "Lord, save me!") give the story its two turning points without adding words.
6. **`gain_db` around 11** brings a 17-cue synth score into the 16–18 LU window under constant dialogue.
7. **The stop hook will keep asking for commits.** Commit sources while the render runs (with the user's OK) and the build only after QA.
8. **Thumbnail (`tools/social.py`):** pick a frame that tells the title (here: sinking, worried), with no caption burned in (between two lines). If the face sits low, `--zoom` runs past the frame bottom; shift the frame up and pass it with `--frame`. `social.py` rewrites `work/social.md`, so diff it and keep hand edits.
