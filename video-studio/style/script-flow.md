# Script flow: kids' Bible stories

Learned from 10 reels of a fast-growing Bible explainer account (Nov 2026; 18K to 3.5M plays).
Every script for this project follows this file. It is a flow, not wording: never copy that
account's lines, characters or stories.

## What the reference account proved

- Pace is steady at **170-185 words a minute** in every video. For kids we slow to **125-140 wpm**
  (research, Dec 2026: slower, warm, child-directed delivery; an 85 s story is about 180-195 words).
- Two flows exist. The **list flow** ("5 things the Bible asks") won the adult relationship topics.
  The **story flow** (a picture the viewer imagines, then "now watch what really happened") carries
  the narrative posts. Kids' stories use the story flow, with one list beat at the end.
- Sentences are short. Most lines are 3-10 words; fragments are normal ("He sees. He talks.
  The crowd gasps."). One idea per line, because every line gets its own picture.
- Scripture is quoted **word for word**, short, and shown on screen while it is read.
- Turns are spoken out loud: "Wait.", "Now watch what really happened.", "Here's what nobody
  tells you." Each one resets attention roughly every 15-20 s.
- The ending is always an action ("Take it.") and then **"Send this to [one specific person]"**.
- The winners name a person the viewer can send it to. Abstract topics stayed near 20K plays.

## The story flow (75-90 s, about 170-200 words, 9:16 primary)

| # | Beat | Time (75 s cut) | Words | What it does | Picture |
|---|---|---|---|---|---|
| 1 | **Hook** | 0-4 s | 8-12 | A present-tense cliffhanger ("A giant is shouting. And a boy walks straight toward him."). No "today we'll learn". | The strangest image in the story |
| 2 | **Stakes** | 5-10 s | 12-18 | Why it looks impossible. Numbers kids can feel ("as tall as a basketball hoop and a half"). | Scale shot, hero small |
| 3 | **Open loop** | 10-14 s | 10-15 | Promise a payoff that comes later ("and the giant made one big mistake"). | Close-up, suspense |
| 4 | **Story beats** | 14-55 s | 100-120 | 4-6 beats in order. Each beat: action line, a sensory micro-beat in fragments, one feeling. | One still per beat, pose swaps on action words |
| 5 | **The KJV line** | inside 4 | 15-30 | One verse (two at most), exactly as written (from `tools/verse.py`), typed on screen, key words red, held 3-5 s after it finishes so it can be screenshotted. | Verse card over the scene |
| 6 | **Turn** | 55-62 s | 15-20 | "Wait. Look at what David said." Pay off the open loop. | Hero hero-shot |
| 7 | **Lesson** | 62-70 s | 15-25 | One lesson a 6-year-old can repeat, in "you" language. Optionally 3 quick points (the list beat). | Modern kid or family scene, or icons |
| 8 | **Ask + share** | last 6 s | 12-18 | A question parents ask their kids tonight, then "Send this to [a specific person]" (Meta/TikTok; YouTube made-for-kids has no comments). | End card with arrow |

## Line rules

- Kid vocabulary for narration; KJV wording only inside the quoted verse box.
- No line over 14 words. Read it aloud: if you need a breath in the middle, split it.
- Every 2-4 s something new is said that can be drawn. If a line can't be drawn, cut it.
- Use names, sounds and senses: "Clack. The stone hits the sling." Never "and then".
- One open loop per video, paid off before the lesson.
- Stay true to the passage: no invented events, no invented speech presented as scripture. Any
  dramatised line is narration, never in quote marks with a reference.
- Gentle with peril: the danger is real, nothing gory. Fine for ages 4-10, watched with parents.
- The share line names a person: "a kid who feels small", "a family that needs a brave story
  tonight", "a grandparent who told you this story first".

## Output of every script (`work/script.md`)

1. Title (also the post caption's first line) and the KJV reference.
2. The beat table: beat, line, word count, picture, on-screen text, verse ref if any.
3. The full narration as one block (what ElevenLabs reads).
4. Caption + 5 hashtags.
5. Checks: word count / wpm target, every quote checked with `tools/verse.py`, one open loop
   paid off, share line names a person.

## Platform rules this flow must keep (research, Dec 2026)

- 9:16 is the primary cut; 16:9 only for long YouTube compilations.
- YouTube: mark each video made for kids, one by one.
- Originality: retell in our own words; only one verbatim KJV verse; vary shots and motion so no two
  videos look templated; a human reviews every frame and every doctrinal claim before posting.
- Voice: a non-Beta ElevenLabs model only. Never clone a real person's voice.
- Description line: "Illustrated and narrated with AI tools. Scripture: KJV. Human-reviewed."

## svgkit upgrades (Dec 2026): what each story file can use

- `series:` one of `story_time`, `brave`, `verse_song`, `who_am_i`, `big_question`. Adds the coloured series badge and opening sting. Rotate slots across the day.
- `ask:` the guide (Pip the lamb) asks a question, then the video holds a real pause (2–3 s) with three dots filling in, then the narrator answers. Example: `- {after: "@mistake#2.e", pause: 2.5, from: "@remember", q: "WHAT WAS THE GIANT'S BIG MISTAKE?"}`. Write the question into the script and make the answer specific, never a generic "great job".
- `guide:` extra Pip appearances, e.g. waving on the end card.
- `mood:` per shot: `midday`, `dawn`, `golden`, `dusk`, `night`, `lamp`, `glory`. It sets the sky, haze, rim light, shadow colour and grade. Vary moods between episodes.
- `fx:` now also `motes` (floating light), `rain`, `fire`.
- `meta:` (`outcome`, `setting`, `hook`) and `log:` (the human decisions). Both are required before posting; `story.py guard` uses them to catch repeats.
- `twos: true` (default) animates characters at 15 poses a second for a hand-drawn rhythm. `grain: true` (default) adds the paper texture. `boil:` is off by default because it was the slowest effect.

Daily loop per episode: `build` → look at the sheet → `render` → `qa` (fix anything marked FIX, look at qa_keyframes.jpg) → `guard` → post → `register`.

### Second round (all upgrades finished)

- **Bendy limbs:** arms and legs are single curved strokes bent from the joint angles (rubber-hose style). Turn off per character with `hose: false`.
- **Hand drawings:** each hand switches between rest, fist, point and open. `point` uses the pointing hand; `wave`, `raise`, `cheer` and `pray` use open hands; `throw`, `whirl`, `run` and `shout` use fists. Hands holding an item rest as fists.
- **Head turns:** when a character looks sideways (`look x=…`, eye darts, looking at whoever is talking), the face slides across the head for a three-quarter view.
- **Speed findings:** most of each frame's time goes on Chrome painting and capturing it, not on our code (about 3 ms). The paper grain cost about 80 ms a frame as a live overlay, so it is now added in the final encode. Pre-rendering backgrounds (`bake: true`) and the resvg renderer were both tested: baking made no measurable difference, and resvg was about 4.5 times slower, so neither is used by default.
