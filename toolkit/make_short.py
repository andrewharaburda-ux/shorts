import numpy as np, subprocess, math, random, wave, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS, DUR = 1080, 1920, 30, 46.0
OUT = "/home/user/youtube/newton_short.mp4"
SCR = "/tmp/claude-0/s/348676788378/scratchpad/"
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FSI = "/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf"
GOLD=(245,197,66); WHITE=(245,245,240); RED=(239,68,68); GREEN=(52,211,153); GRAY=(148,160,184)

_fonts={}
def font(p,s):
    k=(p,s)
    if k not in _fonts: _fonts[k]=ImageFont.truetype(p,s)
    return _fonts[k]

# ---------- background ----------
yy,xx=np.mgrid[0:H,0:W]
d=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.42)/H)**2)
g=np.clip(1-d*1.6,0,1)[...,None]
bg=(np.array([8,12,24])*(1-g)+np.array([22,34,62])*g)
rng=np.random.default_rng(1)
bg=bg+rng.normal(0,3.5,(H,W,1))
BG=Image.fromarray(np.clip(bg,0,255).astype(np.uint8))

def clamp(x,a=0,b=1): return max(a,min(b,x))
def eout(p): p=clamp(p); return 1-(1-p)**3
def eback(p):
    p=clamp(p); c1=1.70158; c3=c1+1
    return 1+c3*(p-1)**3+c1*(p-1)**2

_cache={}
def text_img(txt,fp,size,color,stroke=0):
    k=(txt,fp,size,color,stroke)
    if k in _cache: return _cache[k]
    f=font(fp,size)
    b=f.getbbox(txt,stroke_width=stroke)
    w,h=b[2]-b[0]+40,b[3]-b[1]+40
    im=Image.new("RGBA",(w,h),(0,0,0,0))
    sh=Image.new("RGBA",(w,h),(0,0,0,0))
    ImageDraw.Draw(sh).text((20-b[0]+4,20-b[1]+6),txt,font=f,fill=(0,0,0,170),stroke_width=stroke,stroke_fill=(0,0,0,170))
    sh=sh.filter(ImageFilter.GaussianBlur(6))
    ImageDraw.Draw(im).text((20-b[0],20-b[1]),txt,font=f,fill=color+(255,),stroke_width=stroke,stroke_fill=(0,0,0,255))
    im=Image.alpha_composite(sh,im)
    _cache[k]=im
    return im

def put(canvas,img,cx,cy,scale=1.0,alpha=1.0):
    if alpha<=0.01: return
    if abs(scale-1)>0.01:
        img=img.resize((max(1,int(img.width*scale)),max(1,int(img.height*scale))),Image.BILINEAR)
    if alpha<0.99:
        a=img.getchannel("A").point(lambda v:int(v*alpha)); img=img.copy(); img.putalpha(a)
    canvas.alpha_composite(img,(int(cx-img.width/2),int(cy-img.height/2)))

def T(canvas,t,txt,cy,t_in,t_out,size=100,color=WHITE,fp=FB,pop=True,cx=W/2):
    if t<t_in or t>t_out: return
    p=(t-t_in)/0.35
    a=clamp(p*2.5)*clamp((t_out-t)/0.25)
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

# ---------- chart data (approx. South Sea Company share price, 1720) ----------
DATA=[(0,128),(31,160),(60,200),(91,310),(110,335),(121,400),(152,600),(176,1050),(196,1000),(213,950),(232,850),(244,775),(258,400),(274,200),(305,170),(335,125)]
CX0,CX1,CY0,CY1=150,960,1240,700
def px(day,price): return CX0+(CX1-CX0)*day/335, CY0+(CY1-CY0)*price/1150
def price_at(day):
    for (d0,p0),(d1,p1) in zip(DATA,DATA[1:]):
        if d0<=day<=d1: return p0+(p1-p0)*(day-d0)/(d1-d0)
    return DATA[-1][1]
