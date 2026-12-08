"""Reusable toolkit for 'True Money Stories' vertical Shorts (1080x1920)."""
import numpy as np, subprocess, random, wave, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FSI = "/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf"
GOLD=(245,197,66); WHITE=(245,245,240); RED=(239,68,68); GREEN=(52,211,153); GRAY=(148,160,184); NAVY=(8,12,24)

_fonts={}
def font(p,s):
    if (p,s) not in _fonts: _fonts[(p,s)]=ImageFont.truetype(p,s)
    return _fonts[(p,s)]

def _make_bg():
    yy,xx=np.mgrid[0:H,0:W]
    d=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.42)/H)**2)
    g=np.clip(1-d*1.6,0,1)[...,None]
    bg=np.array([8,12,24])*(1-g)+np.array([22,34,62])*g
    bg=bg+np.random.default_rng(1).normal(0,3.5,(H,W,1))
    return Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).convert("RGBA")
BG=_make_bg()

def clamp(x,a=0,b=1): return max(a,min(b,x))
def eout(p): p=clamp(p); return 1-(1-p)**3
def eback(p):
    p=clamp(p); c1=1.70158; c3=c1+1
    return 1+c3*(p-1)**3+c1*(p-1)**2

_cache={}
def text_img(txt,fp,size,color):
    k=(txt,fp,size,color)
    if k in _cache: return _cache[k]
    f=font(fp,size); b=f.getbbox(txt); w,h=b[2]-b[0]+40,b[3]-b[1]+40
    sh=Image.new("RGBA",(w,h),(0,0,0,0))
    ImageDraw.Draw(sh).text((24-b[0],26-b[1]),txt,font=f,fill=(0,0,0,170))
    sh=sh.filter(ImageFilter.GaussianBlur(6))
    im=Image.new("RGBA",(w,h),(0,0,0,0))
    ImageDraw.Draw(im).text((20-b[0],20-b[1]),txt,font=f,fill=color+(255,))
    _cache[k]=Image.alpha_composite(sh,im); return _cache[k]

def put(canvas,img,cx,cy,scale=1.0,alpha=1.0):
    if alpha<=0.01: return
    if abs(scale-1)>0.01:
        img=img.resize((max(1,int(img.width*scale)),max(1,int(img.height*scale))),Image.BILINEAR)
    if alpha<0.99:
        img=img.copy(); img.putalpha(img.getchannel("A").point(lambda v:int(v*alpha)))
    canvas.alpha_composite(img,(int(cx-img.width/2),int(cy-img.height/2)))

def fade(t,t_in,t_out,fi=0.3,fo=0.25): return clamp((t-t_in)/fi)*clamp((t_out-t)/fo)

def T(canvas,t,txt,cy,t_in,t_out,size=100,color=WHITE,fp=FB,pop=True,cx=W/2):
    """Text that pops (or slides up) in at t_in and fades out at t_out."""
    if t<t_in or t>t_out: return
    p=(t-t_in)/0.35; a=clamp(p*2.5)*clamp((t_out-t)/0.25)
    s=(0.7+0.3*eback(p)) if pop else 1.0
    dy=0 if pop else (1-eout(p))*40
    put(canvas,text_img(txt,fp,size,color),cx,cy+dy,s,a)

def pill(canvas,txt,cx,cy,fill,tcol,alpha,size=40):
    if alpha<=0.01: return
    f=font(FB,size); b=f.getbbox(txt); w=b[2]-b[0]+56; h=b[3]-b[1]+34
    im=Image.new("RGBA",(w,h),(0,0,0,0)); dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=fill+(int(255*alpha),))
    dr.text((28-b[0],17-b[1]),txt,font=f,fill=tcol+(int(255*alpha),))
    canvas.alpha_composite(im,(int(cx-w/2),int(cy-h/2)))

def flash(canvas,t,t0,color=RED,dur=0.7,strength=0.38):
    if t0<=t<t0+dur:
        a=strength*(1-(t-t0)/dur); canvas.alpha_composite(Image.new("RGBA",(W,H),color+(int(255*a),)))

def shake(img,t,t0,dur=2.5,amp=16):
    if t0<=t<t0+dur:
        a=amp*(1-(t-t0)/dur); r=random.Random(int(t*FPS))
        return ImageChops.offset(img,int(r.uniform(-a,a)),int(r.uniform(-a,a)))
    return img

def brand(canvas): pill(canvas,"TRUE MONEY STORIES",W/2,250,(30,44,78),GOLD,1.0,34)

