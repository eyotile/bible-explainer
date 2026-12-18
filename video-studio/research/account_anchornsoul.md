# Account study: @anchornsoul (pass 2 of 3)

Studied 2026-12-18. This is the whole recent account, not one sample. Pass 1 covered @christthroughai (`account_christthroughai.md`); pass 3 covers @askjesus.app.
**This file is about techniques only.** Biblyn never reuses this account's mascot, Jesus design, art, names or exact lines (see "What NOT to copy").

## Method and limits

- **List of reels:** Proxy `get_creator_videos` (Instagram), once with `popular` and once with `latest`. Both calls returned the **same 12 reels** (posted Sep 23 – Oct 18 2026; median 48K plays). `latest` added nothing new, so the study covers 12 reels, not the 25–30 the brief aimed for. The tool does not page further on Instagram. 4 credits used (14 left for the day).
- **All 12 reels analysed locally:**
  - downloaded one at a time with yt-dlp, single reel URLs only, 4–5 s apart, and 45–90 s back-off on 429s (there were ~40 429s; the last reel came through on the 10th try);
  - transcripts: faster-whisper `small`, word timestamps, VAD on, with each segment's no-speech probability kept so that music-only reels are not hallucinated into "speech" (two were: "Thank you for watching!" on a silent reel, and "you" on another);
  - cuts: ffmpeg scene detection at 0.3; loudness: `ebur128`, momentary loudness split into voiced and unvoiced windows; pitch: per-line autocorrelation F0 (the pass-1 scripts, reused);
  - a 12-frame contact sheet per reel, plus transition strips and full-resolution frames for captions and cards, all looked at.
- **The videos were deleted after analysis. No kie.ai credits were spent.** Analysis JSON and sheets stay in the scratchpad (`ig_study/anchornsoul/`), not in the repo.
- **Caveats:**
  - Scene detection **misses cuts on white backgrounds and dissolves**. `DdwEYO-KVUw` shows 0 cuts but has ~6 panel changes; `Ddo6ihHq13q` shows 3 cuts but has ~5 shots. Those counts were corrected by eye from the sheets (marked ≈).
  - `DeCWtD6KMcB` is a **re-upload** of `Dd_paoGqu1n` one day later (same cuts to the frame, same audio, same caption). That gives a rare clean A/B on posting, not on content.
  - Sung lyrics are transcribed as speech. Two reels are a trending song, not voice acting.
  - "Voice character" comes from pitch, timing and transcripts, not from listening.

---

## 1. Per-reel table (sorted by plays)

Abbreviations as pass 1: **fv** = first voice; **wps** = words ÷ (last word − first word); **shots/min** = (cuts + 1) per minute. "Speech" = what carries the words.

