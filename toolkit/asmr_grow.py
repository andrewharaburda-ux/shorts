import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_grow.mp4"
HOOK=2.5; G=1600.0
def simulate():
    r=16.0; x,y=CX+30,CY-200; vx,vy=320.0,0.0; dt=1/1200; t=0; out=[]; b=[]
    rnd=random.Random(2)
    while t<120:
        vy+=G*dt; x+=vx*dt; y+=vy*dt
        dx,dy=x-CX,y-CY; d=math.hypot(dx,dy)
        if d+r>=RC:
            nx,ny=dx/d,dy/d; vn=vx*nx+vy*ny
            if vn>0:
                vx-=2*vn*nx; vy-=2*vn*ny; sp=max(math.hypot(vx,vy),950)
                a=math.atan2(vy,vx)+rnd.uniform(-0.05,0.05); vx,vy=math.cos(a)*sp,math.sin(a)*sp
                r+=4.2 if r<RC*0.8 else 2.0; b.append((t,r))
            x,y=CX+nx*(RC-r-0.5),CY+ny*(RC-r-0.5)
        out.append((x,y,r)); t+=dt
        if r>=RC-6: break
    return out,b,t
ST,BOUNCES,END=simulate()
print("fills at",round(END,1),"bounces",len(BOUNCES))
DUR=HOOK+END+4.0
def st(ts): i=min(len(ST)-1,max(0,int(ts*1200))); return ST[i]
def frame(t):
    c=BG.copy(); s=t-HOOK
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    dr.ellipse((CX-RC-6,CY-RC-6,CX+RC+6,CY+RC+6),outline=(255,255,255,200),width=6)
    x,y,r=st(max(0,s)) if s<END else (CX,CY,RC-6)
    h=(r/RC)*0.8
    if s>=END:
        k=s-END; r=RC-6+8*max(0,1-k/0.3)
    for k in range(10,0,-1):
        tt=s-k*0.015
        if 0<tt<END:
            tx,ty,tr=st(tt); dr.ellipse((tx-tr,ty-tr,tx+tr,ty+tr),fill=hue(h,0.7,1,int(40*(1-k/10))))
    dr.ellipse((x-r,y-r,x+r,y+r),fill=hue(h,0.7,1.0))
    bc=hue(h,0.7,1.0); dr.ellipse((x-r*0.55,y-r*0.65,x-r*0.15,y-r*0.3),fill=tuple(int(v*0.7+255*0.3) for v in bc[:3])+(255,))
    c.alpha_composite(L)
    if t<HOOK+0.5: hook_text(c,t,"Every bounce,","the ball gets BIGGER",HOOK+0.5)
    elif s<END:
        n=sum(1 for bt,_ in BOUNCES if bt<=s)
        put(c,text_img(f"BOUNCES: {n}",FB,70,WHITE),W/2,360,1,clamp((t-HOOK-0.5)/0.3))
        put(c,text_img(f"{int(100*r/RC)}% full",FS,50,GRAY),W/2,440,1,clamp((t-HOOK-0.5)/0.3))
    else:
        k=s-END
        put(c,text_img("IT FILLED",FB,110,GOLD),W/2,330,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        put(c,text_img("THE CIRCLE",FB,110,GOLD),W/2,450,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>1.5: pill(c,"FOLLOW FOR MORE",W/2,1640,RED,WHITE,clamp((k-1.5)/0.3),42)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
last=-1
for i,(bt,r) in enumerate(BOUNCES):
    if bt-last<0.05: continue
    last=bt; marimba(au,HOOK+bt,SCALE[MELODY[i%len(MELODY)]]*(1.0 if r<300 else 0.5 if False else 1.0),0.2)
au.bell(HOOK+END,0.25); au.impact(HOOK+END,0.35)
au.save(SCR+"grow.wav"); render(frame,DUR,SCR+"grow.wav",OUT,SCR+"asmr_grow_")