# ---------------- audio ----------------
SR=44100
class Audio:
    def __init__(self,dur): self.dur=dur; self.N=int(SR*dur); self.a=np.zeros(self.N)
    def add(self,sig,start):
        i=int(start*SR); n=min(len(sig),self.N-i)
        if n>0: self.a[i:i+n]+=sig[:n]
    @staticmethod
    def _env(n,a,r):
        e=np.ones(n); ai,ri=int(a*SR),int(r*SR)
        if ai: e[:ai]=np.linspace(0,1,ai)
        if ri: e[-ri:]=np.linspace(1,0,ri)
        return e
    @staticmethod
    def _lp(x,k): return np.convolve(x,np.ones(k)/k,mode="same")
    def pad(self,freqs,t0,t1,vol=0.1):
        n=int((t1-t0)*SR); ts=np.arange(n)/SR; s=np.zeros(n)
        for f in freqs:
            for det in (-0.6,0.6): s+=np.sin(2*np.pi*(f+det)*ts)+0.3*np.sin(4*np.pi*(f+det)*ts)
        s*=0.75+0.25*np.sin(2*np.pi*0.25*ts)
        self.add(self._lp(s,12)*self._env(n,1.5,1.5)*vol/len(freqs),t0)
    def kick(self,t0,v=0.5):
        n=int(0.45*SR); ts=np.arange(n)/SR; f=50+90*np.exp(-ts*30)
        self.add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-ts*8)*v,t0)
    def tick(self,t0,v=0.08):
        n=int(0.04*SR); s=np.random.default_rng(int(t0*100)).normal(0,1,n); s=s-self._lp(s,4)
        self.add(s*np.exp(-np.arange(n)/SR*120)*v,t0)
    def whoosh(self,t0,v=0.25):
        n=int(0.6*SR); s=self._lp(np.random.default_rng(int(t0*7)).normal(0,1,n),6)
        self.add(s*np.sin(np.linspace(0,np.pi,n))**2*v,t0-0.35)
    def impact(self,t0,v=0.9):
        n=int(2.0*SR); ts=np.arange(n)/SR
        boom=np.sin(2*np.pi*np.cumsum(40+60*np.exp(-ts*6))/SR)*np.exp(-ts*2.2)
        nz=self._lp(np.random.default_rng(3).normal(0,1,n),3)*np.exp(-ts*9)*0.5
        sw=np.sin(2*np.pi*np.cumsum(900*np.exp(-ts*2.5)+50)/SR)*np.exp(-ts*1.5)*0.25
        self.add((boom+nz+sw)*v,t0)
    def bell(self,t0,v=0.15):
        n=int(1.5*SR); ts=np.arange(n)/SR
        self.add((np.sin(2*np.pi*1318.5*ts)+0.6*np.sin(2*np.pi*1975.5*ts)+0.4*np.sin(2*np.pi*2637*ts))*np.exp(-ts*4)*v,t0)
    def save(self,path):
        tt=np.arange(self.N)/SR; a=self.a*np.minimum(1,(self.dur-tt)/1.5)
        a=a/np.max(np.abs(a))*0.8
        with wave.open(path,"wb") as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
            wf.writeframes((a*32767).astype(np.int16).tobytes())

def render(frame,dur,wav,out,stills_prefix=None):
    """python3 script.py --still 1.5 10 ...  -> preview PNGs; otherwise renders the MP4."""
    if "--still" in sys.argv:
        for s in map(float,sys.argv[sys.argv.index("--still")+1:]): frame(s).save(f"{stills_prefix}{s}.png")
        return
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-i",wav,"-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",
        "-profile:v","high","-level","4.1","-g","60","-bsf:v","h264_metadata=sample_aspect_ratio=1/1","-af","loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print("rendered",out,"rc",p.returncode)

# ---------------- narration (Kokoro TTS) ----------------
VOICE_DIR="/home/user/youtube/voice/"
_tts=None
def tts(text,voice="bm_george",speed=1.0):
    """Synthesize text -> mono float array at SR (44.1k). Cached on disk."""
    import hashlib, os, soundfile as sf
    global _tts
    key=hashlib.md5(f"{voice}|{speed}|{text}".encode()).hexdigest()
    path=VOICE_DIR+f"cache/{key}.wav"
    if not os.path.exists(path):
        if _tts is None:
            from kokoro_onnx import Kokoro
            _tts=Kokoro(VOICE_DIR+"model.onnx",VOICE_DIR+"voices.npz")
        os.makedirs(VOICE_DIR+"cache",exist_ok=True)
        a,sr=_tts.create(text,voice=voice,speed=speed,lang="en-gb" if voice[0]=="b" else "en-us")
        sf.write(path,a,sr)
    a,sr=sf.read(path)
    # trim silence at ends
    idx=np.where(np.abs(a)>0.01)[0]
    if len(idx): a=a[max(0,idx[0]-int(0.03*sr)):idx[-1]+int(0.08*sr)]
    n=int(len(a)*SR/sr)
    return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)

def plan(beats,voice="bm_george",speed=1.0,lead=0.3,gap=0.15,scene_gap=0.5,tail=2.5):
    """beats: list of (scene, key, text). Returns S (beat start), E (beat end), SE (scene end), voice track, total duration."""
    S,E,SE={}, {}, {}; t=lead; clips=[]; prev=None
    for scene,key,text in beats:
        if prev is not None: t+= scene_gap if scene!=prev else gap
        a=tts(text,voice,speed); S[key]=t; E[key]=t+len(a)/SR; clips.append((t,a)); t=E[key]; prev=scene
    dur=t+tail
    scenes=[b[0] for b in beats]
    for i,(scene,key,_) in enumerate(beats):
        nxt=next((S[b[1]] for b in beats[i+1:] if b[0]!=scene),None)
        SE[scene]=(nxt-0.1) if nxt else dur
    v=np.zeros(int(SR*dur)+1)
    for st,a in clips: i=int(st*SR); v[i:i+len(a)]+=a
    return S,E,SE,v,dur

