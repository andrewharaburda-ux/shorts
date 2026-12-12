import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_spiro2.mp4"
R,r,p=430.0,110.0,190.0
DRAW=19.0; DUR=DRAW+3.5; LOOPS=151
from math import gcd
TOT=2*math.pi*r/gcd(int(R),int(r))
M=6000
pts=[]
for k in range(M+1):
    th=TOT*k/M
    x=(R-r)*math.cos(th)+p*math.cos((R-r)/r*th); y=(R-r)*math.sin(th)-p*math.sin((R-r)/r*th)
    pts.append((CX+x*0.95,CY+y*0.95))
def frame(t):
    c=BG.copy(); L=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    n=int(M*clamp(t/DRAW)**0.85)
    step=6
    for k in range(0,n-step,step):
        col=hue(0.45+k/M*2.2,0.85,1.0)
        d.line(pts[k:k+step+1],fill=col[:3]+(200,),width=4)
    if n>1 and t<DRAW:
        x,y=pts[n]; d.ellipse((x-16,y-16,x+16,y+16),fill=(255,255,255,90)); d.ellipse((x-8,y-8,x+8,y+8),fill=(255,255,255,255))
    G=L.filter(ImageFilter.GaussianBlur(10))
    c.alpha_composite(G); c.alpha_composite(L)
    if t<3.0:
        a=1-clamp((t-2.6)/0.4)
        put(c,text_img("ONE PEN.",FB,100,WHITE),W/2,300,1,a); put(c,text_img("ZERO MISTAKES.",FB,100,GOLD),W/2,410,1,a)
    elif t>DRAW:
        k=t-DRAW; put(c,text_img("DONE ✨".replace(" ✨",""),FB,110,GOLD),W/2,330,0.7+0.3*eback(min(1,k/0.4)),clamp(k/0.2))
        if t>DRAW+1: pill(c,"WHAT DOES IT LOOK LIKE TO YOU?",W/2,1380,RED,WHITE,clamp((t-DRAW-1)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1480,GOLD,(8,12,24),clamp((t-DRAW-1)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.06)
NL=60
for j in range(NL):
    tk=DRAW*((j+1)/NL)**(1/0.85)
    marimba(au,tk,SCALE[MELODY[j%len(MELODY)]],0.07)
au.bell(DRAW,0.2)
au.save(SCR+"spiro2.wav"); render(frame,DUR,SCR+"spiro2.wav",OUT,SCR+"anim_spiro2_")
