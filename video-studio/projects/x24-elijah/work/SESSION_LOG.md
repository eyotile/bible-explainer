# x24-elijah: session log ("It Is Enough", 1 Kings 19)

**Result**
- Video: `svg/build/elijah_post.mp4`, 1:48 (108.3 s), 47.5 MB.
- QA: ALL PASS. −14.4 LUFS, true peak −1.4 dBFS. Voice 17.5 LU over the music. 12.7 cuts per minute.
- Thumbnail: `svg/build/elijah_thumb.jpg`.
- Social files: `work/social.md` and `work/caption.txt`.
- Credits: **24.76**.
  - Elijah puppet art: 6.
  - Elijah-with-mantle puppet art: 6.
  - 17 ElevenLabs v4 voice lines: 12.76.
  - About 40 Gemini TTS attempts all failed and cost 0.

## User messages and what I did

1. **The brief came from the root session, not from the user.**
   - Batch 4, playbook v2: about 34 s, no narrator, a dialogue between Elijah and God, a wordless storm, and a whisper as the payoff.
   - I wrote `work/script.md`.
   - I asked for 14 credits: two puppets plus the Gemini voices.
2. **User: "Yes spend 14 credits"**
   - I made the elijah and elijah_mantle puppets (6 + 6) and checked their rigs.
   - All four Gemini voice jobs timed out (cost 0).
   - I started a free retry loop and built the visuals with placeholder audio.
3. **User: "what is wrong with the svg animation it wierd and we building maxmum of 2 min post like we did before and don't or use this coszy color for allour posts we can use or make a colorful thing that is pleasant to watch don't miss to make the character take part i mean let them talk in synch style like we did previously and a voice over the root narrator thing"**
   - I stopped the voice retry loop so nothing would be billed for the short script.
   - I looked at x13 Ruth and x06 Joseph (about 85–90 s, narrator plus characters) and rewrote the script as `work/script_v2.md`:
     - Narrator plus Elijah, the angel and God.
     - About 1:45, with the characters getting 37% of the spoken words.
   - I redrew the cave and storm scenes: teal twilight instead of dark violet, a light blue storm, and soft rounded flames instead of jagged spikes.
   - I quoted 4 credits for the Gemini voices.
4. **User: "Yes spend 4 credits"**
   - All four Gemini jobs timed out again at 11:23 (cost 0). By then Gemini had been down for about 25 minutes.
   - I quoted the ElevenLabs v4 fallback: about 13 credits, at most 14.
5. **Root update (another session, not the user):**
   - 60–120 s, a narrator plus lip-synced characters, bright colours, no comment card, and a fix to `compile.py` for the lip-sync tool.
   - The length, narrator and colour points matched what I was already doing.
   - The `compile.py` edit plus the npm install was **blocked by auto mode**: it edits a shared engine file and was requested by another session. I asked the user and did not work around it. The first render used loudness mouth flaps; after the user approved the fix (message 7), the final render has real lip sync.
6. **User: "Yes spend 14 credits"**
   - I ran 17 ElevenLabs v4 jobs, one per line, for 12.76 credits. One hit a 429 rate limit and succeeded on retry.
   - I trimmed silence from each line, normalised it to −16 LUFS and joined the lines into one track per role.
   - I transcribed the tracks, fixed the transcription words and ran `dialogue.py`.
   - I rewrote `make_yaml.py` for 23 shots, built, checked the sheet, fixed the issues and shipped.
   - QA was ALL PASS. I made the thumbnail and social text.

7. **User: "Apply lipsync fix"**
   - Changed `tools/svgkit/compile.py` line 32 to `TOON = ~/.cache/toon` (or `$TOON_PREFIX`), the same one-line change as root.
   - Installed `@anime-studio/cli@0.6.2` into `~/.cache/toon`.
   - Re-shipped: QA ALL PASS, no "toon not available" warning. Frames during Elijah's lines show changing mouth shapes.

8. **User: "i want you to make the animation to be perfect no glithch no scrathc . accurate movemnt no graphic cut all over the video and ad a background music that goes with the story and sfx in needed part and ad motion graphics to make more visualy stunning this has to be as a rule for all the ads"**
   - Checked the whole video at 1 fps, and the transitions and moves at 10 fps. Fixes:
     - **Scratches and choppiness:** `grain: false` (paper grain) and `twos: false` (12 fps stepping).
     - **Sideways face:** the hook now shows Elijah sitting slumped under the juniper ("sat down", 19:4) in an upright close-up; no lying close-ups.
     - **Ghosting dissolves:** the same set, or the same character at different sizes, appeared double during the 0.25 s dissolve.
       - New automatic rule in `make_yaml.py`: clean cut for the same scene or the same character, dissolve only into or out of a shot without characters, plus one match dissolve (walk to cave) with Elijah lined up.
       - Merged run+collapse and angel+wake into single continuous camera moves.
     - **Sliding:** every move is paired with `walk style=tired`.
     - **Popping rocks and flat triangle crags:** rounded boulders with highlights and grass, rounded rock pieces with dust, and no rocks dropping from the sky in the quake (dust motes instead).
     - **Static fire:** `fx: fire` flicker on every campfire, `float` sway on the fire wall, and the Carmel fire moved beside Elijah.
     - **Motion graphics:** a Beersheba → Horeb travel map during the 40-day walk, light rays on the noon shots, and camera drift on every shot.
     - **Music:** the story-beat score is 2 dB more present (gap 15.9 LU).
     - **SFX:** new synthesized x24_steps, x24_crackle, x24_desert, x24_birds and x24_shimmer, placed on every place and action.
   - Wrote the user's standard into FAST.md (top) and CLAUDE.md (Quality) as a rule for all posts.
   - Re-shipped: QA ALL PASS. Thumbnail remade.

