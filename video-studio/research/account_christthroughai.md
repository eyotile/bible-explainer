# Account study: @christthroughai (pass 1 of 3)

Studied 2026-12-18. This is the whole recent account, not one sample. The next passes will cover @anchornsoul and @askjesus.app.
**This file is about techniques only.** Biblyn never reuses this account's character designs, art, names or exact lines (see "What NOT to copy").

## Method and limits

- **List of reels:** Proxy `get_creator_videos` (Instagram, popular sort). It returned the account's 12 latest reels, posted Nov 1 – Dec 17 2026, with a median of 226K plays. That call used 2 credits and left 0 for the day.
- **10 of 12 reels were analysed locally:**
  - Each was downloaded with yt-dlp, single reel URLs only, with 3–60 s back-off. Instagram returned many 429s.
  - Transcripts: faster-whisper `small`, with word timestamps.
  - Cuts: ffmpeg scene detection, threshold 0.3.
  - Loudness: ffmpeg `ebur128`, with momentary loudness split into voiced and unvoiced windows.
  - Pitch: per-line autocorrelation F0.
  - A 12-frame contact sheet per reel, which I looked at.
- **Not analysed** (429 on every retry): `DgC-EqaN3HP` (436K, "you can't force people to choose you") and `DfR94Y8usGH` (273K, "if we ask Jesus for flowers, be ready for the rain"). Only their post captions are known.
- **The videos were deleted after analysis. No kie.ai credits were spent.**
- **Caveats:**
  - `DhDPbpdN-Z4` was 1 day old when measured, so its play count is immature. It earns 24K plays a day, which is mid-pack.
  - Cut counts can include an extra hit when a lighting flash triggers scene detection. Counts were checked against the contact sheets.
  - "Voice character" comes from pitch, timing and transcripts, not from listening.

---

## 1. Per-reel table (sorted by plays)

Abbreviations:
- **fv** = time of the first voice.
- **wps** = words ÷ the time from the first word to the last word, gaps included.
- **line wps** = the speed inside a single line.
- **shots/min** = cuts + 1, per minute.

