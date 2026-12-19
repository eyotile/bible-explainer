# fframes study: what it means for our render speed (Dec 2026)

**Short answer:** fframes is fast because it never opens a browser. It rasterizes every frame's SVG natively, keeps rasters of the parts that do not change, splits the timeline across all cores and encodes inside its own process. It is MIT licensed, so commercial use is fine. On 4 vCPU, the same idea applied to our scenes (a proof of concept in `tools/fastrender/`) rendered the full 90.9 s x12 video's scene layer in **84–87 s, against 175 s through HyperFrames**, and a 5 s window in **5.3 s against 17.5 s**. Inside the scene area it matched HyperFrames at SSIM 0.991. Our HTML overlays (captions, callouts, verse and end cards) are not drawn natively yet. They are the main remaining work.

## 1. What fframes is and why it's fast

Repo: github.com/dmtrKovalenko/fframes, read at commit HEAD on 2026-12-19. It is a Rust workspace: `fframes` (core), `fframes-media`, `fframes-skia-renderer`, an editor, a native preview player and 20+ examples.

- **The frame model.** A video is a Rust `impl Video` whose `render_frame(frame)` returns an SVG tree built with the `svgr!` macro. Each frame is a pure function of the frame index, which is the same model as our `engine.js`.
- **Rasterizer.** It uses `svgr`/`usvgr`, forks of resvg/usvg 0.51, drawing on the CPU with tiny-skia (SIMD). There is an optional Skia GPU backend (Metal or Vulkan). There is no browser and no DOM.
- **Layer cache (the key trick).** The macro tags each node with a *static hash* when its content cannot change. `SvgrCache` (`cache_capacity`, default 20) keeps rasterized static subtrees between frames, so each frame redraws only what moved. The docs say this outright: "Pure CPU rendering is very slow for mostly any filter, shadows, or gradients so it is important to cache unchanged elements." There is also a separate text-layout cache.
- **Parallelism.** `scheduler.rs` cuts the timeline into at most 128 fixed segments. Each thread (one per logical core, `FFRAMES_NUM_THREADS`) renders contiguous runs, so its caches and decoders stay warm. A thread that finishes early takes half of the slowest thread's remaining segments.
- **Encoding.** libav is linked into the process (`ffmpeg-sys-fframes`). Each segment is encoded as it is rendered and the segments are concatenated without re-encoding (`concatenator.rs`). There are no PNG screenshots and no pipe to a separate ffmpeg.
- **Audio, fonts and text.** Audio is mixed in-process (limiter and de-click). Fonts are loaded into fontdb from the media directory. Captions come from WebVTT.
- **Its claim** is that it is "over 30× faster than Remotion" (`render-bench/vs-remotion`). That figure is for scenes written natively in `svgr!`. Our measured gain on a real composition is smaller (see §3).

## 2. License verdict

