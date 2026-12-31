#!/usr/bin/env bash
# One-command setup for a fresh Bible Explainer session. Safe to run again: each step is skipped when already done.
#   bash tools/setup.sh
# Needs the plugin repo attached first (add_repo Eyu-tile/video-studio-claude-plugin) when it is not cloned yet.
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
HOME_DIR="$(dirname "$REPO")"
cd "$HOME_DIR"
t0=$(date +%s)
[ -d video-studio-claude-plugin ] || git clone -q --depth 1 https://github.com/Eyu-tile/video-studio-claude-plugin
VS="$HOME_DIR/video-studio-claude-plugin/plugins/video-studio/bin/vs"
if [ ! -x "$HOME/.cache/video-studio/venv/bin/python" ]; then bash "$VS" setup --ai >/dev/null; fi
ln -sf "$VS" /usr/local/bin/vs 2>/dev/null || true
python3 -c "import vtracer, scipy, yaml, PIL, numpy" 2>/dev/null || python3 -m pip install -q vtracer scipy pyyaml pillow numpy
# vector arms (cast `arms: vector`): OpenCV inpaints the torso behind the erased painted arms (push-pull fill without it)
python3 -c "import cv2" 2>/dev/null || python3 -m pip install -q opencv-python-headless || echo "WARN: opencv not installed"
# warm the HyperFrames CLI and cut every puppet into PNG parts once (renders use these, not the vector art)
(cd "$REPO/video-studio" && npx --yes hyperframes --version >/dev/null 2>&1 || true)
# lip sync (word-aligned mouth shapes); without it puppets fall back to loudness flapping
[ -x "$HOME/.cache/toon/node_modules/.bin/toon" ] || (mkdir -p "$HOME/.cache/toon" && npm install --silent --prefix "$HOME/.cache/toon" @anime-studio/cli@0.6.2 >/dev/null 2>&1 || echo "WARN: lip sync tool not installed")
python3 - "$REPO" <<'EOF'
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(sys.argv[1]) / "tools/svgkit"))
import puppets
names = [p.name for p in puppets.ROOT.iterdir() if (p / "rig.json").exists()]
puppets.ensure_rasters(names)
print(f"puppets ready: {len(names)}")
EOF
# native renderer (tools/fastrender): npm deps + the Rust compositor. Skipped when already built; on any failure
# story.py simply renders with HyperFrames (engine hf), so this never blocks a session.
FR="$REPO/tools/fastrender"
export PATH="$HOME/.cargo/bin:$PATH"
if [ -d "$FR" ]; then
  if ( cd "$FR" && { [ -d node_modules/playwright-core ] || npm ci --no-audit --no-fund >/dev/null 2>&1 || npm i --no-audit --no-fund >/dev/null 2>&1; } \
       && [ -d node_modules/playwright-core ] \
       && { { [ -x rs/target/release/fastraster ] && [ rs/target/release/fastraster -nt rs/src/main.rs ]; } \
            || { command -v cargo >/dev/null && (cd rs && RUSTFLAGS="-C target-cpu=native" cargo build --release -q 2>/dev/null); }; } \
       && [ -x rs/target/release/fastraster ] ); then
    echo "native renderer ready (story.py render/ship use --engine native)"
  else
    echo "native renderer NOT built: renders fall back to HyperFrames (--engine hf)"
  fi
fi
vs doctor 2>&1 | tail -2
echo "setup done in $(( $(date +%s) - t0 ))s"
