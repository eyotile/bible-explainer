# Session log: x06 "Joseph's Hardest Christmas"

Branch: `claude/x06-joseph`. Final video: `svg/build/joseph_post.mp4` (v2, 90.7 s, `story.py qa` ALL PASS).
kie.ai spend: 4.27 credits in total (v1 voices 2.90, v2 character voices 1.37). Email addresses in user messages are redacted.

## 1. User messages, verbatim and in order

The task brief came from the root session, not from the user. It covered setup, the rules and the cast/voices. Then the user wrote:

1. "Permission granted for this exact command only, as one whole string: "cd /home/user && bash video-studio-claude-plugin/plugins/video-studio/bin/vs setup --ai 2>&1 | tail -15; ln -sf \"$PWD/video-studio-claude-plugin/plugins/video-studio/bin/vs\" /usr/local/bin/vs; vs doctor 2>&1 | tail -25". This does not approve any other command, any part of this one, or running it with added options such as turning off the sandbox, extra network access, or running in the background. You may now retry this exact command if you would like. This covers one run."
   - I ran the plugin setup once. `vs doctor` was ready (faster-whisper, node, opencv, rembg).
2. "lets start our post i want 1:30 ad"
   - Taken as the go for the voices (about 3 credits on Gemini TTS, already quoted).
   - Three lines were added to the script to reach 1:30: Matthew 1:20b, "every plan… gone in one sentence", and "the carpenter's son" (Matthew 13:55).
   - Generated the narrator (Orus) and Joseph (Iapetus).
3. "send me the video when it's done"
   - Waited for the render, fixed the true-peak QA fail, checked the frames and fixed text overlapping faces.
   - Sent v1 (90.5 s, QA ALL PASS).
4. "i want to make more engainng like adding a background music that is designed in each level expression to feel it higly and make the character also engage in talking no fully narrated by the main VO so it had to be they had some part something like 40% enging the charactere synching with tiere voice"
   - Rewrote the script so characters speak about 40% of the time: Joseph 5 lines, Mary 2, the angel speaks Matthew 1:20.
   - Planned a beat-by-beat score.
   - Quoted about 1 credit and asked which voice the angel should use.
5. "yes go ahead, use Alnilam for the angel"
   - Generated Joseph (Iapetus), Mary (Leda) and the angel (Alnilam): 1.37 credits.
   - Reused the existing narrator audio.
   - Built v2 (39% character speech, 10 music cues), QA ALL PASS, sent.
6. "alrgiht lets push it drive lets first create a folder called Bible Expaliner and there we. create a folder by the post name and put it there"
   - Created `Bible Explainer/Joseph's Hardest Christmas` through the Drive connector and uploaded `caption.txt`.
   - The video (47 MB) is over the connector's ~7 MB limit.
7. "no we have this puting file on drive feature inside our plugin whihc push any amount of file i mean in size"
   - Found `vs deliver` (Apps Script + resumable upload sessions) and ran `vs deliver setup` for the folder.
   - Reviewed `Code.gs`, sent it to the user with install steps.
8. "Execution log … Exception: No item with the given ID could be found. Possibly because you have not edited this item or you do not have permission to access it. inbox_ @ Code.gs:27 setup @Code.gs:17"
   - Diagnosed it: the script's Google account can't see the connector-made folder.
9. "created the folder manully by the name and runed but still got the same error"
   - Explained that the script opens the folder by its ID, not by name.
   - Searched Drive and found that the user's hand-made folder isn't visible to the connector's account, which proved there are two different accounts.
10. "no am using this email and createdd inside tere [script account email]"
    - Shared the connector-owned Bible Explainer folder with the script account as Editor.
11. "done it ran, upload the video now"
    - Ran `vs deliver inbox`, `plan`, created the request in Drive, read the answer and ran `upload`.
    - Checked the Drive file size: 47,359,894 bytes, matching the source.
12. "and do this for thee other 4 sessions"
    - Fetched `claude/x07-night-shift`, `x08-gifts`, `x09-simeon` and `x10-immanuel` (latest v2 post of each; Gifts = `svg/build_v2/gifts_v2_post.mp4`).
    - Delivered them the same way, plus each `caption.txt`.
    - All four sizes match the source.

## 2. Decisions and why

- **Engine and cast:** `tools/svgkit` with the existing puppets (joseph, mary, angel, manger, donkey) and the `star` prop. No new art was needed, so no image credits were spent.
- **Voices:** the root session switched the project to `google/gemini-3-8-flash-tts` (about 2 credits a minute) before any generation, so the ElevenLabs voices were never used.
  - Narrator: Orus. Joseph: Iapetus (young-man style: "quiet resolve"). Mary: Leda.
  - Angel: Alnilam. The user approved it; Charon stays reserved for Jesus.
  - Kept the root's base style sentences exactly and appended a per-scene emotion.
- **Length 1:30:**
  - v1: the narrator script grew from about 165 to 209 words; pauses were tuned in `work/plan.json`.
  - v2: one narrator line was dropped ("In that town… ruin her") and pauses were tightened to 0.25–0.55 s.
  - `story.py` adds the outro tail (at least 3.2 s with a comment card), so the narration should end at about 87 s for a 90 s video.
- **v2 dialogue:**
  - The narrator recording was reused by cutting lines from `tx_narrator.json` word ranges, so no narrator credits were spent.
  - The line "The Bible never records a single word Joseph said" was removed because it contradicts Joseph speaking.
  - The log notes that the Joseph and Mary lines are dramatised.
  - Character share was checked from `work/lines.json`: 39%.