def reveal_day(t):
    if t<10.0: return 0
    if t<13.0: return 110*eout((t-10)/3.0)**0.8
    if t<17.5: return 110
    if t<20.5: return 110+86*((t-17.5)/3.0)
    if t<25.0: return 196
    if t<27.0: return 196+139*eout((t-25)/2.0)
    return 335

def chart(canvas,t):
    if t<9.8 or t>30.6: return
    A=clamp((t-9.8)/0.5)*clamp((30.6-t)/0.5)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    f=font(FS,32)
    for v in (250,500,750,1000):
        x0,y=px(0,v); dr.line((CX0,y,CX1,y),fill=(255,255,255,28),width=2)
        dr.text((CX0-20,y),f"£{v:,}",font=f,fill=GRAY+(255,),anchor="rm")
    for m,dd in (("Jan",0),("Apr",91),("Jul",182),("Oct",274),("Dec",335)):
        x,_=px(dd,0); dr.text((x,CY0+40),m,font=f,fill=GRAY+(255,),anchor="mm")
    dr.text((W/2,CY0+100),"South Sea Company share price, 1720 (approx.)",font=font(FS,32),fill=GRAY+(255,),anchor="mm")
    D=reveal_day(t)
    if D>0:
        pts=[]; n=int(D)+1
        for i in range(0,n): pts.append(px(i,price_at(i)))
        pts.append(px(D,price_at(D)))
        crashing=D>176
        poly=pts+[(pts[-1][0],CY0),(pts[0][0],CY0)]
        fill=(RED if crashing else GOLD)+(45,)
        dr.polygon(poly,fill=fill)
        up=[p for i,p in enumerate(pts) if i<=176]; down=[p for i,p in enumerate(pts) if i>=176]
        dr.line(up,fill=GOLD+(255,),width=9,joint="curve")
        if len(down)>1: dr.line(down,fill=RED+(255,),width=9,joint="curve")
        tx,ty=pts[-1]; c=RED if crashing else GOLD
        dr.ellipse((tx-16,ty-16,tx+16,ty+16),fill=c+(255,))
        pr=price_at(D)
        lab=f"£{int(round(pr)):,}"
        dr.text((min(tx+20,CX1-40),ty-50),lab,font=font(FB,48),fill=c+(255,),anchor="mm",stroke_width=4,stroke_fill=(8,12,24,255))
    if A<1:
        a=L.getchannel("A").point(lambda v:int(v*A)); L.putalpha(a)
    canvas.alpha_composite(L)
    # markers
    if t>=13.0:
        x,y=px(110,335); pa=A*clamp((t-13.0)/0.3)
        pill(canvas,"NEWTON SELLS",x,y-110,GREEN,(8,12,24),pa,34)
    if t>=22.3:
        x,y=px(196,1000); pa=A*clamp((t-22.3)/0.3)
        pill(canvas,"BUYS BACK IN",x+10,y-115,WHITE,(8,12,24),pa,34)