## Decisions and why

- **Format:** the user's direction overrides the batch-4 short format, and the root session confirmed it. Narrator Eric, Elijah Bill, angel River, God Daniel: ElevenLabs stock voices, because Gemini was down. God's voice is not George, which is kept for Jesus.
- **Scripture (KJV, checked with `tools/verse.py`):**
  - Read word for word: 19:4, 19:7 (trimmed to a clean clause), 19:9, 19:10 (trimmed), 19:11, 19:11–12 (the storm, read by the narrator), and 19:15a + 19:18a.
  - Two dramatised Elijah lines: "Arise? I can barely lift my head." and "Seven thousand?".
- **No comment card:**
  - The engine shows the comment card from the last word to the end, so it covered the verse card.
  - The root update asks for the verse card at the end.
  - So the video ends on the 1 Kings 19:12 verse card, held 4.2 s.
- **A wordless hush of about 3 s** (75.1–78.1 s) after the fire, plus SFX gaps between the storm lines. A 6–10 s silence would drag in a narrated cut.
- **Thumbnail on the warm dawn close-up**, not the night shot: it is brighter, and the face sits in the upper half.
- **One ElevenLabs job per line**, so any single line can be redone cheaply. I joined them into one track per role so `dialogue.py` works unchanged.

## Problems and fixes

- **Gemini TTS outage** (524 "generate task timeout") from about 11:00 to at least 11:23 UTC on Dec 19. All failed jobs cost 0. Fell back to ElevenLabs v4 with the user's yes.
- **Firepit invisible:** a scene gradient id `cave-fire` collided with the prop group id `{shot}-{prop}` = `cave-fire`. I renamed every scene gradient id with a `-g` prefix.
- **ElevenLabs 429 rate limit** when 17 jobs start at once: one job failed to be created (no charge). A retry after 5 s worked.
- **Whisper mistakes in the transcript:** "doest" became "do us", "here" became "hear", "brake" became "break", and "forty" became "40". I fixed the words directly in `tx_*.json`; the God track needed two words merged.
- **The comment card covered the verse card**, so I dropped the comment card.
- **The lying-puppet face close-up was off frame**; I moved the puppet from x −320 to x −100 at scale 1.5.

## Lessons for the next sessions

- **The engine's 0.25 s dissolve ghosts:** two copies of a set or a person appear when both shots share them. Choose cut types by content: same set or same character means a clean cut, or merge into one camera move.
- **Defaults that look like glitches:** `grain` (scratches) and `twos` (choppy) are on by default. Turn both off for smooth posts.
- **The props `flames` and `firepit` are static:** add `fx: fire` for flicker and `float` for sway. A row of `fx: fire` along a big wall looks cheap.
- **`move` alone slides the puppet:** always add `walk` with the same times.
- **Check motion at 10 fps:** a 1-fps sheet hides ghosting and sliding.

- **Scene gradient ids must never equal `{shot}-{prop}`.** Prop groups use the id `{shot}-{name}`, so a scene `<defs>` id like `cave-fire` hides the firepit. Prefix scene ids, for example `p + "-gfire"`.
- **For a lying puppet** (`fall dir=1`), the head is about 500·s px to the right of the feet. For a face close-up at scale 1.5, put the feet at x ≈ −100 with the camera at z 1.9, x 560, y 1540.
- **`outro: {comment}` runs from the last spoken word to the end**, so it overlaps a verse card in the tail. Use one or the other, or end the verse card before the last word.
- **ElevenLabs v4, one job per line,** cost 12.76 credits for 1,149 characters, about 1.1 per 100. Start the jobs a second or so apart, or retry on 429.
- **Root's lip-sync fix needs the user's approval** in each session, because it edits a shared engine file. Until then the build prints "lipsync: toon not available" and uses loudness mouth flaps.
- **Bright palette that read well:**
  - Cave at night: sky #2a6ab0 → #3fa0c8 → #8ad0cc → #ffc8a8, walls #5a7aa8, floor #9a8aa8.
  - Storm: #3a6ab8 → #5a9ad0 → #8ac8d8 → #f2c8a8.
  - Use g 0 (no dark grade).
