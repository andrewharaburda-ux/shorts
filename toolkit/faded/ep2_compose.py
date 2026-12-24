"""Composite rendered Blender frames + word-by-word captions + end card + voice/SFX/music -> MP4."""
import sys, json, re, numpy as np, subprocess, os
sys.path.insert(0, "/home/user/youtube")
from shortlib import *
import shortlib; _cache = shortlib._cache; from PIL import ImageFilter, ImageChops; import random
from PIL import Image, ImageDraw

D = "/home/user/youtube/faded/ep2/"
TJ = json.load(open(D+"t.json")); EV = json.load(open(D+"ev.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = EV["NF"]
YELLOW = (255, 214, 10)
HOT = {"FRIED","NUGGET","BARB","ONE","FOOD","FIGHT","SILENT","TYLER","FAN","MACHINE","GUN","DALE","WHISTLE","CRAZY","MOUTH","TEN","10","FUCKING"}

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
        pill(cv, "FOLLOW FOR EP. 3", W/2, 450, (245, 197, 66), (20, 20, 20), clamp((t-T_END-0.5)/0.3), 46)

def frame(i):
    t = i/FPS
    fn = D+f"frames/f_{i+1:04d}.png"
    cv = Image.open(fn).convert("RGBA")
    # impact punch at bump + landing
    for t0 in (EV["T_HIT"], EV["T_CHIT"]):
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
# Barb yell: boom on ONE
boom(wordtime("b2", "ONE"), 0.7)
# jump on table: boing
nn = int(0.35*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(180+500*ts/0.35)/SR)*np.exp(-ts*5)*0.25, EV["T_JUMP"])
boom(wordtime("b4", "FIGHT"), 1.0)
# dead silence: crickets
for k_ in range(6):
    tc = S["b5"]+0.2+k_*0.27; nn = int(0.09*SR); ts = np.arange(nn)/SR
    sfx.add(np.sin(2*np.pi*4300*ts)*(np.sin(2*np.pi*60*ts) > 0)*np.sin(np.pi*ts/0.09)*0.06, tc)
# throw whoosh + clang into the fan
sfx.whoosh(EV["T_THROW"], 0.6)
nn = int(0.9*SR); ts = np.arange(nn)/SR
clang = sum(np.sin(2*np.pi*fq*ts)*np.exp(-ts*dk) for fq, dk in ((523, 4), (1187, 6), (2210, 9)))
sfx.add(clang*0.18, EV["T_HIT"]); noise(EV["T_HIT"], 0.3, 1, 0.4, 0.002, 0.25)
# fan whir speeding up
t0 = EV["T_HIT"]; dur = 6.0; nn = int(dur*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(30+20*np.minimum(1, ts))/SR)*Audio._lp(rng.normal(0, 1, nn), 8)*3*Audio._env(nn, 0.2, 1.5)*0.12, t0)
# machine-gun nugget pops
tt = EV["T_HIT"]+0.1
while tt < S["b8"]:
    nn = int(0.05*SR); ts = np.arange(nn)/SR
    sfx.add(Audio._lp(rng.normal(0, 1, nn), 1)*np.exp(-ts*90)*0.35, tt); tt += rng.uniform(0.05, 0.09)
# bonk on the whistle + squeak
nn = int(0.4*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(420*np.exp(-ts*4))/SR)*np.exp(-ts*8)*0.5, EV["T_CHIT"])
nn = int(0.45*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*(2900*ts+20*np.sin(2*np.pi*30*ts)))*Audio._env(nn, 0.01, 0.1)*0.15, EV["T_CHIT"]+0.05)
# crowd roar
nn = int(5.0*SR); ts = np.arange(nn)/SR
roar = Audio._lp(rng.normal(0, 1, nn), 2)-Audio._lp(rng.normal(0, 1, nn), 25)
sfx.add(roar*Audio._env(nn, 0.3, 1.5)*0.32*(1+0.4*np.sin(2*np.pi*5*ts)), S["b9"]+0.4)
# Barb hop: rising boing, landing thud, gulp
nn = int(0.5*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(220+700*ts/0.5)/SR)*np.exp(-ts*3)*0.2, EV["T_HOP"])
boom(EV["T_HOPL"], 0.6)
nn = int(0.25*SR); ts = np.arange(nn)/SR
sfx.add(np.sin(2*np.pi*np.cumsum(300-200*ts/0.25)/SR)*np.sin(np.pi*ts/0.25)*0.3, EV["T_CATCH"])
tp = S["b11"]+0.15
for fq, d in ((1318.5, 0), (1760, 0.12)):
    nn = int(1.2*SR); ts = np.arange(nn)/SR
    sfx.add((np.sin(2*np.pi*fq*ts)+0.4*np.sin(2*np.pi*fq*2.76*ts))*np.exp(-ts*3.5)*0.14, tp+d)
# music drops out for the dead silence
i0, i1 = int((S["b5"]-0.05)*SR), int((E["b5"]+0.1)*SR)
music_level[i0:i1] *= 0.0

class M:  # wrapper so shortlib.mix ducks music+sfx under voice
    pass
m = M(); m.a = music_level/np.max(np.abs(music_level))*0.5 + sfx.a[:len(music_level)]
wav = D+"ep2.wav"
mix(m, voice, wav, duck=0.45, music_level=0.75)

if "--still" in sys.argv:
    for s in map(float, sys.argv[sys.argv.index("--still")+1:]):
        frame(int(s*FPS)).save(D+f"comp_{s}.png")
    sys.exit()
out = "/home/user/youtube/shorts/fried_ep2_nuggets.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                      "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest",
                      "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(NF-1):
    p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait(); print("wrote", out)
