#!/usr/bin/env bash
# One-shot setup for Caption Maker (macOS / Linux).
set -e

echo "==> Caption Maker setup"

# --- prerequisite checks ---
missing=0
check() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "  [x] $1 not found — please install it ($2)"
    missing=1
  else
    echo "  [ok] $1"
  fi
}
check python3 "https://www.python.org/downloads/"
check node "https://nodejs.org/"
check ffmpeg "https://ffmpeg.org/download.html"
if [ "$missing" -eq 1 ]; then
  echo "Install the missing tools above, then re-run ./setup.sh"
  exit 1
fi

# --- python deps ---
echo "==> Installing Python deps (faster-whisper)"
python3 -m pip install -r requirements.txt

# --- node deps ---
echo "==> Installing Remotion deps (this may take a minute)"
( cd remotion && npm install )

echo ""
echo "Done! Try it on the bundled sample:"
echo "  node render.mjs samples/demo.mp4 --transcript samples/demo.json --style karaoke"