def frame(t):
    c=BG.copy().convert("RGBA")
    # brand tag
    pill(c,"TRUE MONEY STORIES",W/2,250,(30,44,78),GOLD,1.0,34)
    # S1 hook
    T(c,t,"ISAAC NEWTON",760,0.0,3.5,112,GOLD)
    T(c,t,"lost a fortune",900,0.45,3.5,105,WHITE)
    T(c,t,"in the stock market",1020,0.9,3.5,90,WHITE)
    if 1.3<t<3.5:  # red down arrow
        a=clamp((t-1.3)/0.3)*clamp((3.5-t)/0.25); L=Image.new("RGBA",(W,H)); dr=ImageDraw.Draw(L)
        y=1180+ (1-eout((t-1.3)/0.5))*-60
        dr.polygon([(W/2-70,y),(W/2+70,y),(W/2,y+110)],fill=RED+(int(255*a),)); dr.rectangle((W/2-28,y-90,W/2+28,y),fill=RED+(int(255*a),))
        c.alpha_composite(L)
    # S2
    T(c,t,"London, 1720.",720,3.6,8.3,90,GRAY,FS)
    T(c,t,"The smartest",870,4.5,8.3,120,WHITE)
    T(c,t,"man alive.",1000,4.5,8.3,120,GOLD)
    T(c,t,"He discovered gravity.",1180,5.7,8.3,60,WHITE,FS,pop=False)
    T(c,t,"He invented calculus.",1260,6.5,8.3,60,WHITE,FS,pop=False)
    # S3
    T(c,t,"Everyone wanted one stock:",400,8.4,13.0,62,WHITE,FS,pop=False)
    T(c,t,"SOUTH SEA COMPANY",500,9.0,13.0,92,GOLD)
    T(c,t,"Newton buys in early...",1440,10.4,13.0,62,WHITE,FS,pop=False)
    # S4
    T(c,t,"Then he sells.",420,13.0,17.4,92,WHITE)
    T(c,t,"He doubles his money.",1440,14.0,17.4,72,GREEN)
    T(c,t,"Smart, right?",1540,15.4,17.4,62,GRAY,FS,pop=False)
    # S5
    T(c,t,"But the price kept climbing...",420,17.5,20.9,66,WHITE,FS,pop=False)
    T(c,t,"His friends got rich.",420,21.0,23.9,80,WHITE)
    T(c,t,"So he bought back in.",1440,22.3,23.9,72,WHITE)
    T(c,t,"Near the very top.",1540,22.9,23.9,62,GOLD,FS)
    # S6 crash
    T(c,t,"Then...",420,24.0,25.0,90,WHITE)
    T(c,t,"IT CRASHED.",430,25.05,30.4,130,RED)
    T(c,t,"-88%",1450,26.6,30.4,150,RED)
    T(c,t,"in a few months",1580,27.4,30.4,56,GRAY,FS,pop=False)
    # S7
    T(c,t,"Newton lost",740,30.6,35.4,90,WHITE)
    if 31.0<=t<=35.4:
        p=eout((t-31.0)/1.5); v=int(round(20000*p/100))*100
        a=clamp((t-31.0)/0.2)*clamp((35.4-t)/0.25)
        s=1.0+0.12*max(0,1-abs(t-32.6)/0.25)
        put(c,text_img(f"£{v:,}",FD,220,GOLD),W/2,940,s,a)
    T(c,t,"= millions of dollars",1130,33.0,35.4,64,WHITE,FS,pop=False)
    T(c,t,"in today's money",1210,33.0,35.4,64,WHITE,FS,pop=False)
    # S8 quote
    q=['"I can calculate','the motions of','heavenly bodies,','but not the','madness of people."']
    for i,line in enumerate(q):
        T(c,t,line,640+i*115,35.6+i*0.55,41.4,80,GOLD if i==4 else WHITE,FB,pop=False)
    T(c,t,"— Isaac Newton (reportedly)",1300,39.0,41.4,50,GRAY,FSI,pop=False)
    # S9
    T(c,t,"Even geniuses",760,41.5,46.0,110,WHITE)
    T(c,t,"get FOMO.",890,41.5,46.0,130,GOLD)
    if t>=43.0:
        a=clamp((t-43)/0.3); s=0.8+0.2*eback((t-43)/0.4)
        pill(c,"FOLLOW FOR MORE MONEY STORIES",W/2,1120,RED,WHITE,a,44)
    chart(c,t)
    # crash flash + shake
    if 25.0<=t<25.7:
        a=0.38*(1-(t-25)/0.7); L=Image.new("RGBA",(W,H),RED+(int(255*a),)); c.alpha_composite(L)
    out=c.convert("RGB")
    if 25.0<=t<27.5:
        amp=16*(1-(t-25)/2.5); r=random.Random(int(t*FPS))
        out=ImageChops.offset(out,int(r.uniform(-amp,amp)),int(r.uniform(-amp,amp)))
    return out

