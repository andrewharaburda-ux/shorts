import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_pendulum.mp4"
N=16; CYC=20.0; N0=10
T=[CYC/(N0+i) for i in range(N)]
DUR=CYC+4.5; A=400
YS=[560+i*58 for i in range(N)]
HOLD=1.4
def te(t): return t if t<CYC else (CYC if t<CYC+HOLD else t-HOLD)
def xpos(i,t): return 540+A*math.cos(2*math.pi*te(t)/T[i])
def frame(t):
    c=BG.copy(); L=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for i in range(N):
        col=hue(i/N,0.7,1.0)
        y=YS[i]; d.line((540-A,y,540+A,y),fill=col[:3]+(35,),width=2)
        for k in range(1,9):
            tt=t-k*0.018; x=xpos(i,tt); r=17-k*1.3
            d.ellipse((x-r,y-r,x+r,y+r),fill=col[:3]+(int(90-k*10),))
        x=xpos(i,t); d.ellipse((x-26,y-26,x+26,y+26),fill=col[:3]+(70,)); d.ellipse((x-18,y-18,x+18,y+18),fill=col)
    c.alpha_composite(L)
    if t<3.0:
        a=1-clamp((t-2.6)/0.4)
        put(c,text_img("WAIT FOR IT...",FB,96,GOLD),W/2,300,1,a)
        put(c,text_img("16 pendulums, one perfect moment",FB,46,WHITE),W/2,400,1,a)
    elif t<CYC-0.3:
        put(c,text_img(f"{max(0,int(math.ceil(CYC-t)))}",FB,90,WHITE),W/2,330,1,0.85)
    else:
        k=t-(CYC-0.3); put(c,text_img("PERFECT SYNC",FB,104,GOLD),W/2,330,0.7+0.3*eback(min(1,k/0.4)),clamp(k/0.2))
        if t>CYC+1.2: pill(c,"WATCH IT AGAIN",W/2,1380,RED,WHITE,clamp((t-CYC-1.2)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1480,GOLD,(8,12,24),clamp((t-CYC-1.2)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
NOTES=[SCALE[i%len(SCALE)]*(0.5 if i<len(SCALE) else 1.0) for i in range(N)]
for i in range(N):
    k=0
    while True:
        tc=T[i]*(0.25+0.5*k)
        if tc>CYC: break
        marimba(au,tc,SCALE[i%11]*(1 if i<11 else 2),0.045); k+=1
au.impact(CYC,0.3); au.bell(CYC,0.2)
au.save(SCR+"pend.wav"); render(frame,DUR,SCR+"pend.wav",OUT,SCR+"anim_pend_")
