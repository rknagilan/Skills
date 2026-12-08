#!/usr/bin/env bash
# One-time tool setup inside the cloud sandbox for Zorp From Orbit.
set -e
command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg) || apt-get install -y -qq ffmpeg
(sudo apt-get install -y -qq fonts-liberation fonts-dejavu fonts-noto-color-emoji || apt-get install -y -qq fonts-liberation fonts-dejavu fonts-noto-color-emoji) >/dev/null 2>&1 || true
pip install -q playwright edge-tts numpy pillow yt-dlp
python -m playwright install --with-deps chromium || python -m playwright install chromium
[ -f /root/.ccr/ca-bundle.crt ] && export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=/root/.ccr/ca-bundle.crt
[ -n "$WOOPSOCIAL_API_KEY" ] && curl -s -o /dev/null -w "woopsocial auth: %{http_code}\n" https://api.woopsocial.com/v1/me -H "Authorization: Bearer $WOOPSOCIAL_API_KEY" || echo "WOOPSOCIAL_API_KEY missing"
echo SETUP_OK
