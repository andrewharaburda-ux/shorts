import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_string.mp4"
HOOK=2.8; NB=180; DRAW=36.0; R=440
# no gravity: the ball travels chords; each bounce turns the chord slightly so the pattern blooms
pts=[]; ang=math.pi/2; step=2.39996  # golden angle between hits -> rosette
for i in range(NB+1):
    drift=0.18*math.sin(i/NB*math.pi*3)
    ang+=step+drift
    pts.append((CX+R*math.cos(ang),CY+R*math.sin(ang)))
LENS=[math.dist(pts[i],pts[i+1]) for i in range(NB)]
CUM=[0]
for l in LENS: CUM.append(CUM[-1]+l)
TOT=CUM[-1]
# speed ramps up: bounce times follow distance with accelerating clock
def u_of(t): x=clamp((t-HOOK)/DRAW); return x**1.6
BT=[]
for i in range(1,NB+1):
    target=CUM[i]/TOT; lo,hi=HOOK,HOOK+DRAW
    for _ in range(40):
        m=(lo+hi)/2
        if u_of(m)<target: lo=m
        else: hi=m
    BT.append(lo)
DUR=HOOK+DRAW+5.0
LINES=Image.new("RGBA",(W,H),(0,0,0,0))
drawn=[0]
def frame(t):
    c=BG.copy(); L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    dr.ellipse((CX-R-8,CY-R-8,CX+R+8,CY+R+8),outline=(255,255,255,170),width=5)
    c.alpha_composite(L)
    u=u_of(t)*TOT; i=max(0,min(NB-1,next((k for k in range(NB) if CUM[k+1]>=u),NB-1)))
    ld=ImageDraw.Draw(LINES)
    while drawn[0]<i:
        k=drawn[0]; ld.line((pts[k],pts[k+1]),fill=hue(k/NB*0.9,0.7,1.0,150),width=3); drawn[0]+=1
    c.alpha_composite(LINES)
    if t>=HOOK and t<HOOK+DRAW:
        f=(u-CUM[i])/LENS[i]; (x0,y0),(x1,y1)=pts[i],pts[i+1]; x,y=x0+(x1-x0)*f,y0+(y1-y0)*f
        d2=ImageDraw.Draw(c); d2.line(((x0,y0),(x,y)),fill=hue(i/NB*0.9,0.7,1.0),width=4)
        d2.ellipse((x-14,y-14,x+14,y+14),fill=(255,255,255,255))
    if t<HOOK+0.4:
        a=fade(t,0.1,HOOK+0.4,0.3,0.3)
        put(c,text_img("Every bounce",FB,80,WHITE),W/2,330,1,a); put(c,text_img("draws a line",FB,96,GOLD),W/2,430,1,a)
    elif t<HOOK+DRAW:
        put(c,text_img(f"{len([b for b in BT if b<=t])} lines",FB,64,WHITE),W/2,400,1,clamp((t-HOOK-0.4)/0.3))
    else:
        k=t-HOOK-DRAW
        put(c,text_img(f"{NB} bounces later...",FB,76,GOLD),W/2,400,0.8+0.2*eback(k/0.4),clamp(k/0.3))
        if k>1.6: pill(c,"FOLLOW FOR MORE",W/2,1400,RED,WHITE,clamp((k-1.6)/0.3),54)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
last=-1
for j,bt in enumerate(BT):
    if bt-last<0.06: continue
    last=bt; marimba(au,bt,SCALE[MELODY[j%len(MELODY)]],0.16)
au.bell(HOOK+DRAW,0.25)
au.save(SCR+"string.wav"); render(frame,DUR,SCR+"string.wav",OUT,SCR+"asmr_string_")
