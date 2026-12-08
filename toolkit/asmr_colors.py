import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_colors.mp4"
HOOK=3.0; GAME=40.0; NSEG=120; BR=30; G=900.0
REDC=(239,68,68); BLUEC=(59,130,246)
def simulate(seed):
    rnd=random.Random(seed)
    P=[[CX-120,CY-100,rnd.uniform(-500,500),rnd.uniform(-300,300)],[CX+120,CY-100,rnd.uniform(-500,500),rnd.uniform(-300,300)]]
    seg=[-1]*NSEG; dt=1/600; t=0; frames=[]; events=[]
    while t<GAME:
        for p in P:
            p[3]+=G*dt; p[0]+=p[2]*dt; p[1]+=p[3]*dt
        for who,p in enumerate(P):
            dx,dy=p[0]-CX,p[1]-CY; d=math.hypot(dx,dy)
            if d+BR>=RC:
                nx,ny=dx/d,dy/d; vn=p[2]*nx+p[3]*ny
                if vn>0:
                    p[2]-=2*vn*nx; p[3]-=2*vn*ny; sp=max(math.hypot(p[2],p[3]),850)
                    a=math.atan2(p[3],p[2])+rnd.uniform(-0.08,0.08); p[2],p[3]=math.cos(a)*sp,math.sin(a)*sp
                    ang=math.atan2(dy,dx)%(2*math.pi); k=int(ang/(2*math.pi)*NSEG)
                    for j in range(-3,4): seg[(k+j)%NSEG]=who
                    events.append((t,who,"wall"))
                p[0],p[1]=CX+nx*(RC-BR-0.5),CY+ny*(RC-BR-0.5)
        a,b=P; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy)
        if d<2*BR and d>0:
            nx,ny=dx/d,dy/d; rv=(b[2]-a[2])*nx+(b[3]-a[3])*ny
            if rv<0:
                a[2]+=rv*nx; a[3]+=rv*ny; b[2]-=rv*nx; b[3]-=rv*ny; events.append((t,2,"hit"))
            o=(2*BR-d)/2; a[0]-=nx*o; a[1]-=ny*o; b[0]+=nx*o; b[1]+=ny*o
        frames.append((P[0][0],P[0][1],P[1][0],P[1][1],tuple(seg))); t+=dt
    return frames,events
def score(seg): return seg.count(0),seg.count(1)
best=None
for seed in range(1,40):
    fr,ev=simulate(seed)
    lead=[]; 
    for i in range(0,len(fr),60):
        r,b=score(fr[i][4]); lead.append(0 if r>b else 1 if b>r else -1)
    changes=sum(1 for x,y in zip(lead,lead[1:]) if x!=y and x>=0 and y>=0)
    r,b=score(fr[-1][4]); margin=abs(r-b)
    good=(changes,-abs(margin-8)) if margin>=3 else (-1,0)
    if best is None or good>best[0]: best=(good,seed,fr,ev,r,b)
_,SEED,FR,EV,RF,BF=best
print("seed",SEED,"final red",RF,"blue",BF,"lead-change score",best[0])
DUR=HOOK+GAME+5.0
def st(ts): return FR[min(len(FR)-1,max(0,int(ts*600)))]
def frame(t):
    c=BG.copy(); s=t-HOOK; f=st(s) if s>=0 else (CX-120,CY-100,CX+120,CY-100,tuple([-1]*NSEG))
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    for k in range(NSEG):
        col=(70,80,100) if f[4][k]==-1 else (REDC if f[4][k]==0 else BLUEC)
        a0=k*360/NSEG; dr.arc((CX-RC-14,CY-RC-14,CX+RC+14,CY+RC+14),a0,a0+360/NSEG+0.6,fill=col+(255,),width=16)
    for (x,y),col in (((f[0],f[1]),REDC),((f[2],f[3]),BLUEC)):
        dr.ellipse((x-BR-8,y-BR-8,x+BR+8,y+BR+8),fill=col+(50,)); dr.ellipse((x-BR,y-BR,x+BR,y+BR),fill=col+(255,))
        dr.ellipse((x-BR*0.5,y-BR*0.6,x-BR*0.1,y-BR*0.25),fill=tuple(int(v*0.65+255*0.35) for v in col)+(255,))
    c.alpha_composite(L)
    if t<HOOK+0.5:
        a=fade(t,0.1,HOOK+0.5,0.3,0.4)
        put(c,text_img("PICK A COLOR:",FB,76,WHITE),W/2,300,1,a)
        put(c,text_img("RED",FB,110,REDC),W/2-230,420,1,a); put(c,text_img("or",FS,60,GRAY),W/2,420,1,a)
        put(c,text_img("BLUE",FB,110,BLUEC),W/2+240,420,1,a)
        return c.convert("RGB")
    r,b=score(f[4]); tot=NSEG
    x0,x1,y=110,970,400; wr=(x1-x0)*r/tot; wb=(x1-x0)*b/tot
    d2=ImageDraw.Draw(c)
    d2.rounded_rectangle((x0,y,x1,y+56),radius=28,fill=(40,48,66,255))
    if wr>2: d2.rounded_rectangle((x0,y,x0+wr,y+56),radius=28,fill=REDC+(255,))
    if wb>2: d2.rounded_rectangle((x1-wb,y,x1,y+56),radius=28,fill=BLUEC+(255,))
    d2.text((x0+20,y+28),f"{round(100*r/tot)}%",font=font(FB,40),fill=WHITE,anchor="lm")
    d2.text((x1-20,y+28),f"{round(100*b/tot)}%",font=font(FB,40),fill=WHITE,anchor="rm")
    if s<GAME: put(c,text_img(f"{max(0,math.ceil(GAME-s))}s",FB,64,WHITE),W/2,320,1,1)
    else:
        k=s-GAME; win="RED WINS!" if RF>BF else "BLUE WINS!"; col=REDC if RF>BF else BLUEC
        put(c,text_img(win,FB,120,col),W/2,290,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>1.2: put(c,text_img("Did your color win?",FS,56,WHITE),W/2,1580,1,clamp((k-1.2)/0.3))
        if k>2.2: pill(c,"FOLLOW FOR MORE",W/2,1680,RED,WHITE,clamp((k-2.2)/0.3),42)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
ir=[0,0]; last=[-1,-1]
for et,who,kind in EV:
    if kind=="hit": au.tick(HOOK+et,0.2); continue
    if et-last[who]<0.05: continue
    last[who]=et; f=SCALE[MELODY[ir[who]%len(MELODY)]]*(0.5 if who==0 else 1.0); ir[who]+=1
    marimba(au,HOOK+et,f,0.2)
for k in range(10,0,-1): au.tick(HOOK+GAME-k,0.06 if k>3 else 0.12)
au.bell(HOOK+GAME,0.25); au.impact(HOOK+GAME,0.3)
au.save(SCR+"colors.wav"); render(frame,DUR,SCR+"colors.wav",OUT,SCR+"asmr_colors_")
