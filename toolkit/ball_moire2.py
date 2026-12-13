import sys, math, colorsys, random; sys.path.insert(0,"/home/user/youtube")
import numpy as np
from shortlib import *
from PIL import Image, ImageDraw
SCR="/tmp/claude-0/s/348676788378/scratchpad/"
OUT=sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "/home/user/youtube/shorts/ball_moire2.mp4"
TINT=tuple(int(v) for v in sys.argv[sys.argv.index("--tint")+1].split(",")) if "--tint" in sys.argv else (226,226,230)
TR=int(sys.argv[sys.argv.index("--tr")+1]) if "--tr" in sys.argv else 0
CX,CY=W/2,H/2+40
R=200; SP=8; LW=3; BR=12; G=1.85; V=1500.0; TEND=27.0; RMAX=1150
SEED=int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 8
rng=np.random.default_rng(SEED)
POOL=20000
j=np.arange(POOL)
# smooth gap layout -> neighbouring gaps line up, drift apart slowly into swirls
phase=1.6*np.sin(j*0.0021+rng.uniform(0,6))+0.9*np.sin(j*0.0055+rng.uniform(0,6))+0.0025*j
phase=phase+0.045*np.random.default_rng(99).normal(0,1,POOL)
spin=0.55+0.35*np.sin(j*0.0027+rng.uniform(0,6))+0.12*np.sin(j*0.0091+rng.uniform(0,6))
def rot(k,t): return spin[k]*t+phase[k]
def ingap(k,t,th): return ((th-rot(k,t))%(2*math.pi))<G
# ---- simulate ----
dt=1/480; t=0.0; p=np.array([0.0,0.0]); a0=rng.uniform(0,2*math.pi); v=np.array([math.cos(a0),math.sin(a0)])*V
nb=0; bounces=[]; breaks=[]; chains=[]; samp=[]
Rin=R-BR-LW
while t<TEND+0.5:
    p=p+v*dt; t+=dt
    d=np.hypot(*p)
    if d>=Rin:
        th=math.atan2(p[1],p[0])
        if ingap(nb,t,th):
            c=0
            while ingap(nb,t,th) and nb<POOL-1:
                breaks.append(t); nb+=1; c+=1
            chains.append((t,c,th))
        nrm=p/d; v=v-2*np.dot(v,nrm)*nrm
        ang=math.atan2(v[1],v[0])+rng.uniform(-0.12,0.12); v=np.array([math.cos(ang),math.sin(ang)])*V
        p=nrm*(Rin-0.5); bounces.append(t)
    if abs(t*30-round(t*30))<dt*15: samp.append((t,p[0],p[1]))
# choose N = rings broken by TEND, end on a chain
br=np.array(breaks); N=int(np.searchsorted(br,TEND))
if "--stats" in sys.argv:
    cs=[c for _,c,_ in chains]
    print("rings by",TEND,"=",N,"bounces",len(bounces),"chains",len(cs),"max",max(cs),"mean",np.mean(cs)); sys.exit()
# truncate at the chain that crosses N
S=br[N-1]; chains=[c for c in chains if c[0]<=S]
bounces=[b for b in bounces if b<=S]
DUR=S+3.8
st_t=np.array([s[0] for s in samp]); st_x=np.array([s[1] for s in samp]); st_y=np.array([s[2] for s in samp])
# smoothed "zoom" index
fr=np.arange(int(DUR*30)+2)/30; disp=np.zeros(len(fr)); d=0.0
for i,tt in enumerate(fr):
    tgt=min(N,np.searchsorted(br,tt,side="right"))
    d+= (tgt-d)*(1-math.exp(-(1/30)*9));
    if tgt-d<0.5: d=tgt
    disp[i]=d

import math
from songlib import song
GREEN=(132,235,96)
BIGR=430
# post-escape ball: flies out then bounces inside one big ring
def _endsim():
    i=np.searchsorted(st_t,S); x,y=st_x[i],st_y[i]; dx,dy=x-st_x[i-1],y-st_y[i-1]; n=math.hypot(dx,dy) or 1
    p=np.array([x,y]); v=np.array([dx/n,dy/n])*V*0.75; out=[]; tt=S; h=1/240
    while tt<DUR+0.1:
        p=p+v*h; tt+=h; d=np.hypot(*p)
        if d>BIGR-BR: nrm=p/d; v=v-2*np.dot(v,nrm)*nrm; p=nrm*(BIGR-BR-0.5)
        out.append((tt,p[0],p[1]))
    return np.array(out)
END=_endsim()
def ballpos(t):
    if t>S:
        return np.interp(t,END[:,0],END[:,1]),np.interp(t,END[:,0],END[:,2])
    return np.interp(t,st_t,st_x),np.interp(t,st_t,st_y)
