import sys, math, colorsys, random; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/ball_escape15.mp4"
CX,CY=540,1000; NR=15; R_IN,R_OUT=90,480; BR=13; G=1500.0
RADII=[R_IN+(R_OUT-R_IN)*i/(NR-1) for i in range(NR)]
SPIN=[(0.9+0.12*i)*(1 if i%2==0 else -1) for i in range(NR)]
HOOK=3.0
SEED15=int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 11
# ---------- physics simulation ----------
def simulate(gap0=0.80,seed=SEED15,max_t=120):
    rnd=random.Random(seed)
    x,y=CX,CY-40; vx,vy=260.0,-120.0
    dt=1/600; t=0.0; ring=0; stuck=0.0
    frames=[]; bounces=[]; breaks=[]; gaps=[gap0]*NR
    while t<max_t:
        if ring<NR:
            R=RADII[ring]; ang_ring=SPIN[ring]*t+ring*0.9
            vy+=G*dt; x+=vx*dt; y+=vy*dt
            dx,dy=x-CX,y-CY; d=math.hypot(dx,dy)
            gap=gaps[ring]+0.004*stuck  # gap slowly widens if the ball is stuck a long time
            if d+BR>=R:
                a=(math.atan2(dy,dx)-ang_ring)%(2*math.pi)
                in_gap=a<gap or a>2*math.pi-0.0  # gap spans [0,gap)
                margin=BR/R
                in_gap=(margin<a<gap-margin)
                if d-BR>R+2:
                    breaks.append((t,ring)); ring+=1; stuck=0.0
                elif not in_gap and d<R+BR*0.6:
                    nx,ny=dx/d,dy/d; vn=vx*nx+vy*ny
                    if vn>0:
                        vx-=2*vn*nx; vy-=2*vn*ny
                        sp=math.hypot(vx,vy); target=max(sp*1.0,900)
                        vx,vy=vx/sp*target,vy/sp*target
                        # tiny random nudge so it never gets in a loop
                        ang=math.atan2(vy,vx)+rnd.uniform(-0.06,0.06); vx,vy=math.cos(ang)*target,math.sin(ang)*target
                        bounces.append((t,ring))
                    x,y=CX+nx*(R-BR-0.5),CY+ny*(R-BR-0.5)
            stuck+=dt
        else:
            vy+=G*dt; x+=vx*dt; y+=vy*dt
        frames.append((t,x,y,ring)); t+=dt
        if ring>=NR and t>breaks[-1][0]+2.5: break
    return frames,bounces,breaks
frames,bounces,breaks=simulate()
T0=HOOK  # simulation starts after the hook
SIM_END=breaks[-1][0]
print("escape time",round(SIM_END,1),"bounces",len(bounces),"breaks",[round(b[0],1) for b in breaks])
DUR=T0+SIM_END+4.5
step=10  # frames list is at 600Hz; 30fps -> every 20 samples
def state(ts):
    i=min(len(frames)-1,max(0,int(ts*600))); return frames[i]
def ring_col(i,a=255):
    r,g,b=colorsys.hsv_to_rgb((i/NR)*0.85,0.75,1.0); return (int(r*255),int(g*255),int(b*255),a)
# particles from breaks
PARTS=[]
pr=random.Random(5)
for tb,ri in breaks:
    R=RADII[ri]
    for k in range(70):
        a=pr.uniform(0,2*math.pi); sp=pr.uniform(150,600)
        PARTS.append((tb,ri,CX+R*math.cos(a),CY+R*math.sin(a),math.cos(a)*sp,math.sin(a)*sp))
