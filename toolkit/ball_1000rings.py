import sys, math, colorsys, random; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/ball_1000rings.mp4"
CX,CY=540,1050; NR=1000; R=190.0; SP=3.2; BR=11; G=1400.0; GAP=0.95; RMAX=470
SEED=int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 7
GOLDA=2.399963
def spin(i): return (1.15+0.25*((i*7)%5)/4)*(1 if i%2==0 else -1)
def phase(i): return i*GOLDA
# ---------- physics (screen space; the world zooms in by R/(R+SP) after every ring) ----------
def simulate(seed):
    rnd=random.Random(seed)
    x,y=CX+40.0,CY-30.0; vx,vy=420.0,-260.0
    dt=1/1200; t=0.0; ring=0
    samp=[]; bounces=[]; breaks=[]; k=0
    zs=R/(R+SP)
    tend=None
    while t<4000:
        if ring>=NR:
            if tend is None: tend=t
            if t>tend+6: break
            vy+=G*dt; x+=vx*dt; y+=vy*dt
            if k%10==0: samp.append((x,y,ring))
            k+=1; t+=dt; continue
        vy+=G*dt; x+=vx*dt; y+=vy*dt
        dx,dy=x-CX,y-CY; d=math.hypot(dx,dy)
        if d+BR>=R:
            a=(math.atan2(dy,dx)-(spin(ring)*t+phase(ring)))%(2*math.pi)
            m=BR/R*0.8
            if m<a<GAP-m and d>R:
                breaks.append(t); ring+=1
                x,y=CX+dx*zs,CY+dy*zs; vx*=zs; vy*=zs
            elif not (m<a<GAP-m):
                nx,ny=dx/d,dy/d; vn=vx*nx+vy*ny
                if vn>0:
                    vx-=2*vn*nx; vy-=2*vn*ny
                    sp=math.hypot(vx,vy); tg=max(sp,820)
                    ang=math.atan2(vy,vx)+rnd.uniform(-0.08,0.08)
                    vx,vy=math.cos(ang)*tg,math.sin(ang)*tg
                    bounces.append(t)
                x,y=CX+nx*(R-BR-0.3),CY+ny*(R-BR-0.3)
        if k%10==0: samp.append((x,y,ring))
        k+=1; t+=dt
    return samp,bounces,breaks
samp,bounces,breaks=simulate(SEED)
S=breaks[-1]
print("seed",SEED,"sim seconds",round(S,1),"bounces",len(bounces),"rings",len(breaks))
if "--sim" in sys.argv: sys.exit()
# ---------- time warp: real speed at the start and for the final ring, fast-forward in between ----------
HOOK=0.0; A=7.0; V=44.0; SLOW=4.0   # video time when the sim ends = V
B0,B1=A+1.5,V-SLOW-1.0
def bump(v):
    if v<A or v>V-SLOW: return 0.0
    if v<B0: return (v-A)/(B0-A)
    if v>B1: return (V-SLOW-v)/(V-SLOW-B1)
    return 1.0
NV=int(V*600); vs=np.arange(NV+1)/600
bb=np.array([bump(v) for v in vs]); one=np.ones_like(vs)
K=(S-np.trapezoid(one,vs))/np.trapezoid(bb,vs)
speed=1+K*bb
cum=np.concatenate([[0],np.cumsum((speed[1:]+speed[:-1])/2/600)])
def simt(v):
    if v>=V: return S+(v-V)
    return float(np.interp(v,vs,cum))
def spd(v): return float(np.interp(min(v,V),vs,speed))
DUR=V+5.0
bounce_arr=np.array(bounces); break_arr=np.array(breaks)
def state(st):
    i=min(len(samp)-1,max(0,int(st*120))); return samp[i]
def col(i,a=255):
    r,g,b=colorsys.hsv_to_rgb((i/140.0)%1.0,0.72,1.0); return (int(r*255),int(g*255),int(b*255),a)