| # | Reel | Plays | Like % | Dur s | Size | Hook (first spoken line, or first on-screen text) | Format | Speech | fv s | Words | wps | Shots/min | Verse card | CTA in post caption |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [DeRHHN4JE2v](https://www.instagram.com/reel/DeRHHN4JE2v/) | 1,206,867 | **4.89** | 24.4 | 720×1280 | "She knew I was a Christian" | F1a confession VO | male monologue, 106–131 Hz | 0.02 | 63 | 2.72 | 17.2 | none | "Comment ANCHOR" |
| 2 | [Dd6sloMKw0b](https://www.instagram.com/reel/Dd6sloMKw0b/) | 524,290 | 12.74 | 15.5 | 720×1280 | *(no words at all; lone figure looks up)* | F1b wordless parable | none, music only | — | 0 | — | 11.6 | none | "Comment JESUS" |
| 3 | [Ddo6ihHq13q](https://www.instagram.com/reel/Ddo6ihHq13q/) | 321,134 | **15.15** | 36.3 | 720×1280 | "Jesus, I don't think it's ever gonna get better." (also hand-lettered huge on screen) | F2 sketch-over-painting two-hander | female 211–219 Hz + Jesus 118–140 Hz | 0.00 | 97 | 2.71 | ≈8 | Ps 30:5 (NIV-like) as a quote card during his lines | none |
| 4 | [Dd_paoGqu1n](https://www.instagram.com/reel/Dd_paoGqu1n/) | 320,699 | 11.58 | 14.9 | **1276×718** | (song) "I was never looking for her…" | F1c trending-song montage | sung lyric | 0.00 | 18 | 1.27 | 28.2 | none | "comment FAITH", "send them this" |
| 5 | [DeKYs6Jxr_E](https://www.instagram.com/reel/DeKYs6Jxr_E/) | 164,867 | 13.85 | 33.8 | 720×1280 | *(no words; smiling knight in shining armour)* | F1b wordless parable | none, music only | — | 0 | — | 17.8 | **Matt 11:28 KJV** + App Store end card | "Download Anchor", "Send this to someone…" |
| 6 | [DeZyI1HpBlZ](https://www.instagram.com/reel/DeZyI1HpBlZ/) | 54,860 | 7.78 | 24.4 | 720×1280 | "I prayed for this job." | F1a confession VO (prayer) | male monologue, 97–148 Hz | 0.98 | 59 | 2.65 | 17.2 | none | "Comment 'PRAY'" |
| 7 | [DdwEYO-KVUw](https://www.instagram.com/reel/DdwEYO-KVUw/) | 41,112 | 6.52 | 14.2 | 720×1280 | banner "YOU TRIED TO SPEED-RUN GRACE" / "I'm so hungry." | F3 flat meme comic | meme audio, several voices | 0.61 | 45 | 3.54 | ≈25 | none | none |
| 8 | [Dd1fxn2KeRy](https://www.instagram.com/reel/Dd1fxn2KeRy/) | 20,814 | 9.99 | 9.2 | 720×1280 | "Here! Right here!" | F3 flat meme comic | meme audio | 0.00 | 14 | 2.80 | 26.1 | (Mal 3:10 in caption only) | "Tag someone…" |
| 9 | [DeCWtD6KMcB](https://www.instagram.com/reel/DeCWtD6KMcB/) | 18,991 | 9.73 | 14.9 | 1080×608 | = #4 | **re-upload of #4** | sung lyric | 0.00 | 18 | — | 28.1 | none | same as #4 |
| 10 | [DdrjXFnxOao](https://www.instagram.com/reel/DdrjXFnxOao/) | 17,888 | 13.13 | 39.6 | 720×1280 | bubble "Jesus, everything is too much right now." (**read, not heard**) | F2 sketch-over-painting, mostly silent text | silent for 18.5 s, then Jesus voice ~130 Hz | 18.5 | 27 | 0.96 | **1.5** (one shot) | none | "link in bio" |
| 11 | [DepBHc7tBhN](https://www.instagram.com/reel/DepBHc7tBhN/) | 12,362 | 9.51 | 8.8 | 720×1280 | *(no words; muddy figure on a cliff path)* | F1b wordless parable | none, music only | — | 0 | — | 40.9 | James 4:8 (NIV) | "comment ANCHOR" |
| 12 | [Dd44mhCJg4d](https://www.instagram.com/reel/Dd44mhCJg4d/) | 9,932 | 7.75 | 41.7 | **716×1026** | "I asked God if he was finally tired of me." | F4 storybook page | female narrator 174–291 Hz + Jesus 112–128 Hz | 0.14 | 116 | 3.16 | **1.4** (one pan) | Jer 31:3 inside a bubble + app card | "Comment HOME", "send it" |

**Constants**
- **Loudness:** integrated −14.0 to −15.5 LUFS (11 of 12 between −14.0 and −14.8). Same target as @christthroughai.
- **Music bed under everything:** silencedetect at −35 dB found no gap longer than 0.7 s on any reel; the only 0.4–0.7 s gaps are inside the song intro of #4 and in the last half-second of #7 and #12.
- **Mix on voiced reels:** voice momentary median −11.9 to −15.4 LUFS, music-only windows −20.2 to −25.4. **The voice sits 7–11 LU over the music (median ≈ 10 LU).** On wordless reels the music runs at full level (≈ −14 LUFS).
- **No narrator-as-teacher anywhere.** When there is a voice, it is the person speaking in the first person, or the person and Jesus.
- **The account is an app funnel.** 9 of 12 captions plug the founder's prayer app ("I built Anchor…"), 7 with a "comment KEYWORD and I'll send the link" DM trigger. Two reels show the app inside the story (a lock-screen "Time for prayer" notification), two end on an App Store card.

---

## 2. Format / series catalogue

Unlike @christthroughai (one format), this account rotates **four visual formats** with one recurring mascot (a round, emoji-like head with a warm gradient). There are no named series.

| Format | Reels | How it runs | Plays (mean / median) |
|---|---|---|---|
| **F1. Cinematic mascot.** The mascot is drawn as a clean cel cartoon and composited into richly lit, near-photographic painted backgrounds (warm lamps, golden hour, rain-dark alleys). Full-bleed 9:16 or a white-bordered "card". Three sub-formats: | 7 | | **329K / 165K** |
| — F1a. **First-person confession VO** | #1, #6 | One male voice, past or present tense, confessing a specific failure, with "Lord, forgive me" as the mid-point line. Scenes follow the words literally (bed, phone, steering wheel, hand gripping the shirt over the heart) | 631K / 631K |
| — F1b. **Wordless parable** | #2, #5, #11 | No voice and no captions. One visual turn (looks up and sees the cross; a battle-worn knight is offered a scarred hand; a muddy wanderer is embraced). Ends on a tear, a hand or a verse card | 234K / 165K |
| — F1c. **Trending-song montage** | #4, (#9 re-upload) | A love-song lyric reread as about God ("I was never looking for her / till I found her / now I find her everywhere"). Tired daily-routine montage, then Jesus appears | 321K (19K re-upload) |
| **F2. Sketch-over-painting** | #3, #10 | Simple white line-art figures (a hooded person, a translucent robed Jesus with a gold halo) placed over a painted landscape, in a **wavy torn-paper frame on black**. Serif speech bubbles. Long holds | 169K: voiced 321K vs silent 18K |
| **F3. Flat meme comic** | #7, #8 | White background, small handwritten text, a header banner, meme audio with comic timing | 31K |
| **F4. Storybook page** | #12 | A cream 4:5 page with serif and handwritten text, a narrator, a single slow pan | 10K |

**Reading:** every reel above the account median (48K) is F1 or voiced F2. All reels on flat white or paper-cream backgrounds sit below it.

Recurring visual metaphors:
- **burden as costume or dirt**: battle armour (#5), mud on the hands and jacket (#11);
- **the cross seen from behind the person** (#2, #11: the figure in the foreground, the cross on the hill);
- **night → morning** (#3: windmill at dusk, dark lake, back to the windmill; Ps 30:5 theme);
- **the hand**: a scarred palm held out (#5), a hand gripping the shirt over the heart (#6), a held hand on the duvet (#1), dirty palms looked at (#11);
- **objects of everyday distraction**: phone lock screen, office desk, car, rosary on the mirror (#6).

---

## 3. Hook library

First line heard, or first text seen, with plays. Post-caption first lines are listed too, because on a wordless reel the caption **is** the hook in the feed.

| Plays | Line (verbatim) | Where | Type |
|---|---|---|---|
| 1.21M | "She knew I was a Christian" → "But tonight my actions told her something else" | VO + caption card | confession of a specific, charged sin (sex outside marriage), opens mid-scene |
| 524K | *(none)* · post: "I came to ask Him for something. Then I saw what it cost Him. What I wanted felt so small." | image + post | wordless; the image is the hook (a small figure looking up at an empty sky) |
| 321K | "Jesus, I don't think it's ever gonna get better." | voice + hand-lettered text, 0.0 s | despair **addressed to Jesus by name**, heard |
| 321K | "I was never looking for her" | song | trending lyric, double meaning |
| 165K | *(none)* · post: "You can put the armour down. Jesus sees how tired you are." | image + post | wordless; costume metaphor |
| 55K | "I prayed for this job. / Now I'm too busy to pray." | VO + caption | confession, irony in 2 lines |
| 41K | "YOU TRIED TO SPEED-RUN GRACE" | banner | meme label |
| 21K | "Here! Right here!" | meme audio | meme |
| 18K | "Jesus, everything is too much right now." | **bubble only, no voice** | despair addressed to Jesus, **read** |
| 12K | *(none)* · post: "maybe it's been a while since you last prayed…" | image + post | wordless, only 8.8 s |
| 10K | "I asked God if he was finally tired of me." | narrator, past tense | reported question, storybook |

Turn and payoff lines (who says them):

| Reel | Who | Line |
|---|---|---|
| #1 | person | "Lord, forgive me." (12.9 s, about the midpoint) |
| #1 | person (last line) | "How can I ask her to trust me when I keep breaking the promises I make to you?" |
| #3 | Jesus | "Tell me why it feels that way, my child." |
| #3 | Jesus | "Have you ever known a night that lasted forever?" |
| #3 | Jesus | "Weeping may stay for the night, but joy comes in the morning." (Ps 30:5 paraphrase, shown as a quote card) |
| #3 | person / Jesus | "Okay, will you stay until then?" / "I never planned to leave." |
| #6 | person | "I miss how close we were. I just don't miss what drove me to my knees." |
| #10 | Jesus | "Who told you that you had to carry it alone?" / "I've got it. Rest now." |
| #12 | Jesus | "You have never once been too much for me." |
| #12 | narrator | "He wasn't counting the times I left. He was just glad I came home." |

**Hook findings**
- **Heard beats read.** The two lament-to-Jesus hooks are nearly the same line in the same F2 style. Spoken at 0.0 s: **321K**. Shown only as a bubble, with 18 s of silence before any voice: **18K (18× fewer)**.
- **Specific sin beats general weariness.** The one confession of a concrete, slightly taboo act reached 1.21M. The milder confession (#6, too busy to pray) got 55K in the same format, voice and style.
- **Present tense beats past tense.** The past-tense "I asked God…" storybook is the lowest reel (10K).

---

## 4. Story structure (measured)

There are two working templates.

**T1. Confession monologue (F1a; #1, #6)**, 24 s, 59–63 words, 5–8 lines, one voice:

| Beat | Timing | What happens |
|---|---|---|
| HOOK | 0.0–1.0 s | A short set-up line that implies the sin ("She knew I was a Christian") over a wide, warm, intimate establishing shot held 3.9–4.3 s |
| CONFESSION | 2–12 s | 2–3 lines naming the failure, each one illustrated literally (Bible on a table, hands) |
| PRAYER PIVOT | ≈ 12–13 s (50–55%) | "Lord, forgive me." is the shortest line, said slower (1.8 wps vs 4) and higher (148 Hz vs 101 Hz in #6), over a close-up of a hand gripping the shirt or the closed eyes |
| SELF-SEEING | 15–23 s | The person names the pattern ("I keep breaking the promises I make to you", "Teach me to stay close even when life is good") |
| END | last 1–2 s | No answer from God, no verse card. Back to the opening setting (bedroom, car), eyes open or a Bible in the foreground. The reel ends on the question; the caption gives the comfort |

**T2. Lament → Jesus answers (F2 voiced #3; F4 #12)**, 36–42 s, ~100 words:
- The person's lament at 0.0 s, then Jesus asks a question back ("Tell me why…", "Have you ever known a night that lasted forever?");
- a paraphrased verse in Jesus's mouth, shown on a quote card with a reference and a small **voice-note waveform icon** while he speaks (#3, 15–32 s);
- the person's short yes ("Okay, will you stay until then?"), Jesus's shortest line, and a **bookend** back to the opening image (#3 returns to the windmill shot at 32.8 s).

**Wordless parable (F1b)**, 9–34 s, 3–10 shots:
- a lone figure in a wide shot →
- a reveal shot of the cross, or of what the person carries (armour, mud) →
- close-up on the eyes or a tear →
- contact (a hug, a hand reaching a hand) →
- optional verse card and app card.
The 15.5 s version with only 3 shots (#2) beat the 33.8 s (#5) and the 8.8 s (#11).

**Rhythm**
- Inside a line: 2.4–4.9 words/s (median ≈ 3.8). Gaps between lines: median 0.66–0.96 s per reel. Net 2.65–3.16 words/s for voiced reels. That is a little denser than @christthroughai (1.2–2.6).
- One longer gap of 2.1–2.6 s sits just after the midpoint in both top voiced reels (#1 at 11.6 s, #3 at 22.5 s). It is a breath before the last third.

---

## 5. Visual style, animation and camera

- **Art (F1):**
  - a flat cel mascot with thick brown outlines and a strong warm gradient (yellow → orange → red toward the neck), set against **near-photographic painted backgrounds** with real light sources: bedside lamps, golden hour, a rainy alley, a sunset field;
  - the clash of flat character and rich, lit world is the look; the light, not the character, carries the mood;
  - other humans are drawn in a softer anime style; Jesus is drawn **pale blue-white, glowing and slightly translucent, with a gold halo**, unlike every human (#2, #5, #8, #11, #12). The divine is a different *material*, not just a different character;
  - F2 uses white line-art over painted landscapes, with Jesus as a translucent outline with a warm robe and halo.
- **Animation:**
  - AI image-to-video on most F1 shots: blinking, breathing, a hand sliding, tears running down, a slow head turn. One generated clip per shot, 1.5–8 s;
  - F2 and F4 are close to stills: text and bubbles appear on a held painting, with a slow drift or pan (#10 is one 39.6 s shot; #12 is one 41.7 s pan across a long page).
- **Camera and shot order:**
  - the opening shot is a **wide or medium establishing shot held 3.3–8 s** in the top 3 (first cut at 3.9 / 8.0 / 3.3 s); compare @christthroughai's 1.8 s;
  - then a **close-up of hands or an object** (an "insert") every 1–2 shots: a phone lock screen, a hand on the chest, palms, a scarred hand, a photo held in gauntlets, a rosary;
  - extreme close-ups of the eyes for the emotional peak, often with a single tear (#2 ends on a tear from 11.8 s to the end, 3.7 s);
  - the cross is shown **from behind the person**, over the shoulder (#2, #11). The viewer stands where the person stands;
  - the end returns to the opening setting (#1, #3, #6).
- **Cut rate:**
  - F1: 11.6–40.9 shots/min, median 17.8 (one shot every ~3.4 s); top 3 mean ≈ 12 (about 5 s per shot);
  - F2/F4: 1.4–8 shots/min;
  - the fastest reel (#11, 40.9 shots/min) is one of the weakest. **Slower than @christthroughai (median 23).**
- **Transitions:**
  - mostly hard cuts. F1 shots often sit on a **white "paper card" with a soft drop shadow** that jiggles slightly at the cut, a printed-card flip-book feel (#5, #11);
  - F2 uses dissolves inside the torn-paper frame;
  - a bright, high-key shot for Jesus's entrance (#4, 9.9 s), the only big jump in exposure.
- **Captions:**
  - F1a: the **whole line on one card**, white bold geometric sans (Montserrat-like), **all lower-case, no punctuation**, dark soft shadow and no box, 2 lines, about 2.6% of frame height per line, centred at **≈ 55–61% of the height**, higher than @christthroughai's 70–75%;
  - wordless, song and F2 reels have no burned captions. F2 uses serif speech bubbles placed beside the speaker;
  - the F2 hook line is also **hand-lettered huge across the sky** for the first 3 s (#3).
- **Verse and end cards:**
  - #5: a centred serif quote (Garamond-like) with typographic quote marks and "— Matthew 11:28, KJV" in small caps-like serif, under a small gold brand mark, over the blurred final landscape, about 2.5 s, then an App Store card for about 3.5 s;
  - #11: a black box with white bold sans and the reference in a smaller box, about 1.5 s;
  - #3: the verse on screen for 17 s as Jesus's quote card with a handwritten reference.
- **Format:** 9 of 12 are 720×1280. The landscape song montage still reached 321K; the 4:5 page reached 10K. There is no clear aspect effect in this sample.

## 6. Voice and music

- **Confession voice (F1a):**
  - one male voice in both reels (F0 ≈ 97–131 Hz), soft and close-mic, conversational, slightly tired;
  - lines at 3–4.5 wps; "Lord, forgive me" drops to 1.8 wps and rises in pitch (148 Hz), the one place where the voice *breaks*;
  - likely TTS or a single voice actor reused (consistent timbre, no breaths).
- **Two-hander voices (F2/F4):**
  - the person is a female voice (190–290 Hz), pitch rising on the questions ("Doesn't it make you tired?" 262 Hz);
  - Jesus is a calm male voice, 112–140 Hz, the same in #3, #10 and #12, slower on the scripture line (3.0 wps "Weeping may stay…" vs 4.5–5.2 elsewhere);
  - the last line is the lowest of the reel (#3: "I never planned to leave." is the lowest pitch reading of the reel; the fall closes it).
- **Music:**
  - soft piano, strings or ambient, from 0 s to the end; never a drop-out;
  - on wordless reels the music is the whole soundtrack, mastered to −14 LUFS, swelling at the reveal (#5 rises from about −20 to −14 dB RMS at 13 s, on the old-photo and tears beat);
  - with voice, the music sits about 10 LU under it.
- **Trending audio:** #4 rides a popular love-song lyric; the meme reels use meme audio. These are the account's only non-original sounds.
- **SFX:** almost none. No hits or whooshes on the hooks.

## 7. Post captions and hashtags

- **Length:** 60–200 words, much longer than the video's words.
- **Voice:** the founder in the first person, **lower-case and with ".." ellipses** on the newer posts ("maybe it's been a while since you last prayed.."). It reads as a DM, not a sermon.
- **Structure:**
  1. a line that restates the reel's story as a confession ("The job I begged God for became the reason I stopped making time for Him.");
  2. 2–4 short lines of comfort ("He's not tired of you.. you don't have to fix everything before coming back..🤍");
  3. sometimes a verse in full (Matt 11:28 KJV, Mal 3:10 NIV);
  4. a **send CTA**: "If someone you love feels far from Him right now, send them this.." (#4, #5, #12);
  5. the app plug with a keyword: "comment ANCHOR and I'll send you the link. 🤍";
  6. **3–11 hashtags**, varied (`#faith #jesus #christian #hope #grace`, sometimes `#ChristianAnimation`, `#ChristianReels`).
- **The CTA does not raise comments.** Comments are 0.02–0.06% of plays on reels with a keyword CTA, and 0.04% on the CTA-free #3. Pass 1's 0.04–0.19% with no CTA is higher.
- **🤍** is the signature emoji (christthroughai uses ✝️❤️).

---

## 8. Top quarter vs bottom quarter

Top: #1–#3. Bottom: #10–#12. (#9, a re-upload, is left out of both.)

| Measure | Top 3 | Bottom 3 |
|---|---|---|
| Plays (mean) | 684K | 13K |
| Duration (mean) | 25.4 s (15–36) | 30.0 s (9–42) |
| A voice at 0.0 s | **2/3** (and the third has no words at all) | 0/3 live; 1/3 past-tense narrator; 1/3 voice starts at 18.5 s |
| Words the viewer must **read** | 0–63 (captions of heard lines only) | ~70–120 (bubbles, page text), or 0 |
| Hook | a specific sin / despair said to Jesus / a pure image | despair *read* in a bubble / wordless 8.8 s / "I asked God…" (past) |
| Background | lit, painted, full-bleed or framed on black | 2/3 on cream or white paper |
| Shots/min | 6.6–17.2 (mean ≈ 12); first shot held 3.3–8 s | 1.4 / 40.9 / 1.4: either frozen or frantic |
| Ends on | a question, a tear, or a bookend | an app card (#12), a verse box (#11), a bubble (#10) |
| Verse card | 1/3 (as a quote card) | 2/3 |
| Like % (mean) | 10.9 | 10.1 |
| Keyword CTA in caption | 2/3 | 2/3 |

Reading:
- **Reach follows a live voice or a pure image, with lit, cinematic scenes.** Reels that make the viewer read long text, or that look like a page or a flat meme, stay at 10–40K, whatever their message.
- **The tempo is calm, not frantic.** The top reels hold the first shot 3–8 s and cut every 3.5–7 s. The 8.8 s reel at 41 shots/min is near the bottom.
- **The like rate is not the reach signal here.** The 1.21M reel has the lowest like rate (4.9%), and its comments argue about the topic ("Don't commit sexual immorality"). Charged subject matter travels through sends and arguments.
- **The re-upload got 6% of the original's plays** (19K vs 321K, the next day). Re-posting the same cut is wasted.
- **Verse and app cards don't save a weak reel.** 2 of the 3 bottom reels end on one.

---

## 9. What Biblyn should adopt

These rules map to our pipeline: 2D SVG puppets cut into raster parts with mouth sync, HyperFrames render, Gemini TTS / ElevenLabs, burned captions, 9:16, KJV only in Bible characters' mouths. They are numbered A1… for this account. Where they touch pass 1's C-rules or the playbook's E-rules, that is stated.

1. **A1. A "Confession" cut: a Bible character's first-person KJV prayer as the whole spine.** Scripture has the exact genre: David after Bathsheba ("For I acknowledge my transgressions: and my sin is ever before me", Ps 51:3), the prodigal ("Father, I have sinned against heaven, and in thy sight", Luke 15:21), Jonah from the fish (Jonah 2), Elijah under the juniper ("It is enough; now, O LORD, take away my life", 1 Kings 19:4).
   - One voice, 5–8 lines. The narrator, if there is one, sets the scene in ≤ 1 line (E4/E8).
   - Choose **the specific, uncomfortable failure** (adultery, denial, running away), not general weariness: 1.21M vs 55K here.
   - Don't answer it on screen. End on the character's last line and a held image; the comfort goes in the caption.
   - **Test:** 1 speaking character ≥ 85% of voiced time; last spoken line is the character's.
2. **A2. The shortest, slowest line is the prayer at the midpoint.** A 2–4 word plea ("Have mercy upon me, O God", Ps 51:1 opening) at 45–55% of the runtime, at about half the normal pace, over a close-up of hands or closed eyes. In Gemini, prompt that line alone with "quiet, breaking, almost whispered".
   - **Test:** the line with the lowest wps sits in 0.45–0.55 of the runtime.
3. **A3. A wordless cut, about 15 s, for one image-led moment.** Music only, no captions, 3–5 shots, one reveal, ending on a tear or a hand. Best Bible fits:
   - Peter after the rooster: "And the Lord turned, and looked upon Peter… And Peter went out, and wept bitterly" (Luke 22:61–62);
   - the father running to the prodigal (Luke 15:20);
   - the woman touching the hem (Mark 5:27).
   The reference and the KJV go **only on a final card** (A9) and in the post caption.
   - **Test:** 0 voiced words; 12–18 s; ≤ 6 shots; the last shot is a close-up.
4. **A4. Say the hook, don't make them read it.** If the hook is a line, it is heard at 0.0 s, with the caption card on top. Never open on text-only bubbles with the voice arriving later (321K vs 18K). This reinforces E1 and C1.
   - **Test:** `lines.json[0].s ≤ 0.1` unless the cut is the wordless variant (A3).
5. **A5. Lament to God by name is a C1-grade hook.** With KJV words: "How long wilt thou forget me, O LORD? for ever?" (Ps 13:1); "My God, my God, why hast thou forsaken me?" (Ps 22:1); "Master, carest thou not that we perish?" (Mark 4:38). The answer pairs with it: Ps 30:5 "weeping may endure for a night, but joy cometh in the morning".
6. **A6. Lit worlds, not flat paper.** Put puppets in painted backgrounds with **a visible light source** (a lamp, a fire, a low sun, moonlight on water) and a warm/cool contrast. No flat white or cream backgrounds for story scenes; keep those for cards. Every reel above the median here had one; every reel on flat paper sat below it.
   - **Test:** `qa_keyframes` per shot: background luminance standard deviation above a set floor, and no frame with > 60% near-white pixels outside cards.
7. **A7. God's presence is a different material.** Jesus, angels and the glory of the LORD get a **cool blue-white glow layer and soft bloom**, slightly translucent at the edges, against warm human puppets. In HyperFrames, a CSS glow/blur pass on the divine puppet's layer, not a new design.
   - **Test:** the divine layer carries the glow class in every shot it appears.
8. **A8. Hold the opening wide shot 3–5 s, then cut every 3–6 s.** For confession and wordless cuts, aim for **10–18 shots/min**, with the first cut at 3–5 s. This sits under C9 (20–25 for dialogue two-handers). Choose by format: two-hander → C9; monologue/wordless → A8. It revises E16's "close-up first" for these formats only.
   - **Test:** first cut 3.0–5.0 s; shots/min 10–18.
9. **A9. Insert close-ups of hands and objects.** At least one insert every ~8 s: hands gripping a robe, a coin, a water jar, a torn garment, a fishing net, a nail-scarred palm. Our puppets need **hand-prop close-up layers** (a two-hand rig at large scale) in the asset kit.
   - **Test:** ≥ 1 shot in 3 is a hand or prop close-up.
10. **A10. The cross over the shoulder.** When the cross, the tomb or Jesus is revealed, frame it **from behind the character**, who is in the foreground and faces away from us. The viewer takes that place. Use for the reveal shot of the A3 cut.
11. **A11. Caption style variant.** Whole-line card (C10), white bold geometric sans, **all lower-case, no end punctuation**, soft shadow, 2 lines max. A/B the y position: ≈ 60% (this account) vs our y 1340–1470 band (≈ 72%, pass 1). KJV verse cards keep the exact capitalisation and punctuation (E22).
12. **A12. A serif quote verse card.** For the end card (C11): the verse in a classic serif with curly quotes, "— Book c:v, KJV" below, a small Biblyn mark above, over the blurred last background, 2.5–3 s. Optionally 3 s of a Biblyn end card after it (handle + "Follow for more Bible stories"), never a product pitch.
13. **A13. Bookend ending.** The last shot returns to the first shot's setting (E28's loop, measured here in 3 of the top 6).
14. **A14. Mix: voice ≈ 10 LU over a continuous bed; wordless cuts carry music at full level.** Master −14 LUFS. This agrees with C12. On an A3 cut, the music must have its swell on the reveal shot: fit the track so a crescendo lands at the cut.
15. **A15. Post caption, the Biblyn version.**
    - First line: the story's confession in plain words ("David knew it was wrong. He did it anyway.").
    - Then 2–3 short comfort lines, the KJV verse in full, and a **send CTA**: "Send this to someone who thinks they've gone too far."
    - Then 4–5 hashtags.
    - No keyword-comment CTA: here it did not lift comments (0.02–0.06% vs 0.04–0.19% on CTA-free @christthroughai).
    - This feeds the E26 A/B: the send line is variant B.
16. **A16. Never re-upload the same cut.** A next-day re-post got 6% of the original. If a reel underperforms, change the hook line or the format (A1/A3/C-two-hander) and post it as new work after ≥ 2 weeks.
17. **A17. Rotate 2–3 formats under one look.** This account rotates formats under one mascot; only the cinematic ones work. For Biblyn: the C-two-hander (pass 1), the A1 confession and the A3 wordless cut, all in the same lit-puppet look (A6/A7). That gives variety without leaving the brand.

## 10. What NOT to copy

- **Their mascot** (the round gradient emoji-like head), their glowing Jesus design, their F2 line-art figures, their torn-paper frame or their knight-in-armour, muddy-hands and lock-screen concepts. Biblyn keeps its own puppets and look; use the *techniques* (glow material, inserts, over-shoulder reveal), not the drawings.
- **Their exact lines or song uses** ("She knew I was a Christian", "I never planned to leave", "speed-run grace", the "never looking for her" lyric). Our words come from the KJV and our own narrator lines.
- **Invented modern speech in Jesus's mouth** ("I've got it. Rest now.", NIV-style paraphrases presented as his words). E4 stands: Bible characters speak KJV only.
- **Modern translations on verse cards** (they mix NIV and KJV). Ours are exact KJV, checked with `tools/verse.py`.
- **Suggestive staging.** The 1.21M reel shows a couple in underwear in bed. For a David/Bathsheba-type confession, imply it (a rooftop, a closed door, a lamp going out), never show it.
- **Product placement and DM-bait CTAs** (in-story app notifications, "comment KEYWORD", App Store end cards). They don't lift engagement here and would cheapen a Bible-story brand.
- **Trending love songs re-read as worship**, or meme audio. Licensing is uncertain and the meaning is off-brand; we use our own score.
- **Their voices**, cloned or imitated.
