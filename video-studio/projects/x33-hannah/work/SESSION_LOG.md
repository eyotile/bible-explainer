# x33-hannah "A Woman of a Sorrowful Spirit": session log (Dec 22)

**Result:** `svg/build/hannah_post.mp4` (re-shipped with the root engine fix 165b800 so the music plays under the verse card)
- 94.0 s, 45.0 MB, −14.0 LUFS (peak −1.5 dBFS).
- QA ALL PASS; parity PASS (SSIM 0.994).
- motion_check: median diff 5.25, 5.9% near-still.

**Other files:**
- Thumbnail: `svg/build/hannah_thumb.jpg`.
- Text: `work/social.md` and `work/caption.txt`.

**Credits: 36.55 of the 45 cap.**

| Job | Credits |
|---|---|
| Hannah art | 6 |
| Hannah with Samuel art | 6 |
| ElevenLabs v4 narrator (Eric) | 6.50 |
| ElevenLabs v4 Eli (Bill) | 1.68 |
| ElevenLabs v4 Hannah (Laura) | 4.37 |
| Suno V6 | 12 |

Gemini TTS: 15 timed-out calls at 0 credits. One "Invalid voice_id Charlotte" at 0.

## 1. Messages and what I did
- **Root session (system notification, not the user):** the x33-hannah brief and batch-5 rules (summary in the brief).
  - Applied the engine patch (5b5bd83).
  - Wrote the script, scenes, YAML generator and kie request files (a168ec4).
  - Paid jobs were blocked: the root's relay is not the user's yes in this session. I told @parent.
- **Stop hook** (asked twice to commit and push): committed a168ec4 and c9222af. The push returned 403 both times; not retried, as the brief said.
- **User: "yes, go ahead with the kie jobs"**
  - Made `hannah` (GPT Image 2, style ref) and `hannah_samuel` (style ref + the hannah image), then `make_puppet` and rigs fixed by eye (beard false, tight head ellipse).
  - Launched 5 Gemini voice jobs: all "generate task timeout" (an outage).
  - Ran a free retry loop every 3 min. Asked whether to fall back to ElevenLabs.
- **User: "Use ElevenLabs fallback"**
  - Stopped the loop and ran v4: Eric, Bill, Laura ("Charlotte" was refused).
  - Then −16 LUFS, transcription, plan.json, dialogue.py and the Suno score.
  - Build, ship and fixes (below), then the thumbnail and caption.

## 2. Decisions
- **Eli = simeon puppet** (an elderly priest) with a seat front and a high seat back. There was no budget for a new eli.
- **Samuel as a weaned toddler on Hannah's hip** (1:24), not a newborn. This is one puppet (`hannah_samuel`), so the "empty arms → full arms" change happens at a cut.
- **Silent prayer:** in the lips close-up, Hannah's mouth moves to the first 45% of the narrator's line "Her lips were moving, but no sound came out" (1:13), so her lips move with no voice of her own.
- **ElevenLabs voices:**
  - Narrator Eric (the house fallback narrator).
  - Eli: Bill, who voiced Zacharias, also an elderly priest.
  - Hannah: Laura. Lily, Matilda, Alice, Sarah and Jessica are tied to other characters, and "Charlotte" is not accepted by kie.
  - Tempo 1.0.
- **KJV casing in the transcripts:**
  - LORD (all caps) for the four mentions of God in Hannah's lines and the one in the narration.
  - "my lord" lowercase for Eli in 1:15.
  - "wilt" (Whisper heard "will").
  - Set in tx_*.json, not the global `fix` map, because the map would have made "my lord" into "my LORD".
- **Music take A:** quiet under the hook and sorrow, swells through the prayer, climax on the verse card. `gain_db −12` gives a 17.7 LU gap.
- **Pauses:** 8.5 s for the wordless seasons beat, 1.2–1.4 s after the hook and before the share line, for a 94 s runtime.
- **Transitions:** every cut between two sizes of the same character is a whip or a dip, never a dissolve:
  - whip: lips→road, pray→answer, gold→return
  - dip: road→pray, bloom→gold, return→child, child→wide
  - Dissolves stay only where both sets and characters differ, or a match dissolve at the same size (rain→bloom).

## 3. Problems and fixes
- **Gemini TTS outage** (19:13–19:26+ UTC, instant 524 timeouts, 0 credits): ElevenLabs v4 fallback with the user's yes.
- **Duration 99.2 s instead of 93.9 s:** `narration.to` was set to the video end AND `tail` was added on top. Fixed to x26's pattern: `to: E[13]+.3`, `tail: end−E[13]−.3`.
- **Mix gap 9.1 LU at gain −4:** gain −12 gives 17.7.
- **Ghosting dissolves** (seen in qa_keyframes and 10 fps strips): bloom→gold, child→wide, lips→road, road→pray, pray→answer (push ghosts too) and return→child. Changed to whips and dips as above.
- **Titles over cuts:** "EMPTY ARMS" ran into the dip and "SAMUEL" into the whip. Clamped to `S[3]−1.35` and `S[10]−1.0`.
- **motion_check:**
  - Needed `pip install opencv-python-headless`.
  - It takes the file id `hannah_post`, not `hannah`.
  - First median 4.53; with `camera: {handheld: 1.05}` and 30 motes on the verse card, 5.25.
- **Thumbnail:** `--focus` must be the face in the *video* frame. The first try (540,520) put the title over her face; at t 21.4 the face is at (540,880).
- **social.py** takes the project name (`x33-hannah`), not a path, and needs `work/caption.txt` first.

- **Silent verse card** (root's check after delivery): the last 2 s measured −54.7 dB because the sidechain ducker stopped where the voice key stopped. Applied root engine fix 165b800 in compile.py (pad the key with `apad`, commit f69b960) and re-shipped: QA ALL PASS, gap 16.9 LU, −14.0 LUFS, last 2 s now −23.0 dB (music fading out under the card).

## 4. Lessons for next sessions
- **Gemini down:** don't loop for 30 minutes when the user is present. Ask about the ElevenLabs v4 fallback after 3 timeout rounds.
- **ElevenLabs v4 on kie:**
  - Billing ran about 1.12 credits per 100 characters on the narrator (582 characters = 6.50).
  - `"Charlotte"` is refused; `"Laura"` works.
  - Female stock voices now in use: Lily (Mary), Matilda (Elisabeth), Alice (Martha), Laura (Hannah).
- **Narration end:** `narration.to` = last word + 0.3, and `tail` covers the verse card. Setting `to` to the video end makes the verse card double length.
- **`push` cross-fades too:** it ghosts like a dissolve. Between two sizes of the same character use `whip` (blurred) or `dip`.
- **Soft dusk gradients and flat verse cards** measure low on motion_check. `camera: {handheld: 1.05}` plus denser motes reached 5.25 without visible shake.
- **Keep titles off the next shot:** a callout before a `dip` must end at least `xf + 0.6` s before the next shot's `from`.
- **Global `fix` map:** don't map "lord" to "LORD" when a line says "my lord" to a person (1 Sam 1:15). Edit those words in tx_*.json.
- **Check the tail after every ship:** `ffmpeg -sseof -2 -i <post>.mp4 -af volumedetect -f null -`. Below about −60 dB means the music died under the verse card.
