# x40-hem "If I May Touch But His Clothes" (Mark 5) — session log (Dec 22)

Result: `svg/build/hem_post.mp4`, 84.1 s, 46.7 MB. QA ALL PASS, parity PASS (mean SSIM 0.9936), motion_check diffmed 5.32 / still 0.1 %.
Thumbnail `svg/build/hem_thumb.jpg`; caption `work/caption.txt`; social `work/social.md`. kie credits: 33.17 of the 45 cap.

## 1. Messages and what I did
- **Root brief (background notification from the parent session, batch 5 x40-hem):** applied the cinematic engine patch, wrote the script, scenes, props, SFX, YAML generator and a fake-audio layout, then quoted the paid jobs.
- **Parent cross-session message (engine patch artifact):** extracted the base64 patch from the artifact, sha matched, `git apply --index`, committed c5627e6, ran setup.sh.
- **User: "yes, run the paid kie jobs"** → launched 5 Gemini TTS jobs and the woman_hem puppet. TTS failed (kie outage, 0 credits); woman_hem succeeded (6). Ran woman_hem_reach with woman_hem as a face reference (6). Cut out and rigged both. Retried Gemini 4 more times, then asked about the fallback.
- **Parent cross-session message (x36 lessons: music must reach the verse card, talk needed for lips, Gemini down since 18:38):** set narration.to = end − 2 and tail 2.
- **User: "Use ElevenLabs fallback"** → 13 ElevenLabs v4 lines (9.17), Suno V6 score (12), assembled, built, fixed and shipped.

## 2. Decisions
- Cast: jesus and peter reused; new woman_hem (standing) + woman_hem_reach (kneeling, arm out), GPT Image 2 from the Jesus art; the reach pose used the fresh woman_hem URL as its first reference so the face matches.
- Voices (Gemini outage fallback, the user's yes): narrator Eric, Jesus George, Peter Liam, woman Matilda; the whispered line 5:28 is reused for its echo during the reach. Speed 1.0 (ElevenLabs reads normal speed).
- Music: Suno take A (quiet at the whisper, lift at the healing, soft at the trembling, swell at the payoff). Music gain −10 → 17.6 LU gap.
- Transitions: never dissolve between two shots holding the woman: street dip, unclean flash xf 0, healed flash xf 0, daughter dip, verse dip; whip at the reach and at "Who touched my clothes?".
- Length 84 s (brief 75–110). Character speech ≈ 37 % of the speech (narrator links the scenes).
- Thumbnail: her hopeful reach toward his hand (no spoiler), "Twelve Years. One Touch." + Mark 5:28.

## 3. Problems and fixes
- read_artifact gave no file → pulled the base64 out of the session transcript; sha matched.
- Paid jobs blocked by the auto-mode classifier while the approval lived in the root session → the user approved here.
- Gemini TTS: "generate task timeout" on every job from 19:11 to 19:30 UTC (0 credits) → ElevenLabs v4 with the user's yes.
- Fake transcript must be `{"words": [...]}`; SFX `x40_steps` does not exist → `x24_steps`.
- First crowd figures looked like jars → redrew `_figure` (heads, sleeves, veils, turbans).
- Fake sheet: ghosting on same-set pushes/dissolves, stamps over the face, verse text over crowd heads, small DAUGHTER slam → new sets/cuts, stamps at y 250–460, crowd dropped from the verse shot, DAUGHTER as `grow` 110.
- Mix gap 9.9 LU → music gain −10 (17.6).
- motion_check needs `cv2` (`pip install opencv-python-headless`) and the id is `hem_post`, not `hem`.
- Whisper writes "the whole" for "thee whole" and "12" for "Twelve" → fixed in vo_tx.json.
- `git push` returns 403 every time (left the branch committed locally).

## 4. Lessons for next sessions
- **Same character across a cut = no dissolve.** Use dip or `flash` with `xf: 0`; the flash gives a clean white bloom cut.
- **Reference chaining for poses:** a second puppet pose made with the first pose's fresh kie URL as input_urls[0] matches the face exactly.
- **ElevenLabs fallback per line** (one JSON per line, loudnorm −16, concat per role with 1 s gaps, `vs transcribe`, then `dialogue.py` with word indices) took about 5 minutes end to end.
- **Pad vo.wav to the video end** when narration.to = end − 2, or the build reads past the file.
- **motion_check:** `python3 -I tools/motion_check.py <build dir> <name>_post`, and install opencv-python-headless first.
- Root engine fix 165b800 applied after the first ship (music tail was −91 dB in the last 1.4 s; now −33.5 dB fading). Re-shipped, QA ALL PASS.
- `social.py` takes the project name (`x40-hem`), not a path.
