import sys, math, colorsys, random; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
from ring_combo_sim import simulate, combos, CX, CY, R, SP, BR, GAP
SCR="/tmp/claude-0/s/348676788378/scratchpad/"
N=int(sys.argv[sys.argv.index("--n")+1]) if "--n" in sys.argv else 100
SEED=int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 2
HUE=float(sys.argv[sys.argv.index("--hue")+1]) if "--hue" in sys.argv else 0.0
OUT=f"/home/user/youtube/shorts/ball_rings{N}_s{SEED}.mp4"
RMAX=470; T0=0.0
samp,bounces,breaks,(spin,phase,grp)=simulate(N,SEED)
S=breaks[-1]; DUR=S+4.6
cmb=combos(breaks)
print("N",N,"seed",SEED,"escape",round(S,1),"bounces",len(bounces),"max combo",max(len(c) for c in cmb))
bounce_arr=np.array(bounces); break_arr=np.array(breaks)
def state(st):
    i=min(len(samp)-1,max(0,int(st*120))); return samp[i]
def col(i,a=255):
    r,g,b=colorsys.hsv_to_rgb((HUE+(i/N)*0.9)%1.0,0.75,1.0); return (int(r*255),int(g*255),int(b*255),a)
# combo popups: runs of 4+ rings passed at once
POPS=[(c[-1],len(c)) for c in cmb if len(c)>=4]
PR=random.Random(3)
PARTS=[]
for tb in breaks:
    for k in range(6):
        a=PR.uniform(0,2*math.pi); sp=PR.uniform(120,420); PARTS.append((tb,a,sp))
def frame(t):
    c=BG.copy(); st=t
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    nb=int(np.searchsorted(break_arr,st,side="right"))
    frac=0.0
    if 0<nb<N: frac=1-clamp((st-break_arr[nb-1])/0.10)
    j=nb
    while j<N:
        rr=R+(j-nb+frac)*SP
        if rr>RMAX: break
        rot=spin[j]*st+phase[j]
        w=6 if j==nb else 4
        a=255 if j==nb else int(120+120*clamp(1-(rr-R)/(RMAX-R)))
        dr.arc((CX-rr,CY-rr,CX+rr,CY+rr),math.degrees(rot+GAP),math.degrees(rot+2*math.pi),fill=col(j,a),width=w)
        j+=1
    # shards flying off broken rings
    for tb,a,sp in PARTS:
        age=st-tb
        if 0<=age<0.7:
            ri=int(np.searchsorted(break_arr,tb))
            rr=R+age*sp; px=CX+rr*math.cos(a); py=CY+rr*math.sin(a)+300*age*age
            al=int(220*(1-age/0.7)); s=4
            dr.rectangle((px-s,py-s,px+s,py+s),fill=col(ri,al))
    if st>=S:
        k=st-S
        for q in range(7):
            age=k-q*0.12
            if 0<age<1.6:
                rr=R+age*520; al=int(200*(1-age/1.6))
                dr.ellipse((CX-rr,CY-rr,CX+rr,CY+rr),outline=col(int(q*N/7),al),width=6)
    for kk in range(12,0,-1):
        tt=st-kk*0.012
        if tt<0: continue
        px,py,r0=state(tt)
        if r0!=state(st)[2] and st<S: continue
        r=BR*(1-kk/16)
        dr.ellipse((px-r,py-r,px+r,py+r),fill=(255,255,255,int(80*(1-kk/12))))
    bx,by,_=state(st)
    dr.ellipse((bx-BR-7,by-BR-7,bx+BR+7,by+BR+7),fill=(255,255,255,45))
    dr.ellipse((bx-BR,by-BR,bx+BR,by+BR),fill=(255,255,255,255))
    c.alpha_composite(L)
    n_b=int(np.searchsorted(bounce_arr,st,side="right"))
    if t<2.6:
        a=fade(t,0.0,2.6,0.05,0.3)
        put(c,text_img("GUESS HOW MANY BOUNCES",FB,70,WHITE),W/2,300,1,a)
        put(c,text_img(f"to escape {N} rings",FB,84,GOLD),W/2,400,1,a)
        put(c,text_img("comment before it ends",FS,48,GRAY),W/2,490,1,a)
    elif st<S:
        a=clamp((t-2.6)/0.3)
        put(c,text_img(f"BOUNCES: {n_b}",FB,90,WHITE),W/2,300,1,a)
        put(c,text_img(f"RINGS LEFT: {N-nb}",FB,60,GOLD),W/2,405,1,a)
        for tp,n in POPS:
            age=t-tp
            if 0<=age<0.9:
                put(c,text_img(f"x{n} RINGS!",FB,86,GOLD),W/2,560,0.6+0.4*eback(age/0.25),clamp((0.9-age)/0.25))
    else:
        k=t-S
        put(c,text_img("ESCAPED!",FB,120,GOLD),W/2,300,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>0.5: put(c,text_img(f"{len(bounces)} BOUNCES",FB,96,WHITE),W/2,430,0.8+0.2*eback((k-0.5)/0.4),clamp((k-0.5)/0.2))
        if k>1.4: pill(c,"HOW CLOSE WAS YOUR GUESS?",W/2,1200,(30,44,78),WHITE,clamp((k-1.4)/0.3),50)
        if k>2.1: pill(c,"FOLLOW FOR MORE",W/2,1300,RED,WHITE,clamp((k-2.1)/0.3),54)
    return c.convert("RGB")
if "--still" in sys.argv:
    for a in sys.argv[sys.argv.index("--still")+1:]:
        frame(float(a)).save(SCR+f"rc{N}_{a}.png")
    sys.exit()
au=Audio(DUR)
au.pad([130.8,196,261.6,329.6],0,DUR,0.045)
SC=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3,784.0,880.0,1046.5,1174.7,1318.5,1568.0,1760.0]
MEL=[0,2,4,5,4,2,3,4,6,5,4,2,0,1,2,4,5,7,6,4]
def marimba(t0,f,v):
    n=int(0.5*SR); ts=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*ts)+0.35*np.sin(2*np.pi*f*4*ts)*np.exp(-ts*30))*np.exp(-ts*8); au.add(s*v,t0)
def pluck(t0,f,v):
    n=int(0.3*SR); ts=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*ts)+0.5*np.sin(2*np.pi*2*f*ts))*np.exp(-ts*14); au.add(s*v,t0)
for i,tb in enumerate(bounces): marimba(tb,SC[MEL[i%len(MEL)]],0.22)
for c_ in cmb:
    for k,tb in enumerate(c_): pluck(tb,SC[min(k,len(SC)-1)]*(1 if k<len(SC) else 1),0.10)
au.bell(S,0.28); au.impact(S,0.3)
au.save(SCR+"rc.wav")
render(frame,DUR,SCR+"rc.wav",OUT,SCR+"rc_")
