# Render speed: programmatic SVG/HTML cartoon animation to MP4 at scale

Baseline being optimised: HyperFrames, 1080x1920, 30 fps, about 100 ms/frame on 4 CPU cores, no GPU. A 97 s story is 2,910 frames, so about 291 s (about 4.9 min) of capture before encode. To get under 60 s, the effective cost has to fall to about 20 ms per output frame, a 5x cut. All arithmetic in these notes is mine. Figures marked "(estimate)" are not measured.

## What frame rates per second have people measured for SVG->video with each approach on CPU-only machines?

### Takeaway
Published, like-for-like CPU-only numbers are scarce. Headless-Chrome capture at 1080p clusters around 85-120 ms/frame (about 8-12 fps) per worker, which matches the current baseline. Optimised browser pipelines that cache layers reach about 90-165 ms/frame. Native rasterisers (resvg, CairoSVG and similar) render simple SVGs in single-digit milliseconds, but no source gave a 1080x1920 cartoon-frame benchmark. Remotion Lambda renders a 1-minute video in about 16-19 s by fanning out across many functions.

### Cited Findings
**Headless Chrome (HyperFrames and similar)**
- HyperFrames on Windows 11 with chrome-headless-shell, BeginFrame, 1920x1080 at 30 fps: a 255-frame clip rendered in 30 s and a 270-frame clip in 27 s. That is about 100-118 ms/frame (my arithmetic). — [HyperFrames issue #8888](https://github.com/heygen-com/hyperframes/issues/8888) (via search summary)
- HyperFrames on Linux, 4-core box, 10 s of 1920x1080: capture took 25.9 s, about 86 ms/frame. That run fell back to screenshot mode, not BeginFrame. — [computingforgeeks HyperFrames Linux guide](https://computingforgeeks.com/install-hyperframes-linux/) (via search summary)
- A BeginFrame spike found that frame control costs about the same as plain screenshots (+4-11 ms p50/p95). A cheaper screenshot (about 5 ms vs 33 ms) was offset by the extra frames needed to settle. This was a DOM-capture workload, not 1080p animation. — [juxtapose issue #145](https://github.com/juxtapose-dev/juxtapose/issues/145) (via search summary)
- Browser video editor, 1,050 frames at 1920x1080, headless Chromium on Railway with no GPU (WebGL on SwiftShader):
  - Before optimisation: about 0.9 s/frame, about 10 min per job.
  - After layer caching: scene medians of 87-165 ms/frame, about 3 min per job.
  - The author calls SwiftShader the dominant remaining cost on CPU servers. — [dev.to: How we cut our browser video renderer's frame time by 80%](https://dev.to/ilovevideoeditor/how-we-cut-our-browser-video-renderers-frame-time-by-80-3db1) (2026)
- A 2026 HyperFrames-vs-Remotion comparison (HyperFrames 0.10.15, Remotion 4.0.548, one worker each, 540x960) explicitly left throughput unmeasured. There is no independent head-to-head speed number. — [pkgpulse](https://www.pkgpulse.com/guides/hyperframes-vs-remotion)

**Remotion**
- Remotion publishes no CPU fps table. It recommends `npx remotion benchmark` to find the best concurrency, defaults to about half the system threads, and warns that too much concurrency makes Chrome throttle. — [Remotion performance docs](https://www.remotion.dev/docs/performance); [Remotion benchmark CLI](https://www.remotion.dev/docs/cli/benchmark)
- An older (2021) data point: a Spotify Wrapped demo fell from about 98 s to about 18 s at concurrency 16. — [Remotion 1.3 blog](https://remotion.dev/blog/1-3)
- Remotion Lambda cost examples (2048 MB, us-east-1, Remotion 4.0.381, default concurrency):

  | Render | Frames | Warm | Cold |
  |---|---|---|---|
  | 1-minute video | 1,440 | $0.017 / 18.91 s | $0.021 / 15.52 s |
  | 10-minute HD video | 14,315 | $0.103 / 56.09 s | $0.108 / 60.98 s |
  | 10 s of 4K | — | $0.013 / 45.28 s | — |

  — [Remotion Lambda cost example](https://www.remotion.dev/docs/lambda/cost-example)

**Native SVG rasterisers**
- resvg-js "resize width" suite, in ops/sec: resvg-js 12, sharp (librsvg) 9, @napi-rs/canvas 7, svg2img (canvg + node-canvas) 6. Hardware and inputs are not stated. — [resvg-js README](https://github.com/thx/resvg-js)
- Running the full W3C suite, librsvg 2.50 took about 13 min 23 s and resvg 0.14 about 42 s. On resvg's own test set, librsvg took about 4 min 05 s and resvg about 2 min 30 s (2021 data). — [Inkscape issue 4809](https://gitlab.com/inkscape/inbox/-/issues/4809) via [Wikimedia Phabricator T40010](https://phabricator.wikimedia.org/T40010) (search summary)
- Conflicting evidence on blur-heavy SVGs: an older resvg README says resvg was slower than librsvg on the blur-heavy Oxygen icons. librsvg uses a box-blur approximation plus multithreading, while resvg used a single-threaded IIR blur. — [resvg 0.7 README](https://docs.rs/crate/resvg/0.7.0/source/README.md)
- JVM and Python renderers (500 iterations, small test SVGs): JairoSVG and JSVG about 4-6 ms per render, CairoSVG about 6-13 ms, EchoSVG 18-170 ms. Image size is not stated, so this is not 1080x1920. — [jairosvg benchmark](https://brunoborges.github.io/jairosvg/benchmark.html)
- ThorVG: the only hard figure is for Lottie, not SVG. Canva reports about 80% faster rendering and 70% less peak memory than rLottie in its iOS video-export pipeline. — [LottieFiles/Canva post](https://lottiefiles.com/blog/working-with-lottie-animations/canva-enhances-ios-rendering-faster-and-efficient-with-thorvg.md)
- Skia canvas bindings, "draw house" benchmark on a Ryzen 5950X: @napi-rs/canvas 37 ops/s, node-canvas 30, skia-canvas 26. Other runs disagree, and these are vendor READMEs. — [@napi-rs/canvas README](https://cdn.jsdelivr.net/npm/@napi-rs/canvas@0.1.96/README.md)

**Encoding (ffmpeg / x264)**
- i7-8700K, all cores, 1920x1080 at 30 fps test clip: x264 ultrafast took about 4.8 s and veryfast about 8.9 s. — [x264-benchmark](https://github.com/cmoore1776/x264-benchmark)
- A 2015 4-core i5 showed poor x264 thread scaling: ultrafast was about 46 s at 2 threads and about 52 s at 4 threads. This is old. — [ffmpeg-user thread](https://lists.ffmpeg.org/pipermail/ffmpeg-user/2015-December/029378.html)

### Inferences
- The baseline of about 100 ms/frame is typical for headless Chrome at 1080p on CPU. No source shows a magic flag that brings a single Chrome worker below about 50 ms/frame at this size without removing work from the page.
- Native rasterisers are plausibly 5-20x faster per frame for flat vector cartoons with no filters (estimate). The cited numbers are all for small or icon-sized SVGs, though. Pixel count scales the cost, and 1080x1920 is about 2 MP.
- Encoding is not the bottleneck. x264 veryfast or ultrafast at 1080p is far faster than real time on a modern 4-core CPU, so 97 s of video should encode in roughly 10-30 s (estimate). It can also run concurrently with capture via a pipe.

### Gaps
- No public benchmark of resvg or ThorVG or Blend2D rendering a full 1080x1920 frame with many paths. The team should benchmark this on its own frames (see the plan below).
- No measured CPU-only fps for Motion Canvas, Revideo, Editly, FFCreator or Manim was found. Revideo is a Motion Canvas fork with server-side rendering, but I found no speed claim for it. — [pkgpulse comparison](https://www.pkgpulse.com/guides/remotion-vs-motion-canvas-vs-revideo-programmatic-video-2026)
- No measured Page.startScreencast throughput for deterministic capture. The puppeteer-capture author argues that screencast and captureScreenshot cannot sync CSS animations to a virtual timeline, so screencast is not a deterministic option. — [puppeteer-capture](https://github.com/alexey-pelykh/puppeteer-capture)

## Which approach could realistically cut a 97 s 1080x1920 render from ~5 minutes to under 1 minute, and what SVG features would we lose?

### Takeaway
No single switch is proven to give 5x. The most realistic path keeps Chrome and combines several cuts:
1. Render only unique frames: characters on twos, and skip held or unchanged frames.
2. Use 3-4 parallel workers.
3. Render static backgrounds once and composite the moving layers in ffmpeg.
4. Remove or bake per-frame SVG filters.

Together these should plausibly reach about 45-75 s without losing SVG features (estimate). A full switch to resvg could go further, but you lose CSS animation and JS, and the engine must emit a static SVG per frame. Remotion Lambda reaches 15-20 s per minute of video for cents, but only after a rewrite to React.

### Cited Findings
- **Parallel chunks.** HyperFrames already splits long videos across N Chrome processes, each rendering a frame range, and concatenates the MP4 chunks with ffmpeg. Video-heavy compositions can time out in parallel, and the fix there is one worker. — [HeyGen research: HTML to video](https://www.heygen.com/research/html-to-video)
- **Unchanged-frame detection.** Each `beginFrame` call returns `hasDamage`, which shows whether the frame changed. HyperFrames' screenshot settings are JPEG, quality 80, `optimizeForSpeed: true`. — [HeyGen research](https://www.heygen.com/research/html-to-video)
- **Too much concurrency.** Remotion warns that too much concurrency can slow renders, and that on Lambda the orchestration overhead can outweigh the gains. — [Remotion performance](https://www.remotion.dev/docs/performance); [Lambda optimizing speed](https://www.remotion.dev/docs/lambda/optimizing-speed)
- **Layer caching.** In one browser renderer, caching rasterised layers by content key and applying transform and opacity at draw time cut per-frame time from 518-1,024 ms to 87-165 ms. DOM-capture calls cost 16-300 ms uncached and about 1-3 ms cached. — [dev.to case study](https://dev.to/ilovevideoeditor/how-we-cut-our-browser-video-renderers-frame-time-by-80-3db1)
- **Pre-render expensive effects.** Remotion advises replacing GPU-dependent effects with precomputed images on cloud machines without a GPU. — [Remotion performance](https://www.remotion.dev/docs/performance)
- **Animating on twos.** Each drawing is held for two frames, so 24 fps needs 12 drawings per second. Anime often goes on threes (8 per second). This halves or thirds the number of unique frames. — [iD Tech](https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean); [Wikipedia: Limited animation](https://www.wikipedia.org/wiki/Limited_animation)
- **resvg feature scope.**
  - Out of scope: animations (no plans to add them), scripting, events, the `a`/`script`/`view`/`cursor` elements, and SVG Tiny 1.2.
  - Static SVG is the target, and SVG 2 support is in progress.
  - "Native text rendering" (system text libraries) is listed as unsupported. Text is converted to paths through its own font handling. — [resvg README](https://github.com/linebender/resvg)
- **resvg-js fonts.** It loads custom fonts (`fontFiles`, `fontBuffers`, `defaultFontFamily`) and outputs PNG only. The WASM build is slower than the native addon. — [resvg-js README](https://github.com/thx/resvg-js)
- **Remotion Lambda reference.** A 1-minute video rendered in about 16-19 s for about $0.02. — [Remotion cost example](https://www.remotion.dev/docs/lambda/cost-example)

### Inferences

**Plan A: keep HyperFrames or Chrome, cut the work.** All figures are estimates.

| Step | Unique frames | Capture time |
|---|---|---|
| Today | 2,910 | ~291 s |
| Characters on twos (sample state at 15 fps, write each frame twice, or encode at 15 fps and let ffmpeg `fps=30` duplicate) | 1,455 | ~145 s |
| + 3-4 workers on 4 cores (likely 2-3x, not 4x, because Chrome itself is multi-threaded and the encoder competes for CPU) | 1,455 | ~50-75 s |
| + removing per-frame filters and huge static background redraws (could shave a further 20-50% per frame) | 1,455 | under 60 s plausible |

- No SVG features are lost.
- The main risks: lip-sync and camera moves at 15 fps look steppy. Keep camera pans and text at 30 fps by compositing them separately, or accept the look. Parallel workers also multiply RAM use.

**Plan B: background plate plus moving layers.**
- Render each scene's static background (sky, ground, buildings, blurred elements) once as a PNG.
- Capture only the character and prop layers on a transparent background.
- Composite with ffmpeg `overlay`.
- Caveat: transparent capture needs PNG, which Remotion says is slower than JPEG. A camera that pans or zooms over the background must then be done as an ffmpeg crop/zoompan or a transform on the plate, not inside the page.
- This shrinks the pixels Chrome repaints per frame, but the per-frame screenshot of a full 1080x1920 surface still costs time (estimate).

**Plan C: native rasteriser (resvg-js or @napi-rs/canvas) driven by the story engine.**
- The engine computes each frame's SVG string in Node (pose, transforms) and renders it with resvg. One process per core gives about 4x parallelism with no browser overhead.
- Pipe raw RGBA frames to ffmpeg rather than PNG to avoid PNG encode cost. resvg-js outputs PNG only, so the Rust crate or a raw-pixel API would be needed (estimate).
- What you lose:
  - CSS animations, transitions and keyframes: the engine must "bake" all motion into attributes per frame.
  - JS-driven GSAP timelines, unless you run GSAP headlessly against a virtual DOM and serialise the result.
  - HTML text layout: wrapping, CSS fonts and line-breaking must be done by you, then rendered as SVG `<text>` with explicit positions.
  - `foreignObject`, CSS blend modes and other CSS-only effects.
- What you keep: SVG filters. From my knowledge (not verified in this session), resvg implements the SVG 1.1 filter primitives, including feGaussianBlur, feTurbulence and feDisplacementMap. Cost per frame is still high for big blurs.

**Plan D: Remotion Lambda or another cloud fan-out.**
- About 15-20 s per minute of 1080p video and about $0.02 per minute (published).
- 5 stories of about 90 s per day is roughly $0.03-0.05 per story, a few dollars a month (estimate). An AWS account and Lambda quotas are needed.
- It would require porting the scenes to React, or replicating the chunked fan-out with HyperFrames workers on any serverless or container platform.

### Gaps
- No source measured how much `hasDamage`-based skipping saves on typical cartoon content.
- No published comparison of resvg vs Chrome on the same 1080x1920 cartoon frame. This is the single most valuable benchmark to run in-house:
  1. Export 20 representative frames as static SVG.
  2. Time `resvg` CLI, resvg-js, and Chrome `beginFrame` on them.
  3. Repeat with filters on and off.
- resvg filter support and its blur performance in current versions were not confirmed from primary docs in this session.

## What are the hidden costs (filters, text layout, fonts, determinism, audio sync)?

### Takeaway
The biggest hidden costs are:
- GPU-style effects (blur, drop-shadow, gradients, box/text-shadow, transforms) being software-rendered on CPU.
- Chrome's BeginFrame determinism path depending on an experimental, Linux-and-headless-shell-only API.
- Fonts and network assets that must be embedded to avoid flaky frames.
- Leaving Chrome moves text layout and CSS motion into your own code.

Audio is cheap if muxed once at the end against a fixed frame-time grid.

### Cited Findings

**Filters and CPU-only rendering**
- Remotion lists `box-shadow`, `text-shadow`, `linear-gradient()`, `radial-gradient()`, `filter: blur()`, `filter: drop-shadow()`, `transform` and many 2D canvas operations as GPU-accelerated, and therefore slow without a GPU. Headless Chromium disables the GPU, causing a "significant slowdown in rendering time" (no figure given). AWS Lambda has no GPU. — [Remotion GPU docs](https://www.remotion.dev/docs/gpu)
- SVG `feGaussianBlur` is slower than CSS blur in Firefox because it runs in linear RGB. This Firefox-specific evidence suggests `color-interpolation-filters="sRGB"` may help; that is my inference, not tested in Chrome. — [Mozilla bug 1583828](https://bugzilla.mozilla.org/show_bug.cgi?id=1583828)
- Chrome's guidance on animating blur notes that both SVG and CSS blurs are convolution filters. Its technique is to pre-render a few blurred versions and cross-fade opacity rather than animating the blur radius. — [Chrome: Animating a blur](https://developer.chrome.com/blog/animated-blur/)
- I found no Chrome-specific benchmarks for feTurbulence or feDisplacementMap cost.

**Determinism**
- HyperFrames requires:
  - `chrome-headless-shell` with these flags: `--deterministic-mode`, `--enable-begin-frame-control`, `--run-all-compositor-stages-before-draw`, `--disable-threaded-animation`, `--disable-threaded-scrolling`, `--disable-checker-imaging`, `--disable-image-animation-resync`, `--enable-surface-synchronization`.
  - `performance.now()` follows the injected `frameTimeTicks`.
  - `waitForFunction` hangs because rAF does not run, so the team replaced it with `setTimeout` polling.
  - A warm-up of `beginFrame` every 33 ms with `noDisplayUpdates`.
  - Times quantised to `Math.round(t*fps)/fps`.
  - No `Date.now()`, no unseeded `Math.random()`, no network fetches at render time. — [HeyGen research](https://www.heygen.com/research/html-to-video)
- Platform support is disputed: HeyGen says the full BeginFrame path works only on Linux, while issue #8888 reports success on Windows. — [HeyGen research](https://www.heygen.com/research/html-to-video); [HyperFrames issue #8888](https://github.com/heygen-com/hyperframes/issues/8888)
- `HeadlessExperimental` is an experimental CDP domain that is not available in `--headless=new`. If chrome-headless-shell is discontinued, BeginFrame goes with it. puppeteer-capture rates this risk as moderate-to-high over 3+ years. — [puppeteer-capture](https://github.com/alexey-pelykh/puppeteer-capture); [CDP HeadlessExperimental](https://chromedevtools.github.io/devtools-protocol/tot/HeadlessExperimental/)
- `<video>` elements are non-deterministic in this mode. HyperFrames pre-extracts every video to JPEG frames with ffmpeg and swaps them in as `<img>` data URIs, so a 5 s clip at 30 fps becomes 150 files. — [HeyGen research](https://www.heygen.com/research/html-to-video)

**Fonts and text**
- HyperFrames rewrites Google Fonts `@import` rules to base64-embedded `@fontsource` copies for determinism. — [HeyGen research](https://www.heygen.com/research/html-to-video)
- Outside the browser, resvg has no "native text rendering". Fonts must be supplied explicitly (`fontFiles`/`fontBuffers`) and there is no HTML or CSS text layout. — [resvg README](https://github.com/linebender/resvg); [resvg-js README](https://github.com/thx/resvg-js)

**Image and encoding settings**
- PNG frames are slower than JPEG but required for transparency. VP8/VP9 (WebM, used for alpha video) is "very slow" to encode. — [Remotion performance](https://www.remotion.dev/docs/performance)
- Sources disagree on JPEG vs PNG speed:
  - Bannerbear finds encoding time nearly equal, so JPEG's gain is transfer size. — [Bannerbear](https://bannerbear.com/blog/ways-to-speed-up-puppeteer-screenshots)
  - A Chromium headless-dev thread says JPEG is considerably faster, and that PNG at compression level 1 with filtering off gave about 2x. — [Chromium headless-dev](https://groups.google.com/a/chromium.org/g/headless-dev/c/aVZw00nzxTU)
  - `optimizeForSpeed` restricts compression to zlib q1. — [ScreenshotOne](https://screenshotone.com/blog/optimize-for-speed-when-rendering-screenshots-in-puppeteer-and-chrome-devtools-protocol)

**Audio and muxing**
- In Remotion, an mp3 audio codec makes the "combining videos" step much faster than AAC, at the cost of QuickTime compatibility. Chunked renders pay an audio-concatenation step. — [Remotion Lambda optimizing speed](https://www.remotion.dev/docs/lambda/optimizing-speed)

### Inferences
- **Bake filters.** Every animated blur, glow or texture should be either:
  - pre-rendered to a PNG at story-build time and placed as an `<image>`, or
  - pre-rendered at a few fixed strengths and cross-faded (Chrome's technique).

  Static filtered decorations should be rasterised once into the background plate. A filter on a large element invalidates the whole region each frame on CPU (estimate).
- **Audio sync.** Render picture silently with frame times quantised to 1/30 s (or 1/15 s for twos). Build the narration, music and SFX mix once with ffmpeg on the same timeline, and mux at the end with `-c:v copy`. Chunked renders should concatenate video chunks first and add audio only once, to avoid AAC priming gaps at chunk joins (estimate, a common ffmpeg practice).
- **Workers and memory.** Each Chrome worker takes significant RAM, roughly several hundred MB at 1080x1920 (estimate). On a 4-core container, 3 workers plus 1 core for the ffmpeg encode is a sensible start. Tune with a `remotion benchmark`-style sweep.
- **Hardware encoders.** GPU encoders (NVENC, QSV, VAAPI) need a GPU or iGPU device in the container. On a CPU-only baseline, `libx264 -preset veryfast` (or `ultrafast` plus a higher CRF) is the pragmatic choice. Encode is not the bottleneck.

### Gaps
- No quantitative per-frame cost found for feTurbulence or feDisplacementMap in Chrome or resvg. Measure in-house by toggling filters on a sample scene.
- WebCodecs encoding in headless Chrome without a GPU: the dev.to case study used WebCodecs H.264 but gave no encode timing. Software WebCodecs is unlikely to beat ffmpeg x264 (inference only).
- No measured render speeds were found for Editly, FFCreator, Manim, Motion Canvas or Revideo.
