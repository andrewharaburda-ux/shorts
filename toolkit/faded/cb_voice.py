"""Generate expressive narration lines with Chatterbox (run with /home/user/cbx/bin/python).
usage: cb_voice.py beats.json outdir   (beats.json: [[key, text], ...])"""
import sys, json, os, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
beats = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
torch.manual_seed(7)
m = ChatterboxTTS.from_pretrained(device="cpu")
for k, text in beats:
    p = f"{out}/{k}.wav"
    if os.path.exists(p): continue
    ex = 1.0 if ("!" in text or "fucking" in text) else 0.8
    w = m.generate(text, exaggeration=ex, cfg_weight=0.3)
    ta.save(p, w, m.sr); print(k, w.shape[-1]/m.sr, flush=True)
