# x32-zacchaeus "Come Down" (Luke 19:1-10): session log

Branch `claude/x32-zacchaeus`. Child session of the root (batch 5). Brief from the root: Jericho street, crowd, sycamore; hook
"The most hated man in Jericho climbed a tree… and Jesus stopped walking."; Jesus says 19:5; crowd murmurs (19:7); wordless table
with coins; Zacchaeus says 19:8; verse card 19:10; metaphor up the tree vs at the table; cast jesus + new zacchaeus.

## 1. Messages and what I did

**Root brief (system notification, not a user turn):** the batch-5 rules (cinematic engine patch first, 75–110 s, narrator +
lip-synced KJV characters, bright palette, Suno score, motion_check, 45-credit cap, quote before paying, don't edit shared engine
files, push once, message @parent, don't post).
- Applied the root's cinematic engine patch from its artifact (sha256 checked), committed e4fd167; `tools/setup.sh` OK.
- Wrote `work/script.md`, `work/lines_src.json`, `tools/svgkit/scenes_x32.py` (street, close street, canopy, courtyard; tree,
  leaves, crowd, coins, tax table, dinner table, poor man's bowl; moods x32_gold/x32_tree/x32_warm), a scene test; committed 5e9cda9.
- The paid batch was refused by the permission classifier twice (root approval is not the user's). Asked the user for 27.7 credits.

**Root (cross-session):** "wait for the user's yes in your own session… keep doing unpaid work until they answer." Did that.

**User: "Approve 27.7 credits"**
- Ran the zacchaeus puppet (6.0) and all six Gemini voice jobs. The puppet came back right; every Gemini job failed with
  `generate task timeout` (0 credits), and failed again on an immediate retry.
- Made the puppet (`make_puppet.py --keep 280,170,470,420`) and fixed its rig by eye (eyes, mouth, head, neck, cover_at).
- Made the second pose `zacchaeus_give` (6.0) from the first image's URL (open purse spilling coins, hand on heart); rigged it.
- Started a free background probe loop (Gemini crowd line every 4 min, auto-running the other voices on success).
- Composed the Suno V6 score (12.0, 110 s, arc timestamped in `style`). First submit was refused (style > 1000 chars, 422, no
  charge); shortened to 847 chars. Took take A (clear lift at the climb, climax at ~79–91 s).
- Synthesized street/crowd/coin/leaf SFX in code (`work/make_sfx.py` → `library/sfx/x32_*.wav`, 0 credits).
- Wrote `svg/zacchaeus.yaml` (21 shots, @word cues) and `work/make_voice.py` (prep → transcribe → plan → dialogue.py) and tested
  the whole pipeline with silent stand-ins (`make_voice.py fake`) while waiting; fixed framing from snapshot sheets.

**User (AskUserQuestion): "Switch to ElevenLabs now"** (after ~20 min of Gemini outage, 5 free probes failed)
- Stopped the probe loop, ran ElevenLabs `text-to-speech-v4` for the six jobs (12.66 credits): narrator Eric, Jesus George,
  Zacchaeus Chris, crowd Bill. Levelled each to −16 LUFS, transcribed, assembled with `dialogue.py`.
- Built, set `gain_db` from mix.gap, shipped.

**Root (cross-session, 3 messages read late):** lessons from x35/x36 and engine fix 165b800 (pad the duck key so music plays under
the verse card). My render had music silent for the last ~1 s (−91 dB at 95.5 s) → applied the fix as given (own commit), re-shipped:
−28.9 dB at 91 s, −40 dB at 95.5 s (fade-out).

## Result
`svg/build/zacchaeus_post.mp4`: 96.4 s, 40.0 MB (CRF 22), −14.2 LUFS, peak −1.4 dBTP, voice/music gap 17.4 LU. QA ALL PASS, parity
PASS (SSIM 0.9959). motion_check: 16 shots, median diff 6.39, near-still 0.1%. Thumbnail `svg/build/zacchaeus_thumb.jpg` (copy in
`work/`). Credits 36.66 (puppets 12, Suno 12, ElevenLabs 12.66; Gemini attempts 0). Push to origin: 403 (not retried).

## 2. Decisions and why
- **Narrated story, 14 lines, 94 s + card.** Characters speak 38% of the speech (Jesus 19:5 and 19:9–10, Zacchaeus 19:8, the crowd
  19:7); I kept the narrator at natural ElevenLabs speed rather than speed him up to reach 40%.
- **Second Zacchaeus pose** for the payoff (19:8): the giving gesture is the turn of the story, and a code prop could not do it.
- **Hand-written YAML with `@word` cues** (x31 style) instead of a generator: cues survive real timings. Callout cues are global
  (`@name#2`, `@Up#3`, `@At#3`, `@That#2`, `@Of#2`, `@Jericho#2`); shot/do/sfx cues search from the shot's start.
- **Transitions:** dissolves only between different sets; `whip` into the title and the climb, `push` into the crowd wall and the
  grumbler, `dip` between face close-ups and into "Zacchaeus stood up"; hard cuts on the first shot and on Jesus' call (19:5).
- **DOF rack** on "He looked up" (focus pulls off Jesus to the far street as he looks up), then his point of view in the leaves.
- **Seated at the table:** the table's base sits below the puppets' feet (y 1910 vs 1880–1905) so no feet show under the cloth;
  "stood up" is a `walk` + `move y=1780`.
- **Coins to the poor:** three coin props slide (move) into a beggar's bowl held up by two arms from below the frame.
- **Ending:** 4.4 s tail in `plan.json` and `narration.to` = the padded voice length, so the score keeps playing under the card.
- **Verse card** from two fade callouts (reference + wrapped verse), Luke 19:10 exact.

## 3. Problems and fixes
- Gemini TTS outage (19:13 → at least 19:33 UTC, `generate task timeout`, 0 credits) → ElevenLabs v4 after the user's yes.
- Suno `style` over 1000 characters → 422 at createTask, no charge → shortened.
- `@name` in callouts hit "His name was Zacchaeus" → the verse card showed over the whole video → `@name#2`.
- Shot sfx cues before the shot's start (`@walking` in the title shot, `@name` in the card shot) → "not said after" → `start+x`.
- Quotes inside YAML flow lists (`do: [jesus walk start "@stopped"]`) become literal characters → removed.
- Crowd in front hid Jesus → crowd behind him. Zacchaeus hidden behind the wall → he stands in front of it, dwarfed.
- A ~1 s shot ("seen") with two 0.6 s dissolves ghosted → started it earlier, `xf: 0.4`, longer pause before Jesus speaks.
- Feet under the dinner table gave the seated trick away → table base lower than the feet.
- The poor man's hands read as a stool → arms angled in a V from below the frame.
- First render: the dissolve from Zacchaeus' close-up (canopy) into Jesus' close-up blended the two faces (ghost), seen in
  `qa_keyframes.jpg` and a 10 fps strip → `cut: push` still cross-fades (ghost remained in the second render) → `cut: hard` on the call (the punch beat), `cut: dip` back to Zacchaeus, into Jesus' 19:9 close-up and into the 19:10 two-shot; re-shipped.
- Climbing: listed before the tree prop, Zacchaeus vanished behind the back canopy → list him after `tree`, before `leaves`.
- The post came out at 54.6 MB → re-encoded at CRF 22 (40.2 MB), QA re-run ALL PASS.
- Whisper punctuation: "come down. For to day", "poor," → patched to KJV "come down; for to day", "poor;" in `vo_tx.json`.

## 4. Lessons for next sessions
- **Callout cues are global, shot cues are local.** In callouts, count every earlier use of the word (`@name#2`); in a shot's
  `do`/`fx`/`sfx`, the search starts at the shot's own start, so a cue on a word said just before the cut fails: use `start+x`.
- **Never quote cues inside flow lists** (`do: [a walk start @x]`, not `"@x"`).
- **Suno `style` max 1000 characters** (422, free). Keep the timestamped arc to ~850.
- **Test the whole voice pipeline with silent stand-ins** (`make_voice.py fake`: evenly spaced fake words per role, then the real
  plan/dialogue step). With the voices back, `prep` + `plan` + build took ~2 minutes.
- **Snapshot each shot's middle** (`work/snap.py shots`, reads shot times from `compositions/story.html`) instead of the 12
  even frames of the preview sheet: catches hidden characters and ghosted short shots.
- **Two close-ups of different faces at the same screen spot never dissolve:** the faces double-expose, and `push` also cross-fades. Use `cut: dip` (or `hard` on the punch beat).
- **A tree a puppet climbs:** chars order `tree, puppet, leaves` (trunk behind him, front foliage over him).
- **Native ship took ~15 min here** (adaptive motion blur on a 96 s story with handheld camera), not ~2.5 min; plan for it.
- **Seated puppets behind a table:** put the table's base lower than the puppets' feet.
- **social.py names the thumbnail after the video** (`_post.mp4` → `_thumb.jpg`): give it a copy named `<name>_post.mp4`, or it
  overwrites the copy. Its Instagram hashtag count label is wrong (said 8 for 4); fix by hand.
- **Read cross-session notifications as soon as they are queued**: the root's music-tail fix arrived mid-render and cost a re-ship.
- **ElevenLabs v4 voices for x32:** Eric (narrator), George (Jesus), Chris (Zacchaeus), Bill (crowd); ~1.12 credits/100 chars.
