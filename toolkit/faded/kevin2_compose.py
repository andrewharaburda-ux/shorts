"""Composite rendered Blender frames + word-by-word captions + end card + voice/SFX/music -> MP4."""
import sys, json, re, numpy as np, subprocess, os
sys.path.insert(0, "/home/user/youtube")
from shortlib import *
import shortlib; _cache = shortlib._cache; from PIL import ImageFilter, ImageChops; import random
from PIL import Image, ImageDraw

D = "/home/user/youtube/faded/"
TJ = json.load(open(D+"kevin_t.json")); EV = json.load(open(D+"kevin_ev.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = EV["NF"]
YELLOW = (255, 214, 10)
HOT = {"FADED","FRIED","ROCKET","SEAGULL","HOUSE","MOM","CRAZY","GARY","BUMP","FUCKING","SEAT"}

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
    pill(cv, "TAG YOUR BOY", W/2, 330, (20, 22, 30), WHITE, a*0.92, 58)
    if t > T_END+0.5:
        pill(cv, "FOLLOW FOR MORE", W/2, 450, (245, 197, 66), (20, 20, 20), clamp((t-T_END-0.5)/0.3), 46)

def frame(i):
    t = i/FPS
    fn = D+f"frames/f_{i+1:04d}.png"
    cv = Image.open(fn).convert("RGBA")
    # impact punch at bump + landing
    for t0 in (EV["T_BUMP"], EV["T_LAND"]):
        if t0 <= t < t0+0.35:
            a = 12*(1-(t-t0)/0.35); r = random.Random(i)
            cv = ImageChops.offset(cv, int(r.uniform(-a, a)), int(r.uniform(-a, a)))
    caption(cv, t); endcard(cv, t)
    return cv.convert("RGB")

# ---------------- audio ----------------
au = Audio(DUR)
voice = np.load(D+"kevin_voice.npy")
# original bouncy music: 104 bpm, minor-ish quirky bass + ticks
bpm = 104; beat = 60/bpm
bass = [55.0, 55.0, 65.41, 49.0]
n = int(DUR/beat)
for k in range(n):
    t0 = k*beat
    if k % 2 == 0: au.kick(t0, 0.35)
    au.tick(t0+beat/2, 0.05)
    if k % 4 == 0:
        f0 = bass[(k//4) % 4]; nn = int(beat*3.6*SR); ts = np.arange(nn)/SR
        au.add(np.sin(2*np.pi*f0*ts)*np.exp(-ts*1.2)*0.22 + np.sin(2*np.pi*f0*2*ts)*np.exp(-ts*3)*0.08, t0)
    # plucky marimba melody
    mel = [440, 523.25, 587.33, 523.25, 659.25, 587.33, 523.25, 392.0]
    if k % 2 == 1:
        fq = mel[(k//2) % 8]; nn = int(0.35*SR); ts = np.arange(nn)/SR
        au.add((np.sin(2*np.pi*fq*ts)+0.3*np.sin(4*np.pi*fq*ts))*np.exp(-ts*12)*0.06, t0)
music_level = au.a.copy()
# SFX
sfx = Audio(DUR)
# engine rumble during exterior
t0, t1 = EV["T_D"], EV["T_E"]
nn = int((t1-t0)*SR); rng = np.random.default_rng(5)
rum = Audio._lp(rng.normal(0, 1, nn), 60)*8+0.4*np.sin(2*np.pi*38*np.arange(nn)/SR)
sfx.add(rum*Audio._env(nn, 0.3, 0.3)*0.18, t0)
for tb, v in ((EV["T_BUMP"], 0.8), (EV["T_BUMP"]+6.6/9.0, 0.5)):
    nn = int(0.6*SR); ts = np.arange(nn)/SR
    sfx.add(np.sin(2*np.pi*np.cumsum(70+80*np.exp(-ts*25))/SR)*np.exp(-ts*9)*v, tb)
    sfx.add(Audio._lp(rng.normal(0, 1, nn), 4)*np.exp(-ts*25)*v*0.4, tb)
sfx.whoosh(EV["T_LAUNCH"]+0.35, 0.5)
# rising slide-whistle while he flies up, falling on the way down
tl = EV["T_LAUNCH"]; air = EV["T_LAND"]-0.25-tl
nn = int(air*SR); ts = np.arange(nn)/SR
fq = 500+900*np.sin(np.pi*ts/air)
sfx.add(np.sin(2*np.pi*np.cumsum(fq)/SR)*0.09*Audio._env(nn, 0.1, 0.2), tl)
# landing thud + cheer-ish noise burst
nn = int(0.8*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(60+60*np.exp(-ts*20))/SR)*np.exp(-ts*7)*0.9, EV["T_LAND"])
nn = int(2.2*SR); ts = np.arange(nn)/SR
cheer = Audio._lp(rng.normal(0, 1, nn), 3)-Audio._lp(rng.normal(0, 1, nn), 30)
sfx.add(cheer*Audio._env(nn, 0.25, 1.2)*0.25*(1+0.3*np.sin(2*np.pi*6*ts)), EV["T_LAND"]+0.15)

def boom(t0, v=0.9):
    nn = int(1.2*SR); ts = np.arange(nn)/SR
    s_ = np.sin(2*np.pi*np.cumsum(55+140*np.exp(-ts*18))/SR)*np.exp(-ts*3.2)
    s_ += 0.5*np.tanh(3*np.sin(2*np.pi*110*ts))*np.exp(-ts*6)
    sfx.add(s_*v, t0)
def squawk(t0, v=0.35):
    for k_ in range(3):
        nn = int(0.28*SR); ts = np.arange(nn)/SR
        fq = 1400+500*np.sin(2*np.pi*7*ts)-900*ts/0.28
        car = np.sign(np.sin(2*np.pi*np.cumsum(fq)/SR))*0.5+np.sin(2*np.pi*np.cumsum(fq*2.01)/SR)*0.3
        sfx.add(Audio._lp(car, 3)*np.sin(np.pi*ts/0.28)**0.5*v, t0+k_*0.31)
def creak(t0, dur=0.32, v=0.18):
    nn = int(dur*SR); ts = np.arange(nn)/SR
    pulses = (np.sin(2*np.pi*np.cumsum(35+40*ts/dur)/SR) > 0.97).astype(float)
    sfx.add(Audio._lp(pulses*rng.normal(0, 1, nn), 2)*v*4, t0)
def wordtime(key_, word):
    for t0_, t1_, w_ in words:
        if t0_ >= S[key_]-0.01 and t0_ <= E[key_] and w_.strip(".,!?").upper() == word: return t0_
    return S[key_]
boom(wordtime("b1", "FADED"), 0.9)
creak(S["b2"]+0.55)
sfx.whoosh(EV["T_LAUNCH"]+0.6, 0.7)
squawk(E["b6"]-0.05)
boom(wordtime("b7", "HOUSE"), 0.6)
boom(wordtime("b10", "GARY"), 1.0)
nn = int(3.0*SR); ts = np.arange(nn)/SR
roar = Audio._lp(rng.normal(0, 1, nn), 2)-Audio._lp(rng.normal(0, 1, nn), 25)
sfx.add(roar*Audio._env(nn, 0.15, 1.5)*0.3*(1+0.4*np.sin(2*np.pi*5*ts)), EV["T_F"])

class M:  # wrapper so shortlib.mix ducks music+sfx under voice
    pass
m = M(); m.a = music_level/np.max(np.abs(music_level))*0.5 + sfx.a[:len(music_level)]
wav = D+"kevin.wav"
mix(m, voice, wav, duck=0.45, music_level=0.75)

if "--still" in sys.argv:
    for s in map(float, sys.argv[sys.argv.index("--still")+1:]):
        frame(int(s*FPS)).save(D+f"comp_{s}.png")
    sys.exit()
out = "/home/user/youtube/shorts/faded_bus.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                      "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest",
                      "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(NF-1):
    p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait(); print("wrote", out)
