# Viral blueprints: the most-viewed reels of the 4 studied accounts, and 3 original Biblyn scripts

Made 2026-12-29. Sources: the four account studies (`account_christthroughai.md`, `account_anchornsoul.md`, `account_askjesus.md`, `account_buzzirat.md`), playbook v2 (`instagram_inspiration.md`) and LESSONS ("USER STANDING DIRECTION" onward).

**This file describes techniques only.** Every blueprint below is a paraphrase of how a reel is built. Quotes are kept to a few words where a device needs naming. Biblyn never reuses these creators' characters, art, names, scripts or scene concepts. The 3 scripts at the end are original, and Bible characters speak only exact KJV.

## Method and limits

- **Lists:** Proxy `get_creator_videos`, Instagram, `popular`, one call per account (8 credits in total; 16 left for the day). On Instagram "popular" only ranks the latest ~12 reels, so a reel that has rolled off the page can't be compared. Two older top reels (askjesus `DgxUm4QNBTw`, buzzirat `DhOMy0yTzSA`) are added from the study files with their play counts at that fetch, and marked as such.
- **New reels since the studies** (4): christthroughai `DhTJ6_zN5-Y`, askjesus `DhLEgb_I2Tk`, buzzirat `DhWwp_cAv7D` and `DhWY1_0NyRs`.
  - Downloaded one URL at a time with yt-dlp, 4 s apart. Two of them hit one login-wall error and worked on the retry. The files are in the scratchpad (`viral/dl/`), not in the repo.
  - Transcribed with faster-whisper `small`, word timestamps, VAD on, keeping each segment's no-speech probability. All segments had nsp ≤ 0.2 except the spoken verse in `DhLEgb_I2Tk` (0.63, but the words match John 3:16).
  - Cuts from ffmpeg scene detection at 0.3. A 12-frame contact sheet per reel, plus 1 fps strips of the buzzirat hook and ending, all looked at for on-screen text.
- **The other 8 picked reels** were already transcribed in the Dec 18–22 studies with the same pipeline. Their analysis JSON (word timestamps, cuts, gaps) is still in the scratchpad (`ig_study/`), so I reused it rather than download them again. Nothing failed to download.
- **Caveat on cut counts:** ffmpeg scene detection under-counts cuts on buzzirat-style moving 3D shots and on white or dissolve transitions. Those counts are floors; where I checked by eye, it says so.
- **Spend:** 8 Proxy credits. No kie.ai or Higgsfield credits, nothing posted.

## Picks at a glance