def frame(t):
    c=BG.copy(); st=simt(t)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    nb=int(np.searchsorted(break_arr,st,side="right"))
    # smooth zoom: rings slide inward over 0.12 s of sim time after each break
    frac=0.0
    if nb>0 and nb<NR:
        frac=1-clamp((st-break_arr[nb-1])/0.12)
    if nb<NR:
        j=nb
        while True:
            rr=R+(j-nb+frac)*SP*(R+SP*(j-nb))/R
            if rr>RMAX or j>=NR: break
            rot=spin(j)*st+phase(j)
            w=5 if j==nb else 3
            a=255 if j==nb else int(110+120*clamp(1-(rr-R)/(RMAX-R)))
            dr.arc((CX-rr,CY-rr,CX+rr,CY+rr),math.degrees(rot+GAP),math.degrees(rot+2*math.pi),fill=col(j,a),width=w)
            j+=1
    # ball + short trail (only when playing near real speed)
    s=spd(t)
    bx,by,_=state(st)
    if s<3:
        for k in range(10,0,-1):
            tt=st-k*0.012*s
            if tt<0: continue
            px,py,r0=state(tt)
            if r0!=state(st)[2]: continue
            r=BR*(1-k/14)
            dr.ellipse((px-r,py-r,px+r,py+r),fill=(255,255,255,int(80*(1-k/10))))
    dr.ellipse((bx-BR-7,by-BR-7,bx+BR+7,by+BR+7),fill=(255,255,255,45))
    dr.ellipse((bx-BR,by-BR,bx+BR,by+BR),fill=(255,255,255,255))
    if st>=S:
        k=st-S
        for q in range(7):
            age=k-q*0.12
            if 0<age<1.6:
                rr=R+age*520; al=int(200*(1-age/1.6))
                dr.ellipse((CX-rr,CY-rr,CX+rr,CY+rr),outline=col(q*20,al),width=6)
    c.alpha_composite(L)
    n_b=int(np.searchsorted(bounce_arr,st,side="right"))
    if t<3.2:
        a=fade(t,0.0,3.2,0.05,0.3)
        put(c,text_img("GUESS HOW MANY BOUNCES",FB,70,WHITE),W/2,300,1,a)
        put(c,text_img("to escape 1,000 rings",FB,82,GOLD),W/2,400,1,a)
        put(c,text_img("comment before it ends",FS,48,GRAY),W/2,490,1,a)
    elif st<S:
        a=clamp((t-3.2)/0.3)
        put(c,text_img(f"BOUNCES: {n_b:,}",FB,84,WHITE),W/2,300,1,a)
        put(c,text_img(f"RINGS LEFT: {NR-nb:,}",FB,58,GOLD),W/2,400,1,a)
        if s>1.5: put(c,text_img(f"FAST FORWARD x{int(round(s))}",FS,40,GRAY),W/2,478,1,a)
        elif NR-nb==1: put(c,text_img("LAST RING...",FS,46,RED),W/2,478,1,a)
    else:
        k=t-V
        put(c,text_img("ESCAPED!",FB,120,GOLD),W/2,300,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>0.6: put(c,text_img(f"{len(bounces):,} BOUNCES",FB,92,WHITE),W/2,430,0.8+0.2*eback((k-0.6)/0.4),clamp((k-0.6)/0.2))
        if k>1.6: pill(c,"HOW CLOSE WAS YOUR GUESS?",W/2,1200,(30,44,78),WHITE,clamp((k-1.6)/0.3),50)
        if k>2.4: pill(c,"FOLLOW FOR MORE",W/2,1300,RED,WHITE,clamp((k-2.4)/0.3),54)
    return c.convert("RGB")
if "--still" in sys.argv:
    for a in sys.argv[sys.argv.index("--still")+1:]:
        frame(float(a)).save(SCR+f"r1000_{a}.png")
    sys.exit()
# ---------- sound ----------
au=Audio(DUR)
au.pad([130.8,196,261.6,329.6],0,DUR,0.045)
SCALE=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3,784.0,880.0]
MEL=[0,2,4,5,4,2,3,4,6,5,4,2,0,1,2,4,5,7,6,4]
def marimba(t0,f,v):
    n=int(0.5*SR); ts=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*ts)+0.35*np.sin(2*np.pi*f*4*ts)*np.exp(-ts*30))*np.exp(-ts*8)
    au.add(s*v,t0)
def ping(t0,f,v):
    n=int(0.35*SR); ts=np.arange(n)/SR
    au.add(np.sin(2*np.pi*f*ts)*np.exp(-ts*12)*v,t0)
# map sim events to video time
vt_of=lambda arr: np.interp(arr,cum,vs) if len(arr) else arr
bv=vt_of(np.minimum(bounce_arr,S)); kv=vt_of(np.minimum(break_arr,S))
last=-1; n=0
for v in bv:
    if v-last<0.055: continue
    last=v; marimba(v,SCALE[MEL[n%len(MEL)]],0.2); n+=1
last=-1
for i,v in enumerate(kv):
    if v-last<0.09: continue
    last=v; ping(v,1568*(1+0.5*((i%3)/2)),0.12)
au.bell(V,0.28); au.impact(V,0.3)
au.save(SCR+"r1000.wav")
render(frame,DUR,SCR+"r1000.wav",OUT,SCR+"r1000_")
