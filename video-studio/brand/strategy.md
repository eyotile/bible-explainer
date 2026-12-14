# Biblyn content system (v1, Dec 2026)

**Goal:** build a trusted Christian brand that turns viewers into daily Bible readers, families and customers. Views are not the goal; they are the start of the funnel.

## 1. The mix

| Pillar | Share | Stage | Job | Main CTA |
|---|---|---|---|---|
| Emotional Christian storytelling | 40% | Awareness | Reach, shares, follows | Soft: "Read [chapter] today" in the caption |
| Daily Bible reading and encouragement | 25% | Trust → Conversion | Sign-ups | "Start the free 5-minute daily plan on Biblyn" |
| Kids' Bible stories and quizzes | 25% | Trust | Parents follow, save and come back | "Answer in the comments" + "More stories in Kids' Corner" |
| Product-focused | 10% | Conversion | Sales | "Get it at store.biblyn.com" (shown in use, never a bare ad) |

At 5 posts a day, that is 35 a week: 14 emotional, 9 daily reading, 9 kids, 3 product.

My recommendation for the first 4 weeks is **3 new pieces a day plus 2 variations of last week's best performer** (a new hook, length or ending). New accounts learn faster from variations of a proven video than from volume.

## 2. Formats

### Emotional (Awareness, 40%)

**A. "Jesus and me"** (lead format, modelled on what works for @christthroughai)
- **Who:** two characters in one place: Jesus and a recurring modern person (Leah, Sam or Nana).
- **Story:** one object metaphor carries the whole point, such as two doors, a heavy backpack, a phone at 1%, a locked room or a full calendar. The person pushes back; Jesus answers in one line.
- **Ending:** a verse appears over a payoff image.
- **Length:** 25–40 s.
- **Voice:** two voices instead of a narrator.
- Their top reel (3.7M plays) is a 31-second, two-door dialogue. Small white captions, quiet audio, -14 LUFS.

**B. "3 a.m. thoughts"**
- A POV real-life moment: the alarm, the empty chair at dinner, the unread message.
- One verse answers it. Slow, text-first, with a soft piano bed.

**C. Bible scene, modern feeling**
- Examples: Peter sinking, the prodigal son, Elijah under the tree.
- Told for adults, then cut to Leah or Sam in the same feeling today.

### Daily reading (Trust → Conversion, 25%)

**D. "Day N with Leah"**
- A running series: Leah tries to read the Bible 5 minutes a day.
- She misses days, restarts, and something changes in her week. It is real, not polished.
- The habit is the story, and Biblyn is the tool she uses on screen.

**E. "The chapter in 60 seconds"**
- One chapter retold, ending: "Now read it yourself. It takes 4 minutes."
- CTA: the daily plan.

**F. Habit fixes**
- "Why you quit reading the Bible by January 12", "Read the Bible with no time", "Where to start if you've never read it".
- Value first, Biblyn as the obvious tool.

### Kids' Corner (25%)

**G. The four series we already make:** Big Question, Who Am I?, Brave in the Bible, Story Time.
- Every episode ends with a quiz question about what they just learned ("Comment your answer!").
- Then the Kids' Corner end card, which speaks to parents.
- Pip asks one question mid-story.

### Product (10%)

**H. "Use it tonight"**
- Theo and Ava do the printable on screen, a parent reads the customised book with the child's name in it, or a flip-through with a voice-over of what's inside.
- Show the value before the price.

## 3. Rules for every video

1. **Hook in 1.5 s.** Open on a question, a conflict or a relatable line ("You said you'd read your Bible this year…"), never on a logo.
2. **One idea per video.** One verse, one feeling, one action.
3. **Complete ending.**
   - The full script is read and held for at least 1.8 s after the last word.
   - Then the Biblyn end card.
   - QA fails any video that stops sooner.
4. **The voice wins.**
   - Music and effects sit at least 15 LU under the voice. QA measures this on every render.
   - Music is chosen by emotion:

     | Music style | Use for |
     |---|---|
     | `heartfelt` | Emotional and hard moments |
     | `hopeful` | Encouragement |
     | `reflect` | Prayer |
     | `lullaby` | Bedtime kids' stories |
     | `adventure` | Action kids' stories |
     | `epic` | Big Bible moments |
     | `hook` | Fun kids' quizzes only |

5. **Text: less is more.**
   - Captions stay in one style and one position, inside the safe zone: y 1340–1470, clear of the right-hand buttons.
   - At most one on-screen sticker every 12 s. No random words.
   - Adult videos use the quiet sentence-case `story` caption style.
6. **Same faces.** Recurring characters come only from the locked cast (`cast.md`).
7. **CTA matches the stage.**
   - Awareness asks for a share or save.
   - Trust asks for a comment or follow.
   - Conversion asks for a sign-up or purchase.
   - Only one ask per video.

## 4. Acquisition mechanics

- **Comment keyword:** "Comment PLAN and we'll DM you the 7-day starter plan" (ManyChat or Instagram automation). This turns reach into sign-ups without a link in the video.
- **UTM on every link:** `biblyn.com/?utm_source=ig&utm_medium=reel&utm_campaign=<episode-id>`. This gives sign-ups per video, not per account.
- **Series pinning:** pin the best "Day 1 with Leah" and the best kids' episode, so new followers enter a series.
- **Seasonal tent-poles:** Christmas, New Year (the reading-plan peak, which is our biggest sign-up moment of the year), Lent and Easter, back-to-school.

## 5. Measuring and deciding

**Track every post:**
- Hook rate (3-s views ÷ impressions)
- Average watch %
- Completion %
- Shares, saves and follows per 1,000 reach
- Profile visits
- Link clicks
- Sign-ups (UTM)
- Sales

**Tracking sheet:** `tracking_template.csv`. Each finished episode is also logged with `story.py register` for the repeat guard.

**Weekly review rules:**
- **Scale:** a video at 2× the account median on shares or saves gets 3 variations the next week (a new hook, a new length, a new ending).
- **Fix:** a hook rate below 25% means the first 1.5 s changes.
- **Fix:** a completion rate below 30% means the video gets shorter.
- **Kill:** a format that is below median for 3 posts in a row is dropped.
- **Monthly check:** compare the funnel stages against the 40/25/25/10 plan, and move effort to whichever pillar drives sign-ups per 1,000 reach.

## 6. What I need from you

- **Brand kit.** Biblyn logo, colours and fonts. The end card uses a placeholder wordmark today.
- **Biblyn's real sign-up offer.** For example "free 30-day plan" or "5-minute daily reading". Every conversion CTA quotes it.
- **The first Shopify products and their links,** for the product format.
- **Viral references as you find them.** I add each one to `research/` and break it down.
