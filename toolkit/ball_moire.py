import sys, math, colorsys, random; sys.path.insert(0,"/home/user/youtube")
import numpy as np
from shortlib import *
from PIL import Image, ImageDraw
SCR="/tmp/claude-0/s/348676788378/scratchpad/"
OUT="/home/user/youtube/shorts/ball_moire.mp4"
CX,CY=W/2,H/2+40
R=170; SP=7; LW=3; BR=13; G=1.85; V=1500.0; TEND=23.0; RMAX=1150
SEED=int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 8
rng=np.random.default_rng(SEED)
POOL=20000
j=np.arange(POOL)
# smooth gap layout -> neighbouring gaps line up, drift apart slowly into swirls
phase=1.6*np.sin(j*0.0026+rng.uniform(0,6))+0.9*np.sin(j*0.0068+rng.uniform(0,6))+0.0025*j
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
DUR=S+3.6
st_t=np.array([s[0] for s in samp]); st_x=np.array([s[1] for s in samp]); st_y=np.array([s[2] for s in samp])
# smoothed "zoom" index
fr=np.arange(int(DUR*30)+2)/30; disp=np.zeros(len(fr)); d=0.0
for i,tt in enumerate(fr):
    tgt=min(N,np.searchsorted(br,tt,side="right"))
    d+= (tgt-d)*(1-math.exp(-(1/30)*9));
    if tgt-d<0.5: d=tgt
    disp[i]=d
def col(k,a):
    r,g,b=colorsys.hsv_to_rgb((k/420.0)%1.0,0.55,1.0); return (int(r*255),int(g*255),int(b*255),a)
def ballpos(t):
    if t>S:
        i=np.searchsorted(st_t,S); x,y=st_x[i],st_y[i]; dx,dy=x-st_x[i-1],y-st_y[i-1]; n=math.hypot(dx,dy) or 1
        k=(t-S)*V; return x+dx/n*k, y+dy/n*k
    return np.interp(t,st_t,st_x),np.interp(t,st_t,st_y)
NUMF=font(FB,96);
def frame(t):
    c=Image.new("RGBA",(W,H),(4,4,8,255)); dr=ImageDraw.Draw(c,"RGBA")
    fi=min(len(disp)-1,int(round(t*30))); dd=disp[fi]
    k0=int(dd)
    for k in range(k0, N):
        rr=R+(k-dd)*SP
        if rr>RMAX: break
        if rr<R-0.5: continue
        r0=math.degrees(rot(k,t))
        dr.arc((CX-rr,CY-rr,CX+rr,CY+rr),r0+math.degrees(G),r0+360,fill=col(k,255),width=LW)
    # center disc
    if t<S+0.3:
        a=255 if t<S else int(255*(1-(t-S)/0.3))
        dr.ellipse((CX-R+LW,CY-R+LW,CX+R-LW,CY+R-LW),fill=(10,10,16,a))
    left=max(0,N-int(round(dd)))
    if t<S:
        put(c,text_img(f"{left:,}",FB,86,(225,225,235)),CX,CY-8,1,0.9)
        last=[ch for ch in chains if ch[0]<=t and ch[1]>=3]
        if last:
            tc,n,_=last[-1]; age=t-tc
            if age<1.0: put(c,text_img(f"STREAK ×{n}",FB,30,GOLD),CX,CY+52,1,clamp((1.0-age)/0.3))
    bx,by=ballpos(t)
    if t<S+1.2:
        dr.ellipse((CX+bx-BR-8,CY+by-BR-8,CX+bx+BR+8,CY+by+BR+8),fill=(255,255,255,50))
        dr.ellipse((CX+bx-BR,CY+by-BR,CX+bx+BR,CY+by+BR),fill=(255,255,255,255))
    if t<2.8:
        a=fade(t,0,2.8,0.05,0.35)
        pill(c,f"CAN IT ESCAPE",W/2,230,(10,10,16),WHITE,a,64)
        pill(c,f"{N:,} RINGS?",W/2,345,(10,10,16),GOLD,a,80)
    if t>=S:
        k=t-S
        for q in range(8):
            age=k-q*0.1
            if 0<age<1.8:
                rr=R+age*600; al=int(220*(1-age/1.8))
                dr.ellipse((CX-rr,CY-rr,CX+rr,CY+rr),outline=col(q*55,al),width=8)
        put(c,text_img("ESCAPED!",FB,140,GOLD),W/2,CY-40,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>0.6: put(c,text_img(f"{N:,} RINGS · {len(bounces)} BOUNCES",FB,54,WHITE),W/2,CY+80,1,clamp((k-0.6)/0.3))
        if k>1.4: pill(c,"FOLLOW FOR MORE",W/2,CY+260,RED,WHITE,clamp((k-1.4)/0.3),52)
    return c.convert("RGB")
if "--still" in sys.argv:
    for s in sys.argv[sys.argv.index("--still")+1:]: frame(float(s)).save(SCR+f"moire_{s}.png")
    print("N",N,"S",S,"bounces",len(bounces)); sys.exit()
au=Audio(DUR)
au.pad([110,164.8,220,277.2],0,DUR,0.05)
SC=[220,261.6,293.7,329.6,392,440,523.3,587.3,659.3,784,880,1046.5,1174.7,1318.5,1568]
def marimba(t0,f,v):
    n=int(0.45*SR); ts=np.arange(n)/SR
    au.add((np.sin(2*np.pi*f*ts)+0.3*np.sin(2*np.pi*f*4*ts)*np.exp(-ts*30))*np.exp(-ts*9)*v,t0)
def glass(t0,f,v):
    n=int(0.25*SR); ts=np.arange(n)/SR
    au.add((np.sin(2*np.pi*f*ts)+0.4*np.sin(2*np.pi*f*2.76*ts))*np.exp(-ts*18)*v,t0)
MEL=[0,2,4,2,5,4,2,1,0,2,4,6,5,4,3,2]
cs=set(round(c[0],4) for c in chains)
for i,b in enumerate(bounces): marimba(b,SC[MEL[i%len(MEL)]]/2,0.16)
for tc,n,_ in chains:
    m=min(n,40)
    for q in range(m): glass(tc+q*0.012,SC[min(q,len(SC)-1)],0.09)
    if n>=150: au.whoosh(tc+0.35,0.18)
au.bell(S,0.3); au.impact(S,0.28)
au.save(SCR+"moire.wav")
render(frame,DUR,SCR+"moire.wav",OUT)
