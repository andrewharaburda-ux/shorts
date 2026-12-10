import sys, math, colorsys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
from PIL import ImageFilter
import split_sim as S
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/ball_split.mp4"
S.COOL=0.25
frames,spawns,wall_hits,burst=S.simulate(cap=4000,p_spawn=0.8,seed=1,tmax=40,burst_hold=0.9)
CAPT=[t for t,k,n in spawns if n>=4000][0]
NF=len(frames); DUR=NF/30+3.2
print("frames",NF,"full at",round(CAPT,1),"burst",round(burst,1),"dur",round(DUR,1))
def gcol(g,v=1.0,s=0.6):
    h=(0.48+0.09*g)%1.0
    r,gg,b=colorsys.hsv_to_rgb(h,s,v); return (int(r*255),int(gg*255),int(b*255))
COLS=[gcol(g) for g in range(16)]
spawn_t=np.array([t for t,_,_ in spawns]); spawn_n=np.array([n for _,_,n in spawns])
def count_at(t):
    i=np.searchsorted(spawn_t,t,side="right"); return 1 if i==0 else int(spawn_n[i-1])
def blade_poly(k,t):
    th=S.blade_angle(k,t); u=(math.cos(th),math.sin(th)); p=(-u[1],u[0])
    pts=[]
    for s,w in ((0,3),(S.L*0.55,4),(S.L*0.62,10),(S.L,16)):
        pts.append((S.CX+u[0]*s+p[0]*w,S.CY+u[1]*s+p[1]*w))
    for s,w in ((S.L,16),(S.L*0.62,10),(S.L*0.55,4),(0,3)):
        pts.append((S.CX+u[0]*s-p[0]*w,S.CY+u[1]*s-p[1]*w))
    return pts,u
def frame(t):
    c=BG.copy()
    fi=min(NF-1,int(t*30)); pos,gen=frames[fi]; st=fi/30
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    n=len(pos)
    gtop=int(gen.max()) if n else 0
    broke=st>=burst
    # container
    ring_a=255 if not broke else int(255*clamp(1-(st-burst)/0.35))
    if ring_a>0:
        rr=S.R+(st-burst)*900 if broke else S.R
        dr.ellipse((S.CX-rr,S.CY-rr,S.CX+rr,S.CY+rr),outline=COLS[gtop%len(COLS)]+(ring_a,),width=6)
    r=S.BR
    for (x,y),g in zip(pos,gen):
        if -20<x<W+20 and -20<y<H+20:
            dr.ellipse((x-r,y-r,x+r,y+r),fill=COLS[g%len(COLS)])
    glow=L.filter(ImageFilter.GaussianBlur(7))
    c.alpha_composite(glow); c.alpha_composite(L)
    # blades on top (fade out after the burst)
    if not broke or st-burst<0.5:
        ba=255 if not broke else int(255*(1-(st-burst)/0.5))
        B=Image.new("RGBA",(W,H),(0,0,0,0)); bd=ImageDraw.Draw(B)
        for k in range(2):
            pts,u=blade_poly(k,st)
            bd.polygon(pts,fill=(205,212,225,ba),outline=(255,255,255,ba))
            tx,ty=S.CX+u[0]*S.L,S.CY+u[1]*S.L
            bd.ellipse((tx-9,ty-9,tx+9,ty+9),fill=(255,255,255,ba))
        bd.ellipse((S.CX-12,S.CY-12,S.CX+12,S.CY+12),fill=(30,36,52,ba),outline=(255,255,255,ba),width=3)
        c.alpha_composite(B)
    nb=count_at(st)
    if t<2.8:
        a=fade(t,0.0,2.8,0.05,0.3)
        put(c,text_img("EVERY BLADE HIT = +1 BALL",FB,64,WHITE),W/2,300,1,a)
        put(c,text_img("How many until it BREAKS?",FB,74,GOLD),W/2,395,1,a)
        put(c,text_img("guess in the comments",FS,46,GRAY),W/2,480,1,a)
    elif not broke:
        a=clamp((t-2.8)/0.3)
        sc=1.0+0.06*math.sin(min(1,(st-CAPT))*math.pi) if st>=CAPT else 1.0
        put(c,text_img(f"BALLS: {nb:,}",FB,100,WHITE),W/2,330,sc,a)
        if st>=CAPT: put(c,text_img("IT'S FULL...",FB,64,RED),W/2,440,1,clamp((st-CAPT)/0.2))
    else:
        k=t-burst
        put(c,text_img("IT BROKE!",FB,124,GOLD),W/2,300,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>0.5: put(c,text_img(f"{n:,} BALLS",FB,96,WHITE),W/2,430,0.8+0.2*eback((k-0.5)/0.4),clamp((k-0.5)/0.2))
        if k>1.5: pill(c,"WHAT WAS YOUR GUESS?",W/2,1100,(30,44,78),WHITE,clamp((k-1.5)/0.3),52)
        if k>2.2: pill(c,"FOLLOW FOR MORE",W/2,1200,RED,WHITE,clamp((k-2.2)/0.3),54)
    return c.convert("RGB")
if "--still" in sys.argv:
    for a in sys.argv[sys.argv.index("--still")+1:]:
        frame(float(a)).save(SCR+f"split_{a}.png")
    sys.exit()
au=Audio(DUR)
au.pad([130.8,196,261.6,329.6],0,DUR,0.04)
SC=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3,784.0,880.0,1046.5,1174.7,1318.5,1568.0,1760.0,2093.0]
def pop(t0,f,v):
    n_=int(0.22*SR); ts=np.arange(n_)/SR
    s=(np.sin(2*np.pi*f*ts)+0.3*np.sin(2*np.pi*2*f*ts))*np.exp(-ts*22); au.add(s*v,t0)
last=-1; k=0
for t,_,n in spawns:
    if t>burst: break
    if t-last<0.045: continue
    last=t; lvl=min(len(SC)-1,int(math.log2(max(1,n))*1.2))
    f=SC[(lvl+(k%3))%len(SC)] if lvl>2 else SC[lvl]; k+=1
    pop(t,f,0.12 if n>50 else 0.2)
au.bell(CAPT,0.18); au.impact(burst,0.35); au.bell(burst+0.05,0.3)
au.save(SCR+"split.wav")
render(frame,DUR,SCR+"split.wav",OUT,SCR+"split_")
