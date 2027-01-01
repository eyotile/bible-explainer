# x46-again "Eleven Minutes": session log

Build agent inside the Biblyn ROOT session (batch 7, the x42 method: rig2: false, no arm acts, drawn poses only). Remakes the FLOW of
viral blueprint AN1 ("the specific confession": first-person hook that implies the sin, the promise, a 2.5 s breath, three literal
confession lines, the self-indicting question to God, no answer spoken) and adds a 1 John 1:9 verse card. Lines, character and drawings
are ours. Spend pre-approved by the user in the root chat (cap 21). Script, voice, set and shot plan came from the planning session
(handoff x46.md) and were adopted as written.

## Decisions and why
- **No new art:** reused sibling x51's `kai_sit` (seated on an invisible seat, hands on knees). Its rig.json has no `arms`, so no arm-cut
  hairline, and x51 had already enlarged its head ellipse over all the hair. Put the bed edge behind him: bed top front edge y 1626,
  feet = 1626 + 151 x scale (scale 1.45 -> feet 1845, just in front of the quilt). Checked at full size in the close-ups (clean hair).
  No standing Kai is in the reel, so no `kai_still` copy was needed.
- **Voice:** ElevenLabs v4 Liam (stability .45, similarity .75), one job per line (6), inner voice, no lip sync (no `talk` acts, mouth
  stays the painted closed mouth). dialogue.py cut "Sunday / I deleted / I told Sam / Tonight / it took eleven minutes" as separate
  lines so the pauses could be set (the raw read was 8.3 s for the promise beat). canon.py restores "two a.m.", "eleven", "You".
  Voice peaks limited before the mix (+13 dB, alimiter .45; PLR 20.4 -> 11.7).
- **Length 33.6 s** instead of ~31 s: the natural read is slower than the plan; kept the 2.4 s breath and a 1 s hold before the card.
- **Music:** Suno V6 take A (39 s) with +5 dB in the breath and under the hold + verse card, trimmed to 33.64 s with a 1.8 s fade.
  music gain -15.5 dB -> gap 16.6 LU.
- **Set (scenes_x46.py, code-drawn, free):** bright blue-violet bedroom warmed by the lamp, moonlit window, bed + quilt, nightstand with
  lamp and a small digital clock, a phone lying face-up on the quilt beside Kai (cool glow). Inserts: a SUNDAY phone on a light-oak
  nightstand in daylight ("App deleted · Done" + a text from Sam), tonight's phone on the quilt ("Installing..."; the bar is a
  `timeline` callout that fills 15.25-16.55 s), the bedside clock close-up 1:59 and 2:00 (7-segment digits drawn as paths), and a
  moonlit verse-card sky with a mid layer of hills for parallax. Nothing floats; the phone lies on surfaces, never in a hand.
- **Clock flip:** two shots of the same framing (1:59, 2:00), `cut: hard` on "two", handheld 0 on both and a continuous zoom
  (1.0 -> 1.28 -> 1.33), so the only change at the cut is the digits.
- **Room clock reads 2:04** (now); the 1:59 -> 2:00 inserts are the minutes before. (First render showed 1:59 in the room right after
  the flip to 2:00, a continuity slip.)
- **Engine: HyperFrames (`--engine hf`).** The native renderer does not draw SVG `<text>` inside scene layers (the phone screens came
  out blank in ship #1 although parity passed: no parity sample landed on an insert). HF also avoids the known type-callout + wipe bug.

## Problems and fixes
1. Ship #1 (native): QA ALL PASS, parity PASS, but motion near-still 19.6% (download insert and clock flip locked, verse card over a
   smooth sky) and blank phone screens (native has no scene text). Fixes: small push on the download insert (no drawn track, so the
   callout bar never mismatches), continuous bigger zoom on the clock shots + a soft flickering glow on the digits, bigger push +
   beam + more motes on the verse card, `--engine hf`. Near-still 19.6% -> 6.8-7.1%.
2. Hook framing: captions sat on Kai's shoes; raised the framing and zoomed in (z 1.1-1.24).
3. Clock close-up: the glow's hot core made a white blob on the digits and the face's own glow ellipse read as a brown oval:
   `core=0 a=.55`, face glow off for the close-up.
4. Sunday insert: the SUNDAY headline and the captions overlapped the phone as the camera pushed; phone scaled to 0.88 and the push
   kept centred.

## Full-size checks
First 3 s at 4 fps, 1 fps over the whole video (every shot with Kai), 5 fps over the clock flip, full-res crops of Kai's head in the
face and question close-ups (hair clean at every head move), the clock digits.

## Lessons
- **Native renderer + SVG `<text>` in a scene = blank.** Any scene with drawn text (phone screens, signs) must ship with `--engine hf`
  (x52 did the same), or the text must be paths. Parity's 6 even samples can miss it: look at a full-size frame of every insert.
- A `timeline` callout makes a good progress/download bar over a code-drawn phone; draw no track under it so a small camera push
  never shows two bars.
- A digital clock flip = two scenes with the same framing, a hard cut, handheld 0 and a continuous zoom across the cut.
- Locked inserts and a verse card over a smooth gradient push a 30 s reel over the 10% near-still limit: give each a small push,
  a flicker glow or motes.
