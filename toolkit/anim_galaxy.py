import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
import numpy as np
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_galaxy.mp4"
N=12000; GX,GY,GR=540,960,400; DUR=22.5; FPS_=30
rng=np.random.default_rng(7)
r0=np.sqrt(rng.uniform(0.0025,1,N)); a0=rng.uniform(0,2*np.pi,N)
SECT=8; sec=(a0/(2*np.pi)*SECT).astype(int)
cols=np.array([hue(k/SECT,0.8,1.0)[:3] for k in range(SECT)],float)[sec]/255.0
om=1.0/(r0+0.12)
T1,T2,T3,T4=1.2,11.5,13.0,19.5; PMAX=34.0
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def phi(t):
    if t<T1: return 0.0
    if t<T2: return PMAX*ease((t-T1)/(T2-T1))**1.15
    if t<T3: return PMAX
    if t<T4: return PMAX*(1-ease((t-T3)/(T4-T3)))
    return 0.0
buf=np.zeros((H,W,3),np.float32); last=[-1]
def splat(t):
    p=phi(t); a=a0+om*p
    x=(GX+GR*r0*np.cos(a)).astype(int); y=(GY+GR*r0*np.sin(a)).astype(int)
    ok=(x>1)&(x<W-2)&(y>1)&(y<H-2); x,y,cc=x[ok],y[ok],cols[ok]
    for dx,dy,w in ((0,0,1.0),(1,0,0.5),(-1,0,0.5),(0,1,0.5),(0,-1,0.5)):
        np.add.at(buf,(y+dy,x+dx),cc*w*0.38)
def frame(t):
    global buf
    f=int(round(t*FPS_))
    if f!=last[0]+1: buf[:]=0
    last[0]=f
    buf*=0.72; splat(t)
    img=np.clip(buf,0,1)
    core=Image.fromarray((img*255).astype(np.uint8),"RGB")
    glow=core.filter(ImageFilter.GaussianBlur(9))
    c=BG.copy().convert("RGB")
    c=ImageChops.add(c,glow); c=ImageChops.add(c,core); c=c.convert("RGBA")
    if t<3.4:
        a=1-clamp((t-3.0)/0.4)
        put(c,text_img("12,000 DOTS",FB,110,GOLD),W/2,270,1,a); put(c,text_img("The inner ones spin faster",FB,54,WHITE),W/2,385,1,a)
    elif 7.5<t<T2+0.3:
        put(c,text_img("Totally scrambled now, right?",FB,64,WHITE),W/2,330,1,fade(t,7.5,T2+0.3,0.3,0.3))
    elif T2+0.3<=t<T3+0.6:
        put(c,text_img("NOW... REWIND",FB,104,RED),W/2,320,0.8+0.2*eback(clamp((t-T2-0.3)/0.4)),clamp((t-T2-0.3)/0.2))
    elif T3+0.6<=t<T4:
        put(c,text_img("REWINDING...",FB,80,WHITE),W/2,320,1,clamp((t-T3-0.6)/0.3))
    if t>=T4:
        k=t-T4
        put(c,text_img("PERFECTLY BACK.",FB,100,GOLD),W/2,320,0.7+0.3*eback(clamp(k/0.4)),clamp(k/0.2))
        if k>0.9:
            al=clamp((k-0.9)/0.3)
            pill(c,"DID IT HYPNOTIZE YOU?",W/2,1440,RED,WHITE,al,52); pill(c,"FOLLOW FOR MORE",W/2,1530,GOLD,(8,12,24),al,44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([110,164.8,220,329.6],0,DUR,0.06)
t=0.3; j=0
while t<DUR-0.5:
    sp=abs(phi(t+0.05)-phi(t))/0.05
    marimba(au,t,SCALE[MELODY[j%len(MELODY)]]*(0.5 if T3<=t<T4 else 1.0),0.07)
    j+=1; t+=max(0.12,0.45-0.05*sp)
au.whoosh(T2+0.3,0.35); au.impact(T4,0.5)
au.save(SCR+"galaxy.wav"); render(frame,DUR,SCR+"galaxy.wav",OUT,SCR+"anim_galaxy_")
