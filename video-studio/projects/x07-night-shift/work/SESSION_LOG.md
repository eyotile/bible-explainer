# Session log: x07 "The Night Shift" (Luke 2:8-20)

Branch: `claude/x07-night-shift`. Final video: `svg/build/nightshift_post.mp4` (v2, 93.4 s, QA ALL PASS).
Credits spent: 6.14 in total, all on kie.ai `google/gemini-3-8-flash-tts`. See `work/kie_log.jsonl`.

## 1. User messages (verbatim, in order) and what I did

The session started from the root session's brief: script #2 of `christmas_scripts_v2.md`, setup steps, and rules. That brief was not a user message.
Later the root session sent a voice update: ElevenLabs Eric/Will were replaced by the Gemini TTS library (Sadaltager, Rasalgethi, Iapetus, Charon).

| # | User message | What I did |
|---|---|---|
| 1 | "lets start our post i want 1:30 ad" | I took this as the go for the voices quoted earlier (about 2-3 credits, 5 at most). I stretched the script to about 1:30 with more of Luke 2 and Jesus' John 10:11 line. I generated four voices, assembled them, built, rendered and ran QA. I fixed the loudness (true peak) and delivered v1 (93.2 s) with `work/caption.txt`. |
| 2 | "send me the video when it's done" | I waited for the render and QA, then sent `nightshift_post.mp4` and the caption. |
| 3 | "i want to make more engainng like adding a background music that is designed in each level expression to feel it higly and make the character also engage in talking no fully narrated by the main VO so it had to be they had some part something like 40% enging the charactere synching with tiere voice" | I planned v2: two shepherds in dialogue plus the angel and Jesus, carrying 40-50% of the speech, and a music mood per beat. I reused the narrator, angel and Jesus audio and prepared two new shepherd voice requests. I quoted about 1 credit (2 at most) and asked for a yes. |
| 4 | "yes go ahead" | I generated the young shepherd (Rasalgethi) and the old shepherd (Algenib) for 1.19 credits. I rebuilt the dialogue track, rewrote the story (21 shots) with a per-beat score, made the music louder, rendered and ran QA (ALL PASS). |
| 5 | "send me the video when it's done" | I waited for QA, checked the keyframes, sent v2, committed, pushed, and reported to @parent. |

## 2. Decisions and why

### Voices (Gemini TTS through `tools/kie.py ... --ext wav`)
| Role | Voice | Why |
|---|---|---|
| Narrator | Sadaltager | Assigned by root. Uses the narrator style sentence. |
| Angel | Iapetus | Assigned by root. Style: "radiant, joyful, majestic". I moved the Bible quotes from the narrator to the angel's own voice because voices are cheap now and a voice per character feels more alive. |
| Young shepherd | Rasalgethi | Assigned by root. Each line has its own style through several `dialogue_turns` (tired, terrified, stunned, hushed awe, bursting with joy). |
| Old shepherd (v2) | Algenib | My own choice, because the library has no second shepherd voice. It is gruff but warm, in his fifties, and contrasts with the young one. I told the user. |
| Jesus | Charon | Assigned by root. Style: "tender, quiet certainty". |

- **Speed:** Gemini reads slowly with the "measured pace" style. I sped up the tracks with ffmpeg `atempo`, which keeps the pitch: narrator ×1.2, angel ×1.15, Jesus and shepherds ×1.1. I divided the transcript word times by the same factor instead of transcribing again.
- **Reuse:** v2 re-cut the paid v1 narrator, angel and Jesus audio with `plan.json` word ranges, so only the new shepherd lines cost credits.

### Script and timing
- **v1:** The script had to reach 1:30, so I added the angel's Luke 2:11, Luke 2:12, the full 2:14 and Jesus' John 10:11. The first assembly ran 98.6 s, so I cut "Just another long, cold night" and Luke 2:11, and "To… us?" now answers "to all people" directly. The voice ends at 89.4 s and the video runs 93.2 s.
- **v2:** The first assembly ran 111 s with 54% character speech, too long. I cut the old shepherd's "Another cold night, boy", shortened Luke 2:15 to "Let us now go even unto Bethlehem", tightened two narrator lines, and dropped the angel's 2:12. The voice ends at 89.6 s, the video runs 93.4 s, and characters carry 50% of the spoken time.
- **Captions** for every quote are KJV word for word (Luke 2:10, 2:14, 2:15 in part, John 10:11). Transcript words were fixed by hand in `tx_*.json` where Whisper misheard ("if"→"in", "has"→"is", "To..." and capitals).

### Scenes and puppets
- **Puppets:** only existing ones (shepherd ×2, angel ×3, Mary, Joseph, manger, Jesus) plus sheep and star props. No new art, so no image credits.
- **Scenes:** `fields_night` for the hook, the shepherds' life and the turn. `angel_sky` with mood glory for the angels. `bethlehem_night` for "looked down on" (v1), the run and telling everyone. `stable` with mood lamp for the manger. `meadow` with mood golden for Jesus the good shepherd.
- **Hard cuts** on the energy beats: sky splits, "What is that?!", "To… us?", the army, the run, telling everyone.
- **v2 shots:** close-ups on whoever speaks. Each puppet gets `talk` actions only over its own line times (taken from `work/vo_tx.json`), plus `shout`, `shiver`, `sad`, `happy`, `nod` and `cheer` to fit each line. The three angels all `talk` during "Glory to God", because the whole army is singing.
- **On-screen text** sits at y 400 for the word-by-word verses, with the reference at y 215 so the two never overlap and the text stays clear of the angel's face. There are three stamps: NOBODY TRUSTED, THE NIGHT SHIFT, THE FIRST PREACHERS. "PEOPLE LIKE YOU" is size 76 so it stays inside the frame.
- **Ending:** `outro: {comment: ...}`, the comment-only end card ("type ME"). No links and no brand, as the rules require.

