# Account study: @askjesus.app (pass 3 of 3)

Studied 2026-12-18. This covers the whole recent account, not one sample. Pass 1 was @christthroughai (`account_christthroughai.md`); @anchornsoul is studied in parallel.
**This file is about techniques only.** Biblyn never reuses this account's character designs, art, names, mascot or exact lines (see "What NOT to copy").

## Method and limits

- **List of reels:** Proxy `get_creator_videos` (Instagram), `popular` and then `latest`. **Both returned the same 12 reels** (posted Nov 19 – Dec 18 2026), so 12 is the whole recent account; the 25–30 target could not be reached. Median 10.5K plays. 4 Proxy credits used.
- **10 of 12 reels were analysed locally:**
  - Downloaded with yt-dlp, single reel URLs only, 4 s between reels and 20–240 s back-off on 429s. Instagram returned many 429s.
  - Transcripts: faster-whisper `small`, word timestamps (pass-1 scripts `ig_scripts/analyze.py` and `voice.py`, with the numpy PCM workaround).
  - Cuts: ffmpeg scene detection, threshold 0.3. Loudness: `ebur128`, momentary loudness split into voiced and unvoiced windows. Pitch: per-line autocorrelation F0, which also sorted lines by speaker.
  - A 12-frame contact sheet per reel, plus a 1 fps sheet of one reel and full-size crops of captions and the end card. I looked at all of them.
- **Not analysed** (429 on every retry over ~40 min): `Dg-MXluRzyw` (44K, "I blocked him yesterday and unblocked him today") and `Dg5C_TQBNm7` (7.7K, "I've been praying, but I'm still depressed"). Only their post captions are known.
- **The videos were deleted after analysis. No kie.ai credits were spent.**
- **Caveats:**
  - `DhF7KDNh6kS` (0 days) and `DhDWNk7M0oC` (1 day) have immature play counts. Plays per day: 18.9K and 2.3K.
  - The two oldest story reels (Dec 7–8) were posted when the account was probably smaller, so their low plays are partly due to that.
  - Speaker split comes from pitch (Jesus < 165 Hz). A few of Jesus's higher-pitched questions were counted as the person's, so Jesus's word share is a slight undercount.
  - "Voice character" comes from pitch, timing and transcripts, not from listening.

---

## 1. Per-reel table (sorted by plays)

Abbreviations as in pass 1: **fv** = first voice; **wps** = words ÷ (first word → last word); **shots/min** = (cuts + 1) per minute; **J%** = Jesus's share of spoken words.