def frame(t):
    c=BG.copy()
    st=t-T0
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    cur=state(st)[3] if st>=0 else 0
    lb=max([b[0] for b in breaks if b[0]<=st] or [0.0])
    for i in range(NR):
        gap=0.80+(0.004*max(0,st-lb) if i==cur else 0)
        if i<cur: continue
        R=RADII[i]; rot=SPIN[i]*max(0,st)+i*0.9
        # draw arc excluding the gap (PIL angles in degrees, clockwise from x-axis)
        start=math.degrees(rot+gap); end=math.degrees(rot+2*math.pi)
        a=255 if st>=0 or t>i*0.15 else 0
        if st<0: a=int(255*clamp((t-i*0.12)/0.3))
        dr.arc((CX-R,CY-R,CX+R,CY+R),start,end,fill=ring_col(i,a),width=10)
    # particles
    for tb,ri,px0,py0,vx,vy in PARTS:
        age=st-tb
        if 0<=age<1.2:
            px=px0+vx*age; py=py0+vy*age+0.5*G*age*age*0.5
            al=int(255*(1-age/1.2)); s=6
            dr.rectangle((px-s,py-s,px+s,py+s),fill=ring_col(ri,al))
    # ball + trail
    if st>=0:
        for k in range(14,0,-1):
            tt=st-k*0.012
            if tt<0: continue
            _,bx,by,_=state(tt); r=BR*(1-k/18)
            dr.ellipse((bx-r,by-r,bx+r,by+r),fill=(255,255,255,int(90*(1-k/14))))
        _,bx,by,_=state(st)
        dr.ellipse((bx-BR-8,by-BR-8,bx+BR+8,by+BR+8),fill=(255,255,255,40))
        dr.ellipse((bx-BR,by-BR,bx+BR,by+BR),fill=(255,255,255,255))
    else:
        dr.ellipse((CX-BR,CY-40-BR,CX+BR,CY-40+BR),fill=(255,255,255,255))
    c.alpha_composite(L)
    if t<HOOK+0.6:
        a=fade(t,0.1,HOOK+0.6,0.3,0.4)
        put(c,text_img("Can the ball escape",FB,76,WHITE),W/2,330,1,a)
        put(c,text_img("all 15 rings?",FB,96,GOLD),W/2,430,1,a)
    else:
        left=NR-(state(st)[3] if st<SIM_END+0.01 else NR)
        a=clamp((t-HOOK-0.6)/0.3)
        if st<SIM_END:
            put(c,text_img(f"RINGS LEFT: {left}",FB,72,WHITE),W/2,380,1,a)
        else:
            k=st-SIM_END
            put(c,text_img("ESCAPED!",FB,130,GOLD),W/2,400,0.7+0.3*eback(k/0.4),clamp(k/0.2))
            if k>1.2: put(c,text_img("Watch it again?",FS,56,GRAY),W/2,520,1,clamp((k-1.2)/0.3))
            if k>2.0: pill(c,"FOLLOW FOR MORE",W/2,1640,RED,WHITE,clamp((k-2.0)/0.3),42)
    return c.convert("RGB")
# ---------- sound ----------
au=Audio(DUR)
au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
SCALE=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3,784.0,880.0]  # C major pentatonic, 2 octaves
MELODY=[0,2,4,5,4,2,3,4,6,5,4,2,0,1,2,4,5,7,6,4]
def marimba(t0,f,v):
    n=int(0.6*SR); ts=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*ts)+0.35*np.sin(2*np.pi*f*4*ts)*np.exp(-ts*30))*np.exp(-ts*7)
    au.add(s*v,t0)
last=-1
for i,(tb,ri) in enumerate(bounces):
    if tb-last<0.06: continue
    last=tb; f=SCALE[MELODY[i%len(MELODY)]]*(1+0.0*ri)
    marimba(T0+tb,f,0.22)
def shatter(t0):
    n=int(0.8*SR); ts=np.arange(n)/SR; nz=np.random.default_rng(int(t0*100)).normal(0,1,n)
    nz=nz-Audio._lp(nz,3); s=nz*np.exp(-ts*9)*0.35
    for f in (1568,2093,2637): s+=np.sin(2*np.pi*f*ts)*np.exp(-ts*5)*0.15
    au.add(s,t0)
for tb,ri in breaks: shatter(T0+tb)
au.bell(T0+SIM_END,0.25); au.impact(T0+SIM_END,0.3)
au.save(SCR+"ball15.wav")
render(frame,DUR,SCR+"ball15.wav",OUT,SCR+"ball_escape15_")
