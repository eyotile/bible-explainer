# Session log: x15 "Five Stones" (Kids' Corner, 1 Samuel 17)

Branch: `claude/x15-david-stones`. Final video: `svg/build/stones_post.mp4`.
kie.ai credits: **14.97** (Goliath art 6, Saul art 6, voices 2.97). See `work/kie_log.jsonl`.

## 1. Messages in order, and what I did

The brief came from the root session, not from the user: make brief #5 of `batch2_briefs.md` to the batch-1 v2 standard, read the rules, lessons, playbook, cast, voices and all five batch-1 logs, do the setup, write the full script and the credit quote, and wait for a yes.

| # | From | Message (verbatim) | What I did |
|---|---|---|---|
| 1 | root brief | (task brief, not a user message) | Read everything, cloned the plugin, ran `vs setup --ai`, `vs doctor` and pip (all passed). Wrote `work/script.md`: 17 lines, about 51% character speech, KJV lines, the quiz, the comment card. Quoted ≈14.9 credits (≈18 worst case). Waited. |
| 2 | stop hook | "There are untracked files in the repository. Please commit and push these changes to the remote branch." | The commit/push was held by the permission check. CLAUDE.md says commit only when asked, so I didn't retry and asked the user to approve the quote. |
| 3 | user | "Permission granted for this exact command only, as one whole string: "git add video-studio/projects/x15-david-stones/work/script.md && git commit -qm \"x15 Five Stones: script v1 and credit quote (awaiting approval)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YacuxRB3cnTovfES3hRxNm\" && git push -u origin claude/x15-david-stones 2>&1 \| tail -2". This does not approve any other command, any part of this one, or running it with added options such as turning off the sandbox, extra network access, or running in the background. You may now retry this exact command if you would like. This covers one run." | Ran that exact command once. The branch was pushed with the script. |
| 4 | user | "yes go ahead" | Generated Goliath and Saul art plus four voices (14.97 credits). Built two puppets, transcribed and assembled the dialogue, wrote the story file, built, fixed framing, rendered, ran QA (ALL PASS) and checked frames. The quiz stones were too small to count, so I added an optional `r=` to the stone fx and re-rendered. QA ALL PASS again; sent the video (92.4 s) and caption. |
| 5 | stop hooks | "There are untracked/uncommitted changes… commit and push." | Held until QA passed, then made the end-of-session commit. |

## 2. Decisions and why

- **Cast:**
  - David is the existing puppet. It already holds a sling and a shepherd's bag, so it needed no new art.
  - Goliath and Saul are new GPT Image 2 image-to-image art, made from the Jesus B reference with the same prompt frame as the cast designs.
  - Sheep, lion, bear and Pip the lamb are existing props.
- **Voices:**
  - Narrator: Sadaltager, with "telling a Bible story to children: warm, playful wonder".
  - David: Iapetus, styled as a brave shepherd boy in his late teens.
  - Goliath: Algenib, booming and mocking, kept cartoonish for children.
  - Saul: Algieba, an older king, worried.
  - Each role was one request, with one turn per emotion.
- **Scripture:**
  - Every character line is KJV: Goliath 17:10 and 17:43; David 17:32b, 17:37a, 17:45 (to "LORD of hosts") and "the battle is the LORD's" (17:47); Saul 17:33, shortened with an ellipsis.
  - Only 17:45 has a reference label, and it is shown word by word.
  - "Over nine feet" is six cubits and a span (17:4).
- **Quiz:**
  - The narrator never says "five".
  - The `ask` beat (Pip and the bubble "HOW MANY STONES?") adds a 3.5 s pause, and five stones fly into David's bag during it, each with a bell, so kids can count.
  - The end card asks for the number in the comments.
- **Length:**
  - Raw takes ran 90.5 s, too long. I applied `atempo` (narrator 1.10, characters 1.04), scaled the word times and stored `tempo` in each `tx_*.json`.
  - The voice track is 85.3 s, plus the 3.5 s quiz pause and the 3.6 s tail, for 92.4 s in total.
  - Characters carry 50.9% of the spoken time.
- **Music:** a mood per beat:

  | Mood | Beat |
  |---|---|
  | hook_minor | hook |
  | dread | Goliath |
  | tense | 40 days |
  | warm | David arrives |
  | rise | "I will go" |
  | sad | Saul's doubt |
  | promise | lion and bear |
  | groove | the brook |
  | silence | the quiz |
  | tense | the mockery |
  | glory | 17:45 |
  | epic | the run |
  | silence | the throw |
  | triumph | the fall |
  | promise | the lesson |
  | end | end card |

  Volume and cap are 0.45, `duck_ratio` 4 and `gain_db` 9, for a voice-over-music gap of 19.7 LU.
- **"Fell upon his face":** Goliath falls forward toward David, in a separate shot with only Goliath, so he doesn't land on David.

## 3. Problems and fixes

- **Goliath's teeth were cut out:** the first `--keep` box was left of his head, so the pure-white pocket clean-up removed his teeth. Fix: a keep box over the real head (280,0,560,300), checked on a green background.
- **Whisper skipped David's first line** (0–4.6 s) and invented "The LORD that" at 0 s with low p. Fix: cut that stretch, transcribe it alone with a prompt, and merge the words (`work/.tx_d0.json`).
- **Close-ups showed full bodies:** a puppet at scale 1.85 and y 2080 with cam z 1.0 still shows the whole body. Fix: cam z 1.3–1.36 at y about 1330 gives waist-up close-ups (cam z about 1.15 on the verse shot, so the text clears the head).
- **The fall direction flips with a flipped puppet:** with `[x, y, s, -1]`, `fall dir=1` falls to the left (forward, toward David) and `dir=-1` falls right.
- **Ask pause timing:** numeric times in the YAML are timeline seconds after the `ask` pause is inserted, so every time after the quiz is shifted by the pause (+3.5 s).
- **Quiz stones too small:** the `stone` fx circle was fixed at r 12, which reads as a speck at phone size. Fix: `compile.py` takes an optional `r=` (default unchanged); the quiz uses r 30.
- **Keyframes can miss fast props:** the lion and bear were not in either QA keyframe of the memory shot, but they are there. Check with frames pulled at the exact action times before changing anything.
- **Music too quiet:** `gain_db` 5 only moved the gap from 25.9 to 23.1 LU; 9 gave 19.7.

## 4. Lessons for the next sessions

1. When an image shows teeth or eye whites, put the `make_puppet.py --keep` box over the actual head (check the head x on a grid first), then look at the cut-out on green.
2. For close-ups with puppets, zoom the camera (z about 1.3, y about 1330). Raising the puppet scale alone still shows the whole body.
3. `ask` beats shift every later word. Use `@word` cues after a quiz, or add the pause to numeric times.
4. Kids' quiz: don't say the answer aloud. Show it (stones plus bells during the pause), then ask for it on the comment card.
5. Flipped puppets mirror `fall dir`.
6. Anything kids must count needs size: stones at r 30 with a bell each, not the default r 12.
