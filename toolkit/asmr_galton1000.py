import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_galton1000.mp4"
ROWS=12; DX=68; DY=54; TOPY=560; BR=4; NB=1000
BIN_TOP=TOPY+ROWS*DY+20; BIN_BOT=1560; HOOK=2.8
RELEASE=[HOOK+0.3+28.0*(i/NB)**1.15 for i in range(NB)]  # release times, speeding up
STEP=0.085
rnd=random.Random(11)
PATHS=[[rnd.random()<0.5 for _ in range(ROWS)] for _ in range(NB)]
BIN=[sum(p) for p in PATHS]
def peg_x(row,k): return CX+(k-row/2)*DX
def ball_pos(i,t):
    t0=RELEASE[i]
    if t<t0: return None
    s=(t-t0)/STEP
    if s<ROWS:
        row=int(s); f=s-row
        k=sum(PATHS[i][:row]); x0=peg_x(row,k); x1=peg_x(row+1,k+PATHS[i][row])
        x=x0+(x1-x0)*f; y=TOPY+row*DY-14+DY*f-30*math.sin(math.pi*f)*0.6
        return x,y,False
    return None
# landing order per bin to stack
landed=sorted(range(NB),key=lambda i:RELEASE[i])
STACK={}; cnt=[0]*(ROWS+1)
for i in landed: STACK[i]=cnt[BIN[i]]; cnt[BIN[i]]+=1
PER_ROW=7
def stack_pos(i):
    b=BIN[i]; k=STACK[i]; row,col=divmod(k,PER_ROW)
    x=peg_x(ROWS,b)-((PER_ROW-1)/2)*(2*BR+1)+col*(2*BR+1)
    return x,BIN_BOT-BR-row*(2*BR+1)
END=RELEASE[-1]+ROWS*STEP+0.6; DUR=END+5.0
def frame(t):
    c=BG.copy(); L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    for r in range(ROWS):
        for k in range(r+1):
            x=peg_x(r,k); y=TOPY+r*DY; dr.ellipse((x-5,y-5,x+5,y+5),fill=(200,210,230,255))
    for b in range(ROWS+2):
        x=peg_x(ROWS,b)-DX/2; dr.line((x,BIN_TOP,x,BIN_BOT),fill=(255,255,255,70),width=3)
    dr.line((peg_x(ROWS,0)-DX/2,BIN_BOT+2,peg_x(ROWS,ROWS)+DX/2,BIN_BOT+2),fill=(255,255,255,120),width=3)
    for i in range(NB):
        p=ball_pos(i,t); col=hue(i/NB*0.8+0.05,0.65,1.0)
        if p:
            x,y,_=p; dr.ellipse((x-BR,y-BR,x+BR,y+BR),fill=col)
        elif t>=RELEASE[i]+ROWS*STEP:
            tf=t-(RELEASE[i]+ROWS*STEP); x,y=stack_pos(i)
            sy=TOPY+ROWS*DY-14; yy=min(y,sy+(y-sy)*min(1,tf/0.25)**2) if tf<0.25 else y
            dr.ellipse((x-BR,yy-BR,x+BR,yy+BR),fill=col)
    c.alpha_composite(L)
    if t<HOOK+0.6: hook_text(c,t,"Watch 1,000 balls make","a perfect shape",HOOK+0.6,300)
    elif t<END:
        n=sum(1 for i in range(NB) if t>=RELEASE[i]+ROWS*STEP)
        put(c,text_img(f"{n} / {NB}",FB,70,WHITE),W/2,380,1,clamp((t-HOOK-0.6)/0.3))
    if t>=END:
        k=t-END; a=clamp(k/0.6)
        L2=Image.new("RGBA",(W,H),(0,0,0,0)); d2=ImageDraw.Draw(L2)
        pts=[]
        for xi in range(0,401):
            b=xi/400*ROWS; mu=ROWS/2; sd=math.sqrt(ROWS)/2
            dens=NB*math.exp(-((b-mu)**2)/(2*sd*sd))/(sd*math.sqrt(2*math.pi))
            h=dens/PER_ROW*(2*BR+1)
            pts.append((peg_x(ROWS,0)+b*DX,BIN_BOT-h-6))
        n=int(len(pts)*clamp(k/1.0))
        if n>1: d2.line(pts[:n],fill=GOLD+(int(255*a),),width=7,joint="curve")
        c.alpha_composite(L2)
        put(c,text_img("THE BELL CURVE",FB,100,GOLD),W/2,360,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>1.2: put(c,text_img("Random every time. Same shape every time.",FS,42,WHITE),W/2,460,1,clamp((k-1.2)/0.3))
        if k>2.4: pill(c,"FOLLOW FOR MORE",W/2,1640,RED,WHITE,clamp((k-2.4)/0.3),54)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.06)
rr=random.Random(3)
for i in range(NB):
    for r in range(ROWS):
        click(au,RELEASE[i]+r*STEP,rr.choice((1800,2100,2400,2700,3000)),0.025)
    marimba(au,RELEASE[i]+ROWS*STEP+0.2,SCALE[BIN[i]%len(SCALE)],0.03)
au.bell(END,0.25)
au.save(SCR+"galton1000.wav"); render(frame,DUR,SCR+"galton1000.wav",OUT,SCR+"asmr_galton1000_")