# ---------- audio ----------
SR=44100; N=int(SR*DUR); tt=np.arange(N)/SR; audio=np.zeros(N)
def add(sig,start):
    i=int(start*SR); n=min(len(sig),N-i); audio[i:i+n]+=sig[:n]
def env(n,a,r):
    e=np.ones(n); ai=int(a*SR); ri=int(r*SR)
    if ai: e[:ai]=np.linspace(0,1,ai)
    if ri: e[-ri:]=np.linspace(1,0,ri)
    return e
def lp(x,k): return np.convolve(x,np.ones(k)/k,mode="same")
def pad(freqs,t0,t1,vol):
    n=int((t1-t0)*SR); ts=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs:
        for det in (-0.6,0.6): s+=np.sin(2*np.pi*(f+det)*ts)+0.3*np.sin(2*np.pi*2*(f+det)*ts)
    s*=0.75+0.25*np.sin(2*np.pi*0.25*ts)
    add(lp(s,12)*env(n,1.5,1.5)*vol/len(freqs),t0)
pad([110,164.8,220,261.6],0,25.6,0.10)
pad([73.4,110,146.8,174.6],24.9,46,0.11)
def kick(t0,v):
    n=int(0.45*SR); ts=np.arange(n)/SR; f=50+90*np.exp(-ts*30)
    add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-ts*8)*v,t0)
def tick(t0,v):
    n=int(0.04*SR); s=np.random.default_rng(int(t0*100)).normal(0,1,n); s=s-lp(s,4)
    add(s*np.exp(-np.arange(n)/SR*120)*v,t0)
for b in np.arange(3.6,24.9,0.5):
    if abs((b-3.6)%1.0)<1e-6: kick(b,0.5)
    if b>=8.4: tick(b,0.05+0.10*(b-8.4)/16)
for b in np.arange(41.5,46,1.0): kick(b,0.35)
def whoosh(t0,v=0.25):
    n=int(0.6*SR); s=np.random.default_rng(int(t0*7)).normal(0,1,n); s=lp(s,6)
    e=np.sin(np.linspace(0,np.pi,n))**2; add(s*e*v,t0-0.35)
for w in (3.6,8.4,13.0,17.5,24.0,30.6,35.6,41.5): whoosh(w)
def impact(t0,v):
    n=int(2.0*SR); ts=np.arange(n)/SR
    boom=np.sin(2*np.pi*np.cumsum(40+60*np.exp(-ts*6))/SR)*np.exp(-ts*2.2)
    nz=lp(np.random.default_rng(3).normal(0,1,n),3)*np.exp(-ts*9)*0.5
    sweep=np.sin(2*np.pi*np.cumsum(900*np.exp(-ts*2.5)+50)/SR)*np.exp(-ts*1.5)*0.25
    add((boom+nz+sweep)*v,t0)
impact(0.0,0.45); impact(25.0,0.9)
for i,x in enumerate(np.linspace(31.0,32.5,16)): tick(x,0.12)
def bell(t0,v):
    n=int(1.5*SR); ts=np.arange(n)/SR
    add((np.sin(2*np.pi*1318.5*ts)+0.6*np.sin(2*np.pi*1975.5*ts)+0.4*np.sin(2*np.pi*2637*ts))*np.exp(-ts*4)*v,t0)
bell(32.6,0.18); bell(43.0,0.12)
audio*=np.minimum(1,(DUR-tt)/1.5)
audio=audio/np.max(np.abs(audio))*0.8
with wave.open(SCR+"music.wav","wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((audio*32767).astype(np.int16).tobytes())

# ---------- render ----------
if "--still" in sys.argv:
    for s in map(float,sys.argv[2:]): frame(s).save(SCR+f"still_{s}.png")
    sys.exit()
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
    "-i",SCR+"music.wav","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",
    "-af","loudnorm=I=-14:TP=-1.5","-c:a","aac","-b:a","192k","-ar","48000","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
for i in range(int(DUR*FPS)):
    p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); p.wait(); print("done",p.returncode)
