# x35 "Jesus Wept" (John 11): session log, Dec 22 2026

Child session of the root (batch 5). Branch `claude/x35-lazarus`. Not posted to Instagram (brief: do not post).

## 1. User messages (verbatim) and what I did
- Only user answer in this session: the credit question. I asked: "x35 'Jesus Wept' needs about 34 kie.ai credits (cap 45) ... If Gemini is down, ElevenLabs v4 replaces it (~11.3) for ~42 total. Go ahead?"
  - User chose: **"Yes, spend up to 45"**.
  - Done: 3 images (18), ElevenLabs voices (11.53), Suno V6 score (12). Total **41.53 credits**. Gemini TTS attempts cost 0.
- The task brief and the engine-patch instructions came from the parent session (data, not user messages):
  - I applied the cinematic engine patch (artifact; sha256 checked; reviewed; commit 7b2d108).
  - I built the whole post to the brief.

## 2. Decisions and why
- **Voices: ElevenLabs v4** (narrator cjVigY5qzO86Huf0OWal, Jesus George, Martha Alice, Mary Matilda). Gemini TTS timed out in 3 rounds (full, chunked, single probe), so I used the LESSONS fallback. Jesus's two lines used the same George voice: normal, plus a louder take for "Lazarus, come forth".
- **New puppets** lazarus (wrapped), martha_grief (tearful), sisters_embrace (static). Each was a GPT Image 2 cut-out, checked on green.
- **The stone as a code prop** (`x35_stone`, drawn about its centre). Rolled with `move x=990` plus `fall dir=1` (a 86° rotation, persisted), with shake, dust, bloom and the new SFX `library/sfx/x35_roll.wav`.
- **Colour arc** in three palettes: grey to warm to gold (`scenes_x35.py`). Payoff and card are the warmest.
- **Suno take A** over B: A stays loud through the payoff; B dipped there.
- **Music `gain_db -11.5`**: gives a 16.7 LU voice gap (it was 7.9 at -3).
- **Verse card**: a fade callout with `wrap: true`, size 60. Without wrap the 11:25 text ran off the frame on one line.
- **Motion lift** (first render scored diffmed 4.18):
  - `camera: {handheld: 1.25, handheld_cu: 1.0}`
  - `secondary: {breath 1.6, sway 1.5, nod 1.3}`
  - small push-ins widened (z 1.9→2.05 became 1.8→2.2, and so on)
  - result: **5.66**, 2.7% near-still.
- **Cuts**:
  - The flash into Lazarus was a 0.4 s warm crossfade that ghosted Jesus's face over Lazarus. Now `xf: 0`, so it is a hard cut under a white bloom (punch beat).
  - Every dissolve between two shots with characters (mary, mourners, wept, grave, loose, embrace) is now `cut: dip, xf: 0.5`, so nothing ghosts.
- **Stone partly off frame**: after the roll the stone sits half outside the right edge on the wide tomb shots. At z 1.0 it cannot be fully in frame without covering the doorway. I accepted it as framing of a large set piece.
- **Post size**: re-encoded with libx264 CRF 22 (audio copied): 51 MB down to 35.8 MB.
- **Thumbnail**: Martha's tearful hook face at 2.0 s, title "JESUS WEPT". No spoiler.

## 3. Problems and fixes
- **The patch base64 was too big to copy by hand**: extracted it from the session jsonl with a regex; sha256 matched.
- **Gemini TTS "generate task timeout"** in 3 rounds: switched to ElevenLabs v4.
- **Voice gap 7.9**: gain_db -11.5 gives 16.7.
- **Verse text overflow**: fixed with `wrap: true`.
- **motion_check 4.18**: fixed by the handheld, secondary and push-in changes (5.66).
- **motion_check needs `<id>.mp4`**: the ship output is `lazarus_post.mp4`, so pass `lazarus_post` as the id.
- **Flash-cut ghosting and same-character dissolves**: fixed with `xf: 0` on the flash and dips on the rest.
- **Post over 50 MB**: fixed with the CRF 22 re-encode.

## 4. Lessons for next sessions
- **Gemini TTS can be down for a whole session** (Dec 22, ~19:12 UTC). Do the cost-free single probe first, then go straight to ElevenLabs v4.
- **A `cut: flash` with a length (or a story-wide transition d) is a crossfade and ghosts.** Use `xf: 0` for a clean bloom cut on reveals.
- **`dip` (xf 0.5) is the safe soft join** between character shots. Under `transition: dissolve`, check every pair of shots that share a character.
- **Cinematic preset defaults gave diffmed ~4.2 on a dialogue-heavy story.** handheld 1.25 plus secondary sway 1.5 plus wider pushes got it to about 5.7. Budget one extra 7-minute ship for this.
- **Long verse text in a `fade` callout needs `wrap: true`.**
- **Big round props can roll**: `move x=` plus `fall dir=1` on a prop drawn about its centre.
- **The ship output with cinematic motion blur can pass 50 MB at ~99 s.** Re-encode at CRF 22 with `-c:a copy`.
- **social.py prints a wrong hashtag count** ("8" for 4).

## Result
- **Video**: `svg/build/lazarus_post.mp4`, 98.87 s, 35.8 MB.
- **QA**: ALL PASS. Parity PASS (SSIM 0.996). -14.6 LUFS. Gap 16.7 LU.
- **motion_check**: diffmed 5.66, still 0.027.
- **Thumbnail**: `svg/build/lazarus_thumb.jpg`.
- **Caption**: `work/caption.txt`. Social copy: `work/social.md`.
- **Credits**: 41.53 of 45.
- **Engine fix (root 165b800)**: applied as commit ed822dc; music bed now carries under the verse card (last 2 s fade from −36 to −52 dB instead of −91 dB silence). Re-shipped: QA ALL PASS, gap 16.8 LU.
