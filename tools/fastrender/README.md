# fastrender: the native render engine for svgkit stories

`story.py render|ship` use this by default once `bash tools/setup.sh` has built it; `--engine hf` uses HyperFrames.
Background, design and measurements: `video-studio/research/fframes_render_speed.md`.

| File | Job |
|---|---|
| `scene.mjs` | runs the composition's own `engine.js` in Node (linkedom) and serializes the posed SVG |
| `compose.mjs` | per shot: static layer runs rasterized once, moving-only parts re-projected, puppets and the rest live |
| `rs/` (`fastraster`) | Rust compositor (resvg + tiny-skia + SWAR projection kernel); RGBA frames to ffmpeg |
| `overlays.mjs` | HTML overlays (captions, callouts, stickers, verse/end/comment cards): Chrome screenshots each look once with HyperFrames' fonts; frames carry matrix + opacity |
| `fonts.mjs` | HyperFrames' embedded @font-face set (one-frame debug render, cached in `~/.cache/fastrender`) |
| `render.mjs` | driver: overlay pass, one chunk per core, `-c copy` join, `mix.wav` muxed |
| `parity.mjs` | N frames HF snapshot vs native, full-frame SSIM gate (0.98) |
| `naive_worker.mjs`, `overlay_states.mjs` | research baselines only |

```bash
node tools/fastrender/render.mjs <project>/svg/build out.mp4 [--start s --end s] [--workers n] [--fps 30]
node tools/fastrender/parity.mjs <project>/svg/build [--n 8] [--at 1.5,40] [--min 0.98]
```

Motion blur: `--samples n --shutter s` gives up to n sub-frames per frame, summed in linear light by fastraster. It is adaptive:
only frames whose layers or puppet parts travel more than `--adapt` px (default 4; 0 = every frame) over the shutter get
sub-frames, about one per `--step` px (default 3). `story.py` passes these from the story's `motion_blur:` key.
Cinematic stories (`motion_preset: cinematic`) also send `"aff"` (rotated/skewed parts use fastraster's affine kernel),
pre-blurred depth-of-field layers and a per-shot whip `"blur"`.

Caches live in `<build>/.fastrender-cache/` (git-ignored with the build): static layer SVGs, overlay frames, sprites.
They are keyed by content, so a rebuild after a YAML edit only re-captures what changed.

Limits (use `--engine hf`; `ship` runs a 6-frame parity check and re-renders with hf on a FAIL):
- overlays whose inside changes every frame (the Pip guide puppet, map/timeline line draws, counters, typing) are
  correct but captured once per frame, so they cost Chrome time again;
- HyperFrames-only features svgkit does not emit today: video clips, shader transitions, colour-grading attributes;
- `fastraster` is built with `-C target-cpu=native`: rebuild on each machine (setup.sh does).
