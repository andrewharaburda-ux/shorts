import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_fourier.mp4"
DRAW=18.0; DUR=DRAW+3.8; NT=60; S=26.0
Ns=1000
V=[]
for k in range(10):
    a=-np.pi/2+k*np.pi/5; rr=390 if k%2==0 else 160; V.append(rr*np.exp(1j*a))
V.append(V[0]); seg=Ns//10; z=np.concatenate([V[k]+(V[k+1]-V[k])*np.linspace(0,1,seg,endpoint=False) for k in range(10)])
Ns=len(z)
C=np.fft.fft(z)/Ns; fr=np.fft.fftfreq(Ns,1/Ns)
idx=sorted(range(Ns),key=lambda k:-abs(C[k]))
idx=[k for k in idx if fr[k]!=0][:NT]
C0=C[0]; OX,OY=CX,CY-20
def chain(th):
    p=complex(OX,OY)+C0; out=[p]
    for k in idx:
        p=p+C[k]*np.exp(1j*fr[k]*th); out.append(p)
    return out
M=1500; trace=[chain(2*np.pi*m/M)[-1] for m in range(M+1)]
def frame(t):
    c=BG.copy(); L=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    f=clamp(t/DRAW); n=int(M*f)
    step=3
    for k in range(0,n-step+1,step):
        col=hue(0.10+0.9*k/M,0.8,1.0)
        seg=[(p.real,p.imag) for p in trace[k:k+step+1]]
        d.line(seg,fill=col[:3]+(230,),width=6)
    if t<DRAW:
        ch=chain(2*np.pi*f)
        for i in range(len(ch)-1):
            r=abs(ch[i+1]-ch[i]); a=int(150*(1-i/len(ch)))+40
            if r>1.5: d.ellipse((ch[i].real-r,ch[i].imag-r,ch[i].real+r,ch[i].imag+r),outline=(150,185,255,min(255,a+60)),width=3)
            d.line([(ch[i].real,ch[i].imag),(ch[i+1].real,ch[i+1].imag)],fill=(255,214,102,220),width=3)
        x,y=ch[-1].real,ch[-1].imag; d.ellipse((x-14,y-14,x+14,y+14),fill=(255,255,255,90)); d.ellipse((x-7,y-7,x+7,y+7),fill=(255,255,255,255))
    G=L.filter(ImageFilter.GaussianBlur(9)); c.alpha_composite(G); c.alpha_composite(L)
    if t<3.0:
        a=1-clamp((t-2.6)/0.4)
        put(c,text_img(f"{NT} SPINNING CIRCLES",FB,90,WHITE),W/2,290,1,a); put(c,text_img("guess what they draw",FB,64,GOLD),W/2,395,1,a)
    elif t>DRAW:
        k=t-DRAW; put(c,text_img("A PERFECT STAR",FB,110,GOLD),W/2,330,0.7+0.3*eback(min(1,k/0.4)),clamp(k/0.2))
        if t>DRAW+1: pill(c,"DID YOU GUESS IT?",W/2,1380,RED,WHITE,clamp((t-DRAW-1)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1480,GOLD,(8,12,24),clamp((t-DRAW-1)/0.3),44)
    return c.convert("RGB")
if "--still" in sys.argv:
    for a in sys.argv[sys.argv.index("--still")+1:]: frame(float(a)).save(SCR+f"four_{a}.png")
    sys.exit()
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.06)
NL=56
for j in range(NL): marimba(au,DRAW*(j+0.5)/NL,SCALE[MELODY[j%len(MELODY)]],0.07)
au.bell(DRAW,0.22)
au.save(SCR+"four.wav"); render(frame,DUR,SCR+"four.wav",OUT,SCR+"anim_four_")
