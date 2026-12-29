#!/bin/bash
# Installs what the videos need. Run once per machine.
set -e; cd "$(dirname "$0")/lib"
npm install --no-save --no-audit --no-fund --prefix . three@0.170.0
pip install --break-system-packages numpy scipy soundfile sherpa-onnx playwright
python3 -c "from playwright.sync_api import sync_playwright as p
with p() as q: q.chromium.launch().close()" 2>/dev/null || python3 -m playwright install chromium
command -v ffmpeg >/dev/null || echo "ffmpeg is missing: install it too"
# speech checker (Whisper small.en) so every line gets transcribed and compared to the script
[ -d whisper ] || { mkdir -p whisper; curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.en.tar.bz2 | tar xj -C whisper || { rm -rf whisper; echo "Whisper model not downloaded: lines won't be checked"; }; }
