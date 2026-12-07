#!/usr/bin/env bash
# One-time tool setup inside the cloud sandbox.
set -e
command -v ffmpeg >/dev/null || (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg) || apt-get install -y -qq ffmpeg
pip install -q playwright edge-tts numpy
python -m playwright install --with-deps chromium || python -m playwright install chromium
[ -f /root/.ccr/ca-bundle.crt ] && export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=/root/.ccr/ca-bundle.crt
[ -n "$WOOPSOCIAL_API_KEY" ] && curl -s -o /dev/null -w "woopsocial auth: %{http_code}
" https://api.woopsocial.com/v1/me -H "Authorization: Bearer $WOOPSOCIAL_API_KEY" || echo "WOOPSOCIAL_API_KEY missing"
echo SETUP_OK