def mix(music,voice,path,duck=0.35,music_level=0.55):
    """Duck music under the voice, mix, write wav."""
    n=min(len(music.a),len(voice)); m=music.a[:n]/np.max(np.abs(music.a))*music_level
    k=int(0.25*SR); x=(np.abs(voice[:n])>0.005).astype(float); cs=np.concatenate([[0],np.cumsum(x)]); idx=np.arange(n); env=(cs[np.clip(idx+k//2,0,n)]-cs[np.clip(idx-k//2,0,n)])/k
    env=np.clip(env*3,0,1); m=m*(1-(1-duck)*env)
    out=voice[:n]/max(1e-9,np.max(np.abs(voice)))*0.9+m
    tt=np.arange(n)/SR; out*=np.minimum(1,(n/SR-tt)/1.0)
    out=out/np.max(np.abs(out))*0.9
    with wave.open(path,"wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((out*32767).astype(np.int16).tobytes())

# ---------------- generic narrated-Short builder ----------------
def build(name, beats, els, specials=(), crash=None, speed=1.15, end_chord="bright", outdir="/home/user/youtube/shorts/"):
    """
    beats: [(scene, key, narration)]
    els:   {beat_key: [(text, y, size, color, kind, delay, until), ...]}  (last 3 optional)
           kind: 'pop' | 'slide' | 'big' | 'pill' | 'italic'; delay: seconds or 'NN%' of the beat; until: beat key
    specials: functions f(c, t, S, E, SE) drawn on top
    crash: beat key where the red flash + shake + impact happen
    """
    import os
    os.makedirs(outdir,exist_ok=True)
    SCR="/tmp/claude-0/s/348676788378/scratchpad/"
    S,E,SE,VOICE,DUR=plan(beats,speed=speed,gap=0.1,scene_gap=0.35,tail=2.0)
    scene_of={k:s for s,k,_ in beats}
    print(name,"duration",round(DUR,1))
    items=[]
    for k,lst in els.items():
        for spec in lst:
            spec=list(spec)+[None]*(7-len(spec))
            txt,y,size,col,kind,delay,until=spec
            kind=kind or "pop"; delay=delay or 0
            if isinstance(delay,str): delay=float(delay[:-1])/100*(E[k]-S[k])
            t_in=S[k]+delay
            t_out=(S[until]-0.05) if until else SE[scene_of[k]]
            items.append((txt,y,size,col,kind,t_in,t_out))
    def frame(t):
        c=BG.copy(); brand(c)
        for f in specials:
            if getattr(f,"under",False): f(c,t,S,E,SE)
        for txt,y,size,col,kind,t_in,t_out in items:
            if not (t_in<=t<=t_out): continue
            if kind=="pill":
                pill(c,txt,W/2,y,col,NAVY if col in (GOLD,GREEN,WHITE) else WHITE,fade(t,t_in,t_out,0.25),size)
            elif kind=="big": T(c,t,txt,y,t_in,t_out,size,col,FD)
            elif kind=="slide": T(c,t,txt,y,t_in,t_out,size,col,FS,pop=False)
            elif kind=="italic": T(c,t,txt,y,t_in,t_out,size,col,FSI,pop=False)
            else: T(c,t,txt,y,t_in,t_out,size,col,FB)
        for f in specials:
            if not getattr(f,"under",False): f(c,t,S,E,SE)
        if crash: flash(c,t,S[crash])
        img=c.convert("RGB")
        return shake(img,t,S[crash]) if crash else img
    # music
    au=Audio(DUR); first={}
    for s,k,_ in beats: first.setdefault(s,k)
    firsts=list(first.values())
    cr=S[crash] if crash else firsts[-1] and S[firsts[-1]]
    last=S[firsts[-1]]
    if crash:
        au.pad([110,164.8,220,261.6],0,cr+0.6,0.10)
        au.pad([73.4,110,146.8,174.6],cr-0.1,last+0.4,0.11)
    else:
        au.pad([110,164.8,220,261.6],0,last+0.6,0.10)
    au.pad([130.8,196,261.6,329.6] if end_chord=="bright" else [73.4,110,146.8,174.6],last-0.2,DUR,0.10)
    start=S[firsts[1]] if len(firsts)>1 else 0.5
    for b in np.arange(start,cr-0.1,0.5):
        if abs((b-start)%1.0)<1e-6: au.kick(b,0.45)
        au.tick(b,0.03+0.08*(b-start)/max(1,cr-start))
    for k in firsts[1:]: au.whoosh(S[k])
    au.impact(0.0,0.45)
    if crash: au.impact(S[crash],0.9)
    au.bell(S[beats[-1][1]],0.1)
    wav=SCR+name+"_mix.wav"; mix(au,VOICE,wav)
    render(frame,DUR,wav,outdir+name+".mp4",SCR+name+"_")
    return S,E,SE