| # | Reel | Plays | Like % | Dur s | Hook line (verbatim) | Format / metaphor | fv s | Words | wps | Shots/min | Verse card | CTA on video |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [DfxJZButRKz](https://www.instagram.com/reel/DfxJZButRKz/) | 3,745,331 | 7.05 | 31.3 | "Open this door, Jesus!" | Defiance → Jesus. Two doors (my plan vs His). Reveal: top-down shot of the garden behind His door | 0.0 | 81 | 2.59 | 24.9 | Jer 29:11 | none |
| 2 | [DgK1VmuN3ro](https://www.instagram.com/reel/DgK1VmuN3ro/) | 1,777,948 | 8.61 | 28.3 | "Sorry, Jesus. I'm busy." | Refusal, said 4 times as a montage (bed/phone, shoes, desk, church). Collapse, then hug | 0.0 | 29 | 1.16 | 21.2 | Matt 11:28 (black card) | none |
| 3 | [DffEcpvu8Iy](https://www.instagram.com/reel/DffEcpvu8Iy/) | 1,044,250 | 12.01 | 42.8 | "I'm tired of following you, Jesus." | Leaving. Signpost JESUS/WORLD. A wordless 9.6 s journey through seasons, the person gets dirty and torn. Return, then hug | 0.0 | 61 | 1.59 | 21.1 | Heb 13:5 | none |
| 4 | [DfcZpzRu9Lo](https://www.instagram.com/reel/DfcZpzRu9Lo/) | 772,707 | 10.45 | 18.3 | "I thought they loved me." | Heartbreak lament. Picnic blanket, box of couple photos | 0.0 | 34 | 2.37 | 23.0 | Ps 36:5 | none |
| 5 | DgC-EqaN3HP | 436,067 | 8.43 | — | (not downloaded) | Caption: one-sided relationships | — | — | — | — | — | — |
| 6 | DfR94Y8usGH | 273,462 | 6.53 | — | (not downloaded) | Caption: "ask for flowers, be ready for rain" | — | — | — | — | — | — |
| 7 | [DfNIPVbOjeb](https://www.instagram.com/reel/DfNIPVbOjeb/) | 179,128 | 8.95 | 24.8 | "I can't go to heaven." | Socratic Q&A. Shepherd with sheep, teen holding a lamb | 0.0 | 52 | 2.23 | 19.4 | **none** | none |
| 8 | [DgiFIqeNehw](https://www.instagram.com/reel/DgiFIqeNehw/) | 121,043 | **13.33** | 34.6 | "Leave me alone, Jesus." (after a 1 s knock) | Shame/hiding. Jesus knocks at a door, then the door opens | 1.08 | 70 | 2.38 | 22.5 | Rom 8:1 | none |
| 9 | [DgAVfust4Ko](https://www.instagram.com/reel/DgAVfust4Ko/) | 120,664 | 10.01 | 26.5 | "Where am I? I left Jesus. Now I'm lost." | Lost sheep. Dark red forest, candle, shepherd with lantern | 0.0 | 37 | 1.64 | 22.6 | Luke 15:4 | none |
| 10 | [DfPtMepN0yE](https://www.instagram.com/reel/DfPtMepN0yE/) | 57,008 | 6.55 | 16.1 | "I'm done praying." | Q&A at a campfire in the rain. Static, both seated | 0.0 | 26 | 1.93 | 26.1 | **none** | none |
| 11 | [DfkIzyMOHeU](https://www.instagram.com/reel/DfkIzyMOHeU/) | 45,969 | 5.79 | 18.5 | "I hate my past." | Q&A on a beach at night. Static, both seated | 0.0 | 28 | 2.01 | 29.3 | Rom 8:1 | none |
| 12 | [DhDPbpdN-Z4](https://www.instagram.com/reel/DhDPbpdN-Z4/) | 24,353 (1 day) | 5.80 | 27.1 | "I can't do this anymore!" | Burden. A sack labelled WORRIES; Jesus carries it | 0.0 | 38 | 1.87 | 24.4 | 1 Pet 5:7 | none |

**Constants across all 10 analysed reels**
- **Loudness:** integrated loudness is −14.0 to −14.4 LUFS on every reel.
- **Music:** there is no true silence anywhere (silencedetect at −35 dB found nothing). The music bed runs under the whole reel.
- **Mix:** voice momentary median ≈ −12.9 LUFS, music-only windows ≈ −23.8, so **the voice sits about 11 LU over the music**.
- **Format and finish:** 720×1280 delivery. No on-video CTA. Every post caption ends "✝️❤️" plus four hashtags.

---

## 2. Format / series catalogue

The account has **one format**, repeated each time:
- **"Modern person vs Jesus, two-hander."** A present-day young person (hoodie, turtleneck, office shirt) and a recurring Jesus character share one symbolic setting.
- There is **no narrator in any reel (0/10).**
- There is never a Bible-times story. The person speaks first, every time.

Sub-formats:

| Sub-format | Reels | How it runs | Results |
|---|---|---|---|
| **A. Defiance / refusal to Jesus** (the person tells Jesus no, or orders him) | #1 door, #2 busy, #3 leaving, #8 leave me alone | The hook names Jesus. A physical metaphor plus a journey or action. The person suffers the consequence. Return, then embrace | **Mean 1.67M plays; all of the top 3** |
| **B. Lament + Socratic answer** (the person states a pain; Jesus asks "Why?" and reframes) | #4 heartbreak, #7 heaven, #10 praying, #11 past, #12 worries | The hook is an "I…" statement. Short Q&A. An aphorism. A verse card | Mean 216K (773K driven by the heartbreak topic) |
| **C. Lost and found** | #9 lost | Monologue, a search, then found | 121K |

Recurring visual metaphors:
- a door (×2: #1, #8);
- a path or signpost (#3, #9);
- sheep or a shepherd's crook (#7, #9);
- an object labelled with the problem (a WORRIES sack, a box of couple photos);
- weather as an inner state: rain (#10), snow and storm (#3), night (#2, #11), a red forest (#9).

---

## 3. Hook library

**First spoken line, verbatim, with plays.** There are only 10 openers for this account. Turn and payoff lines follow, because the account's aphorisms are hook-grade and get quoted.

| Plays | Line | Type |
|---|---|---|
| 3.75M | "Open this door, Jesus!" | command / defiance, names Jesus |
| 1.78M | "Sorry, Jesus. I'm busy." | refusal, names Jesus, repeated 4× |
| 1.04M | "I'm tired of following you, Jesus." | rejection, names Jesus |
| 773K | "I thought they loved me." | lament (charged topic: heartbreak) |
| 179K | "I can't go to heaven." | despair claim |
| 121K | "Leave me alone, Jesus." | rejection, names Jesus (but starts after a 1 s knock) |
| 121K | "Where am I? I left Jesus. Now I'm lost." | disoriented monologue |
| 57K | "I'm done praying." | quitting statement |
| 46K | "I hate my past." | self-hate statement |
| 24K* | "I can't do this anymore!" | breakdown statement |

Second beats and turn lines (who says them, which reel):

| Reel | Who | Line |
|---|---|---|
| #1 | Jesus | "Do you know what's behind it?" |
| #1 | Person | "No, but it's my plan and it looks amazing." |
| #1 | Person | "It's my life. I get to choose. Why won't it open?" |
| #1 | Jesus | "What I shut, no one can open. And what I open, no one can shut." (a Rev 3:7 paraphrase) |
| #1 | Person | "But I'm scared to go in alone." |
| #1 | Jesus | "Then we'll walk in together." |
| #2 | Jesus | "Good. Now try again, but this time with Me." |
| #3 | Jesus | "Especially after you left. I will never leave your side." |
| #4 | Jesus | "Love never fails. If it fails, then it wasn't love." |
| #4 | Person / Jesus | "Who's going to love me now?" / "Me. Now and forever." |
| #7 | Person / Jesus | "You see a sinner?" / "I see a soul that's worth it." |
| #7 | Jesus | "It's about accepting your salvation. Not understanding it." |
| #8 | Jesus | "Your worth was never about what you do. It's about what I did." |
| #8 | Person / Jesus | "How long have you been knocking?" / "Every day." |
| #9 | Jesus | "You didn't choose Me, but I chose you." |
| #10 | Jesus | "It's about relationship, not repetition." |
| #12 | Person / Jesus | "I don't want to be strong anymore." / "Then don't be." |

**Hook finding.** The **4 reels whose first line addresses Jesus by name in defiance average 1.67M plays.** The 6 that open with an "I"-lament average 200K. That is **8.4×**. All of the top 3 are defiance hooks.

---

## 4. Story structure (measured)

The template is the same every time. It runs **6–13 spoken lines, alternating speakers.**

| Beat | Measured timing | What happens |
|---|---|---|
| HOOK | 0.0 s (9/10 reels) | The person's line, 3–7 words, at 3–4 words a second |
| Jesus's short question | ~2–3 s | "Why?" / "Why not?" / "Do you know what's behind it?" (6/10 reels) |
| PRESSURE | 3–15 s | The person justifies. Jesus answers in ≤ 8-word lines |
| WORDLESS stretch (top reels only) | 4–10 s of music and action | #2: a 7.1 s montage of the busy day, then collapse. #3: a 9.6 s walk through seasons. #1: 3.7 s while the door opens |
| TURN | ~60–75% of runtime | Jesus delivers an aphorism, often a chiasmus or a "not X, Y" ("relationship, not repetition") |
| PAYOFF | final 15% | The shortest line of the reel: "Then don't be." / "I love you." / "Every day." An embrace, walking together or a hand held (6/10). The wide shot returns |
| VERSE CARD | the last 3–5 s after the voice ends (median 4.0 s) | The reference in large type plus the verse in a modern translation (NIV/NLT-like), centred, over the last wide shot. 8/10 reels |

**Rhythm**
- Lines are **fast inside** (3.5–5 words/s), with a **0.6–1.2 s gap after nearly every line** (median about 0.85 s).
- So the overall rate is only **1.2–2.6 words/s**.
- The silence between speakers is where the reel "breathes". The voice itself is not slow.

---

## 5. Visual style, animation and camera

- **Art:**
  - Hand-drawn storybook-comic look: thick dark outlines, flat warm fills, a light paper/grain texture and painterly backgrounds.
  - Faces are simple, with big expressive eyes. Tears are drawn as clear blue drops.
  - "Boil" motion marks above heads in emotional beats.
  - The Jesus character design is distinctive and is **their brand** (do not copy).
- **Animation:**
  - AI image-to-video clips: real character motion (walking in through a door, hugging, a hand on the shoulder, crying), hair moving, approximate mouth flaps.
  - No puppet rig look.
  - Each shot is one generated clip of about 1.5–4 s.
- **Colour tells the mood. The setting is picked for the feeling:**
  - night blue: loneliness, busyness;
  - golden field: home and choice;
  - grey snow and storm: life without God;
  - dark red forest with red eyes: lost;
  - sunset orange: rest;
  - rainy forest: doubt.
- **Light changes for the payoff.** In #3 the field goes from grey to golden. In #8 the door opens onto sunset light. Grace is shown as warmer light.
- **Framing:**
  - Shot/reverse-shot medium close-ups for dialogue.
  - The opening shot is usually a **wide or medium two-shot that shows the metaphor** (bed + phone + Jesus waiting; door + Jesus; signpost). Close-ups follow.
  - The ending returns to a wide shot. #1 ends on a top-down reveal shot.
  - The camera mostly holds, with slow drift or push-ins. Only hard cuts; I saw no whips or zooms as transitions. One fade to black (#2's verse card).
- **Cut rate:**
  - 19.4–29.3 shots/min, median ≈ 23 (one shot every ~2.6 s).
  - First cut at 1.3–3.2 s (median 1.8 s).
  - Wordless montages cut every 2–5 s.
- **Captions:**
  - The **whole spoken line on one card** (1–10 words, 1–2 lines), white bold sans-serif (IG-native "Classic" style) with a soft shadow and no box.
  - No word-by-word reveal, no keyword colour.
  - Small: about 3.5% of the frame height.
  - Centred at **about 70–75% of the frame height** (about y 1340–1440 at 1920), i.e. inside our safe band.
  - On-screen text **labels the metaphor** ("WORRIES" on the sack, "JESUS / WORLD" on signs); there are no other text slams.
- **Verse card:** the reference in large white bold (about 2× the caption size) above 2–4 lines of the verse, centred at about 55–60% of the height, over the held final picture (once over black).

## 6. Voice and music

- **Jesus:**
  - The same deep adult male voice in every reel, F0 ≈ 92–108 Hz.
  - Warm and calm, with a slight smile on the short payoff lines.
  - Lines of 3–9 words at a normal-to-brisk 3.7–5 words/s inside the line.
  - Likely a cloned or stock TTS voice (ElevenLabs-like). It sounds consistent and clean, with no breaths between reels.
- **The person:**
  - A different voice per character: female 186–340 Hz (pitch climbs on "I'm alone!", 340 Hz) or male 110–145 Hz.
  - Emotional delivery: exasperated, tearful, shouting on the hook.
  - Only 1 of 10 hooks sounds calm.
- **No narrator, no voice-over.** All the "teaching" is in Jesus's lines and in the post caption.
- **Music:**
  - A soft emotional bed (piano, strings or ambient pad) runs from 0 s to the end. It never cuts out; it dips about 5–10 dB in a few moments (#1 at 9–10 s, #3 at 7 s) and rises in the wordless montages.
  - Mix: voice ≈ 11 LU over the music. Master: −14 LUFS.
- **SFX:** few. A knock in #8's first second is the only clearly placed SFX in the hooks.

## 7. Post captions and hashtags

- **Length:** 60–130 words.
- **Opening patterns:** "We often…", "Many of us…", "Sometimes we feel…", "You are never too far gone…".
  - The caption restates the reel's lesson as a shared "we" struggle, then gives the answer.
  - It sometimes cites a verse inline (Matthew 6:7).
  - It often closes with a nudge to act tonight: "talk to Him tonight", "Trust God guys".
- **Ending:** always "✝️❤️", then **exactly 4 hashtags**: `#jesus #bible #christian #faith` (the order varies).
- **No share or comment CTA** on the video or in the caption. Comments run 0.04–0.19% of plays.

---

## 8. Top quarter vs bottom quarter

Top: #1–#3. Bottom: #10–#12. #12 is immature, so the pattern was also checked against #9 (121K).

| Measure | Top 3 (mean) | Bottom 3 (mean) |
|---|---|---|
| Plays | 2.19M | 42K |
| Duration | **34.1 s** (28–43) | **20.6 s** (16–27) |
| Hook | **3/3 defiance aimed at Jesus by name** | 0/3, all "I" laments |
| Words | 57 | 31 |
| Longest wordless stretch | **6.8 s** (3.7 / 7.1 / 9.6) | 2.6 s (1.2 / 1.4 / 5.3) |
| Shots/min | **22.4** | 26.6 |
| Physical metaphor + journey or transformation | 3/3 (door, busy montage, leaving road + seasons) | 1/3 (worries sack); 2/3 are two people sitting and talking |
| Visible change in the person (dirty/torn → hug, collapse → hug) | 3/3 | 0/3 |
| Verse card | 3/3 | 2/3 |
| Like % | 9.2 | 6.0 |

Reading:
- **Reach comes from conflict with Jesus plus a story the eyes can follow without words.**
- The losers are "talking heads by a campfire": the right words with no action. They are shorter and cut *faster*, so a high cut rate isn't the driver.
- The highest like rate (#8, 13.3%) and the 773K heartbreak reel show that **the topic's emotional charge** (shame, rejection by a partner) adds likes even without the defiance hook.

---

## 9. What Biblyn should adopt

These rules map to our pipeline: 2D SVG puppets cut into raster parts with mouth sync, HyperFrames render, Gemini TTS / ElevenLabs on kie.ai, burned captions, 9:16. Numbering continues the C-series for this account.

1. **C1. A conflict hook aimed at God, said by a character, at 0.0 s.** Biblical stories are full of these, and the KJV gives exact words. Examples:
   - Jonah fleeing ("I do well to be angry");
   - Martha ("Lord, dost thou not care…");
   - Peter ("Lord, this shall not be unto thee");
   - the disciples in the storm ("Master, carest thou not that we perish?");
   - Gideon ("If the LORD be with us, why then is all this befallen us?").

   Rank script hooks: defiance or complaint to God by name > lament > narrator set-up. **Test:** `lines.json[0]` is a character line, `s ≤ 0.1`, and it contains "Lord", "Master" or "God" or is addressed to him.
2. **C2. A two-hander dialogue spine.** Alternate the character and God/Jesus, 6–13 lines. The narrator is optional and kept to ≤ 15% (tightens E8's 25%). **Test:** count speaker changes ≥ 5.
3. **C3. Fast lines, real gaps.**
   - Don't slow the TTS. Keep Gemini or ElevenLabs at natural pace (about 3.5–4.5 words/s inside a line).
   - Insert **0.6–1.2 s gaps between speakers** in `dialogue.py`.
   - The target net rate is 1.6–2.6 words/s.
   - This **replaces E12's per-role rates.**
   - **Test:** median inter-line gap 0.7–1.0 s.
4. **C4. One wordless action stretch of 4–10 s** with music and a visible change (walk away, collapse, a storm hits, sinking). It sits just before the turn. Puppet limits: build it from 2–3 cut shots of ≤ 1.5 s glide plus held reactions, not one long walk. **Test:** a voice-free window ≥ 4 s before the turn line.
5. **C5. A physical metaphor carries the theme, and its label is on screen.** Examples: a door, a fork in the road, a heavy sack, a boat in a storm. Label it with ≤ 1 word of on-screen text if it's abstract. This reinforces E10. Puppet scenes suit props that open, fall or get handed over. **Test:** the prop id appears in the first and the last shot.
6. **C6. Show the change on the body and in the light.** Swap the character's puppet state (dusty or torn variant, tears, head down) and shift the grade from cold to warm at the payoff. **Test:** `qa_keyframes` show a different colour temperature in the first and last thirds.
7. **C7. The payoff is the shortest line, then contact.** The final God/Jesus line is ≤ 5 words, followed by an embrace, a hand on the shoulder, walking together or a hand held. **Test:** last line ≤ 5 words; final shot is a two-shot.
8. **C8. Runtime 25–45 s, aim ~32 s.** This narrows E5's 35–50. The best reach was at 28–43 s, and the 16–20 s cuts underperformed here.
9. **C9. Cut rate 20–25 shots/min.** Opening shot: a **wide or medium two-shot that shows the conflict and the metaphor**, then shot/reverse-shot close-ups. This **revises E16's "close-up first"**. Hard cuts only. **Test:** shots/min within 20–25; shot 1 shows both speakers or the metaphor prop.
10. **C10. Captions: whole line per card.** White bold sans with a shadow and no box, centred in our y 1340–1470 band, 1–2 lines. This **relaxes E20's 1–3 words for the first 5 s**: a whole-line card worked here at 3.75M. Keep the keyword highlight optional, and A/B test it.
11. **C11. An end verse card over the held final wide shot.** Show it for 3–5 s after the last word: the reference large, the verse below, captions hidden. Use the **exact KJV** for us (they use modern paraphrases; we keep E22/KJV accuracy). This complements E22's mid-video card. **Test:** a card in the final 5 s with a `tools/verse.py` diff of 0.
12. **C12. Music is a continuous emotional bed and never drops to silence.**
    - It dips 5–10 dB on the turn and rises in the wordless stretch.
    - Voice about 11–14 LU over the music. Master to −14 LUFS for Reels.
    - This **revises E23 (music to silence on the turn)**: keep that as an A/B variant only.
    - Our LESSONS 16–18 LU gap is safe but could come down to about 12–14 for short form.
13. **C13. Voice casting by contrast.** God/Jesus: one stable low, warm male voice across the whole series (our Charon / ElevenLabs George). The other character: an emotional, higher, varied voice with exasperation or tears on the hook. Prompt Gemini with "frustrated, close to tears" on hook lines.
14. **C14. Post caption.** Open with "We often…/Many of us…" as a shared struggle, then 2–3 lesson sentences, then a nudge for tonight, then ✝️❤️, then 4 core tags (`#jesus #bible #christian #faith`), plus our 1–2 story tags. The share-CTA A/B test from E26 still stands: this account uses none, so it neither proves nor disproves it.
15. **C15. A series feel comes from one recurring format, not one recurring hook phrase.** Every Biblyn short can be "someone in the Bible argues with God, and God answers in a few words". That is recognisable in the first second, and it fits Scripture.

## 10. What NOT to copy

- **Their Jesus design** (long hair with purple highlights, long nose, beard, white tunic with an X lacing and blue belt), their recurring young characters, or their storybook-comic art style. Biblyn keeps its own puppets and look.
- **Their exact lines** ("Sorry, Jesus. I'm busy.", "Then don't be.", "relationship, not repetition", etc.) or their specific scene concepts (two doors with a garden reveal, the WORRIES sack, the JESUS/WORLD signpost). Use the *pattern* (defiance hook, labelled prop, shortest-line payoff) with Bible-story content and KJV words.
- **Putting invented modern words into Jesus's mouth.** They do this freely. Biblyn's rule (E4) stands: Bible characters speak KJV only, and paraphrase belongs to a labelled narrator or on-screen text.
- **Their voice**, cloned or imitated (LESSONS line 24).
- **Their AI image-to-video look.** Not our pipeline, and it would blur brand identity.