- **Music, v1:** Silent Night music box, with full strings from "I'm staying".
- **Music, v2 (one mood per beat):**

  | Time (s) | Mood |
  |---|---|
  | 0 | hook_minor |
  | 6.6 | warm |
  | 14 | tense |
  | 24.4 | tears |
  | 31.9 | promise |
  | 35.9 | rise |
  | 47.7 | slowmo |
  | 56.6 | rise |
  | 62.2 | silent_night_full |
  | 80.3 | silent_night |

  Volume is at the engine cap of 0.14, with ducking on. The voice-over-music gap is 22.3 LU (at least 15 is required).
- **Scenes:** chosen to give each beat its own mood (8 scenes, 7 moods):
  - bethlehem_night for the hook
  - village golden for the carpenter
  - house_inside lamp for the news, then grey for "gone"
  - bedroom_night for the dream
  - angel_sky for the angel
  - desert at dusk for "walk away"
  - desert_night for the road
  - stable for the end
- **Close-ups:** same framing as x05: char `[540, 2080, 1.85]` with cam `z ~1.0-1.1, y ~1060-1080`. Hard cuts on the hook, the news, "gone", the choice and "I'm staying".
- **Callouts:**
  - Matthew 1:20 as `words` (lit word by word while the angel speaks).
  - Stamps: NOT HIS, ~90 MILES, STAY = TRUST GOD. Grows: GONE., JUST STAY.
  - Nazareth → Bethlehem `map`, and a Matthew 13:55 label.
- **Ending:** `outro: {comment: "Who are you choosing to stay for this Christmas? Type their first letter 💬"}`. No link or brand.
- **Drive delivery:**
  - The connector account owns `Bible Explainer`; it is shared as Editor with the account that runs the Apps Script.
  - Delivery target `bible-explainer`: root `1H1V7Tc79CJKZqIbL0F-AiaVPO5oTaZzn`, inbox `_claude_uploads` `1KHL0f0BMdhGRtzWJ7-Wqhn-pMDH6RfqJ`, saved in `video-studio/style/delivery.json`.
  - One subfolder per post, named after the post title. Drive folder names avoid a colon: "Immanuel - 700 Years Early".

## 3. Problems and fixes

- **Plugin setup blocked:** the auto-mode classifier blocked `vs setup --ai` plus the `/usr/local/bin` symlink. The user then approved that exact command once.
- **Failed TTS take:** Gemini TTS returned a 0.07 s file for the 2-word line "I'm staying." The redo with a longer text ("I'm staying. I'm staying with her.") worked, and only words 0-1 were used. Lesson: very short single lines can come back empty, so give the model a little more text and cut it.
- **`vs transcribe` output name:** `-o work/tx_x` writes `work/tx_x.json` + `.md`. Don't add an extension.
- **Whisper mistakes:** fixed in `tx_*.json` before running `dialogue.py`, not with `plan.fix`, which applies to every occurrence of a word:
  - "and" heard as "in"
  - "90" instead of "ninety"
  - "his son" instead of "His Son"
  - a lowercase first word
- **QA true peak:** QA failed at a true peak of -0.4 dBFS (limit -0.5). Fixed after the render without touching the picture: `ffmpeg -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=11`, then QA ALL PASS. Running `story.py qa` while the render is still writing the post crashes on loudness parsing, so wait for the render to exit.
- **Text placement:**
  - Callouts of 30+ characters at size 64 ran off the frame. Fix: shorter text ("ALMOST WALKED AWAY") or size 50.
  - Callouts at y 540-600 covered faces in close-ups. Where the face sits depends on the close-up framing (cam y 1480 versus 1080), so check `qa_keyframes.jpg` after each framing change and move the text to an empty band.
- **Counter fx:** the `counter` fx (1000→0) read wrong for "no words recorded". Replaced it with a fade label plus a "0" stamp.
- **Drive connector limit:** uploads stop at about 7 MB. Use `vs deliver` for videos.
- **"No item with the given ID":** the Apps Script ran under a different Google account than the Drive connector. Making a same-name folder doesn't help, because the script uses the folder ID. Fix: share the target folder with the script's account as Editor, or run the script in the connector's account.
- **Escaped answer files:** the connector returns the script's `res_*.json` with markdown escapes (`\[`, `\_`, `\&`). Unescape before saving locally for `vs deliver upload`.
- **Nothing committed under `out/`:** the project's `out/` is gitignored, so the delivery records stay local. Don't commit `res.json`; it holds the one-time upload links.

## 4. Lessons for the next sessions

1. Quote kie.ai credits before every generation, even tiny ones. Gemini TTS costs about 0.03 credits per short line and about 2.8 credits for 90 s of narration.
2. For engaging story posts, aim for about 40% of the speaking time from characters, each with a `talk` action timed to its line from `work/lines.json`. Keep the narrator for bridges and the scripture setup, and let the angel or prophet speak the verse itself, shown as a `words` callout.
3. To add dialogue later, reuse the existing narrator recording by cutting lines with `dialogue.py` word ranges. That way only the new character lines cost credits.
4. Score the video beat by beat in `music.synth`, not with one carol. Change the mood at each emotional turn, keep a carol (`silent_night_full`) for the birth, set volume to 0.14 and leave ducking on.
5. Aim for narration ending about 87 s for a 1:30 video, because the comment outro adds at least 3.2 s.
6. Check `qa_keyframes.jpg` after every render. QA passes do not catch text over faces.
7. Use hard cuts on the hook, the bad news, the choice and the decision line. Keep the shot rate around 14 per minute.
8. Deliver to Drive with `vs deliver plan/upload` into `Bible Explainer/<post title>`. The script is already installed and the target is saved. Check each file size with `get_file_metadata` afterwards.
