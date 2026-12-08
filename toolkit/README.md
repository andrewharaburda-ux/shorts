# Shorts toolkit

Scripts that render the channel's Shorts (1080x1920, 30fps).

- `shortlib.py`: drawing, audio, TTS narration (Kokoro), and the narrated-Short builder
- `asmrlib.py`: helpers for the ASMR/physics videos
- `racelib.py`: bar-chart race builder
- One script per video, e.g. `python3 ball_escape15.py` writes `shorts/ball_escape15.mp4`

Needs: python3, numpy, pillow, ffmpeg, kokoro-onnx (voice model files go in `voice/`: kokoro `model.onnx` + `voices.npz`, downloaded from Hugging Face).
