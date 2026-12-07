#!/usr/bin/env bash
# One-time tool setup inside the cloud sandbox.
set -e
command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg) || apt-get install -y -qq ffmpeg
pip install -q playwright edge-tts numpy
python -m playwright install --with-deps chromium || python -m playwright install chromium
echo SETUP_OK