# orb image (radial gradient) built once
def _orb():
    n=2*R; yy,xx=np.mgrid[0:n,0:n]; d=np.hypot(xx-R+0.5,yy-R+0.5)/R
    g=np.clip(46-30*d**1.5,8,60); a=np.where(d<1,255,0)
    im=np.dstack([g,g,g*1.05,a]).astype(np.uint8); return Image.fromarray(im,"RGBA")
ORB=_orb()
def glow(r,col,alpha):
    n=int(r*4); im=Image.new("RGBA",(n,n),(0,0,0,0)); d=ImageDraw.Draw(im)
    for q in range(12,0,-1):
        rr=r*2*q/12; a=int(alpha*(1-q/12)**1.6)
        d.ellipse((n/2-rr,n/2-rr,n/2+rr,n/2+rr),fill=col+(a,))
    return im
GLW=glow(BR*1.6,(255,255,255),150); GGL=glow(BR*1.9,GREEN,190)
streak=[]
for tc,n,_ in chains:
    streak.append((tc,n))
def cur_streak(t):
    # cumulative streak: consecutive bounces that broke rings
    tot=0; last=None
    for tc,n in streak:
        if tc>t: break
        tot+=n; last=tc
    return tot,last
# streak resets when a bounce breaks nothing
bounce_hit={round(tc,5) for tc,_,_ in chains}
runs=[]; run=0; rstart=None
for b in bounces:
    if round(b,5) in bounce_hit:
        n=[c[1] for c in chains if round(c[0],5)==round(b,5)][0]; run+=n; runs.append((b,run))
    else:
        runs.append((b,0)); run=0
RT=np.array([r[0] for r in runs]); RV=[r[1] for r in runs]
def streak_at(t):
    i=int(np.searchsorted(RT,t,side="right"))-1
    return (RV[i],RT[i]) if i>=0 else (0,None)
FINAL_STREAK=RV[-1]
def frame(t):
    bgv=0 if t<S else int(34*clamp((t-S)/0.6))
    c=Image.new("RGBA",(W,H),(bgv,bgv,bgv+2,255)); dr=ImageDraw.Draw(c,"RGBA")
    fi=min(len(disp)-1,int(round(t*30))); dd=disp[fi]
    if t<S+0.05:
        k0=int(dd)
        for k in range(k0, N):
            rr=R+(k-dd)*SP
            if rr>RMAX: break
            if rr<R-0.5: continue
            r0=math.degrees(rot(k,t)); inner=(k==k0)
            dr.arc((CX-rr,CY-rr,CX+rr,CY+rr),r0+math.degrees(G),r0+360,fill=(245,245,245,255) if inner else TINT+(255,),width=5 if inner else LW)
        c.alpha_composite(ORB,(int(CX-R),int(CY-R)))
    else:
        k=t-S; rr=R+(BIGR-R)*eout(k/0.5)
        dr.ellipse((CX-rr,CY-rr,CX+rr,CY+rr),outline=(170,170,172,255),width=7)
    left=max(0,N-int(round(dd))) if t<S else 0
    put(c,text_img(f"{left:,}",FB,96,(122,122,128)),CX,CY-14,1,1)
    sv,st0=streak_at(t) if t<S else (FINAL_STREAK,S)
    if sv>=2:
        put(c,text_img(f"STREAK ×{sv:,}",FB,38,GREEN),CX,CY+62,1,1)
    bx,by=ballpos(t); bx+=CX; by+=CY
    hot = t<S and st0 is not None and sv>=2 and (t-st0)<0.45
    if hot:
        c.alpha_composite(GGL,(int(bx-GGL.width/2),int(by-GGL.height/2)))
        dr.ellipse((bx-BR-9,by-BR-9,bx+BR+9,by+BR+9),outline=GREEN+(255,),width=5)
    c.alpha_composite(GLW,(int(bx-GLW.width/2),int(by-GLW.height/2)))
    dr.ellipse((bx-BR,by-BR,bx+BR,by+BR),fill=(255,255,255,255))
    return c.convert("RGB")
if "--still" in sys.argv:
    for s_ in sys.argv[sys.argv.index("--still")+1:]: frame(float(s_)).save(SCR+f"m2_{SEED}_{s_}.png")
    print("N",N,"S",S,"final streak",FINAL_STREAK); sys.exit()
DROP=10.3
mus=song(DUR,drop_t=DROP,end_t=S,tr=TR)
tk=np.zeros_like(mus)
for b in bounces:
    i=int(b*SR); n=int(0.06*SR); ts=np.arange(n)/SR
    s_=np.sin(2*np.pi*1900*ts)*np.exp(-ts*90)*0.05
    m=min(n,len(tk)-i)
    if m>0: tk[i:i+m]+=s_[:m]
a=mus+tk; a=a/np.max(np.abs(a))*0.85
import wave
with wave.open(SCR+"m2.wav","wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((a*32767).astype(np.int16).tobytes())
render(frame,DUR,SCR+"m2.wav",OUT)
