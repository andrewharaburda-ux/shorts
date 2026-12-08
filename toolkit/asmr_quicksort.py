import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/asmr_quicksort.mp4"
N=150; HOOK=3.0; SORT_T=24.0
rnd=random.Random(9); arr=list(range(N)); rnd.shuffle(arr)
OPS=[]  # (index, value) writes, plus snapshots
a=arr[:]
def quick_sort(lo,hi):
    if lo>=hi: return
    p=a[(lo+hi)//2]; i,j=lo,hi
    while i<=j:
        while a[i]<p: i+=1
        while a[j]>p: j-=1
        if i<=j:
            a[i],a[j]=a[j],a[i]; OPS.append((i,a[i])); OPS.append((j,a[j])); i+=1; j-=1
    quick_sort(lo,j); quick_sort(i,hi)
quick_sort(0,N-1)
print("writes",len(OPS))
SWEEP=3.0; DUR=HOOK+SORT_T+SWEEP+4.0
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
        put(c,text_img("Watch a computer",FB,76,WHITE),W/2,380,1,aa)
        put(c,text_img("sort a rainbow",FB,96,GOLD),W/2,480,1,aa)
    elif t<HOOK+SORT_T:
        put(c,text_img(f"{n} moves",FB,64,WHITE),W/2,420,1,clamp((t-HOOK-0.4)/0.3))
        put(c,text_img("Quick sort",FS,44,GRAY),W/2,500,1,clamp((t-HOOK-0.4)/0.3))
    if t>=HOOK+SORT_T+SWEEP:
        k=t-HOOK-SORT_T-SWEEP
        put(c,text_img("SORTED.",FB,130,GOLD),W/2,440,0.7+0.3*eback(k/0.4),clamp(k/0.2))
        if k>1.4: pill(c,"FOLLOW FOR MORE",W/2,1640,RED,WHITE,clamp((k-1.4)/0.3),42)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.04)
def beep(t0,f,v,d=0.06):
    n=int(d*SR); ts=np.arange(n)/SR; e=np.minimum(1,ts/0.004)*np.exp(-ts*30)
    au.add((np.sin(2*np.pi*f*ts)+0.25*np.sin(4*np.pi*f*ts))*e*v,t0)
for j,(k,v) in enumerate(OPS):
    beep(HOOK+SORT_T*j/len(OPS),220+v*6,0.10)
for i in range(N): beep(HOOK+SORT_T+SWEEP*i/N,220+i*6,0.08)
au.bell(HOOK+SORT_T+SWEEP,0.25)
au.save(SCR+"quicksort.wav"); render(frame,DUR,SCR+"quicksort.wav",OUT,SCR+"asmr_quicksort_")