| # | Reel | Plays | Like % | Dur s | Hook line (verbatim, spoken at fv) | Format | fv s | Words | wps | Shots/min | J% | Verse (spoken last) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [DgxUm4QNBTw](https://www.instagram.com/reel/DgxUm4QNBTw/) | **333,628** | 11.7 | 69.5 | "Jesus, why should I wait until marriage when everyone around me is having sex?" | A. Socratic Q&A, campfire at night | 0.0 | 151 | 2.31 | 12.1 | 65 | 1 Thess 4:3 |
| 2 | [Dg2ea-LieHp](https://www.instagram.com/reel/Dg2ea-LieHp/) | 55,503 | **18.7** | 59.8 | "Jesus, I genuinely hate the way I look." | A, rainy porch | 0.0 | 150 | 2.51 | 11.0 | 63 | 1 Sam 16:7 |
| 3 | Dg-MXluRzyw | 44,057 | 11.3 | — | "Jesus, I blocked him yesterday and unblocked him today. I can't seem to move on." (caption) | (not downloaded) | — | — | — | — | — | — |
| 4 | [DhAxZQfwt9I](https://www.instagram.com/reel/DhAxZQfwt9I/) | 24,683 | 11.7 | 63.0 | "Jesus, nobody at church wants to answer this honestly. Is masturbation a sin?" | A, ship cabin at night | 0.0 | 148 | 2.51 | 13.3 | 58 | 1 Cor 6:12 |
| 5 | [DhF7KDNh6kS](https://www.instagram.com/reel/DhF7KDNh6kS/) | 18,933 (0 days) | 11.2 | 62.4 | "Jesus, I'm dating someone who doesn't believe in You, but he's actually a really good person." | A, lavender hill at dusk | 0.0 | 143 | 2.46 | 13.5 | 62 | 2 Cor 6:14 |
| 6 | [Dgz5gkCTo9J](https://www.instagram.com/reel/Dgz5gkCTo9J/) | 13,334 | 14.4 | 62.2 | "Jesus, I don't think I believe in God anymore." | A, attic at sunset (boy, not the girl) | 0.0 | 137 | 2.35 | 11.6 | 57 | Jer 29:13 |
| 7 | Dg5C_TQBNm7 | 7,659 | 11.7 | — | "Jesus, I've been praying, but I'm still depressed. What am I doing wrong?" (caption) | (not downloaded) | — | — | — | — | — | — |
| 8 | [Dguv4FOBqWX](https://www.instagram.com/reel/Dguv4FOBqWX/) | 3,705 | 10.0 | 66.1 | "Jesus, I think I'm addicted to pornography." | A, rocky hillside at dawn | 0.0 | 151 | 2.44 | 15.4 | 65 | Prov 28:13 |
| 9 | [DgpmO2ih503](https://www.instagram.com/reel/DgpmO2ih503/) | 3,055 | 12.0 | **103.4** | "Jesus. I told one friend my secret. By lunch, everyone knew." | B. Jesus retells His own Gospel scene (Last Supper / Judas), dock at night | 0.7 | 221 | 2.29 | 12.2 | 70 | Ps 55:22 (paraphrased in) |
| 10 | [DgsK_p0OaOm](https://www.instagram.com/reel/DgsK_p0OaOm/) | 2,535 | 10.1 | 45.9 | "Jesus. Nobody ever texts me first." | B. Jesus retells the woman at the well, desert | 0.0 | 95 | 2.27 | 18.3 | 75 | Ps 68:6 (paraphrased in) |
| 11 | [DhDWNk7M0oC](https://www.instagram.com/reel/DhDWNk7M0oC/) | 2,333 (1 day) | 12.1 | 63.8 | "Jesus, why do innocent people suffer?" | A, forest path | 0.0 | 141 | 2.36 | 16.0 | 57 | John 11:35 |
| 12 | [Df6o4OMBMZ1](https://www.instagram.com/reel/Df6o4OMBMZ1/) | 845 | **0.36** | 41.1 | "Meet the all-new Ask Jesus." | C. App ad: phone UI mock-ups, VO only | 0.0 | 83 | 2.12 | 14.6 | — | none |

**Constants across all 9 story reels**
- **Opening:** first voice at 0.0 s (8/9; one at 0.7 s). The first word is always **"Jesus,"** said by the young person.
- **Loudness:** integrated −14.0 to −14.2 LUFS on every reel, including the app ad.
- **Music:** a soft bed (piano/pad) under the whole reel. The only silence (silencedetect −35 dB) is the final ~1 s.
- **Mix:** voice momentary median ≈ −14.5 LUFS, music-only windows ≈ −24 to −30, so **the voice sits about 10–13 LU over the music** (median 11.6).
- **Delivery:** 720×1280. The voice fills 92–99% of the runtime, so there are **no wordless stretches**. The longest gap between words is 0.8–1.2 s.
- **Ending:** the last spoken line is the verse, read by Jesus. A "Find the answer on AskJesus" end card follows over a wide two-shot for about 4 s (9/9).

---

## 2. Format / series catalogue

The account has **one series format**: "Jesus, [my problem]". The same young person (a girl in a pink coat, named "Maya" once; one reel uses a boy in a hoodie) stands with Jesus in a cosy 3D set and asks Him about a modern, often taboo struggle. **There is no narrator in any reel.**

| Format | Reels | How it runs | Results |
|---|---|---|---|
| **A. Socratic Q&A counsel** (Dec 9 onward) | #1, 2, 4, 5, 6, 8, 11 (+ #3, #7 by caption) | Hook question or confession → Jesus asks a probing question back (at 4–7 s) → the person explains → Jesus reframes → **1–2 pushbacks** ("But what if…?", "So I shouldn't…?") → Jesus gives a firm, practical answer → Jesus **quotes the verse** as the last line | Median 18.9K; it holds **all of the top 5** |
| **B. Jesus retells His own Gospel scene** (Dec 7–8, the first two story reels) | #9, #10 | Hook → Jesus asks "What did you tell yourself…?" → **Jesus tells, in the first person, a moment from His life** ("I once sat at a well at noon…", "On my last night, I ate supper with my twelve closest friends…"). Cutaways to an empty Bible-land landscape with a small "JOHN 4" / "JOHN 13" label → applies it → gives one concrete action ("Tell one safe person… Out loud, not in a text.") → the person agrees ("Okay. My mum. Tonight.") | 2.5–3.1K, then the account dropped this format |
| **C. App advert** | #12 | Flat phone UI mock-ups, kinetic headline words, calm male VO listing features, App Store end card | **845 plays, 0.36% likes**: the account's worst by 3× |

Sets change every reel and set the mood: campfire at night (purity), rainy grey porch (self-image), ship cabin at night (shame), lavender hill at dusk (dating), attic at sunset (doubt), rocky dawn hillside (addiction), forest path (suffering), dock at night with fireflies (betrayal), desert (loneliness). No set or prop is a metaphor in the christthroughai sense. The set is only atmosphere.

**Recurring rewatch device:** every post since Dec 7 asks **"Did you spot the golden Puff? 🐰"**. A small gold bunny figurine is hidden in each set (I confirmed one, out of focus in the foreground of `DhF7KDNh6kS` at 0.5 s). This is a seek-and-find reason to rewatch and comment.

---

## 3. Hook library

First spoken line verbatim (the post caption opens with the same words), with plays:

| Plays | Line | Type |
|---|---|---|
| 334K | "Jesus, why should I wait until marriage when everyone around me is having sex?" | **challenge to a rule + social pressure** ("why should I… when everyone…") |
| 55K | "Jesus, I genuinely hate the way I look." | self-hate confession (likes 18.7%) |
| 44K | "Jesus, I blocked him yesterday and unblocked him today. I can't seem to move on." | specific relationship behaviour |
| 25K | "Jesus, nobody at church wants to answer this honestly. Is masturbation a sin?" | **forbidden question + "church won't tell you"** |
| 19K* | "Jesus, I'm dating someone who doesn't believe in You. But he's actually a really good person." | dilemma, "but" defence |
| 13K | "Jesus, I don't think I believe in God anymore." | doubt confession |
| 7.7K | "Jesus, I've been praying, but I'm still depressed. What am I doing wrong?" | complaint about prayer |
| 3.7K | "Jesus, I think I'm addicted to pornography." | shame confession (no "everyone" or "church" frame) |
| 3.1K | "Jesus. I told one friend my secret. By lunch, everyone knew." | micro-story |
| 2.5K | "Jesus. Nobody ever texts me first." | loneliness statement |
| 2.3K* | "Jesus, why do innocent people suffer? If God is good, why doesn't He stop it?" | theodicy (abstract, not personal) |
| 845 | "Meet the all-new Ask Jesus." | product |

Second beat: Jesus answers the hook with a **question** in 9/9 story reels: at 3.5–7 s in all 7 format-A reels, and at 8–14 s in the two B reels, which have longer hooks. These are the account's real formula:
- "What makes you believe you must follow what everyone else is doing?" (#1)
- "What makes you look at yourself that way?" (#2)
- "What have you heard about it?" (#4)
- "What makes you want this relationship?" (#5)
- "What has brought you to that point?" (#6)
- "What usually happens before you return to it?" (#8)
- "What did you tell yourself on the walk home?" (#9)
- "What do you tell yourself when the screen stays dark?" (#10)
- "What made you think about this?" (#11)

Pushback lines from the person (the middle engine, 1–2 per reel):
- "But what if I genuinely love someone?" / "What if I've already made mistakes?" (#1)
- "But I'm not making this up." / "So I shouldn't care about my appearance?" (#2)
- "So the real question is whether I'm being controlled by it?" (#4)
- "So is it okay to date him?" / "But what if I bring him to church and he eventually believes?" (#5)
- "But what if I don't find all the answers?" (#6)
- "But what if I fail again?" (#8)
- "So what? I just trust everyone again? Like nothing happened?" (#9)
- "But that still doesn't explain why that child has to suffer." (#11)

**Hook finding.**
- Every reel starts the same way, so the topic and its framing drive reach.
- The 2 hooks that **push against a rule or authority** ("why should I… when everyone", "nobody at church wants to answer") average **179K**.
- The 3 bare shame or loneliness statements ("I think I'm addicted", "nobody texts me first", "I told one friend my secret") average **3.1K**. That is **58×**.
- Sex, body image and an ex fill the top 3 places. Abstract theology (suffering) and the app ad are at the bottom.

---

## 4. Story structure (measured)

Format A is the same every time: **12–18 lines, 5–9 speaker turns, 137–151 words, 60–70 s.**

| Beat | Measured timing | What happens |
|---|---|---|
| HOOK | 0.0–4 s | The person, 1–2 lines starting "Jesus,". Often the question is split in two ("…honestly." / "Is masturbation a sin?") |
| PROBE | 3.5–7 s (A); 8–14 s (B) | Jesus answers with a "What makes you…?" question. This is the first cut (median first cut 3.8 s) |
| CONTEXT | 7–17 s | The person gives specifics ("Instagram. Other girls look perfect.", "I saw a little child in the hospital.") |
| REFRAME | 15–30 s | Jesus states the principle. Lines run 9–15 words (median), much longer than christthroughai's ≤ 8 |
| PUSHBACK ×1–2 | ~23 s and ~40–50 s | "But what if…?" Each one restarts the tension |
| FIRM ANSWER | 40–55 s | Imperatives: "Don't make peace with sin.", "Examine what you believe.", "Then learn to love them with patience, honor, and self-control." |
| VERSE | last 5–8 s of speech | Jesus speaks the verse (NKJV wording) in yellow captions. A small yellow reference label appears top-centre ("1 CORINTHIANS 6:12") |
| END CARD | final ~4 s | "Find the answer on AskJesus" over the held wide two-shot. Older reels: a 2 s black card with the app logo and App Store badge |

**Rhythm**
- Inside a line: 2.5–3.2 words/s (median 2.9). This is **calm and slower than christthroughai** (3.5–5).
- Gaps between lines: median 0.64–0.82 s, max ≈ 1 s.
- Overall rate: 2.3–2.5 words/s. Because nobody pauses for action, it feels like a counselling session, not a story.

---

## 5. Visual style, animation and camera

- **Art:**
  - Stylised 3D toy figures, like peg dolls or vinyl collectibles: a big round head, a cylinder body, stubby mitten hands and no visible legs on Jesus's robe.
  - Faces are flat: dot eyes with a white highlight, pink blush ovals, a tiny mouth.
  - Tears are stylised streams.
  - Sets are low-poly and soft-lit, with warm practical lights (fire, lantern, window), floating dust or fireflies, and rain or fog.
  - Rendered like a Blender/Unity scene, not AI video: geometry and lighting stay stable between shots.
- **Animation:**
  - Minimal. Mouth-shape swaps (o / smile / frown), blinks, brow changes, small head tilts, hands clasped at the chest.
  - Characters basically **stand still**. No walking, hugs or action beats were seen.
- **Camera:**
  - **Shot/reverse-shot medium close-ups with a blurred over-the-shoulder foreground figure** (shallow depth of field) make up nearly every shot.
  - Low angle on Jesus (the child's eye-line), close-ups on the person.
  - One wide two-shot around 10 s establishes the set. The ending holds a wide two-shot.
  - Slow drift or push-in (judged from the sheets). Hard cuts only.
  - Cut rate **11–18 shots/min (median 13.3)**, half of christthroughai's. **Cuts mostly land on line changes**: in format A, 54 of 92 cuts (59%) fall within 0.3 s of a new Whisper line (#1: 10/13; #2: 9/10). The rest are reaction or angle cuts inside long Jesus lines.
  - The B-format reels add 2–3 **cutaway landscape shots** (an empty Bible-land setting with the chapter label) while Jesus tells His story.
- **Captions:**
  - **Phrase chunks of 2–4 words** (e.g. "until marriage when", "dignity and purpose."), one line, bold rounded sans with a soft dark shadow and no box.
  - **Colour shows the speaker: white = the person, yellow = Jesus's counsel and the verse.** (In B-format reels Jesus's storytelling lines are white and his counsel lines are yellow.)
  - Centred at **~70% of the frame height** (y ≈ 1340 at 1920), small (~3.5% of the frame height).
  - Chunks cross-fade quickly, and two chunks overlapping can be seen in single frames.
- **On-screen text:**
  - A **small yellow all-caps scripture reference top-centre (y ≈ 7%)** while a passage is quoted or retold.
  - The end card "Find the answer on AskJesus" (grey-white, ~y 18%).
  - Nothing else: no titles, no labels on props.

## 6. Voice and music

- **Jesus:**
  - One deep, warm adult male voice in every reel, F0 ≈ 86–125 Hz.
  - Measured and gentle, about 2.5–3 words/s. Rises to 150–200 Hz on the opening question ("What makes you…?") to sound curious.
  - Likely ElevenLabs-type TTS: clean, no breaths, the same timbre every time.
  - He addresses the person by name once ("Maya, …") and uses "I/Me" for His own Gospel life in the B format.
- **The person:**
  - A young, almost child-like female voice, F0 ≈ 220–330 Hz. It is used even for the boy (#6), so the voice belongs to the series, not to the character.
  - Pitch climbs on pushbacks ("But what if I fail again?" 333 Hz). Hurt or tearful, never shouting.
- **The app ad:** a calm male VO (~95 Hz) that sounds like Jesus's voice. It flopped.
- **Music:**
  - A soft piano/pad bed from 0 s to the end. Never silent until the final second. No swells for beats, because there are no wordless beats.
  - Voice ~11.6 LU over the music. Master −14 LUFS.
- **SFX:** none heard or seen in the waveforms (no knocks, rain hits or whooshes) beyond ambient set sound.

## 7. Post caption, CTA and app promotion

The template has been identical on every story reel since Dec 7:

```
<hook line verbatim> 💔            (or 💛 🕯️ 🌧️)
Share this with someone who <specific situation>.

"<verse, NKJV>" <Reference>

<Personal question>? Tell Him in the comments.
Did you spot the golden Puff? 🐰

✦ AskJesus: Bible Chat
Download on the App Store
Link in bio

#jesus #faith #christiananimation #<topic> #AskJesus
```

- **Share CTA:** it names **a very specific person** ("someone who scrolls past a hundred perfect faces and then looks in the mirror", "someone who keeps going back to someone who hurt them").
- **Comment CTA:** "Tell Him in the comments." This barely works: comments run 0.01–0.05% of plays (162 on 334K). It is weaker than christthroughai's, which had no CTA.
- **App promotion appears three times:** the on-video end card (9/9), the app block in the caption, and the link in bio. **The only dedicated app ad got 845 plays and 3 likes.** Promotion rides on the story reels. It is never the content.
- **Translation:** the verses are **NKJV** (e.g. "He who covers his sins will not prosper", "Do not be unequally yoked together with unbelievers"). That is close to KJV, so Biblyn can use the same kind of verse payoff in exact KJV.

---

## 8. Top quarter vs bottom quarter

Top: #1–#3 (333K, 56K, 44K). Bottom: the 3 lowest non-ad reels with mature counts: #8, #9, #10 (3.7K, 3.1K, 2.5K). The app ad (#12) is excluded; #11 is 1 day old.

| Measure | Top 3 | Bottom 3 |
|---|---|---|
| Plays (mean) | 144K | 3.1K |
| Topic | sex, body image, an ex: **romance/body** | porn shame, a betrayed secret, loneliness |
| Hook frame | rule challenge + "everyone" (#1); hate-myself (#2); a specific repeated behaviour (#3) | bare confession or statement, 2/3 opening "Jesus." as a separate sentence |
| Format | 2/2 measured are A (Socratic Q&A) | 1 A, 2 B (Jesus retells His Gospel scene) |
| Runtime | 60–69 s | 46–103 s |
| Words / J% | 150 / 64% | 156 / 70% |
| Shots/min | 11.6 | 15.3 |
| Wordless stretch | none | none |
| Like % | 13.9 | 10.7 |
| Ending | the verse spoken + end card | the same (#9, #10 end on Jesus's own line and a black app card) |

Reading:
- Production is the same across all reels, so **the topic and the framing of the question are almost the only variables, and they explain a 58× spread.**
  - Romance, sex and body image travel.
  - Shame confessions without a "but everyone / but church" frame don't.
- More cuts did not help (the bottom cut faster). Neither did more Jesus talk.
- The format where Jesus retells a Gospel scene (closest to Biblyn's subject) was **only tried in the first two story reels**, which got low counts. The account then dropped it. Because the account was smaller then, this is **weak evidence against** the format, not proof.
- **The ceiling of this whole account is low next to christthroughai** (median 10.5K vs 226K). That matches pass 1's finding that static talking two-handers are christthroughai's own bottom tier. askjesus is entirely that tier, stretched to 60 s.

---

## 9. What Biblyn should adopt

These rules fit our pipeline: 2D SVG puppets, HyperFrames, Gemini/ElevenLabs voices, burned captions, 9:16, KJV only in Bible characters' mouths. They are numbered Q1… for this account. Where a rule conflicts with pass 1's C-rules, the C-rule wins unless stated, because christthroughai's reach is 20× higher.

1. **Q1. Make the person's hook push against something.** Within the C1 conflict hook, prefer a **challenge to a rule or to "everyone"** over a bare lament. Biblical KJV examples:
   - Martha: "Lord, dost thou not care that my sister hath left me to serve alone?"
   - the elder brother: "Lo, these many years do I serve thee…"
   - Peter: "Lord, how oft shall my brother sin against me, and I forgive him?"
   - the disciples: "Why could not we cast him out?"

   **Test:** the hook line contains a "why", a "but" or a comparison to others.
2. **Q2. God's second line is a probing question.** At 3.5–7 s, Jesus (or God) answers the hook with a short question before any teaching. This was in 9/9 of this account's reels (≤ 7 s in all format-A reels) and in 6/10 of christthroughai's. The KJV supplies many:
   - "What is thy name?"
   - "Doest thou well to be angry?"
   - "Whom seekest thou?"
   - "What wilt thou that I should do unto thee?"
   - "Lovest thou me?"

   **Test:** `lines.json[1]` (or `[2]`) is a God/Jesus line ending in "?", starting ≤ 7 s.
3. **Q3. One pushback, not two.** Put a single "But…" line from the character at ~55–65% of the runtime (e.g. Peter's "Lord, why cannot I follow thee now?"). It restarts tension right before the turn. askjesus uses two and runs 60 s+; we keep one to stay in C8's 25–45 s. **Test:** exactly one character line starting "But", "Why" or "Lord, if" between 50% and 70% of the runtime.
4. **Q4. The verse is the last spoken line, in the Bible speaker's own mouth.** End on the KJV verse said by Jesus or God when the story allows it (e.g. "Come unto me…" said by Jesus), then hold the wide shot ~3–4 s. Combine with C11: the spoken verse and the reference label together, captions in the accent colour. **Test:** the last line's text is a `tools/verse.py` exact match.
5. **Q5. Captions in the speaker's colour.** Keep C10's centred line card at y 1340–1470, but **colour by speaker**: white for the human character, brand accent (warm gold) for God/Jesus and for any quoted verse. This is cheap in our caption step, since `lines.json` already has `speaker`. It is optional for phrase chunks: askjesus used 2–4-word chunks, christthroughai whole lines. Keep whole lines as the default and A/B test the chunks. **Test:** the caption ASS has one style per speaker role.
6. **Q6. A small reference label at the top while scripture is quoted.** Show a short all-caps reference ("JOHN 4") top-centre (y ≈ 7–9%, outside the IG top UI), with a fade in and out, for the time a passage is spoken. **Test:** the label is present during every KJV-quoted line.
7. **Q7. Cut on speaker change, with an over-the-shoulder foreground.** Default shot pattern for dialogue: shot/reverse-shot medium close-ups. The listener's puppet is in the near foreground, scaled up and blurred (a HyperFrames CSS `filter: blur(6–10px)` layer), the speaker in focus. Most cuts land within ±0.3 s of a new line. Keep C9's 20–25 shots/min by adding reaction or cutaway shots inside long lines. **Test:** ≥ 80% of speaker changes have a cut within 0.3 s.
8. **Q8. Cutaways in the "Jesus retells" style for flashbacks.** When a character recalls a past event (Joseph to his brothers, Paul's road to Damascus, Peter after the denial), cut to 1–2 **empty setting shots** of that place (no extra puppets needed) with the reference label, while the line plays. This gives visual variety from existing backgrounds at almost no puppet cost. **Test:** recalled-event lines have ≥ 1 cutaway shot.
9. **Q9. Mood comes from the set and the light, one setting per short.** One background per short, chosen for the emotion: fire at night for temptation or confession, rain for self-image or grief, sunset for doubt or return. Add drifting particles (dust, fireflies, rain) as a HyperFrames overlay for life when the puppets are still. This supports C6's light shift. **Test:** one background id per short, with an ambient particle layer present.
10. **Q10. A recurring hidden easter egg.** Hide one small brand object (our own design, e.g. a tiny gold lamp or dove; never a rabbit) somewhere in every short, and use the same one-line caption ask each time. It gives a reason to rewatch and a low-friction comment ("found it at 0:12"). **Test:** the easter-egg prop appears in ≥ 1 shot; the caption line is present.
11. **Q11. A share CTA that names a specific person.** Caption line 2: "Share this with someone who <specific situation>", e.g. "…who keeps serving while everyone else sits", not "…who needs this". This makes the E26 share-CTA A/B concrete. askjesus's comment CTA ("Tell Him in the comments") earned ≤ 0.05% comments, so don't rely on comment prompts. **Test:** `caption.txt` line 2 matches `^Share this with someone who .{25,}`.
12. **Q12. Promotion rides on story reels and is never its own reel.** If Biblyn promotes anything (a channel, an app, a series), put it in a ≤ 3 s end-card line and the caption footer. **Never post a feature ad as a reel:** askjesus's ad got 845 plays and 0.36% likes, against a median of 10.5K. **Test:** no short whose script lacks a story.
13. **Q13. Same voices, same topic register, every short.** Keep one stable low male voice for Jesus/God (C13) and add a **tone shift for His first probing question**: slightly brighter and curious (Gemini prompt: "gently curious, warm"). Then settle low for the answer. **Test:** QA by ear on line 2.
14. **Q14. Choose the story moment for an emotionally charged modern topic.** Topic decided reach here more than any production choice. Map Bible moments to the topics that travel: romance, purity, body image, an ex, rejection, betrayal. Examples:
    - Leah unloved ("now therefore my husband will love me");
    - Hannah taunted by Peninnah;
    - the woman at the well and her five husbands;
    - David and Bathsheba;
    - Michal despising David.

    Keep "suffering of the innocent" and other abstract theology as low priority. **Test:** the brief names the modern feeling in one line before the story is chosen.

## 10. What NOT to copy

- **Their characters and art:** the peg-doll/vinyl-toy 3D look, the girl in the pink coat with yellow buttons, the boy in the teal hoodie, their Jesus design (white robe, red over-shoulder sash, rope belt), or their low-poly sets. Biblyn keeps its own 2D puppets.
- **The "golden Puff" bunny**, the name "Puff", the name "Maya", the phrase "Find the answer on AskJesus", or the caption block "✦ AskJesus: Bible Chat". Use the *device* (a hidden recurring object, an end line) with our own object and words.
- **Their exact lines and Q&A scripts** ("What makes you…?" phrasings, "Don't make peace with sin.", "Reaching first never made anyone small", etc.). Use the *pattern* (hook → probe question → pushback → verse) with KJV words.
- **Invented modern counsel in Jesus's mouth.** askjesus has Jesus give long modern-English counselling speeches and retell the Gospels in modern words. Biblyn's rule stands: **Bible characters speak KJV only**. Any modern reframe goes to a labelled narrator or to on-screen text, never to Jesus.
- **The 60–100 s runtime with no wordless beats.** It is the account's look, and its median is 20× below christthroughai's. Stay at C8's 25–45 s with C4's wordless stretch.
- **Their voices**, cloned or imitated.

## 11. Where this account agrees or disagrees with @christthroughai

| | Agrees (now confirmed by 2 accounts) | Disagrees |
|---|---|---|
| Hook | The first voice at 0.0 s is the human character addressing Jesus by name; no narrator (0/9, 0/10) | askjesus opens with a question or confession, christthroughai with defiance. Both work best when the line *pushes against* something |
| Second beat | Jesus answers with a short question (9/9, 6/10) | — |
| Rhythm | 0.6–0.85 s gap after each line | askjesus speaks slower inside lines (2.9 vs 3.5–5 wps) and longer for Jesus (9–15 vs ≤ 8 words a line) |
| Audio | −14 LUFS, a continuous music bed, voice ~11 LU over it, 720×1280 | — |
| Ending | Scripture closes the reel | askjesus has Jesus speak the verse; christthroughai shows a silent text card |
| Runtime | — | 60–70 s vs 28–43 s; christthroughai's reach is 20× higher |
| Visual story | — | askjesus has no metaphor prop, no journey, no wordless stretch, no hug; static standing talk at 13 shots/min. It looks like christthroughai's bottom tier |
| Captions | Centred at ~70% of the height, white bold with a shadow, no box | askjesus uses 2–4-word chunks coloured by speaker; christthroughai uses whole lines in white |
| CTA | Comment prompts do nothing (≤ 0.2% either way) | askjesus uses a specific share line, a comment line, an easter egg and an app plug; christthroughai uses none |
| Topic | Romance and relationship pain travels on both (heartbreak 773K; purity 334K, ex 44K) | — |
