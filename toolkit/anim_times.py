import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_times.mp4"
NP=300; R=440; DUR=24.0; K0,K1=2.0,12.0; T0,T1=0.0,21.0
def kval(t):
    p=clamp((t-T0)/(T1-T0))*(K1-K0); n=int(p); fr=p-n
    if n>=K1-K0: return K1
    q=clamp((fr-0.45)/0.55); return K0+n+q*q*(3-2*q)
P=[(CX+R*math.cos(2*math.pi*i/NP-math.pi/2),CY+R*math.sin(2*math.pi*i/NP-math.pi/2)) for i in range(NP)]
def frame(t):
    c=BG.copy(); Lr=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(Lr)
    k=kval(t)
    for i in range(NP):
        a=2*math.pi*(i*k)/NP-math.pi/2
        col=hue(i/NP+t*0.03,0.8,1.0)
        d.line((P[i],(CX+R*math.cos(a),CY+R*math.sin(a))),fill=col[:3]+(120,),width=2)
    d.ellipse((CX-R-4,CY-R-4,CX+R+4,CY+R+4),outline=(255,255,255,90),width=3)
    Gl=Lr.filter(ImageFilter.GaussianBlur(8)); c.alpha_composite(Gl); c.alpha_composite(Lr)
    if t<3.0:
        a=1-clamp((t-2.6)/0.4)
        put(c,text_img("300 DOTS.",FB,100,WHITE),W/2,290,1,a); put(c,text_img("ONE RULE.",FB,100,GOLD),W/2,400,1,a)
    else:
        put(c,text_img(f"× {round(k) if abs(k-round(k))<0.02 else round(k,1)}",FB,100,WHITE),W/2,340,1,clamp((t-3.0)/0.3))
    put(c,text_img("connect every dot n to dot n × k",FB,40,GRAY),W/2,1560,1,clamp((t-3.0)/0.3)*(1-clamp((t-T1)/0.3)))
    if t>T1+0.5: pill(c,"WHICH SHAPE WAS YOUR FAVORITE?",W/2,1380,RED,WHITE,clamp((t-T1-0.5)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1480,GOLD,(8,12,24),clamp((t-T1-0.5)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.06)
last=int(K0); j=0
for f in range(int(DUR*30)):
    kv=int(kval(f/30))
    if kv>last: marimba(au,f/30,SCALE[MELODY[j%len(MELODY)]],0.09); last=kv; j+=1
au.bell(T1,0.2)
au.save(SCR+"times.wav"); render(frame,DUR,SCR+"times.wav",OUT,SCR+"anim_times_")
