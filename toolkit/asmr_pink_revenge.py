import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_pink_revenge.mp4"
HOOK=0.0; G=1300.0; BR=12; NR=5; GAP=0.75
CENT=[(285,820),(795,820),(285,1330),(795,1330)]
RADII=[70+i*(225-70)/(NR-1) for i in range(NR)]
NAMES=["PURPLE","ORANGE","PINK","CYAN"]; COLS=[(168,85,247),(249,115,22),(236,72,153),(34,211,238)]
def sim(cx,cy,seed,max_t=60):
    rnd=random.Random(seed); spins=[(1.0+0.15*i)*(1 if (i+seed)%2==0 else -1) for i in range(NR)]
    x,y=cx+rnd.uniform(-15,15),cy-20; vx,vy=rnd.uniform(-250,250),-100.0; dt=1/600; t=0; ring=0
    fr=[]; bo=[]; br=[]; lb=0
    while t<max_t:
        vy+=G*dt; x+=vx*dt; y+=vy*dt
        if ring<NR:
            R=RADII[ring]; dx,dy=x-cx,y-cy; d=math.hypot(dx,dy); rot=spins[ring]*t+ring*1.1
            gap=GAP+0.01*(t-lb)
            if d+BR>=R:
                a=(math.atan2(dy,dx)-rot)%(2*math.pi); m=BR/R
                if d-BR>R+2: br.append(t); ring+=1; lb=t
                elif not (m<a<gap-m) and d<R+BR*0.6:
                    nx,ny=dx/d,dy/d; vn=vx*nx+vy*ny
                    if vn>0:
                        vx-=2*vn*nx; vy-=2*vn*ny; sp=max(math.hypot(vx,vy),620)
                        an=math.atan2(vy,vx)+rnd.uniform(-0.07,0.07); vx,vy=math.cos(an)*sp,math.sin(an)*sp; bo.append(t)
                    x,y=cx+nx*(R-BR-0.5),cy+ny*(R-BR-0.5)
        fr.append((x,y,ring,[spins[i]*t+i*1.1 for i in range(NR)],[GAP+(0.01*(t-lb) if i==ring else 0) for i in range(NR)]))
        t+=dt
        if ring>=NR: break
    return fr,bo,br
best=None
for base in range(60,400):
    res=[sim(cx,cy,base*10+i,max_t=30) for i,(cx,cy) in enumerate(CENT)]
    fin=[r[2][-1] if len(r[2])==NR else 99 for r in res]
    if max(fin)>26 or min(fin)<11: continue
    srt=sorted(fin)
    if fin[2]!=srt[0]: continue
    spread=srt[1]-srt[0]
    score=(0.25<spread<1.2, -abs(srt[-1]-22))
    if best is None or score>best[0]: best=(score,base,res,fin)
_,BASE,RES,FIN=best
ORDER=sorted(range(4),key=lambda i:FIN[i])
print("finish times",[round(f,1) for f in FIN],"order",[NAMES[i] for i in ORDER])
END=max(FIN); DUR=HOOK+END+4.0
def st(i,s): fr=RES[i][0]; return fr[min(len(fr)-1,max(0,int(s*600)))]
def frame(t):
    c=BG.copy(); s=t-HOOK
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    for i,(cx,cy) in enumerate(CENT):
        x,y,ring,rots,gaps=st(i,max(0,s))
        done=s>=FIN[i]
        for k in range(NR):
            if k<ring: continue
            R=RADII[k]; dr.arc((cx-R,cy-R,cx+R,cy+R),math.degrees(rots[k]+gaps[k]),math.degrees(rots[k]+2*math.pi),fill=COLS[i]+(int(255*(0.45+0.55*(k==ring))),),width=7)
        if not done or s-FIN[i]<1.5:
            dr.ellipse((x-BR-6,y-BR-6,x+BR+6,y+BR+6),fill=COLS[i]+(60,)); dr.ellipse((x-BR,y-BR,x+BR,y+BR),fill=COLS[i]+(255,))
    c.alpha_composite(L)
    for i,(cx,cy) in enumerate(CENT):
        if s>=FIN[i]:
            place=ORDER.index(i)+1; lab={1:"1st",2:"2nd",3:"3rd",4:"4th"}[place]
            k=s-FIN[i]; put(c,text_img(lab,FB,110 if place==1 else 80,GOLD if place==1 else WHITE),cx,cy,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        elif s<3.0:
            put(c,text_img(NAMES[i],FB,44,COLS[i]),cx,cy-255,1,1-clamp((s-2.6)/0.4))
    if s<3.0:
        a=1-clamp((s-2.6)/0.4)
        put(c,text_img("PINK'S REVENGE",FB,96,COLS[2]),W/2,330,1,a)
        put(c,text_img("Pick one before it's too late",FB,52,WHITE),W/2,440,1,a)
    elif s<FIN[ORDER[0]]:
        put(c,text_img("Can Pink redeem itself?",FB,60,WHITE),W/2,420,1,clamp((s-3.0)/0.3))
    else:
        w=ORDER[0]; k=s-FIN[w]
        put(c,text_img(("PINK GOT REVENGE!" if w==2 else f"{NAMES[w]} WINS!"),FB,92,COLS[w]),W/2,430,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if s>END+1.0: pill(c,"WHO GETS REVENGE NEXT? 👇".replace(" 👇",""),W/2,1060,RED,WHITE,clamp((s-END-1.0)/0.3),52); pill(c,"FOLLOW FOR THE NEXT RACE",W/2,1150,GOLD,(8,12,24),clamp((s-END-1.0)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.05)
OCT=[0.5,1.0,0.75,1.5]
for i in range(4):
    last=-1
    for j,bt in enumerate(RES[i][1]):
        if bt-last<0.08: continue
        last=bt; marimba(au,HOOK+bt,SCALE[MELODY[j%len(MELODY)]]*OCT[i]*(1 if OCT[i]<1.2 else 0.66),0.10)
    for bt in RES[i][2]: au.tick(HOOK+bt,0.15)
    au.bell(HOOK+FIN[i],0.18 if ORDER.index(i)==0 else 0.08)
au.impact(HOOK+FIN[ORDER[0]],0.3)
au.save(SCR+"pink.wav"); render(frame,DUR,SCR+"pink.wav",OUT,SCR+"asmr_pink_")
