import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_multiply.mp4"
G=900.0; BR=11; CAP=400; dt=1/600
import os
P=float(os.environ.get('P','0.27'))
rnd=random.Random(7)
balls=[[CX,CY-200,260.0,0.0,0.0]]
snaps=[]; bounces=[]; t=0; endt=None
while t<40:
    new=[]
    for b in balls:
        b[3]+=G*dt; b[0]+=b[2]*dt; b[1]+=b[3]*dt
        dx,dy=b[0]-CX,b[1]-CY; d=math.hypot(dx,dy)
        if d+BR>=RC:
            nx,ny=dx/d,dy/d; vn=b[2]*nx+b[3]*ny
            if vn>0:
                b[2]-=2*vn*nx; b[3]-=2*vn*ny
                sp=max(math.hypot(b[2],b[3]),700); an=math.atan2(b[3],b[2])
                b[2],b[3]=math.cos(an)*sp,math.sin(an)*sp
                b[0],b[1]=CX+nx*(RC-BR-0.5),CY+ny*(RC-BR-0.5)
                if len(balls)+len(new)<CAP and t>2.3 and rnd.random()<P:
                    a2=an+rnd.uniform(-0.6,0.6); new.append([b[0],b[1],math.cos(a2)*sp,math.sin(a2)*sp,(b[4]+0.013*(len(balls)+len(new)))%1])
                    bounces.append(t)
    balls+=new
    if round(t*600)%20==0: snaps.append([(b[0],b[1],b[4]) for b in balls])
    t+=dt
    if len(balls)>=CAP and endt is None: endt=t
    if endt is not None and t>endt+3: break
SIM=t; DUR=SIM+0.5
print("cap reached at",round(endt,1),"dur",round(DUR,1))
if os.environ.get("SIMONLY"): sys.exit()
def frame(tt):
    c=BG.copy(); L=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    s=snaps[min(len(snaps)-1,int(tt*30))]
    d.ellipse((CX-RC-6,CY-RC-6,CX+RC+6,CY+RC+6),outline=(255,255,255,140),width=6)
    for x,y,h in s:
        col=hue(h,0.75,1.0); d.ellipse((x-BR,y-BR,x+BR,y+BR),fill=col)
    c.alpha_composite(L)
    n=len(s)
    if tt<2.5:
        a=1-clamp((tt-2.1)/0.4)
        put(c,text_img("EVERY BOUNCE",FB,96,WHITE),W/2,300,1,a); put(c,text_img("= ONE MORE BALL",FB,96,GOLD),W/2,410,1,a)
    else:
        put(c,text_img(f"{n} BALLS",FB,110,GOLD if n>=CAP else WHITE),W/2,360,1,1)
    if n>=CAP and tt>endt+1: pill(c,"GUESS HOW LONG IT TOOK?",W/2,1380,RED,WHITE,clamp((tt-endt-1)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1480,GOLD,(8,12,24),clamp((tt-endt-1)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
last=-1
for j,bt in enumerate(bounces):
    if bt-last<0.045: continue
    last=bt; click(au,bt,SCALE[MELODY[j%len(MELODY)]]*2,0.08)
au.impact(endt,0.3); au.bell(endt,0.2)
au.save(SCR+"mult.wav"); render(frame,DUR,SCR+"mult.wav",OUT,SCR+"anim_mult_")
