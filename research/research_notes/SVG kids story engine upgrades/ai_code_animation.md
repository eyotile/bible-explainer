# AI-assisted code-based (SVG/Lottie/HTML) animation and story-to-cartoon pipelines, December 2026 view

Scope: tools, models and pipelines that could help an LLM agent (Claude Code) produce kids' Bible cartoon videos faster and with fewer tokens, in a CPU-only Linux container. Research covered 16 tool calls (searches and fetches), done 2026-12-13. Items from 2024 or earlier are marked [older]. GPU-only or paid items are marked [GPU] / [PAID].

## Which of these are usable today in a CPU-only Linux container under a permissive licence?

### Takeaway
The neural SVG and Lottie generators (OmniSVG, StarVector, OmniLottie, AnimTOON, Chat2SVG) have released weights, and several are Apache or MIT. All of them are built and benchmarked for CUDA GPUs, though, so none is a realistic per-shot tool in a CPU-only container. The pieces that do run on CPU under permissive licences are the "render and support" layer: HyperFrames or Remotion (HTML/React to MP4), Kokoro TTS (Apache-2.0), Rhubarb lip sync, WhisperX/MFA alignment and ACE-Step music (MIT, but also GPU-oriented). Piper's maintained fork is now GPL-3.0.

### Cited Findings
**(1) Text/image-to-SVG models**
- OmniSVG: code and weights are Apache-2.0. Its MMSVG training dataset is CC BY-NC-SA 4.0. Weights are on Hugging Face as OmniSVG/OmniSVG1.1_4B, plus a legacy 3B model — [HF OmniSVG](https://huggingface.co/OmniSVG/OmniSVG); [search summary of README](https://github.com/OmniSVG)
- OmniSVG1.1_4B: the base is Qwen2.5-VL-3B-Instruct, and the download is about 7.6 GB. Inference needs about 16 GB of GPU memory (tested on CUDA 12.1 and PyTorch 2.3). Generation takes about 4 s for 256 tokens, 18 s for 1,024, 37.5 s for 2,048 and 83 s for 4,096 SVG tokens (on GPU). The authors claim output ranges from icons to "intricate anime characters". The card was updated 2025-12-02, and the paper dates from April 2025 — [HF OmniSVG1.1_4B](https://huggingface.co/OmniSVG/OmniSVG1.1_4B); [arXiv 2504.06263](https://arxiv.org/abs/2504.06263) [GPU]
- StarVector: the 1B im2svg model card lists apache-2.0. The 8B model exists, but I could not verify its licence — [HF starvector-1b-im2svg](https://huggingface.co/starvector/starvector-1b-im2svg); [StarVector README](https://raw.githubusercontent.com/joanrod/star-vector/main/README.md) [older: 2023–24, GPU]
- Chat2SVG (CVPR 2025): an LLM writes a template SVG and image diffusion refines it. Code is linked from the project page. Optimising one SVG of about 30 shapes takes about 10 minutes on an RTX 4090 and uses about 5 GB of VRAM — [arXiv 2411.16602](https://arxiv.org/html/2411.16602v2); [CVPR supplement](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Wu_Chat2SVG_Vector_Graphics_CVPR_2025_supplemental.pdf) [GPU]
- LLM4SVG: the paper says "code, model, and data will be released" at the project page. I could not confirm that the release happened — [arXiv 2412.11102](https://arxiv.org/html/2412.11102v1)
- InternSVG / SArena: the authors report that InternSVG beats Claude-Sonnet-4, the strongest proprietary baseline, by about 11% accuracy on SArena-Icon — [arXiv 2510.11341](https://arxiv.org/pdf/2510.11341v2)

**(2) Text-to-vector animation**
- OmniLottie (CVPR 2026, arXiv 2603.02138): an autoregressive model that extends Qwen2.5-VL with Lottie-specific tokens. It is trained on MMLottie-2M and does text-to-Lottie, text+image-to-Lottie and video-to-Lottie. Weights are at HF `OmniLottie/OmniLottie` and run with `inference_hf.py --text "A bouncing ball"`. A hosted endpoint exists at fal.ai (`fal-ai/omnilottie`) [PAID]. The licence on the weights is unclear: one third-party summary says the code is Apache-2.0 but the weights carry no stated commercial terms. The paper itself is CC BY-NC-ND 4.0 — [arXiv abs](https://arxiv.org/abs/2603.02138); [CVPR 2026 page](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_OmniLottie_Generating_Vector_Animations_via_Parameterized_Lottie_Tokens_CVPR_2026_paper.html); [fal.ai](https://fal.ai/models/fal-ai/omnilottie/llms.txt); [cnb.cool mirror](https://cnb.cool/ai-models/OmniLottie) [GPU]
- OmniLottie's motivation is that raw Lottie JSON carries "extensive invariant structural metadata and formatting tokens", so its tokenizer converts the JSON into command and parameter sequences — [arXiv abs](https://arxiv.org/abs/2603.02138)
- AnimTOON: a compact plain-text animation format, for example `rot 0.0->-67 0.04->46`, plus a 3B LoRA on Qwen2.5-3B-Instruct. The model writes only keyframes. Shapes come from an input SVG, and a converter emits `.lottie`. The repo is MIT. Weights are at `srk0102200/AnimTOON-3B`, with no separate weight licence stated. It uses about 5 GB of VRAM, and the example code is CUDA fp16. The author calls it an early research release, about 60% through training — [GitHub animtoon](https://github.com/srk0102/animtoon) [GPU for the model; the format works with any LLM]
- AnimTOON's self-reported numbers: 166–597 output tokens per animation, against 616–4,095 for OmniLottie and about 18,202 for raw Lottie JSON. It claims 100% format validity because the converter guarantees it, against 88.3% for OmniLottie. Known failures: it cannot generate shapes, position animation on shape groups breaks layouts, and multi-character scenes are not supported. The page is inconsistent about its advantage over OmniLottie ("3-4x" in the title, "5-7x" in the table) — [GitHub animtoon](https://github.com/srk0102/animtoon)

**(3) Renderers and agent skills (CPU-friendly)**
- HyperFrames (HeyGen): a free, open-source framework that turns HTML, CSS, media and seekable animations into deterministic MP4. It installs as an agent skill with `npx skills add heygen-com/hyperframes` and works with Claude Code, Cursor, Gemini CLI and Codex. It launched around April 17, 2026. The licence is reported as Apache-2.0 by third parties; confirm it in the repo — [GitHub heygen-com/hyperframes](https://github.com/heygen-com/hyperframes); [dev.to review](https://dev.to/andrew-ooo/hyperframes-review-heygens-html-to-video-for-ai-agents-170i); [HeyGen help](https://help.heygen.com/en/articles/15001510-hyperframes-x-heygen)
- Remotion has official agent skills (`npx skills add remotion-dev/skills`). Note: Remotion's own licence is not covered here; see Gaps — [skills.sh remotion](https://skills.sh/oakoss/agent-skills/remotion); [Apidog guide](https://apidog.com/blog/claude-code-remotion)

**(4) Supporting audio tools**
- Kokoro-82M TTS: the weights are Apache-2.0, trained only on public-domain or permissively licensed audio. Sample code falls back to CPU. The espeak-ng phonemizer dependency is GPLv3 — [HF hexgrad/Kokoro-82M README](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/README.md)
- Piper: the original MIT repo rhasspy/piper was archived (read-only on October 6, 2025). Development moved to OHF-Voice/piper1-gpl, which is GPL-3.0. Voice files remain on HF rhasspy/piper-voices. The Python module was renamed to `piper_tts` in v1.9.0 — [piper1-gpl README](https://raw.githubusercontent.com/OHF-Voice/piper1-gpl/main/README.md); [Debian WNPP](https://www.mail-archive.com/debian-wnpp@lists.debian.org/msg274337.html); [release v1.9.0](https://newreleases.io/project/github/OHF-Voice/piper1-gpl/release/v1.9.0)
- Rhubarb Lip Sync: a CLI that creates 2D mouth animation from voice recordings. PocketSphinx is the English recogniser, and a "phonetic" recogniser handles other languages, though usually less precisely. It outputs TSV, XML or JSON mouth cues (9 mouth shapes), not SVG, so the agent maps cues to its own mouth drawings. Mirrors list the licence as MIT; the official LICENSE was not verified — [GitHub mirror](https://github.com/wzpan/rhubarb-lip-sync); [Gitee mirror](https://gitee.com/imjesson/rhubarb-lip-sync) [older]
- Forced alignment: in an independent study on TIMIT and Buckeye, Montreal Forced Aligner (MFA) beat WhisperX and MMS on word-boundary accuracy at every tolerance threshold. WhisperX is weaker at tight tolerances. WhisperX adds VAD and phoneme alignment because Whisper's own timestamps are inaccurate — [arXiv 2406.19363](https://arxiv.org/html/2406.19363v1); [WhisperX arXiv 2303.00747](https://arxiv.org/html/2303.00747v2)
- Music: the ACE-Step 1.5 model card lists the MIT licence and says generated music can be used commercially — [HF ACE-Step v1.5](https://huggingface.co/ACE-Step/acestep-v15-base/blob/main/README.md). Stable Audio Open 1.0 was released under a non-commercial research licence — [TechCrunch](https://techcrunch.com/2024/06/05/stability-ai-releases-a-sound-generator/). A later claim puts it under the Stability Community License (free commercial use under $1M revenue); this is unverified and conflicts with the 1.0 terms — [creativeainews](https://www.creativeainews.com/articles/best-open-source-ai-music-models-2026/)

### Inferences
- In a CPU-only container, the dependable pipeline is: Claude writes SVG/HTML from a reusable character and prop library → HyperFrames or Remotion renders → Kokoro speaks → Rhubarb (or alignment) drives mouth swaps → CC0/CC-BY or ACE-Step music. The neural SVG and Lottie models are better used offline on a rented GPU, in batch, to grow the asset library (props, backgrounds, animal icons). They are not a per-video step.
- OmniSVG at 4B parameters would technically load in CPU RAM (about 16 GB or more), but its GPU timings (37 s for 2k tokens) suggest CPU runs would take many minutes per asset. This is untested and inferred.
- Kokoro is the best fit for an Apache-licensed, CPU-capable narrator. Piper is fine for internal use, but GPL-3.0 matters if the pipeline is redistributed. Using a GPL CLI as a separate process for your own videos does not normally affect the video output (licensing judgement, not legal advice).
- For lip sync, Rhubarb's 9-shape output maps directly onto the Preston Blair-style mouth sets that SVG cartoon characters already use. This is cheap and fits CPU.

### Gaps
- No published CPU benchmarks for OmniSVG, StarVector, OmniLottie or AnimTOON.
- I did not verify the licences for: StarVector-8B, OmniLottie weights, AnimTOON weights, Rhubarb itself, Remotion (I believe Remotion needs a paid company licence above a small team size, but this is not sourced here), and MusicGen weights (believed CC-BY-NC, unverified).
- No sources found for: SVGDreamer, IconShop [older, 2023], "Qwen-SVG", LottieGen, MotionLLM-type vector systems, or aeneas accuracy.
- XTTS-v2 (Coqui Public Model License, non-commercial, from background knowledge, not sourced) and ElevenLabs reseller pricing were not researched in this pass.
- I found no royalty-free SFX generator with a verified licence.

## Which ideas most reduce per-video agent effort (tokens/time) while increasing visual variety?

### Takeaway
The biggest wins come from making the agent write a compact scene description instead of drawing code. Ways to do that: a keyframe DSL such as AnimTOON's text format (about 98% fewer tokens than raw Lottie JSON), a JSON scene graph that points to pre-built, rigged SVG characters and props, and installable skills and block registries (HyperFrames, Remotion skills) that hold the boilerplate. Variety comes from swapping parameters (palette, props, poses, camera, backgrounds) inside the templates, not from redrawing characters.

### Cited Findings
- AnimTOON separates "shapes from an input SVG" from "keyframes written by the model". Output is 166–597 tokens, against about 18k for raw Lottie JSON. A converter guarantees the output is valid. The format "works with any LLM, no custom tokenizer" — [GitHub animtoon](https://github.com/srk0102/animtoon)
- OmniLottie also gets its efficiency by stripping invariant JSON structure into command and parameter tokens — [arXiv 2603.02138](https://arxiv.org/abs/2603.02138)
- Code2Video (Show Lab NUS, NeurIPS 2025) uses three agents: a Planner (storyboard), a Coder (Manim code with scope-guided auto-fix) and a Critic (a VLM refines layout using visual-anchor prompts). It reports 40% improvement over direct code generation. Repo: showlab/Code2Video — [arXiv 2510.01174](https://arxiv.org/abs/2510.01174); [OpenCV blog](https://opencv.org/code2video/)
- Existing Claude Code skills for code-drawn cartoons include:
  - A cartoon-shorts skill: about 60 s vertical story shorts with flat 2D characters in a three.js world, rendered in Remotion — [aiuxplayground claude-animated-shorts](https://aiuxplayground.com/skills/claude-animated-shorts)
  - "animation-styles": 39 code-drawn styles in Remotion, with SVG-path characters — [skillsllm](https://skillsllm.com/skill/animation-styles)
  - "Animate": procedural animation rendered with a headless browser — [cth9191/animate README](https://raw.githubusercontent.com/cth9191/animate/main/README.md)
  - A Subclip cartoon-animation skill plus a separate SVG-rigging skill — [skillsdirectory](https://www.skillsdirectory.com/skills/subclip-app-cartoon-animation)
  - claude-code-video-toolkit: script, VO, music, visuals and MP4 render — [README](https://cdn.jsdelivr.net/gh/digitalsamba/claude-code-video-toolkit@main/README.md)
  - These are community projects with unverified maintenance — [search summary sources above]
- HyperFrames is deterministic HTML-to-MP4 and ships as an agent skill — [GitHub](https://github.com/heygen-com/hyperframes)

### Inferences
- Recommended representation: a per-episode `episode.json` with scenes, each listing a background id, a list of characters (character id, pose, expression, position), props, dialogue lines (voice id, text), camera moves and transitions. A fixed renderer (HyperFrames or Remotion component) expands it. The agent then writes about 1–3k tokens per video instead of tens of thousands of SVG/JS tokens. AnimTOON's arrow keyframe syntax (`prop t->v t->v`) is a good model for terse motion lines inside that JSON.
- Variety without redrawing:
  - Parameterised character rigs: head, torso, robe, beard, headwear and skin/palette as swappable SVG parts.
  - A library of 20–40 reusable backgrounds (desert, boat, temple, garden, night sky) with procedural variation (time of day, weather, parallax layers).
  - Prop libraries.
  - A camera DSL (push-in, pan, shake).
  - Grow the library offline with GPU models or Claude, and review each asset once.
- Keep a Planner → Coder → Critic loop as in Code2Video, but have the Coder output JSON, not drawing code, and give the Critic rendered keyframes.

### Gaps
- No measured token-per-video numbers for any Claude skill. The savings above are inferred from AnimTOON's per-animation figures.
- I did not inspect the internal formats (DSL or JSON schemas) of the community cartoon skills.

## What do practitioners report about quality and pitfalls when LLMs generate SVG characters or animations?

### Takeaway
LLMs write valid SVG easily, but characters drawn from scratch are inconsistent: odd proportions, floating limbs, and objects that look generically like the thing. That is because most generation happens "blind", without rendering and looking at the result. Benchmarks show big gaps between models. Specialised models beat general LLMs on icons but not yet on consistent multi-character scenes. Fixes: render-and-look loops, VLM critics, and reusing rigged parts.

### Cited Findings
- Simon Willison's "pelican riding a bicycle" SVG test (running since Oct 2024): results ranged from a pig-like pelican floating above a rail-cart bike to a Gemini result he called "the best I've seen" — [Simon Willison](https://simonwillison.net/2024/oct/25/pelicans-on-a-bicycle/); [tag archive](https://simonwillison.net/tags/pelican-riding-a-bicycle/?page=4)
- HN discussion of the same test:
  - Writing SVG "without visual feedback is actually hard".
  - Generated SVGs usually come straight from tokens, not from a render loop.
  - Commenters noted proportion flaws such as the pelicans' short legs.
  - [HN item 50791502](https://news.ycombinator.com/item?id=50791502)
- SVGenius benchmark (2025): 2,377 queries, 8 task categories, 18 metrics, 22 (M)LLMs tested zero-shot. It found "significant capability disparities" in understanding, editing and generation — [arXiv 2506.03139](https://arxiv.org/abs/2506.03139v1); [project](https://zju-real.github.io/SVGenius)
- Raster metrics applied after rendering give limited diagnosis of SVG-specific geometric and layout defects. SVGEval instead scores renders with a VLM rubric (binary diagnosis plus a 1–5 scale) — [SVGEval arXiv 2608.01977](https://arxiv.org/pdf/2608.01977)
- InternSVG's authors note that generated SVGs "often suffer from limited editability and weak detail-aware control" — [arXiv 2510.11341](https://arxiv.org/pdf/2510.11341v2)
- OmniLottie's format validity is reported at 88.3%, so about 12% of outputs fail. AnimTOON reports that position animation on shape groups breaks layouts and that multi-character scenes are unsupported (self-reported) — [GitHub animtoon](https://github.com/srk0102/animtoon)

**(5) QA automation**
- Code2Video's Critic uses a VLM with "visual anchor" prompts to fix layout. The project evaluates with VLM-as-a-Judge aesthetics and "TeachQuiz", where a VLM must answer questions after watching the video — [arXiv 2510.01174](https://arxiv.org/html/2510.01174v1)
- SVGEval's four-aspect rubric is a ready template for frame-level VLM review — [arXiv 2608.01977](https://arxiv.org/pdf/2608.01977)

### Inferences
- For kids' Bible cartoons, don't have the LLM draw new characters per video. Design a small cast once (original designs, not copies of copyrighted characters), approve them by eye, and store them as rigged SVG parts. The LLM then only poses and arranges them.
- QA plan for high volume:
  - Deterministic checks first, with no model cost: SVG parses, every referenced asset id exists, nothing sits outside the safe frame, text fits, no black or frozen frames (ffmpeg), audio aligned to scene durations, loudness.
  - Then a VLM pass on a few keyframes per scene, using an SVGEval-style rubric: characters complete, not overlapping, right expression, readable text, nothing scary or inappropriate for kids.
  - Escalate only the failures to the human.
- The ~12% invalid-output rate for neural Lottie generation means any neural animation step needs a validator and converter between it and the renderer (as AnimTOON does).

### Gaps
- I found no practitioner write-ups that specifically cover kids' or Bible cartoon production with LLM-generated SVG characters.
- No quantitative data on how often VLM critics catch real defects in cartoon frames, or on false-positive rates.
- I could not retrieve the HN thread's date or full comment set.
