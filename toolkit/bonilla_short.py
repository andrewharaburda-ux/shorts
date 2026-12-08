import sys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *

DUR=46.0
SCR="/tmp/claude-0/s/348676788378/scratchpad/"
OUT="/home/user/youtube/bonilla_short.mp4"
PAYMENT=1_193_248.20; TOTAL=25*PAYMENT  # $29,831,205

def bars(c,t):
    if not (30.6<=t<=36.0): return
    A=fade(t,30.6,36.0)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    x0,maxw=140,800
    rows=[("PAY IN 2000",5.9,GRAY,690,30.9),("PAY 2011 to 2035",29.8,GOLD,960,31.7)]
    for lab,val,col,y,t0 in rows:
        p=eout((t-t0)/1.2)
        dr.text((x0,y),lab,font=font(FB,44),fill=WHITE+(int(255*A*clamp((t-t0)/0.3)),),anchor="lm")
        w=maxw*val/29.8*p
        if w>4: dr.rounded_rectangle((x0,y+45,x0+w,y+155),radius=18,fill=col+(int(255*A),))
        if p>0.05:
            v=val*p; txt=f"${v:.1f}M"
            tx=x0+w+20 if w<560 else x0+w-20; anc="lm" if w<560 else "rm"
            tc=(WHITE if w<560 else NAVY)
            dr.text((tx,y+100),txt,font=font(FB,64),fill=tc+(int(255*A),),anchor=anc)
    c.alpha_composite(L)

def frame(t):
    c=BG.copy(); brand(c)
    # S1 hook
    T(c,t,"The Mets pay a retired player",700,0.0,3.6,70,WHITE)
    T(c,t,"$1.19 MILLION",840,0.35,3.6,140,GOLD)
    T(c,t,"every single year",970,0.75,3.6,78,WHITE)
    T(c,t,"He hasn't played since 2001.",1130,1.6,3.6,56,GRAY,FS,pop=False)
    # S2
    T(c,t,"Meet Bobby Bonilla.",760,3.7,8.4,96,WHITE)
    T(c,t,"6-time MLB All-Star.",900,4.6,8.4,70,GOLD,FS,pop=False)
    T(c,t,"In 2000, the Mets",1060,5.8,8.4,70,WHITE,FS,pop=False)
    T(c,t,"wanted him gone.",1150,6.3,8.4,70,WHITE,FS,pop=False)
    # S3
    T(c,t,"But they still owed him",760,8.5,13.0,72,WHITE,FS,pop=False)
    T(c,t,"$5.9 MILLION",900,9.2,13.0,150,GOLD)
    T(c,t,"So his agent made an offer...",1080,10.8,13.0,58,GRAY,FS,pop=False)
    # S4
    T(c,t,"Don't pay him now.",700,13.1,19.0,92,WHITE)
    T(c,t,"Wait 11 years.",830,14.3,19.0,92,WHITE)
    T(c,t,"Then pay him every year",980,15.7,19.0,68,WHITE,FS,pop=False)
    T(c,t,"for 25 years.",1070,15.7,19.0,68,WHITE,FS,pop=False)
    if t>=17.2: pill(c,"WITH 8% INTEREST",W/2,1230,GOLD,NAVY,fade(t,17.2,19.0),52)
    # S5
    T(c,t,"Why would the Mets agree?",700,19.1,24.0,66,WHITE,FS,pop=False)
    T(c,t,"The owners had money with",840,20.2,24.0,62,GRAY,FS,pop=False)
    T(c,t,"BERNIE MADOFF",950,20.9,24.0,120,GOLD)
    T(c,t,"and expected bigger returns",1090,22.0,24.0,60,WHITE,FS,pop=False)
    T(c,t,"than 8%.",1170,22.0,24.0,60,WHITE,FS,pop=False)
    # S6 crash
    T(c,t,"Then in 2008...",640,24.1,30.5,72,WHITE,FS,pop=False)
    T(c,t,"MADOFF WAS",820,25.0,30.5,120,RED)
    T(c,t,"A FRAUD.",960,25.0,30.5,140,RED)
    T(c,t,"The biggest Ponzi scheme",1140,26.6,30.5,60,WHITE,FS,pop=False)
    T(c,t,"in history.",1220,26.6,30.5,60,WHITE,FS,pop=False)
    T(c,t,"The Mets were stuck with the deal.",1380,28.0,30.5,50,GRAY,FS,pop=False)
    # S7 bars
    T(c,t,"The final bill:",470,30.6,36.0,92,WHITE)
    bars(c,t)
    if t>=33.4:
        put(c,text_img("5x MORE",FB,150,RED),W/2,1330,0.7+0.3*eback((t-33.4)/0.35),fade(t,33.4,36.0,0.15))
    # S8 counter
    if 36.1<=t<=41.5:
        a=fade(t,36.1,41.5); p=clamp((t-36.6)/3.0)
        yr=2011+int(round(24*p))
        put(c,text_img("EVERY JULY 1st",FB,64,WHITE),W/2,600,1,a)
        put(c,text_img(str(yr),FD,230,GOLD),W/2,780,1.0+0.04*(p<1 and (t*8)%1<0.5),a)
        paid=PAYMENT*(int(round(24*p))+1)
        put(c,text_img(f"${paid:,.0f}",FD,110,WHITE),W/2,1000,1,a)
        put(c,text_img("total paid by then",FS,52,GRAY),W/2,1100,1,a)
    T(c,t,"Fans call it",1250,39.6,41.5,60,WHITE,FS,pop=False)
    T(c,t,"\"Bobby Bonilla Day\"",1340,39.9,41.5,80,GOLD)
    # S9
    T(c,t,"Sometimes the smartest",700,41.6,46.0,74,WHITE)
    T(c,t,"money move is",800,41.6,46.0,74,WHITE)
    T(c,t,"patience.",930,42.1,46.0,140,GOLD)
    if t>=43.2: pill(c,"FOLLOW FOR MORE MONEY STORIES",W/2,1130,RED,WHITE,clamp((t-43.2)/0.3),44)
    flash(c,t,25.0)
    return shake(c.convert("RGB"),t,25.0)

au=Audio(DUR)
au.pad([110,164.8,220,261.6],0,25.6,0.10); au.pad([73.4,110,146.8,174.6],24.9,41.8,0.11)
au.pad([130.8,196,261.6,329.6],41.2,DUR,0.10)  # brighter C-major ending
import numpy as np
for b in np.arange(3.7,24.9,0.5):
    if abs((b-3.7)%1.0)<1e-6: au.kick(b,0.5)
    if b>=13.1: au.tick(b,0.05+0.10*(b-13.1)/12)
for b in np.arange(30.6,36,1.0): au.kick(b,0.4)
for w in (3.7,8.5,13.1,19.1,24.1,30.6,36.1,41.6): au.whoosh(w)
au.impact(0.0,0.45); au.impact(25.0,0.9); au.impact(33.4,0.35)
for b in np.linspace(36.6,39.6,25): au.tick(b,0.13)
au.bell(9.2,0.12); au.bell(39.7,0.18); au.bell(43.2,0.12)
au.save(SCR+"bonilla.wav")
render(frame,DUR,SCR+"bonilla.wav",OUT,SCR+"b_")
