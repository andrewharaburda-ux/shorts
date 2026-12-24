"""Composite rendered Blender frames + word-by-word captions + end card + voice/SFX/music -> MP4."""
import sys, json, re, numpy as np, subprocess, os
sys.path.insert(0, "/home/user/youtube")
from shortlib import *
import shortlib; _cache = shortlib._cache; from PIL import ImageFilter, ImageChops; import random
from PIL import Image, ImageDraw

D = "/home/user/youtube/faded/ep1/"
TJ = json.load(open(D+"t.json")); EV = json.load(open(D+"ev.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = EV["NF"]
YELLOW = (255, 214, 10)
HOT = {"FRIED","PRUITT","ONE","ONLY","BOX","HELL","YEAH","VOLCANO","ROOF","SCHOOL","DALE","WHISTLE","CANNONBALL","CONVERTIBLE","AIRBAGS","CRAZY","FOAM","PLUS","TYLER","FUCKING"}

# word timings: spread each beat's words over its clip, weighted by length (+pause after punctuation)
words = []
for k in TJ["order"]:
    ws = TJ["text"][k].replace("...", "… ").split()
    wts = [len(w)+2+(3 if w[-1] in ".,…" else 0) for w in ws]
    tot = sum(wts); t = S[k]; span = E[k]-S[k]
    for w, wt in zip(ws, wts):
        d = span*wt/tot
        words.append((t, t+d, w.strip("…").upper()+("..." if w.endswith("…") else "")))
        t += d

def stroke_word(txt, size, col):
    key = ("sw", txt, size, col)
    if key in _cache: return _cache[key]
    f = font(FB, size); b = f.getbbox(txt); w, h = b[2]-b[0]+60, b[3]-b[1]+60
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.text((30-b[0], 34-b[1]), txt, font=f, fill=(0, 0, 0, 150), stroke_width=12, stroke_fill=(0, 0, 0, 150))
    im = im.filter(ImageFilter.GaussianBlur(3)); dr = ImageDraw.Draw(im)
    dr.text((30-b[0], 30-b[1]), txt, font=f, fill=col+(255,), stroke_width=9, stroke_fill=(0, 0, 0, 255))
    _cache[key] = im; return im

def caption(cv, t):
    for i, (t0, t1, w) in enumerate(words):
        nxt = words[i+1][0] if i+1 < len(words) else t1+0.4
        if t0 <= t < min(nxt, t1+0.35):
            p = (t-t0)/0.18
            sc = 0.75+0.25*eback(p)
            base = w.strip(".,!?…\u2019'")
            col = YELLOW if (w in HOT or base in HOT) else WHITE
            img = stroke_word(w, 150, col)
            if img.width > 1000: img = img.resize((1000, int(img.height*1000/img.width)))
            put(cv, img, W/2, 1240, sc)

T_END = EV["T_END"]
def endcard(cv, t):
    if t < T_END: return
    a = clamp((t-T_END)/0.3)
    pill(cv, "SEND THIS TO YOUR BOY", W/2, 330, (20, 22, 30), WHITE, a*0.92, 54)
    if t > T_END+0.5:
        pill(cv, "FOLLOW FOR EP. 2", W/2, 450, (245, 197, 66), (20, 20, 20), clamp((t-T_END-0.5)/0.3), 46)

def frame(i):
    t = i/FPS
    fn = D+f"frames/f_{i+1:04d}.png"
    cv = Image.open(fn).convert("RGBA")
    # impact punch at bump + landing
    for t0 in (EV["T_BLOW"], EV["T_LAND"]):
        if t0 <= t < t0+0.35:
            a = 12*(1-(t-t0)/0.35); r = random.Random(i)
            cv = ImageChops.offset(cv, int(r.uniform(-a, a)), int(r.uniform(-a, a)))
    caption(cv, t); endcard(cv, t)
    return cv.convert("RGB")

# ---------------- audio ----------------
au = Audio(DUR)
voice = np.load(D+"voice.npy")
bpm = 108; beat = 60/bpm
bass = [55.0, 65.41, 49.0, 58.27]
mel = [523.25, 659.25, 587.33, 523.25, 783.99, 659.25, 587.33, 440.0]
for k in range(int(DUR/beat)):
    t0 = k*beat
    if k % 2 == 0: au.kick(t0, 0.35)
    au.tick(t0+beat/2, 0.05)
    if k % 4 == 0:
        f0 = bass[(k//4) % 4]; nn = int(beat*3.6*SR); ts = np.arange(nn)/SR
        au.add(np.sin(2*np.pi*f0*ts)*np.exp(-ts*1.2)*0.22 + np.sin(2*np.pi*f0*2*ts)*np.exp(-ts*3)*0.08, t0)
    if k % 2 == 1:
        fq = mel[(k//2) % 8]; nn = int(0.35*SR); ts = np.arange(nn)/SR
        au.add((np.sin(2*np.pi*fq*ts)+0.3*np.sin(4*np.pi*fq*ts))*np.exp(-ts*12)*0.06, t0)
music_level = au.a.copy()
sfx = Audio(DUR); rng = np.random.default_rng(5)
def boom(t0, v=0.9):
    nn = int(1.2*SR); ts = np.arange(nn)/SR
    s_ = np.sin(2*np.pi*np.cumsum(55+140*np.exp(-ts*18))/SR)*np.exp(-ts*3.2)
    s_ += 0.5*np.tanh(3*np.sin(2*np.pi*110*ts))*np.exp(-ts*6)
    sfx.add(s_*v, t0)
def wordtime(key_, word):
    for t0_, t1_, w_ in words:
        if t0_ >= S[key_]-0.01 and t0_ <= E[key_] and w_.strip(".,!?").upper() == word: return t0_
    return S[key_]
def noise(t0, dur, lp, v, a=0.05, r=0.3):
    nn = int(dur*SR); sfx.add(Audio._lp(rng.normal(0, 1, nn), lp)*Audio._env(nn, a, r)*v, t0)
boom(wordtime("b1", "FRIED"), 0.9)
# box pour: sandy hiss
noise(EV["T_DUMP"]-0.1, 1.3, 1, 0.12)
boom(wordtime("b6", "HELL"), 0.7)
# volcano rumble building
t0 = EV["T_V"]; dur = EV["T_BLOW"]-t0; nn = int(dur*SR); ts = np.arange(nn)/SR
rum = Audio._lp(rng.normal(0, 1, nn), 40)*6*(ts/dur)**1.5 + 0.3*np.sin(2*np.pi*42*ts)*(ts/dur)
sfx.add(rum*0.25, t0)
# Pruitt dive: cartoon slide down
nn = int(0.4*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(900-700*ts/0.4)/SR)*0.08*np.sin(np.pi*ts/0.4), EV["T_DIVE"]-0.45)
# BLOW: big explosion + launch whoosh + debris
boom(EV["T_BLOW"], 1.2); noise(EV["T_BLOW"], 1.5, 3, 0.5, 0.005, 1.2)
sfx.whoosh(EV["T_LAUNCH"]+0.1, 0.8)
# rising slide whistle up, wind while high
nn = int(1.6*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(500+1100*ts/1.6)/SR)*0.09*Audio._env(nn, 0.05, 0.3), EV["T_LAUNCH"]+0.2)
noise(EV["T_X1"], EV["T_LAND"]-EV["T_X1"]-0.2, 30, 0.35, 0.5, 0.5)
# coach whistle x2
for k_, tw in enumerate((S["b10"]+0.35, S["b10"]+0.75)):
    nn = int(0.32*SR); ts = np.arange(nn)/SR
    trill = np.sin(2*np.pi*(2950*ts+18*np.sin(2*np.pi*28*ts)))
    sfx.add(trill*0.18*Audio._env(nn, 0.01, 0.06), tw)
# falling whistle into the car
tf = S["b11"]+0.5; dur = EV["T_LAND"]-tf; nn = int(dur*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(1400-1000*ts/dur)/SR)*0.08*Audio._env(nn, 0.1, 0.05), tf)
# landing crash + airbag pops
boom(EV["T_LAND"], 1.1); noise(EV["T_LAND"], 0.6, 2, 0.5, 0.003, 0.5)
for k_ in range(2): noise(EV["T_LAND"]+0.08+k_*0.06, 0.15, 1, 0.5, 0.002, 0.12)
# crowd roar
nn = int(5.0*SR); ts = np.arange(nn)/SR
roar = Audio._lp(rng.normal(0, 1, nn), 2)-Audio._lp(rng.normal(0, 1, nn), 25)
sfx.add(roar*Audio._env(nn, 0.4, 1.5)*0.32*(1+0.4*np.sin(2*np.pi*5*ts)), S["b12"]+0.9)
# "A plus": ding
tp = S["b14"]+0.35
for fq, d in ((1318.5, 0), (1760, 0.12)):
    nn = int(1.2*SR); ts = np.arange(nn)/SR
    sfx.add((np.sin(2*np.pi*fq*ts)+0.4*np.sin(2*np.pi*fq*2.76*ts))*np.exp(-ts*3.5)*0.14, tp+d)

class M:  # wrapper so shortlib.mix ducks music+sfx under voice
    pass
m = M(); m.a = music_level/np.max(np.abs(music_level))*0.5 + sfx.a[:len(music_level)]
wav = D+"ep1.wav"
mix(m, voice, wav, duck=0.45, music_level=0.75)

if "--still" in sys.argv:
    for s in map(float, sys.argv[sys.argv.index("--still")+1:]):
        frame(int(s*FPS)).save(D+f"comp_{s}.png")
    sys.exit()
out = "/home/user/youtube/shorts/fried_ep1_volcano.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                      "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest",
                      "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(NF-1):
    p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait(); print("wrote", out)