**MIT** (`LICENSE.txt`, "Copyright (c) 2025-2026 Dmitriy Kovalenko"; every crate's `Cargo.toml` says `license = "MIT"`).

- Commercial use is allowed, including a monetised faith brand.
- We may use, modify, ship and even copy its code, as long as we keep the copyright and permission notice in any copy of substantial portions.
- It comes with no warranty.
- Its own dependencies are permissive too:
  - resvg/usvg/svgr: Apache-2.0 or MIT
  - tiny-skia: BSD-3
- ffmpeg is LGPL, or GPL when built with x264. That does not restrict the videos we sell.
- **No fframes code was copied into our PoC.** It is our own implementation of the same ideas.

## 3. Where our render time goes

The machine is 4 vCPU (Xeon 2.1 GHz, AVX-512) with 15 GB RAM. `vs hf render` picks 4 workers and BeginFrame capture in chrome-headless-shell with a software GPU.

**x12 render of 10–15 s (150 frames), from HyperFrames' own breakdown:**

| Stage | Time | Notes |
|---|---|---|
| `npx --yes hyperframes` start-up | ~5 s (13 s the first time) | wall 22.3 s against 17.5 s reported |
| compile + audio + probe + setup | 7.2 s | fixed per render |
| **capture** | **7.9 s** | 19 fps, so **≈ 210 ms per frame per Chrome worker** |
| encode | 3.9 s | runs after capture here because `--start/--end` turns off streaming encode; in full renders it overlaps capture |
| Overlay-only capture (scene SVG hidden) | 2.6 s | HTML overlays ≈ ⅓ of capture, SVG scene ≈ ⅔ |
| 3 workers instead of 4 | capture 10.4 s | 4 workers (= `nproc`) is right |

- `--experimental-fast-capture` only engages on macOS with a hardware GPU, so it does nothing here.
- **Full video:** 2727 frames ÷ 19 fps ≈ 143 s of capture, plus fixed costs and the encode tail, gives the 175 s we see.
- **Conclusion:** HyperFrames is capture-bound. The cost is Chrome painting a 1080×1920 SVG with gradients over 2280×3120 rects, blend modes and puppet PNGs, then screenshotting it. Inside Chrome (option a) little is left to gain on this machine: avoiding `npx` saves ~5 s per render.

**Why a naive native renderer is *not* faster:** I rasterized each whole frame SVG with resvg every frame (`naive_worker.mjs`, resvg CLI 0.51).

- It costs 170–430 ms per frame, no better than Chrome.
- About 60% of that is gradient fills on the huge background rects. Even an empty full-frame fill costs ~35 ms in resvg-js.
- The win only comes from fframes' cache idea: don't redraw what didn't change.

## 4. Proof of concept: `tools/fastrender/`

How it works (our code, not fframes code):

1. **`scene.mjs`** runs the composition's own `engine.js` and `renderX` in Node against a light DOM (linkedom), so every pose, lip-sync value, camera move and fx is identical to the browser. It serializes only visible nodes. An id index cut the scene cost from 100 ms to 4–5 ms per frame.
2. **`compose.mjs`** plans each shot:
   - It samples the shot every 1/15 s and classifies each child of each parallax layer as:
     - **static**: rasterized once per shot at the sharpest zoom it is seen at
     - **moving-static**: only its own transform or opacity changes, e.g. the rain sheet, waves and motes; rasterized once and re-projected
     - **live**: puppets, blend-mode grades
   - Puppet `<image>` parts are drawn from images decoded once, with their full transform, instead of being decoded by resvg every frame.
3. **`rs/` (`fastraster`, Rust: resvg 0.51 + tiny-skia):**
   - It keeps the raster cache.
   - It projects cached rasters with a SWAR bilinear source-over kernel for translate+scale moves (2× faster than tiny-skia's `draw_pixmap`), and falls back to tiny-skia when there is rotation.
   - It renders live parts with resvg and streams RGBA straight into ffmpeg.
4. **`render.mjs`:**
   - It splits the frame range into one contiguous chunk per core.
   - Each chunk runs Node → fastraster → ffmpeg (x264 veryfast, CRF 16).
   - The chunks are joined with `-c copy` and `mix.wav` is muxed in.

Run it:
```bash
cd tools/fastrender && npm i && (cd rs && RUSTFLAGS="-C target-cpu=native" cargo build --release)
node render.mjs <project>/svg/build out.mp4 [--start 10 --end 15] [--workers 4]
```

**Results on x12-peter-water.** These cover the SVG scene layer only; HTML overlays are not drawn.

| | HyperFrames (Chrome) | fastrender | Speed-up |
|---|---|---|---|
| 5 s window (10–15 s, 150 frames) | 17.5 s reported (22.3 s wall) | **5.3–5.8 s** wall, everything included | 3.0–4.2× |
| Full video (90.9 s, 2727 frames) | 175 s | **84–87 s** (31–32 fps) | ~2.0× |
| Per frame per worker | ~210 ms capture + encode | layers 45–55 ms + puppets 9–15 ms + live SVG 18–21 ms + scene 4–5 ms + x264 | |

The 5 s window gains more because HyperFrames' fixed ~12 s (npx, compile, audio) weighs more on short clips. Short drafts and re-renders gain the most.

**Visual check** against the HyperFrames render (x264 on both):

| Comparison | Region | SSIM | PSNR |
|---|---|---|---|
| 5 s window | full frame | 0.971 | 25.9 dB (the gap is the missing captions and callouts) |
| 5 s window | scene band y 620–1300 | **0.991** | **40.9 dB** |
| 5 s window | bottom band y 1580–1920 | 0.993 | 35.1 dB |
| Full video vs shipped `peter_master.mp4` | full frame | 0.9705 | |
| Full video vs shipped `peter_master.mp4` | scene band | 0.984 | |

Side by side: `video-studio/research/fframes_poc_side_by_side.jpg`. For frames 30 and 120 it shows HyperFrames | native | 6× amplified difference. Apart from the HTML text, the difference is only anti-aliasing at edges.

A bug found on the way: gradients defined inside a layer's `<defs>` but used at shot level (the vignette). The planner now carries every `<defs>` in the shot into each pass.

## 5. Recommended plan

| Stage | Work | Expected time for an 85 s video |
|---|---|---|
| 0, hours | `vs hf render`: call the installed `hyperframes` binary instead of `npx --yes` | 175 → ~170 s (HyperFrames is at its ceiling on 4 vCPU) |
| 1, 2–3 days | **Native overlays, so the whole video renders without a browser.** `compile.py` also emits each overlay as SVG: captions as per-word sprites (Lilita One with `paint-order` stroke; `text-shadow` as an offset copy), `.xc` callouts, the verse card (EB Garamond, rounded rects, shadow as an offset rect) and the end/comment card. `engine.js` keeps the timing, and the native path applies its transforms and opacities to the cached sprites (fframes' subtree cache again). TTF fonts go into fastraster's fontdb. `story.py render --engine native\|hf`, with native as the default once QA passes. | render **~90–95 s** (overlays are small areas); ship ≈ 201 → **~125 s** |
| 2, 1–2 days | Performance pass: an opaque-copy fast path for far layers; skip regions under opaque layers; split frames across threads inside a worker; composite the paper grain in Rust and encode once (today `story.py` re-encodes the master to add grain); x264 `superfast` per chunk | render **~50–60 s** (~45–55 fps) |
| 3, 1 day | Use the native renderer for `story.py sheet` (12 frames in < 1 s instead of an HF snapshot), the QA keyframes and drafts. Keep HF for `lint`/`check` and as a reference render with an SSIM gate on a few frames. | build loop 20 s → ~5 s |

**Option (c), adopting fframes itself, is not recommended for now.** It would mean rewriting `compile.py` and `engine.js` as Rust `svgr!` code with no HTML at all. That is a full rewrite for roughly the gain the PoC already shows. Its MIT code is worth borrowing later, with the notice kept: the segment scheduler and in-process libav encode.

**Files to change (stages 1–3):**
- `tools/svgkit/compile.py`: SVG overlay emission, a TTF font list, a `meta` entry for the native path
- `tools/svgkit/engine.js`: overlay code writes SVG attributes as well as CSS styles
- `tools/svgkit/story.py`: `render()`/`sheet()` engine switch, grain in the compositor, a reference-SSIM gate in `qa`
- `tools/fastrender/*`: harden it, sample each frame instead of every 1/15 s, add a grayscale post-step
- `tools/setup.sh`: `npm ci` + `cargo build`
- `video-studio/FAST.md`, `LESSONS.md`: document the new render path

## 6. Risks: what the native path loses or must re-implement

- **HTML/CSS overlays** (20 elements in x12, with 1039 distinct overlay states across 2727 frames) are not drawn yet. They depend on:
  - `-webkit-text-stroke` and `paint-order`
  - `text-shadow` and `box-shadow`
  - `border-radius`
  - CSS transforms on each word
  - web fonts (woff2 needs converting to TTF for fontdb)
  - the emoji in the comment card, which needs a colour emoji font and has to be checked in resvg

  Until stage 1 is done, captions need HyperFrames: an overlay-only Chrome pass costs about ⅓ of today's capture.
- **CSS `filter: grayscale()/brightness()`** on the scene (the `grey` fx) needs a colour-matrix step.
- **`getTotalLength()`** (the `map`/`timeline` fx) is missing in linkedom and needs a path-length helper.
- **Sampling.** Static detection samples every 1/15 s, so a change shorter than that could be frozen. The fix is to sample every frame, which is cheap.
- **Rasterizer differences.** tiny-skia and Chrome's Skia differ slightly in anti-aliasing and gradient dithering. The `boil` feTurbulence filter would not match Chrome exactly if used. Blend modes are supported.
- **HyperFrames features** we would have to rebuild if a story ever uses them: video clips, shader transitions, colour-grading attributes, composition variables and HF's audio mixing. Today we mux `mix.wav` as is.
- **Portability.** `target-cpu=native` binaries must be built on each machine (setup.sh). A portable build costs roughly 1.3–2× on the layer draw.
- **Two engines to keep in sync** (HF and native). The SSIM reference gate in QA limits the drift.

## 7. Stage 1 result (built, Dec 2026)

Native engine is the default for `story.py render/ship` (fallback and reference: `--engine hf`).

- **Overlays:** each overlay "unit" (overlay box, caption word, any element engine.js moves with a CSS transform) is
  screenshotted by Chrome once per distinct look, with HyperFrames' own embedded fonts (taken from a one-frame
  `--debug` render), emoji included. Frames carry only the unit's matrix and opacity, read from Chrome's computed styles
  while engine.js poses the page. x12: 316 sprites, overlay pass ~10 s cold, cached afterwards.
- **Delivery:** paper grain is composited per frame and the post is encoded once (the hf path re-encodes the master, ~60 s).
- **Timing fix:** HyperFrames renders frame f at round(f/30·1000)/1000 s; using f/30 put every 6th frame's characters
  one "two" off.

| | hf render | native render | hf ship | native ship | parity (12 frames, full-frame SSIM) | post vs post SSIM |
|---|---|---|---|---|---|---|
| x12-peter-water (90.9 s) | 228 s | **112 s** | 261 s | **151 s** | PASS, mean 0.9941, min 0.9905 | 0.9806 |
| x19-word-flesh (86.3 s, gold callouts, verse words, 🕯️ outro) | 210 s | **125 s** (overlays cold) | 241 s | **156 s** | PASS, mean 0.9950, min 0.9935 | 0.9805 |

Post-vs-post SSIM is lower because both files carry grain and lossy H.264; frame-level parity compares lossless PNGs.
Side by side (HF | native, captions and verse words included): `fastrender_stage1_side_by_side.jpg`.
Native ship includes a 6-frame parity check (HF snapshot, ~25 s) run next to QA.
