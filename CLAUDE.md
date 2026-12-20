# Bible Explainer: rules for every session

This is a standalone project. It is not a Hyperscale project, so do not use Hyperscale tools.

## Read before you start (and nothing more)
1. `video-studio/FAST.md`: the fast path, one post start to finish. **Follow it.**
2. `video-studio/LESSONS.md`: mistakes already made and how not to repeat them.
3. `video-studio/brand/cast.md` and `video-studio/brand/voices/voices.md` when you pick the cast and voices.
4. The closest finished project's YAML as a template. Do **not** read old SESSION_LOGs; their lessons are in LESSONS.md.

## Hard rules
- **Money:** kie.ai is the only paid service, used for Gemini TTS voices and GPT Image 2 art. Before each call, tell the user the exact cost and get a yes. Log every job.
- **Posting:** everything goes to ONE Instagram account (biblyn_story) through `tools/ig_post.py`. Never post without the user's yes to that exact post; never ask for or print the token.
- **Content:** no website, Biblyn mention or links in the video unless the user asks. End on a 4 s verse card (playbook v2), not a comment-prompt card; put a specific share line in the post caption instead. Scripture is KJV, quoted word for word when labelled.
- **Identity:**
  - Use only the puppet cast and the voice library.
  - Never copy another creator's character or voice.
  - Never clone a voice without the speaker's recorded consent.
- **Quality:** `python3 tools/svgkit/story.py qa <story>.yaml` must show ALL PASS. Then look at a contact sheet before delivering.
- **User standard for every post** (details in FAST.md, top):
  - Narrator plus lip-synced characters, 60–120 s, bright colours.
  - No glitches or scratches (`grain: false`, `twos: false`).
  - Real walking, never sliding.
  - No ghosting dissolves.
  - A story-following score, SFX where needed, and motion graphics.
  - Check motion at 10 fps before delivering.
- **Git:**
  - Work on your own branch `claude/<project>`. Never push to `main`; the root session merges.
  - Commit or push only when the user asks, except the end-of-session log below.
- **Secrets:** API keys are injected by the environment. Never write them into files.

## End of every session (mandatory)
0. Make the post's **9:16 thumbnail and social description** with `tools/social.py` (FAST.md step 7) and look at the thumbnail. A post is not finished without them.
0b. **Instagram:** after the user has watched the final video, offer to post it to the one Bible Explainer account (biblyn_story) with `tools/ig_post.py` (FAST.md step 8). Post or schedule only after their explicit yes to that exact post.
1. Write `video-studio/projects/<project>/work/SESSION_LOG.md` with these four parts:
   - every user message verbatim, each with what you did in response
   - every decision and why
   - every problem and its fix
   - lessons for the next sessions
2. Commit it and push it to your branch.
3. Message the root session (send_message to `@parent`) with the video path, the thumbnail path, length, QA result, credits spent and the commit id.

The root session merges your branch and adds your lessons to `video-studio/LESSONS.md`, so the next sessions start from everything you learned.

## Setup for a fresh session
The cloud environment's setup script already installs everything when a new session starts (plugin clone, `vs setup`, this setup). Check with `vs doctor`; only if something is missing, run:
```bash
bash tools/setup.sh        # plugin, vs, Python packages, HyperFrames, puppet PNG parts; skips what is already there
```

## Speed rules
- Iterate with `story.py build` (compile is cached, lint ~4 s) and the preview sheet. Render the full video once, with `story.py ship`.
- Run independent steps together: all kie.ai voice jobs at once, all transcriptions at once.
- Puppets render from PNG parts in `brand/puppets/<name>/raster/` (made automatically). After new art, run `bash tools/setup.sh` or just build.
