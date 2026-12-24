import sys; sys.path.insert(0,"/home/user/youtube")
from asmrlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/anim_lissajous49rainbow.mp4"
NG=7; CELL=124; R=46; X0=540-(NG+1)*CELL/2+CELL/2; Y0=550
DRAW=18.0; DUR=DRAW+4.0; M=900
def cx(j): return X0+(j+1)*CELL
def cy(i): return Y0+(i+1)*CELL
def ang(f,p): return 2*math.pi*f*p-math.pi/2
def frame(t):
    c=BG.copy(); Lr=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(Lr)
    p=clamp(t/DRAW); n=int(M*p)
    for j in range(NG):
        x,y=cx(j),Y0; col=hue(0.85*(j/NG),0.8,1.0)
        d.ellipse((x-R,y-R,x+R,y+R),outline=col[:3]+(160,),width=3)
        a=ang(j+1,p); px,py=x+R*math.cos(a),y+R*math.sin(a); d.ellipse((px-7,py-7,px+7,py+7),fill=col)
        if t<DRAW: d.line((px,py,px,cy(NG-1)+R),fill=(255,255,255,25),width=1)
    for i in range(NG):
        x,y=X0,cy(i); col=hue(0.85*(i/NG),0.8,1.0)
        d.ellipse((x-R,y-R,x+R,y+R),outline=col[:3]+(160,),width=3)
        a=ang(i+1,p); px,py=x+R*math.cos(a),y+R*math.sin(a); d.ellipse((px-7,py-7,px+7,py+7),fill=col)
        if t<DRAW: d.line((px,py,cx(NG-1)+R,py),fill=(255,255,255,25),width=1)
    for i in range(NG):
        for j in range(NG):
            col=hue(0.85*(i+j)/(2*NG-2),0.8,1.0)
            pts=[(cx(j)+R*math.cos(ang(j+1,q/M)),cy(i)+R*math.sin(ang(i+1,q/M))) for q in range(n+1)]
            if len(pts)>1: d.line(pts,fill=col[:3]+(230,),width=3)
            if t<DRAW and pts: x,y=pts[-1]; d.ellipse((x-6,y-6,x+6,y+6),fill=(255,255,255,255))
    for j in range(NG): put(Lr,text_img("ABCDEFG"[j],FB,40,(220,220,235)),cx(j),Y0-R-34,1,1)
    for i in range(NG): put(Lr,text_img(str(i+1),FB,40,(220,220,235)),X0-R-30,cy(i),1,1)
    Gl=Lr.filter(ImageFilter.GaussianBlur(7)); c.alpha_composite(Gl); c.alpha_composite(Lr)
    if t<3.0:
        a=1-clamp((t-2.6)/0.4)
        put(c,text_img("49 CURVES",FB,100,WHITE),W/2,220,1,a); put(c,text_img("PICK YOURS: A1 TO G7",FB,84,GOLD),W/2,330,1,a)
    elif t>DRAW:
        k=t-DRAW; put(c,text_img("MATH IS ART",FB,104,GOLD),W/2,360,0.7+0.3*eback(min(1,k/0.4)),clamp(k/0.2))
        if t>DRAW+1: pill(c,"WHICH SQUARE WON? COMMENT IT",W/2,1570,RED,WHITE,clamp((t-DRAW-1)/0.3),52); pill(c,"FOLLOW FOR MORE",W/2,1655,GOLD,(8,12,24),clamp((t-DRAW-1)/0.3),44)
    return c.convert("RGB")
au=Audio(DUR); au.pad([130.8,196,261.6,329.6],0,DUR,0.06)
for j in range(48):
    marimba(au,DRAW*j/48,SCALE[MELODY[j%len(MELODY)]],0.07)
au.bell(DRAW,0.2)
au.save(SCR+"anim_lissajous49rainbow.wav"); render(frame,DUR,SCR+"anim_lissajous49rainbow.wav",OUT,SCR+"anim_lissajous49rainbow_")