| Account (median plays now) | Reel | Plays | Length | Why it went viral, in one line |
|---|---|---|---|---|
| @christthroughai (128K) | [DfxJZButRKz](https://www.instagram.com/reel/DfxJZButRKz/) | 3,822,841 | 31.3 s | Opens with a command shouted at Jesus, a door the eye can follow, and the shortest line last |
| | [DgK1VmuN3ro](https://www.instagram.com/reel/DgK1VmuN3ro/) | 1,826,762 | 28.3 s | One relatable excuse said 4 times over a day montage, then a collapse and a hug: viewers see themselves |
| | [DhTJ6_zN5-Y](https://www.instagram.com/reel/DhTJ6_zN5-Y/) **new** | 1,395,582 (5 days; 279K/day, the account's fastest) | 18.3 s | A two-word prayer repeated 6 times over an ordinary day, even the bad moment, ending asleep where it began: a loop |
| @anchornsoul (48K) | [DeRHHN4JE2v](https://www.instagram.com/reel/DeRHHN4JE2v/) | 1,235,848 | 24.4 s | A first-person confession of one specific, taboo failure: it gets sent and argued over |
| | [Dd6sloMKw0b](https://www.instagram.com/reel/Dd6sloMKw0b/) | 525,119 | 15.5 s | No words at all: one look up, one reveal, one tear, and the post caption works as the hook |
| | [Ddo6ihHq13q](https://www.instagram.com/reel/Ddo6ihHq13q/) | 322,535 | 36.3 s | Despair said aloud to Jesus at 0.0 s, answered with a question and a night-to-morning promise |
| @askjesus.app (5.9K) | [DhLEgb_I2Tk](https://www.instagram.com/reel/DhLEgb_I2Tk/) **new** | 787,011 (9 days) | 62.8 s | A forbidden question about attraction and fear of rejection, said by name to Jesus in the first second |
| | [DhF7KDNh6kS](https://www.instagram.com/reel/DhF7KDNh6kS/) | 737,904 (18.9K at day 0; it grew 39× in 10 days) | 62.4 s | A dating dilemma with a "but he's good" defence, so half the audience argues each side |
| | [DgxUm4QNBTw](https://www.instagram.com/reel/DgxUm4QNBTw/) (from the study) | 333,628 (Dec 18) | 69.5 s | It challenges a rule with "everyone else" social pressure, then pushes back twice |
| @buzzirat (4.6K; repost account) | [DhWwp_cAv7D](https://www.instagram.com/reel/DhWwp_cAv7D/) **new** | 56,476 | 122.7 s | An absurd rich-man act opens it, money climbs, and an ironic twist lands in the last 3 s |
| | [DhWY1_0NyRs](https://www.instagram.com/reel/DhWY1_0NyRs/) **new** | 30,870 | 65.1 s | A mystery with a villain-free cause, an expert nobody believes, a test that proves it, and a "why" |
| | [DhOMy0yTzSA](https://www.instagram.com/reel/DhOMy0yTzSA/) (from the study) | 107,628 (Dec 22) | 38.4 s | An act that looks insane, a boss who mocks it, and a crash test that flips the mockery |

**What changed since the studies:**
- askjesus's median fell to 5.9K, yet two reels jumped to 738K–787K. Both are about romance or sexuality.
- `DhF7KDNh6kS` was 18.9K on its first day and reached 738K ten days later. Reach can arrive late: judge a reel after a week, not a day.
- christthroughai's newest hit (`DhTJ6_zN5-Y`) has **no conflict at all**. It is gratitude over a daily routine, and it is the account's fastest reel. This is the one exception to "defiance first".

---

# Part 1: Blueprints

Each blueprint uses the same fields:
- **Hook:** the first 3 s.
- **Beats:** timestamps.
- **Rhythm:** words per sentence (median/max), the gap between lines, and the speed inside a line.
- **Who speaks.**
- **Cuts:** the cut rate and the first cut.
- **Captions.**
- **Ending/CTA.**
- **Why it went viral.**

## @christthroughai

### CT1 · DfxJZButRKz: "the wrong door" (3.82M, 31.3 s, 7.0% likes)
- **Hook (0–3 s):** a **command/defiance** shouted at Jesus by name, over a two-shot showing the person, Jesus and a closed door. Jesus answers with a short question at 2.2 s.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0.0 | Hook: the person orders the door open |
  | 2.2 | Jesus asks if the person knows what is behind it |
  | 3.8–15 | Setup: the person defends the plan; Jesus offers a second, plain-looking door; the person calls it boring |
  | 15.4 | Pushback: "my life, my choice" |
  | 18.6–22.3 | **Turn:** Jesus gives a two-part paraphrase of Rev 3:7, built as a chiasmus |
  | 23.2 | Confession of fear |
  | 25.2 | **Payoff**, 5 words |
  | 26.3–31.3 | Wordless 3.7 s: the door opens, a top-down shot reveals the garden, then the verse card (Jer 29:11) |

- **Rhythm:** 11 lines, median 5 words a sentence (max 10). Inside a line, 4.3 words/s, so delivery is brisk. Gaps of 0.6–0.8 s between speakers, and one 1.9 s breath before the turn. Overall 2.6 words/s.
- **Who speaks:** two voices, no narrator. The young person is emotional, Jesus is low and calm.
- **Cuts:** 24.9 shots/min, first cut at 2.0 s, shot/reverse-shot. The ending returns to a wide shot.
- **Captions:** each whole line on one card, white bold with a shadow, at about 72% of frame height. One small label sits on the metaphor.
- **Ending/CTA:** verse card over the held reveal. Nothing on the video asks for an action. The post caption starts with "We often…" and ends ✝️❤️ plus 4 tags.
- **Why it went viral:**
  1. Conflict with Jesus in the first word.
  2. A metaphor anyone gets without sound: two doors.
  3. The reveal is a **picture** (the garden), not a line.
  4. The shortest line is the payoff ("together").
  5. A universal "my plan vs His" topic.

### CT2 · DgK1VmuN3ro: "the excuse, four times" (1.83M, 28.3 s)
- **Hook:** a refusal with an apology, said to Jesus by name, at 0.0 s, while Jesus waits at the bedside.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0.0 | Refusal ×1 (bed, phone) |
  | 3.2 | Refusal ×2 (shoes, late) |
  | 4.3–8.3 | 4 s wordless |
  | 8.3–12.0 | Refusal ×3 and ×4 (desk, church) |
  | 12.0–19.1 | **7.1 s wordless montage** of the day piling up, then a collapse |
  | 19.1 | The person gives up |
  | 20.4 | Jesus's payoff, an invitation of fewer than 10 words |
  | 24.9–28.3 | Hug, then a verse card on black (Matt 11:28) |

- **Rhythm:** only 29 words. Median sentence 2 words. Gaps of 1.3–7 s, so it is mostly pictures. Overall 1.2 words/s.
- **Who speaks:** the person ×5 (the same line), Jesus ×1.
- **Cuts:** 21 shots/min, first cut at 3.2 s. The montage cuts every 2–3 s.
- **Captions:** whole line, white.
- **Ending/CTA:** verse card on black, no CTA.
- **Why it went viral:**
  1. **Repetition:** by the 3rd excuse viewers predict the 4th and stay to see it break.
  2. A very relatable sin (busyness, the phone).
  3. Wordless stretches carry the story.
  4. A visible collapse, then contact (the hug).

### CT3 · DhTJ6_zN5-Y: "a whole day of thank-yous" (1.40M in 5 days, 18.3 s, **12.9% likes**) · new
- **Hook (0–1.2 s):** **an image, not a line.** A man asleep in bed wakes up smiling. His voice starts at 1.2 s.
- **Beats** (each beat is one everyday moment with the same two-word thanks):

  | Time | Moment |
  |---|---|
  | 1.2 | Wakes |
  | 2.5 | Running water in his hands |
  | 4.1 | At the laptop, labelled *stressed*, and **still** thanks |
  | 7.2 | Gym, Jesus standing by |
  | 9.2 | Dinner across the table from Jesus |
  | 11.6 | Bed, Jesus lying beside him, thanks again |
  | 13.0–18.3 | **5.3 s verse card** (1 Thess 5:18, a modern translation) over the man asleep: the same framing as the first frame |

- **Rhythm:** 18 words (6 × the same 3-word thanks). Pause of about 1 s between each. 1.5 words/s.
- **Who speaks:** one voice, warm.
- **Cuts:** 26 shots/min, first cut at 0.6 s. Each shot is a static AI clip of about 2 s.
- **Captions:** a small white whole-line card near the middle of the frame. A one-word italic stage direction (*stressed*) labels a mood. The verse card is in **gold/orange**.
- **Ending/CTA:** the end matches the start (asleep in bed), so the reel **loops**. The post caption lists everyday blessings and ends with ✝️❤️ and 4 tags.
- **Why it went viral:**
  1. Ultra-short and seamless, so it gets rewatched.
  2. Positive and easy to send ("this is my morning").
  3. Repetition that turns on the bad moment: thanks while stressed.
  4. Jesus is shown **present in ordinary places** (the gym, dinner).
  5. Posted at Christmas, in a gratitude season.

## @anchornsoul

### AN1 · DeRHHN4JE2v: "the specific confession" (1.24M, 24.4 s, 4.9% likes: it travels by sends and arguments)
- **Hook:** a first-person set-up line that **implies** a specific sexual sin, at 0.02 s, over a warm wide bedroom shot held 3.9 s.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0–5.7 | Hook, then the contrast: what she believed about him vs what he did tonight |
  | 5.7–11.6 | The promise they made |
  | 11.6 | **2.6 s breath** at the midpoint |
  | 9–18.5 | The confession, 3 lines, illustrated literally |
  | 18.5–23.2 | The self-indicting question to God |
  | 23.2–24.4 | Ends on the question; no answer shown |

- **Rhythm:** 63 words; long flowing sentences (median 24 words). Inside a line 3.0 words/s, overall 2.7 words/s.
- **Who speaks:** one male voice-over, close-mic.
- **Cuts:** 17 shots/min, first cut at 3.9 s. Hands and objects are shown as inserts.
- **Captions:** whole line, lower-case, no punctuation, white, at about 58% of frame height.
- **Ending/CTA:** no verse card. The comfort and a comment-keyword app plug are in the post caption; the plug did not lift comments.
- **Why it went viral:**
  1. **A concrete, uncomfortable sin** instead of general weariness (22× the same format on a milder sin).
  2. An honest, unresolved ending makes people reply.
  3. It is a plea **to God**, said by the sinner.
  4. A calm, cinematic picture with nothing preachy in it.

### AN2 · Dd6sloMKw0b: "the wordless look up" (525K, 15.5 s, 12.7% likes)
- **Hook:** a lone small figure in a wide shot, looking up. No sound but music. The post caption's first line is the real hook (a small want against a huge cost).
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0–8.0 | Held wide shot |
  | 8.0 | Reveal of what it cost, seen over the shoulder |
  | 11.8–15.5 | Extreme close-up on a tear, held to the end |

- **Rhythm:** no words. 3 shots.
- **Who speaks:** nobody.
- **Cuts:** 11.6 shots/min, first cut at 8.0 s.
- **Captions:** none.
- **Ending/CTA:** the tear, then a comment-keyword plug in the post caption.
- **Why it went viral:**
  1. It works muted and in any language.
  2. One reveal, one emotion.
  3. Short enough to rewatch, with long holds.
  4. The over-shoulder framing puts the viewer in the figure's place.

### AN3 · Ddo6ihHq13q: "night that won't end" (323K, 36.3 s, **15.1% likes**)
- **Hook:** despair said **aloud to Jesus by name** at 0.0 s, with the same words hand-lettered huge across the sky for 3 s.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0.0 | Hook |
  | 3.3 | Jesus asks why it feels that way |
  | 5.7 | The person explains (dark, morning isn't coming) |
  | 10.3 | Jesus's question about whether any night lasts forever |
  | 12.9 | Short pushback |
  | 16.0–31.6 | **Turn:** Ps 30:5 paraphrased as a quote card, then the promise to stay |
  | 32.4 | The person's small yes-question |
  | 32.8 | Bookend cut back to the opening image |
  | 34.5 | Jesus's shortest, lowest line |

- **Rhythm:** 97 words, median sentence 9 words. Gaps 0.6–2.1 s. Inside a line 3.7 words/s.
- **Who speaks:** a female voice and Jesus.
- **Cuts:** about 8 shots/min. There are long holds on a painting inside a torn-paper frame.
- **Captions:** serif speech bubbles beside the speaker.
- **Ending/CTA:** no CTA. The post caption says morning is coming.
- **Why it went viral:**
  1. Depression and hopelessness are a charged, common feeling.
  2. **Heard**, not read: the same line shown only as a bubble got 18× less.
  3. A question-led Jesus.
  4. A one-image metaphor: night turning to morning.

## @askjesus.app

### AJ1 · DhLEgb_I2Tk: "the forbidden question" (787K, 62.8 s, **16.6% likes**) · new
- **Hook:** at 0.0 s the person asks Jesus, by name, an identity question few churches discuss openly (same-sex attraction), then adds that they have tried to ignore it.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0.0–6.4 | Hook (2 lines) |
  | 6.9 | Jesus **probes with a question**: are you afraid to talk about it |
  | 9.7–18.1 | The fear: family rejection, and Christians who speak with contempt |
  | 18.9–27.7 | Jesus rejects mockery and contempt first (2 lines) |
  | 27.7 | **Pushback**: what do I do with these feelings |
  | 32–47 | Firm counsel, 3 lines: don't decide from fear, feelings don't have to decide actions |
  | 48.0 | Second pushback: can I still come to God |
  | 50.9 | Reassurance |
  | 53.6–58.6 | Jesus speaks John 3:16 |
  | 58.6–62.8 | "Find the answer" end card over a wide two-shot |

- **Rhythm:** 146 words, median sentence 10 words (max 17). Gaps 0.6–1.0 s. Inside a line 2.9 words/s, so delivery is calm.
- **Who speaks:** a young female voice, and Jesus with about 60% of the words.
- **Cuts:** 12.4 shots/min, first cut at 4.0 s, cutting on the change of speaker with an over-shoulder foreground.
- **Captions:** 2–4-word chunks, white for the person, **yellow for Jesus**, at about 70% of frame height.
- **Ending/CTA:** spoken verse, then an app end card. Line 2 of the post caption is a share line naming a specific person.
- **Why it went viral:**
  1. **The most charged topic on the account** (sexuality and identity) asked directly.
  2. Jesus first defends the person from cruelty, so both sides of the debate share it.
  3. A question-first Jesus.
  4. A specific share line ("someone who is afraid to say it").
  5. Fear of family rejection is universal even for viewers outside the topic.

### AJ2 · DhF7KDNh6kS: "the dating dilemma" (738K, 62.4 s, 11.1% likes)
- **Hook:** a 1-sentence dilemma with a built-in defence ("…but he's good"), at 0.0 s.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0.0 | Hook |
  | 6.9 | Probe question about motive |
  | 9.5 | Context: kinder than some church guys |
  | 15.0 | Jesus concedes a point first |
  | 20.2 | First pushback ("so is it okay?") |
  | 22.8–30.9 | Two reframing questions |
  | 31.6 | Second pushback ("what if he believes later?") |
  | 36–46 | The firm line |
  | 46.5 | The person admits it is hard to hear |
  | 50–58 | Jesus speaks the verse (2 Cor 6:14) |
  | 58–62 | End card |

- **Rhythm:** 143 words, median sentence 11 words. Gaps 0.6–1.0 s.
- **Who speaks:** two voices.
- **Cuts:** 13.5 shots/min, cutting on the change of speaker.
- **Captions:** chunks coloured by speaker.
- **Ending/CTA:** the verse, then an end card. The post caption has a share line.
- **Why it went viral:**
  1. Romance.
  2. A **real dilemma with a sympathetic other side**, so the comments argue.
  3. Jesus grants a point before holding the line, which reads as fair.
  4. The verse lands as the verdict.

### AJ3 · DgxUm4QNBTw: "why should I, when everyone…" (334K at Dec 18, 69.5 s)
- **Hook:** it **challenges a rule** (waiting until marriage) with the "everyone else is" frame, at 0.0 s.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0.0 | Hook |
  | 5.9 | Probe question |
  | 9.7–17.5 | Missing out (3 short lines) |
  | 18.3 | Jesus's second question |
  | 23.5 | Pushback |
  | 25–38 | Dignity and purpose |
  | 38.5 | Pushback 2 ("what if I love them?") |
  | 41.6–50.7 | The firm counsel |
  | 51.3 | Pushback 3 ("what if I already failed?") |
  | 53.9 | Grace line |
  | 58.8–65.4 | The verse spoken (1 Thess 4:3) |
  | 65–69 | End card |

- **Rhythm:** 151 words, median sentence 8.5 words.
- **Who speaks:** two voices.
- **Cuts:** 12 shots/min.
- **Captions:** chunks coloured by speaker.
- **Ending/CTA:** verse, then end card.
- **Why it went viral:**
  1. Sex and purity.
  2. A "the rules vs everyone" frame.
  3. **The pushbacks voice the viewer's own objections.**
  4. The last pushback (past mistakes) is answered with grace, which widens who shares it.

## @buzzirat (motion craft; repost account, so plays are low)

### BZ1 · DhWwp_cAv7D: "paid to wreck his own car" (56K, 122.7 s)
- **Hook:** a **flash-forward to the absurd act**: a rich man pays a stranger a big sum to destroy his brand-new car, the stranger refuses, and the price doubles. Narration starts at 0.0 s. The car, the briefcase of cash and a yellow money caption are all in the first frame.
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0–11 | Flash-forward with quick character quotes |
  | 12–17 | The narrator teases that it gets worse |
  | 17.3 | "You see, three days earlier" back-fill: the one-of-a-kind car, its details |
  | 34.8 | **Complication:** an identical second car exists |
  | 45–58 | **Escalating money:** an offer, refused, raised twice |
  | 58–78 | A second complication: the status lie and a public photo |
  | 79–99 | The destruction montage, with the car sunk in a pool as the hero image |
  | 100–105 | False victory ("one of one") |
  | 105–119 | Setup of the twist: the stranger notices a detail (the scratch) |
  | 119.7–122.3 | **Macro insert of the scratch, a one-line reveal, hard stop** 0.4 s after the last word |

- **Rhythm:** 318 words. The narrator speaks in bursts with comic quotes inside (2–6 words each). Gaps ≤ 0.9 s; there are no pauses longer than 1 s in 2 minutes.
- **Who speaks:** a narrator plus 4 character voices.
- **Cuts:** scene detection found only 19 because of continuous moves. The 1 fps strip shows a new framing every 1–2 s. Constant push-ins.
- **Captions:** 1–2 words at a time, **UPPERCASE**, white, with **yellow on money and names**, at about 70% of frame height.
- **Ending/CTA:** the twist is the end. The post caption is clickbait with an em-dash ("Wait for the … Twist!"), plus spam tags.
- **Why it (relatively) went viral:**
  1. An act that looks insane in the first sentence.
  2. **Money numbers** that climb.
  3. The status-anxiety motive is easy to recognise.
  4. Dramatic irony: the viewer suspects the twist before the hero does.
  5. The ironic self-destruction lands as a hard stop, which drives rewatches.

### BZ2 · DhWY1_0NyRs: "the dead phones mystery" (31K, 65.1 s)
- **Hook:** a contrast mystery (one kind of device dies, the other doesn't) in the first sentence, then a 2-word answer: "Perfectly fine".
- **Beats:**

  | Time | Beat |
  |---|---|
  | 0–4.8 | Hook |
  | 5–9 | False leads, each 1 line (charging, a hacker) |
  | 9.3–14.4 | The expert's theory is mocked with a logic objection |
  | 14.8–22 | The clue (the timeline) |
  | 22.9–27.8 | **Nobody believes him**, voiced as scoffing |
  | 27.8–36.5 | **The test** on screen, with a 2.5 s held pause before the result |
  | 36.9 | **Pivot "why" question** |
  | 39–56 | Mechanism in 6 short lines, shown in an X-ray/blueprint mode |
  | 56.8–64.3 | The cure, plus a callback line with a punch ("it's even in the manual") |

- **Rhythm:** 218 words, 3.4 words/s, median sentence 7 words. One deliberate 2.5 s silence before the test result.
- **Who speaks:** a narrator and short character quotes.
- **Cuts:** 24 shots/min, first cut at 5.5 s, with macro objects and labelled props (a temperature placard).
- **Captions:** 1–3 lower-case words, white.
- **Ending/CTA:** the punchline, then a stop 0.9 s later.
- **Why it went viral:**
  1. A puzzle hook the viewer wants solved.
  2. A scoffer, then proof.
  3. A single held silence before the reveal.
  4. A new visual mode for the "why".

### BZ3 · DhOMy0yTzSA: "the eggshell car" (108K at Dec 22, 38.4 s)
- **Hook:** a builder sabotages a new car on purpose (in the first sentence, at 0.0 s).
- **Beats:**

  | Time | Beat |
  |---|---|
  | 5.5 | Contrast: everyone else builds tanks |
  | 8.3 | **The boss mocks him publicly** |
  | 13.6 | The test, rigged to shame him |
  | 18.9–27.6 | The crash; the crowd cheers for the wrong car |
  | 27.6–38.1 | **The doors open, the reversal, and a hard stop** |

- **Rhythm:** 126 words, 3.3 words/s, no gap over 0.5 s.
- **Who speaks:** narrator only.
- **Cuts:** a floor of 4 detected cuts, but the camera never stops: 90% of shots move.
- **Captions:** 1–3 words.
- **Ending/CTA:** the reversal is the last line.
- **Why it went viral:**
  1. An act that looks insane.
  2. **A scoffer with stakes.**
  3. A physical test you can see.
  4. The scoffer's own test proves him wrong.

---

## The 5 cross-account patterns that matter most

1. **The topic's emotional charge beats production.**
   - In each account the biggest outliers are about romance, sexuality, shame or rejection: anchornsoul 1.24M (sexual sin), askjesus 787K / 738K / 334K (attraction, dating, purity), christthroughai's 773K heartbreak reel.
   - The same art, voice and format on a mild topic gets 20–60× less.
   - **For Biblyn:** pick story moments that touch love, being unchosen, sexual shame, or public humiliation.
2. **Something pushes against something in the first second, out loud.**
   - Defiance at Jesus (CT1), a refusal (CT2), a rule challenge (AJ3), a forbidden question (AJ1), an act that looks insane (BZ1, BZ3).
   - The voice or the act lands at 0.0 s.
   - The only exceptions are pure-image reels (AN2, CT3), where the first frame is itself a recognisable human moment.
3. **A story the eyes can follow: repetition, a journey or a reveal.**
   - The 4×/6× repeated line (CT2, CT3) makes viewers predict the next beat and wait for it to break.
   - The door, the collapse, the 7 dips in our Naaman script are physical changes.
   - The top christthroughai and anchornsoul reels carry 4–10 s with **no words**.
4. **The last line is the shortest, or it is a twist, and the ending loops or bookends.**
   - The short payoff ("together", "every day"), the bookend to the first frame (CT3, AN3), and the ironic hard stop (BZ1, BZ3) all end within ~1 s of the reveal.
   - What follows is either a verse card or nothing.
   - Rewatches come from endings that send you back to the start.
5. **God answers with a question or with the fewest words; the human carries the emotion.**
   - Jesus or God replies with a probe question in 9 of 9 askjesus reels and in 6 of 10 christthroughai reels.
   - His lines get shorter as the reel goes on. The human voice is higher, faster and charged.
   - Speakers are separated by 0.6–1.0 s gaps. Narrator-led reels (buzzirat) run at 3.3–3.6 words/s with no gap over 1 s, except one held silence before the reveal.

**Smaller, still useful:**
- A share line naming a specific person is now on every askjesus post, including both of its big hits.
- Comment prompts and app plugs still don't lift comments (≤ 0.06%).
- Yellow/gold is used for God's lines (askjesus), for money (buzzirat) and for the verse card (christthroughai's new reel).

---

# Part 2: Three original Biblyn scripts

These follow the current format:
- **Length and voices:** 80–100 s, a narrator VO (plain modern English), and characters speaking **exact KJV** with real toon lip sync.
- **Look:** bright, colourful scenes.
- **Structure:** a hook in the first second, one wordless beat, and a 4 s verse card at the end.
- **Caption:** the hook as a question, then a "Send this to someone who…" line, then 4 hashtags.

**Every KJV line below was checked against `tools/verse.py`.** Trims stop only at the verse's own punctuation (clause boundaries). No story is on the avoid list or in `projects/`.

**Production defaults** (from LESSONS rule #2 and the cinematic engine):
- `motion_preset: cinematic`, dissolves 0.45–0.6 s between different sets, no hard cuts except the marked punch beat.
- A camera move on every shot, motion graphics at least every 15 s, and SFX on the hook, the turn and the payoff.
- Mix at −14 LUFS with the voice ≥ 15 LU over the music.
- Voices as before: narrator Eric, Jesus George (ElevenLabs). Any other voices are listed per script.

## Script 1 · "Neither Do I" (John 8:2–11)

- **Built on:** **AJ3 · DgxUm4QNBTw** (a rule-challenge hook, a pushback, and the verse as the last words of the Bible speaker), with **AN1**'s charged, specific sin and CT1/CT2's wordless stretch.
- **Why this story:** it has sexual shame, public humiliation and religious accusers, which is the most-shared topic band on two accounts. It is told from mercy, with no suggestive staging.
- **Runtime:** ≈ 92.6 s.

| Time (s) | Picture | Who | Line |
|---|---|---|---|
| 0.0–3.6 | **Hook, the one hard cut.** Bright morning temple court. A woman is pushed to the ground in the middle of a seated crowd; Jesus sits teaching. Wide two-shot, then a fast push to the accuser | Scribe 1 · KJV John 8:4 | "Master, this woman was taken in adultery, in the very act." |
| 4.4–9.6 | Over-the-shoulder shot past the woman's veil to a second scribe holding a scroll. Insert: knuckles tight round a stone | Scribe 2 · KJV John 8:5 | "Now Moses in the law commanded us, that such should be stoned: but what sayest thou?" |
| 9.6–11.0 | Title card **NEITHER DO I** (fx rise) over the wide shot. SFX: a stone clacks on the flagstones | — | — |
| 10.4–17.0 | Slow pull-out across the crowd's faces | Narrator | "Early morning at the temple. Jesus is teaching a crowd when these men push a woman into the middle of it." |
| 17.2–22.4 | Callout **LEVITICUS 20:10 · BOTH** (icon: two figures, one greyed out) | Narrator | "Notice who's missing. The law named two people for this. They brought one." |
| 22.8–31.0 | Close-up of Jesus, still seated. Split-screen motion graphic: "LET HER GO → breaks the Law" / "STONE HER → …" | Narrator | "Because she isn't the real target. He is. Say let her go, and he breaks the law. Say stone her, and the friend of sinners is finished." |
| 31.4–36.4 | Jesus leans down. Macro: his finger in the dust | Narrator | "So what does Jesus do? He bends down… and writes in the dirt with his finger." |
| 36.4–42.0 | **Wordless beat 1 (5.6 s).** Music only. The finger tracing; the men glance at each other; a stone shifts in a fist; wind lifts the dust. We never see the words | — | — |
| 42.0–45.5 | The men lean in, impatient (an `act` on 3 puppets) | Narrator | "They keep pushing. So he stands up, and says one sentence." |
| 46.3–51.5 | **Turn.** Low angle as Jesus rises, with a soft bloom. The music dips about 8 dB. SFX: a low swell | Jesus · KJV John 8:7 | "He that is without sin among you, let him first cast a stone at her." |
| 52.0–55.0 | He kneels again and writes | Narrator | "Then he bends down, and goes back to writing." |
| 55.4–63.0 | **Wordless beat 2 (7.6 s), the visible change.** *Thud.* The oldest man's stone drops; he turns away. *Thud, thud,* one by one. The camera pulls back as the court empties until two figures are left (the stones are staging; the text says only that they left) | — | — |
| 63.0–67.0 | Wide on the empty court, the light warming | Narrator | "The oldest one first. Then the rest. Until it's just the two of them." |
| 67.8–72.8 | Jesus stands; two-shot at eye level | Jesus · KJV John 8:10 | "Woman, where are those thine accusers? hath no man condemned thee?" |
| 73.8–75.6 | Close-up on her face, eyes lifting. **The slowest and shortest line** | Woman · KJV John 8:11 | "No man, Lord." |
| 76.6–81.8 | **Payoff.** He offers a hand and she stands. Gold rim light, then sparkles. SFX: a warm chime | Jesus · KJV John 8:11 | "Neither do I condemn thee: go, and sin no more." |
| 82.4–88.4 | She walks out through the sunlit gate (walk legs matched to the move), past dropped stones. **Callback** | Narrator | "They came to trap him with her sin. Their own consciences sent them home. She was pushed in… and walked out free." |
| 88.6–92.6 | **Verse card (4 s), KJV Psalm 103:12** | Card | "As far as the east is from the west, so far hath he removed our transgressions from us." |

- **Thumbnail:** a ring of raised fists holding stones, seen from ground level. In the middle, the woman with her head down, and Jesus kneeling with a finger in the dust. Text: **WHO THROWS FIRST?**
- **Caption:**
  - Hook question: *They had the law, the witnesses and the stones. So why did every one of them walk away?*
  - Share line: *Send this to someone who thinks their worst moment is the end of their story.*
  - Hashtags: `#jesus #bible #grace #john8`
- **Cast:**
  - **Reuse:** `jesus`; `simon` as scribe 1; `isaiah` as scribe 2; `nathan` as the eldest, who leaves first; `daniel`, `judah` and `benjamin` as the crowd and the other accusers.
  - **New:** `woman_accused`, fully clothed, with a fallen veil; poses: on the ground, then standing. A recolour of `woman_hem` would also work, but she is a known character, so a new face is better.
  - **New props:** stones (in-hand and dropped), the dust-writing macro.
- **Voices:** narrator Eric, Jesus George. The accusers should sound sharp and higher (Liam, Will); the woman's voice is quiet and breaking.
- **Notes:**
  - **Staging rule:** nothing suggestive at all; the shame is shown by the veil, the dust and the crowd.
  - Comments may say John 7:53–8:11 is missing from early manuscripts. It is in the KJV; don't argue it on screen.

## Script 2 · "Now Will I Praise" (Genesis 29:16–35; 35:19; 49:31)

- **Built on:** **CT2 · DgK1VmuN3ro** (one longing line repeated over a montage until it breaks, a wordless collapse, then the turn), with **CT3**'s repetition that flips into gratitude, and **BZ1**'s twist ending.
- **Why this story:** being unchosen in love, compared with a prettier sister, and hoping a husband will love her: the romance-plus-body-image band that tops askjesus and christthroughai.
- **Runtime:** ≈ 97.4 s.

| Time (s) | Picture | Who | Line |
|---|---|---|---|
| 0.0–5.2 | **Hook.** Bright desert dawn. Jacob storms out of a tent at Laban. In the background, Leah stands in the doorway and hears every word | Jacob · KJV Gen 29:25 | "What is this thou hast done unto me? did not I serve with thee for Rachel?" |
| 5.2–6.0 | Title card **NOW WILL I PRAISE** (fx rise), held small | — | — |
| 5.8–12.0 | Flashback in a warmer grade: Jacob working the flocks; a counter **YEAR 1 … YEAR 7** | Narrator | "Seven years Jacob worked for Rachel. The bride was brought to him in the dark. And in the morning… it was her sister, Leah." |
| 12.4–19.6 | Two sisters side by side: Rachel admired at the well, Leah half in shadow. Push-in on Leah | Narrator | "The Bible says Leah's eyes were tender. Rachel was the beautiful one. Their father swapped them in the dark, and Leah heard every word." |
| 19.8–23.8 | A second wedding canopy; Jacob looking only at Rachel | Narrator | "A week later, Jacob married Rachel too. And he loved Rachel more." |
| 24.2–27.6 | Light rays over Leah's tent (fx rays, sweep) | Narrator | "But God saw the one nobody chose." |
| 28.4–34.8 | **Repeat 1.** Leah holds a newborn up, hopeful. Counter **SON 1 · REUBEN** | Leah · KJV Gen 29:32 | "Surely the LORD hath looked upon my affliction; now therefore my husband will love me." |
| 35.4–38.0 | Jacob passes, glances, and walks on toward Rachel's tent (walk legs; the camera pans) | — | — |
| 38.0–38.8 | Leah's smile fades | Narrator | "He didn't." |
| 39.6–45.6 | **Repeat 2.** A second baby; her hope is quieter. Counter **SON 2 · SIMEON** | Leah · KJV Gen 29:33 | "Because the LORD hath heard that I was hated, he hath therefore given me this son also" |
| 46.0–47.6 | A lamp glows in Rachel's tent across the camp | Narrator | "Still Rachel's tent." |
| 48.4–54.4 | **Repeat 3.** Three boys around her; she almost pleads. Counter **SON 3 · LEVI** | Leah · KJV Gen 29:34 | "Now this time will my husband be joined unto me, because I have born him three sons" |
| 55.0–62.5 | **Wordless beat (7.5 s).** A bright teal night; the boys asleep. Leah sits outside, watching the far lamp. She looks up; stars, then the first dawn warms the sky (cold to warm grade). The music swells | — | — |
| 63.2–65.4 | **Turn, the shortest and slowest line.** A fourth baby, held close and not held up. The counter **SON 4 · JUDAH** morphs to **PRAISE**. Gold light. SFX: a soft chime | Leah · KJV Gen 29:35 | "Now will I praise the LORD" |
| 66.0–72.6 | Leah smiling at the baby, not looking toward the tents | Narrator | "Listen to what changed. This time she didn't mention Jacob at all. She named the boy Judah. It sounds like praise." |
| 73.0–78.6 | **Twist 1.** An animated family tree grows from Judah: **DAVID** (a crown icon) … **JESUS** (a light) | Narrator | "And here's the twist. From Judah came King David. And from David's family, centuries later… Jesus." |
| 79.0–86.0 | Egypt, years later. Old Jacob in bed with his sons around him. Insert: a road marker "BETHLEHEM" where Rachel's grave is | Narrator | "Years later, dying in Egypt, Jacob told his sons where to bury him. Rachel lay by the road to Bethlehem. But Jacob said:" |
| 86.8–88.6 | **Twist 2.** Close-up of old Jacob, gently | Jacob · KJV Gen 49:31 | "and there I buried Leah." |
| 89.2–93.0 | The cave tomb in warm light; a soft dissolve to young Leah with Judah. A bookend to her tent door | Narrator | "The wife he never chose… is the one he chose to lie beside." |
| 93.4–97.4 | **Verse card (4 s), KJV 1 Samuel 16:7** (the clause after "for the LORD seeth not as man seeth;") | Card | "for man looketh on the outward appearance, but the LORD looketh on the heart." |

- **Thumbnail:** Leah in a sunlit tent doorway holding a baby up, while Jacob in the background walks toward another tent's glowing lamp. Text: **NOBODY CHOSE HER.**
- **Caption:**
  - Hook question: *She was the sister nobody picked. So why did God build Jesus' family tree through her?*
  - Share line: *Send this to someone who has ever felt like the second choice.*
  - Hashtags: `#bible #jesus #leah #genesis`
- **Cast:**
  - **Reuse:** `jacob` (young: tint his hair darker if possible; old: the current art is fine). Also a stand-in for Laban: `nathan` or `abraham`.
  - **New:** `leah_bible`, a biblical Leah. The existing `leah` puppet is a modern woman in jeans from the e-series, so it can't be used. `leah_bible` needs a hold-baby-up pose and a hold-baby-close pose.
  - **New:** `rachel`. A fallback is `orpah` with a new head-cover colour, but a new face reads better.
  - **New props:** 4 baby bundles, which can be the same prop reused; small boys can be props or reuse a tinted `ishmael`.
- **Voices:** narrator Eric. Leah's voice should be warm, hopeful and fragile, with the pitch dropping on each repeat. Jacob's two voices are one male voice, young and angry, then old and soft.
- **Notes:** say "tender" eyes on screen and don't explain them; the word is debated (weak or delicate). No bed or wedding-night staging: the hook is the morning outside the tent.

## Script 3 · "Wash, and Be Clean" (2 Kings 5:1–16)

- **Built on:** **BZ1 · DhWwp_cAv7D** (an absurd act stated first, a "You see" back-fill, escalating money numbers, a proud man's rage, and an ironic callback twist with a hard stop), with **BZ3**'s scoffer-proved-wrong and **CT2**'s counted repetition (7 dips).
- **Why this story:** pride against a simple instruction. The rich man's fortune can't buy what a slave girl's words point to, and the healing comes back "like a little child's", which calls back to the little girl. It reads as fun, epic and easy to send.
- **Runtime:** ≈ 99 s.

| Time (s) | Picture | Who | Line |
|---|---|---|---|
| 0.0–4.8 | **Hook.** A blazing-gold chariot column; a chest of gold coins clinks open. Crash-zoom on the general's proud face | Narrator | "A great general hauled six thousand pieces of gold into Israel… and was told to go take a bath." |
| 1.0–2.4 | Title card **WASH, AND BE CLEAN** (fx rise) | — | — |
| 5.2–11.0 | Naaman in armour reviewing troops; a cheering army. On "leprosy", an insert: the gauntlet slides off to show white patches on his hand. SFX sting | Narrator | "You see, Naaman commanded the army of Syria. A great man. A mighty soldier. But under the armour… leprosy." |
| 11.4–16.6 | His house; a small girl from Israel serving his wife | Narrator | "And the only one who knew the cure was a little girl his raiders had carried off from Israel." |
| 17.2–23.2 | The girl to her mistress, urgent and hopeful | Little maid · KJV 2 Kgs 5:3 | "Would God my lord were with the prophet that is in Samaria! for he would recover him of his leprosy." |
| 23.8–29.8 | A packing montage. Kinetic counters slam in yellow/gold: **10 TALENTS OF SILVER · 6,000 PIECES OF GOLD · 10 CHANGES OF RAIMENT** | Narrator | "So off he goes, with a letter from his king and a fortune: ten talents of silver, six thousand pieces of gold." |
| 29.8–30.4 | The king of Israel reads the letter. SFX: cloth ripping | — | — |
| 30.4–36.2 | The king clutches his torn robe (comic panic, `fear` act; keep lip sync) | King of Israel · KJV 2 Kgs 5:7 | "Am I God, to kill and to make alive, that this man doth send unto me to recover a man of his leprosy?" |
| 36.6–42.2 | The chariot and horses pull up at a plain little house. The door stays shut. Hold on the closed door | Narrator | "Then the prophet Elisha sends for him. Naaman rolls up with his horses and chariot… and Elisha doesn't even come out." |
| 42.8–48.8 | A young servant steps out, polite and plain | Messenger · KJV 2 Kgs 5:10 | "Go and wash in Jordan seven times, and thy flesh shall come again to thee, and thou shalt be clean." |
| 49.4–54.4 | **The scoffer.** Naaman explodes (`yell` act, not `shout`). Cutaway: the clear blue rivers of Damascus against the muddy Jordan, as a split-screen motion graphic | Naaman · KJV 2 Kgs 5:12 | "Are not Abana and Pharpar, rivers of Damascus, better than all the waters of Israel?" |
| 54.4–56.4 | The chariot wheels turn hard, with dust particles and a skid SFX (wordless micro-beat) | — | — |
| 56.6–65.6 | **Pivot.** His servants run alongside and stop him. An older servant speaks gently | Servant · KJV 2 Kgs 5:13 | "My father, if the prophet had bid thee do some great thing, wouldest thou not have done it? how much rather then, when he saith to thee, Wash, and be clean?" |
| 66.2–70.6 | Naaman stops and the armour drops piece by piece (SFX clanks). A modern analogy line | Narrator | "Ever notice? We'll do something hard to earn it… but not something simple to receive it." |
| 71.0–78.4 | **Wordless beat (7.4 s).** Muddy Jordan, bright day. Big kinetic counter **1 … 2 … 3 … 4 … 5 … 6**, each dip with a splash SFX. At **6**, hold: the hand is still spotted and the music hangs. **7:** he bursts up and the music resolves | — | — |
| 78.6–83.8 | **Callback.** Macro: his hand is clean and soft. Then cut back to the little girl's face at the house | Narrator | "His skin came back like a little child's. Remember who started all this? A little child." |
| 84.4–89.0 | Naaman, dripping and beaming, before Elisha (now outside) | Naaman · KJV 2 Kgs 5:15 | "Behold, now I know that there is no God in all the earth, but in Israel" |
| 89.4–94.6 | He pushes the gold chest forward; Elisha raises a palm, no. The chest goes back on the cart. **Hard stop** on the closed chest | Narrator | "He tried to pay. Elisha wouldn't take a coin. The waters of Israel did what all his gold couldn't." |
| 95.0–99.0 | **Verse card (4 s), KJV 1 Corinthians 1:27** (first clause) | Card | "But God hath chosen the foolish things of the world to confound the wise" |

- **Thumbnail:** Naaman in full armour, waist-deep in a muddy river, mid-splash. On the bank, an open chest of gold. A big **7** in the corner. Text: **HE BROUGHT GOLD. GOD SAID: BATHE.**
- **Caption:**
  - Hook question: *Why would the most powerful general in Syria dip himself in a muddy river seven times?*
  - Share line: *Send this to someone who keeps trying to earn what God wants to give.*
  - Hashtags: `#bible #jesus #naaman #faith`
- **Cast:**
  - **Reuse:** `darius` as the king of Syria (letter scene, one shot); `saul`, without the crown read, as the king of Israel (alternatively `herod`; either will be recognised, so keep it to 1–2 shots); `daniel` as the messenger (Gehazi); `judah` and `benjamin` as Naaman's servants; `hannah` as Naaman's wife (one shot, from behind).
  - **New:** `naaman`, a Syrian general in armour, with **two skin states**: spotted hands (stylised pale patches, nothing gruesome) and clean hands. A removable gauntlet/armour variant would help.
  - **New:** `little_maid`, a girl of about 10.
  - **New:** `elisha`, bald (2 Kgs 2:23) and plain; don't reuse `elijah`, who would read as the wrong prophet.
  - **New props:** chariot and horses, a gold chest, a letter scroll, Jordan river scenes (muddy and bright), and clear Damascus rivers for the split screen.
- **Voices:** narrator Eric, brisk and storytelling (3.3–3.6 words/s, per BZ). Naaman is a deep, proud voice that cracks to wonder on the last line; the maid is a child's voice; the servant is old and gentle; the king of Israel is high and panicky.
- **Notes:**
  - Keep every number inside the text. There are no distances and no modern currency.
  - 5:16 (Elisha refusing the gift) is narrated, not quoted, to stay under 100 s. The KJV line "As the LORD liveth, before whom I stand, I will receive none" can replace the narrator's "wouldn't take a coin" if the cut has 3 s to spare.

---

## KJV check log

All 21 quoted KJV strings (18 character lines and 3 verse cards) were checked, by script, as exact substrings of `python3 tools/verse.py "<ref>"` output. Trims end at the verse's own `;`, `:`, `,` or `?`:
- John 8:4, 8:5, 8:7, 8:10, 8:11 (twice); Ps 103:12 (whole verse).
- Gen 29:25 (first 2 clauses), 29:32, 29:33 (before ": and she called"), 29:34 (before ": therefore"), 29:35 (before ": therefore"), 49:31 (last clause); 1 Sam 16:7 (last clause).
- 2 Kgs 5:3, 5:7 (before "wherefore consider"), 5:10, 5:12 (before "may I not"), 5:13, 5:15 (before ": now therefore"); 1 Cor 1:27 (first clause).

The narrator's factual claims were checked against the text:
- Lev 20:10 names both the man and the woman.
- Luke 7:34: "friend of … sinners".
- Gen 35:19: Rachel was buried on the way to Bethlehem.
- Gen 47:28 and 49:29–31: Jacob was in Egypt when he gave his burial charge.
- 2 Kgs 5:1–16: the gifts, the closed door and the refusal.
- 2 Kgs 2:23: Elisha's bald head.
