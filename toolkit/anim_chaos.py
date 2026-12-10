import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
import numpy as np
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_chaos.mp4"
N=50; g=9.81; L=1.0; EPS=1e-5
th1=np.full(N,np.pi*0.62); th2=np.full(N,np.pi*0.62)+np.arange(N)*EPS; w1=np.zeros(N); w2=np.zeros(N)
def deriv(a1,a2,v1,v2):
    d=a1-a2; den=3-np.cos(2*d)
    acc1=(-3*g*np.sin(a1)-g*np.sin(a1-2*a2)-2*np.sin(d)*(v2*v2*L+v1*v1*L*np.cos(d)))/(L*den)
    acc2=(2*np.sin(d)*(2*v1*v1*L+2*g*np.cos(a1)+v2*v2*L*np.cos(a1+a2-a1-a2+d)))/(L*den)
    return v1,v2,acc1,acc2
SPEED=0.85; SUB=40; FPS_=30; DUR=24.0
states=[]; spread=[]
s=[th1,th2,w1,w2]; h=SPEED/FPS_/SUB
for f in range(int(DUR*FPS_)+2):
    states.append((s[0].copy(),s[1].copy())); spread.append(float(np.std(s[1])))
    for _ in range(SUB):
        k1=deriv(*s); k2=deriv(*[x+h/2*k for x,k in zip(s,k1)]); k3=deriv(*[x+h/2*k for x,k in zip(s,k2)]); k4=deriv(*[x+h*k for x,k in zip(s,k3)])
        s=[x+h/6*(a+2*b+2*c+d) for x,a,b,c,d in zip(s,k1,k2,k3,k4)]
TC=next(i for i,v in enumerate(spread) if v>0.6)/FPS_
print("chaos at",round(TC,1))
PX,PY,AL=540,900,250
def tips(f):
    a1,a2=states[min(f,len(states)-1)]
    x1=PX+AL*np.sin(a1); y1=PY+AL*np.cos(a1); x2=x1+AL*np.sin(a2); y2=y1+AL*np.cos(a2); return x1,y1,x2,y2
def frame(t):
    c=BG.copy(); Lr=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(Lr)
    f=int(t*FPS_)
    for k in range(12,0,-1):
        _,_,x2,y2=tips(max(0,f-k))
        for i in range(N):
            col=hue(i/N,0.8,1.0); r=5-k*0.3
            d.ellipse((x2[i]-r,y2[i]-r,x2[i]+r,y2[i]+r),fill=col[:3]+(int(120-k*9),))
    x1,y1,x2,y2=tips(f)
    for i in range(N):
        col=hue(i/N,0.8,1.0)
        d.line((PX,PY,x1[i],y1[i]),fill=col[:3]+(70,),width=3); d.line((x1[i],y1[i],x2[i],y2[i]),fill=col[:3]+(110,),width=3)
        d.ellipse((x2[i]-8,y2[i]-8,x2[i]+8,y2[i]+8),fill=col)
    d.ellipse((PX-10,PY-10,PX+10,PY+10),fill=(255,255,255,255))
    c.alpha_composite(Lr)
    if t<3.2:
        a=1-clamp((t-2.8)/0.4)
        put(c,text_img("50 PENDULUMS",FB,96,WHITE),W/2,280,1,a); put(c,text_img("0.001° apart",FB,80,GOLD),W/2,390,1,a)
    elif t<TC:
        put(c,text_img("they move as one...",FB,58,WHITE),W/2,330,1,clamp((t-3.2)/0.3))
    else:
        k=t-TC; put(c,text_img("CHAOS.",FB,120,RED),W/2,330,0.7+0.3*eback(min(1,k/0.4)),clamp(k/0.2))
        if t>DUR-4: pill(c,"THIS IS CHAOS THEORY",W/2,1380,RED,WHITE,clamp((t-DUR+4)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1480,GOLD,(8,12,24),clamp((t-DUR+4)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.06)
prev=None
for f in range(1,int(DUR*FPS_)):
    a=states[f][0][0]; b=states[f-1][0][0]
    if math.sin(a)*math.sin(b)<0 and f/FPS_<TC: marimba(au,f/FPS_,SCALE[(f//7)%11],0.08)
for j in range(24):
    tt=TC+j*0.35
    if tt<DUR-0.3: click(au,tt,SCALE[MELODY[j%len(MELODY)]]*2,0.07)
au.impact(TC,0.5); au.whoosh(TC-0.3,0.25)
au.save(SCR+"chaos.wav"); render(frame,DUR,SCR+"chaos.wav",OUT,SCR+"anim_chaos_")
