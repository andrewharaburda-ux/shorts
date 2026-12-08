import sys, math; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/penny_asmr.mp4"
HOOK=4.0
# day n appears at time T[n]; slow at first, faster in the middle, slow for the last days (drama)
gaps=[1.3]*3+[0.9]*7+[0.75]*10+[1.0]*5+[1.4]*4
T=[None]; t=HOOK
for g in gaps+[0]: T.append(t); t+=g
END=T[30]+1.6; DUR=END+6.5
def amt(n): return 0.01*2**(n-1)
def fmt(v): return f"${v:,.2f}"
def frame(t):
    c=BG.copy(); brand(c)
    if t<HOOK+0.3:
        a=fade(t,0,HOOK+0.3,0.3,0.3)
        put(c,text_img("$1,000,000 today",FB,84,GREEN),W/2,720,1,a)
        put(c,text_img("or",FS,60,GRAY),W/2,830,1,clamp((t-0.8)/0.3)*a)
        put(c,text_img("1 penny, doubled",FB,84,GOLD),W/2,940,1,clamp((t-1.4)/0.3)*a)
        put(c,text_img("every day for 30 days?",FB,70,WHITE),W/2,1040,1,clamp((t-1.8)/0.3)*a)
        return c.convert("RGB")
    n=max([i for i in range(1,31) if T[i]<=t] or [1])
    # bars
    X0,X1,YB,YT=90,990,1400,700
    bw=(X1-X0)/30
    vmax_target=amt(n); 
    # smooth autoscale
    prev=amt(max(1,n-1)); p=eout((t-T[n])/0.5); vmax=prev+(vmax_target-prev)*p if n>1 else vmax_target
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    for i in range(1,n+1):
        v=amt(i); grow=eback((t-T[i])/0.45) if i==n else 1
        h=max(3,min(YB-YT,(YB-YT)*min(1.0,v/vmax)*grow))
        x=X0+(i-1)*bw
        col=GOLD if i<n else (255,225,120)
        dr.rounded_rectangle((x+2,YB-h,x+bw-2,YB),radius=4,fill=col+(255,))
    dr.line((X0,YB+2,X1,YB+2),fill=(255,255,255,70),width=2)
    for d in (1,10,20,30):
        dr.text((X0+(d-0.5)*bw,YB+30),str(d),font=font(FS,30),fill=GRAY+(255,),anchor="mm")
    c.alpha_composite(L)
    put(c,text_img(f"DAY {n}",FB,90,WHITE),W/2,420,1,1)
    pop=1.0+0.12*max(0,1-(t-T[n])/0.25)
    col=GREEN if n>=28 else GOLD
    put(c,text_img(fmt(amt(n)),FD,130 if n<27 else 120,col),W/2,560,pop,1)
    if n==20 and t<T[21]: put(c,text_img("Day 20... still only $5,242",FS,50,GRAY),W/2,1500,1,fade(t,T[20],T[21]))
    if t>=END:
        a=clamp((t-END)/0.4)
        put(c,text_img("Compounding is powerful.",FB,70,WHITE),W/2,1500,1,a)
        if t>=END+1.6: put(c,text_img("Which would you pick?",FS,56,GOLD),W/2,1590,1,clamp((t-END-1.6)/0.4))
        if t>=END+3.0: pill(c,"FOLLOW FOR MORE MONEY STORIES",W/2,1690,RED,WHITE,clamp((t-END-3)/0.3),40)
    return c.convert("RGB")
au=Audio(DUR)
au.pad([130.8,196,261.6,329.6],0,DUR,0.08)
def clink(t0,v,f):
    n=int(0.5*SR); ts=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*ts)+0.5*np.sin(2*np.pi*f*2.76*ts)+0.3*np.sin(2*np.pi*f*5.4*ts))*np.exp(-ts*14)
    au.add(s*v,t0)
for i in range(1,31):
    clink(T[i],0.10+0.12*i/30,900+i*35)
    if i>=20:  # extra coins pouring in
        for j in range(int((i-19)*1.5)): clink(T[i]+0.03*j,0.04,1400+((i*7+j*13)%9)*90)
au.bell(END,0.2); au.impact(END,0.25)
au.save(SCR+"penny.wav")
render(frame,DUR,SCR+"penny.wav",OUT,SCR+"penny_asmr_")
