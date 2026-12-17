import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_sort.mp4"
N=100; HOOK=2.0; SORT_T=20.0
rnd=random.Random(4); arr=list(range(N)); rnd.shuffle(arr)
OPS=[]  # (index, value) writes, plus snapshots
a=arr[:]
ALGO=sys.argv[sys.argv.index("--algo")+1] if "--algo" in sys.argv else "heap"
LABEL={"heap":"Heap sort","radix":"Radix sort","shell":"Shell sort","cocktail":"Cocktail shaker sort","comb":"Comb sort"}[ALGO]
OUT=f"/home/user/youtube/shorts/asmr_sort_{ALGO}.mp4"
def wr(k,v): a[k]=v; OPS.append((k,v))
def sw(i,j):
    x,y=a[i],a[j]; wr(i,y); wr(j,x)
if ALGO=="heap":
    def sift(st,end):
        r=st
        while 2*r+1<=end:
            c=2*r+1
            if c+1<=end and a[c]<a[c+1]: c+=1
            if a[r]<a[c]: sw(r,c); r=c
            else: return
    for st in range(N//2-1,-1,-1): sift(st,N-1)
    for end in range(N-1,0,-1): sw(0,end); sift(0,end-1)
elif ALGO=="radix":
    B=4; e=1
    while e<N:
        buckets=[[] for _ in range(B)]
        for v in a: buckets[(v//e)%B].append(v)
        k=0
        for bk in buckets:
            for v in bk: wr(k,v); k+=1
        e*=B
elif ALGO=="shell":
    gap=N//2
    while gap>0:
        for i in range(gap,N):
            j=i
            while j>=gap and a[j-gap]>a[j]: sw(j,j-gap); j-=gap
        gap//=2
elif ALGO=="cocktail":
    lo,hi=0,N-1
    while lo<hi:
        for i in range(lo,hi):
            if a[i]>a[i+1]: sw(i,i+1)
        hi-=1
        for i in range(hi,lo,-1):
            if a[i-1]>a[i]: sw(i,i-1)
        lo+=1
elif ALGO=="comb":
    gap=N; done=False
    while not done:
        gap=max(1,int(gap/1.3)); done=(gap==1)
        for i in range(N-gap):
            if a[i]>a[i+gap]: sw(i,i+gap); done=False
assert a==sorted(a)
print("writes",len(OPS))
H1,H2=("You asked for",ALGO.upper()+" SORT") if ALGO in ("comb","shell") else ("Watch a computer","sort a rainbow")
SWEEP=2.5; DUR=HOOK+SORT_T+SWEEP+3.0
STATES=[arr[:]]; cur=arr[:]
for k,v in OPS: cur[k]=v; STATES.append(cur[:])
def op_at(t): return int(clamp((t-HOOK)/SORT_T)*len(OPS))
X0,X1,YB,HMAX=60,1020,1450,800
def frame(t):
    c=BG.copy(); n=op_at(t); A=STATES[n]
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); bw=(X1-X0)/N
    hi=OPS[n-1][0] if 0<n<=len(OPS) and t<HOOK+SORT_T else -1
    sweep=(t-HOOK-SORT_T)/SWEEP if t>HOOK+SORT_T else -1
    for i,v in enumerate(A):
        h=HMAX*(0.1+0.9*(v+1)/N); col=hue(v/N*0.85,0.75,1.0)
        if i==hi: col=(255,255,255,255)
        if 0<=sweep and i/N<=sweep: col=hue(v/N*0.85,0.45,1.0)
        dr.rectangle((X0+i*bw+1,YB-h,X0+(i+1)*bw-1,YB),fill=col)
    c.alpha_composite(L)
    if t<HOOK+0.4:
        aa=fade(t,0.1,HOOK+0.4,0.3,0.3)
        put(c,text_img(H1,FB,76,WHITE),W/2,380,1,aa)
        put(c,text_img(H2,FB,96,GOLD),W/2,480,1,aa)
    elif t<HOOK+SORT_T:
        put(c,text_img(f"{n} moves",FB,64,WHITE),W/2,420,1,clamp((t-HOOK-0.4)/0.3))
        put(c,text_img(LABEL,FS,44,GRAY),W/2,500,1,clamp((t-HOOK-0.4)/0.3))
    if t>=HOOK+SORT_T+SWEEP:
        k=t-HOOK-SORT_T-SWEEP
        put(c,text_img("SORTED.",FB,130,GOLD),W/2,440,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>1.4: pill(c,"FOLLOW FOR MORE",W/2,1400,RED,WHITE,clamp((k-1.4)/0.3),54)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.04)
def beep(t0,f,v,d=0.06):
    n=int(d*SR); ts=np.arange(n)/SR; e=np.minimum(1,ts/0.004)*np.exp(-ts*30)
    au.add((np.sin(2*np.pi*f*ts)+0.25*np.sin(4*np.pi*f*ts))*e*v,t0)
for j,(k,v) in enumerate(OPS):
    beep(HOOK+SORT_T*j/len(OPS),220+v*9,0.10)
for i in range(N): beep(HOOK+SORT_T+SWEEP*i/N,220+i*9,0.08)
au.bell(HOOK+SORT_T+SWEEP,0.25)
au.save(SCR+f"sort_{ALGO}.wav"); render(frame,DUR,SCR+f"sort_{ALGO}.wav",OUT,SCR+f"asmr_sort_{ALGO}_")
