# Bible Explainer: rules for every session

This is a standalone project. It is not a Hyperscale project, so do not use Hyperscale tools.

## Read before you start
1. `video-studio/LESSONS.md`: mistakes already made and how not to repeat them.
2. `video-studio/PLAYBOOK.md`: the proven way to make a video, step by step.
3. `video-studio/brand/cast.md`: the puppet cast. `video-studio/brand/voices/voices.md`: the voice library.
4. The newest finished project closest to your task, used as a template (for example `video-studio/projects/x06-joseph`).

## Hard rules
- **Money:** kie.ai is the only paid service, used for Gemini TTS voices and GPT Image 2 art. Before each call, tell the user the exact cost and get a yes. Log every job.
- **Content:** no website, Biblyn mention or links in the video unless the user asks. End on a comment-prompt card. Scripture is KJV, quoted word for word when labelled.
- **Identity:**
  - Use only the puppet cast and the voice library.
  - Never copy another creator's character or voice.
  - Never clone a voice without the speaker's recorded consent.
- **Quality:** `python3 tools/svgkit/story.py qa <story>.yaml` must show ALL PASS. Then look at a contact sheet before delivering.
- **Git:**
  - Work on your own branch `claude/<project>`. Never push to `main`; the root session merges.
  - Commit or push only when the user asks, except the end-of-session log below.
- **Secrets:** API keys are injected by the environment. Never write them into files.

## End of every session (mandatory)
1. Write `video-studio/projects/<project>/work/SESSION_LOG.md` with these four parts:
   - every user message verbatim, each with what you did in response
   - every decision and why
   - every problem and its fix
   - lessons for the next sessions
2. Commit it and push it to your branch.
3. Message the root session (send_message to `@parent`) with the video path, length, QA result, credits spent and the commit id.

The root session merges your branch and adds your lessons to `video-studio/LESSONS.md`, so the next sessions start from everything you learned.

## Setup for a fresh session
```bash
# the plugin (attach Eyu-tile/video-studio-claude-plugin with add_repo first), next to this repo
cd /home/user && git clone --depth 1 https://github.com/Eyu-tile/video-studio-claude-plugin
bash video-studio-claude-plugin/plugins/video-studio/bin/vs setup --ai
ln -sf "$PWD/video-studio-claude-plugin/plugins/video-studio/bin/vs" /usr/local/bin/vs && vs doctor
python3 -m pip install -q vtracer scipy pyyaml pillow numpy
```