### Music
- **v1:** `silent_night`, swelling to `silent_night_full` for the army of angels and for the turn.
- **v2:** a mood per beat: silent_night (hook) → sad (overlooked life) → tense ("the night everything changed") → slowmo (sky splits) → promise (angel) → epic (army) → rise (decision and run) → silent_night_full (manger) → triumph (telling everyone) → home (Jesus) → promise (turn) → end (end card).
- **Louder score (v2):** `compile.py` caps the music volume at 0.14 and ducks the music with a sidechain whenever anyone speaks. With 50% dialogue the music was almost always ducked and sat at about -43 LUFS, 31 LU under the voice. Raising `volume` or `duck_threshold` changed nothing measurable. Fix: I pre-rendered the same mood list with `synth.py score` into `assets/score.wav`, added +16 dB with an `alimiter`, and set `music: {file: ../assets/score.wav, volume: 0.14}`, with the mood list kept as a comment in the YAML. Result: the bed is at -36.5 LUFS, 24 LU under the voice (the rule needs at least 15), and it still ducks under the lines and swells in the gaps. `tools/` is unchanged.

## 3. Problems and fixes

| Problem | Fix |
|---|---|
| Gemini TTS sometimes returned near-empty audio: angel 0.02 s and shepherd 0.12 s, and the angel's empty take was still charged 1.03. | Followed the root rule: anything under 1 s gets regenerated once. Both redos were good. For the very short shepherd line I added text ("To... us? Good news... for us?") and used only "To... us?". |
| One Jesus job ended with `generate task timeout`, at 0 credits. | Retried once and it worked (0.21 credits). |
| Whisper dropped "a manger" (it read "lying in just like") and misheard KJV words. | Ran `vs transcribe ... --prompt "<script text>" --no-cache`. |
| With the prompt, Whisper skipped the old shepherd's first two lines entirely. | Transcribed that file again without the prompt. Rule: check that the word count matches the script. |
| v1 QA failed on loudness: true peak +1.7 dBFS. The single-pass `loudnorm` in compile.py overshoots on peaky TTS. | Ran `assets/vo.wav` through `acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,alimiter=limit=0.5`, rebuilt, and put the new `build/assets/mix.wav` into the rendered mp4 with `-c:v copy` (no new render). Final: -14.0 LUFS, TP -0.7. In v2 I applied it before the build, and QA got TP -1.6. |
| `dialogue.py` writes a fresh, unlimited `vo.wav` every run. | Run the limiter again after every `dialogue.py`, before `story.py build`. |
| YAML gotcha: `emph: [... true ...]` turned into a boolean and compile crashed (`'bool' object has no attribute 'lower'`). | Quoted every `emph` word. |
| `hyperframes check`: `layout:content_overlap` between the LUKE reference and the multi-line `words` callout. | Moved the references to y 215 and the words to y 400. |
| `npm error enoent` lines during build or render. | Harmless noise; the build and render both succeed. Filter it out with `grep -v '^npm'`. |
| `lipsync: toon not available, using loudness`. | Loudness-based mouths work well enough when the `talk` windows match each speaker's own line times. |

## 4. Lessons for the next sessions
1. **Quote first, every time.** Give the exact credit cost and get an explicit yes before any kie call, including small re-dos for a new version. The Gemini TTS log credits are the truth, and they come in well under the estimate.
2. **Reuse paid audio.** Use `plan.json` word ranges to re-cut lines for a new version. Only generate the lines that are new.
3. **One TTS request per role.** Give it several `dialogue_turns`, each with its own emotion in the style ("; this line: terrified"). The acting is far better than one style for all lines.
4. **Speed Gemini voices up** by 1.1-1.2 with `atempo`, and scale the transcript times instead of transcribing again.
5. **Always transcribe with `--prompt` of the script, then check that the word count matches the script.** If words are missing, run it again without the prompt.
6. **Peak-limit `assets/vo.wav` after every `dialogue.py` run**, or QA fails on true peak.
7. **Time-fit with the transcript, not by guessing.** Print `lines.json`, compute the total and the character share, then cut whole lines or phrases and tighten pauses (0.3-0.6 s within a scene, 0.8-1.1 s before the turn).
8. **For dialogue-heavy videos, pre-render the score louder.** Use `synth.py score` plus +16 dB plus `alimiter`, used as `music.file`. The built-in 0.14 cap plus ducking buries the music under constant dialogue. Aim for a 20-25 LU gap; QA needs at least 15.
9. **Give each emotional beat its own music mood**, and put the swells on the big reveals (sky splits → slowmo, army → epic, manger → silent_night_full, testimony → triumph).
10. **Characters speak in close-ups**, with `talk` only over their own line times and an emotion action on top. Use hard cuts for reactions ("What is that?!", "To… us?").
11. **Quote every word in YAML lists** (`emph`), not only yes/no/on: `true` and `false` break too.
12. **Keep verse text and references apart:** verse at y about 400, reference at y about 215, big stamps at size 76-88 so they fit the frame.
13. **Look at the preview sheet before rendering**, and restart the render if you spot a fix. One render takes about 4.5 minutes.
