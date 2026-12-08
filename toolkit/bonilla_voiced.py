import sys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"
OUT="/home/user/youtube/bonilla_short_voiced.mp4"
PAYMENT=1_193_248.20

BEATS=[
 ("hook","h1","The New York Mets pay a retired player one point one nine million dollars. Every single year."),
 ("hook","h2","He hasn't played since two thousand and one."),
 ("s2","s2a","Meet Bobby Bo-nee-ya. A six-time All-Star."),
 ("s2","s2b","In two thousand, the Mets wanted him gone."),
 ("s3","s3a","But they still owed him five point nine million dollars."),
 ("s3","s3b","So his agent made an offer."),
 ("s4","s4a","Don't pay him now. Wait eleven years."),
 ("s4","s4b","Then pay him every year, for twenty five years."),
 ("s4","s4c","With eight percent interest."),
 ("s5","s5a","Why would the Mets agree?"),
 ("s5","s5b","The owners had money with Bernie Maydoff,"),
 ("s5","s5c","and expected much bigger returns than eight percent."),
 ("s6","s6a","Then, in two thousand and eight,"),
 ("s6","s6b","Maydoff was exposed as a fraud."),
 ("s6","s6c","The biggest Ponzi scheme in history. And the Mets were stuck."),
 ("s7","s7a","So instead of five point nine million, the final bill is twenty nine point eight million."),
 ("s7","s7b","Five times more."),
 ("s8","s8a","Every July the first, from twenty eleven to twenty thirty five."),
 ("s8","s8b","Fans even call it Bobby Bo-nee-ya Day."),
 ("s9","s9a","Sometimes, the smartest money move is patience."),
 ("s9","s9b","Follow for more true money stories."),
]
S,E,SE,VOICE,DUR=plan(BEATS,speed=1.2,gap=0.1,scene_gap=0.35,tail=2.0)
print("duration",round(DUR,1))

def bars(c,t):
    t0,t1=S["s7a"]+0.3,SE["s7"]
    if not (t0<=t<=t1): return
    A=fade(t,t0,t1); L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); x0,maxw=140,800
    sd=E["s7a"]-S["s7a"]
    rows=[("PAY IN 2000",5.9,GRAY,690,S["s7a"]+0.3),("PAY 2011 to 2035",29.8,GOLD,960,S["s7a"]+sd*0.45)]
    for lab,val,col,y,ts in rows:
        if t<ts: continue
        p=eout((t-ts)/1.2)
        dr.text((x0,y),lab,font=font(FB,44),fill=WHITE+(int(255*A*clamp((t-ts)/0.3)),),anchor="lm")
        w=maxw*val/29.8*p
        if w>4: dr.rounded_rectangle((x0,y+45,x0+w,y+155),radius=18,fill=col+(int(255*A),))
        if p>0.05:
            big=w>=560
            dr.text((x0+w-20 if big else x0+w+20,y+100),f"${val*p:.1f}M",font=font(FB,64),fill=(NAVY if big else WHITE)+(int(255*A),),anchor="rm" if big else "lm")
    c.alpha_composite(L)

def frame(t):
    c=BG.copy(); brand(c)
    e=SE["hook"]; h=S["h1"]
    T(c,t,"The Mets pay a retired player",700,h,e,70,WHITE)
    T(c,t,"$1.19 MILLION",840,h+1.3,e,140,GOLD)
    T(c,t,"every single year",970,h+3.0,e,78,WHITE)
    T(c,t,"He hasn't played since 2001.",1130,S["h2"],e,56,GRAY,FS,pop=False)
    e=SE["s2"]
    T(c,t,"Meet Bobby Bonilla.",760,S["s2a"],e,96,WHITE)
    T(c,t,"6-time MLB All-Star.",900,S["s2a"]+1.0,e,70,GOLD,FS,pop=False)
    T(c,t,"In 2000, the Mets",1060,S["s2b"],e,70,WHITE,FS,pop=False)
    T(c,t,"wanted him gone.",1150,S["s2b"]+0.8,e,70,WHITE,FS,pop=False)
    e=SE["s3"]
    T(c,t,"But they still owed him",760,S["s3a"],e,72,WHITE,FS,pop=False)
    T(c,t,"$5.9 MILLION",900,S["s3a"]+1.0,e,150,GOLD)
    T(c,t,"So his agent made an offer...",1080,S["s3b"],e,58,GRAY,FS,pop=False)
    e=SE["s4"]
    T(c,t,"Don't pay him now.",700,S["s4a"],e,92,WHITE)
    T(c,t,"Wait 11 years.",830,S["s4a"]+1.1,e,92,WHITE)
    T(c,t,"Then pay him every year",980,S["s4b"],e,68,WHITE,FS,pop=False)
    T(c,t,"for 25 years.",1070,S["s4b"]+1.0,e,68,WHITE,FS,pop=False)
    if t>=S["s4c"]: pill(c,"WITH 8% INTEREST",W/2,1230,GOLD,NAVY,fade(t,S["s4c"],e),52)
    e=SE["s5"]
    T(c,t,"Why would the Mets agree?",700,S["s5a"],e,66,WHITE,FS,pop=False)
    T(c,t,"The owners had money with",840,S["s5b"],e,62,GRAY,FS,pop=False)
    T(c,t,"BERNIE MADOFF",950,S["s5b"]+(E["s5b"]-S["s5b"])*0.65,e,120,GOLD)
    T(c,t,"and expected bigger returns",1090,S["s5c"],e,60,WHITE,FS,pop=False)
    T(c,t,"than 8%.",1170,S["s5c"]+1.2,e,60,WHITE,FS,pop=False)
    e=SE["s6"]
    T(c,t,"Then in 2008...",640,S["s6a"],e,72,WHITE,FS,pop=False)
    T(c,t,"MADOFF WAS",820,S["s6b"],e,120,RED)
    T(c,t,"A FRAUD.",960,S["s6b"]+0.6,e,140,RED)
    T(c,t,"The biggest Ponzi scheme",1140,S["s6c"],e,60,WHITE,FS,pop=False)
    T(c,t,"in history.",1220,S["s6c"]+0.6,e,60,WHITE,FS,pop=False)
    T(c,t,"The Mets were stuck with the deal.",1380,S["s6c"]+1.6,e,50,GRAY,FS,pop=False)
    e=SE["s7"]
    T(c,t,"The final bill:",470,S["s7a"],e,92,WHITE)
    bars(c,t)
    if t>=S["s7b"]: put(c,text_img("5x MORE",FB,150,RED),W/2,1330,0.7+0.3*eback((t-S["s7b"])/0.35),fade(t,S["s7b"],e,0.15))
    s,e=S["s8a"],SE["s8"]
    if s<=t<=e:
        a=fade(t,s,e); cd=E["s8a"]-s-0.8; p=clamp((t-s-0.5)/cd); n=int(round(24*p))
        put(c,text_img("EVERY JULY 1st",FB,64,WHITE),W/2,600,1,a)
        put(c,text_img(str(2011+n),FD,230,GOLD),W/2,780,1,a)
        put(c,text_img(f"${PAYMENT*(n+1):,.0f}",FD,110,WHITE),W/2,1000,1,a)
        put(c,text_img("total paid by then",FS,52,GRAY),W/2,1100,1,a)
    T(c,t,"Fans call it",1250,S["s8b"],e,60,WHITE,FS,pop=False)
    T(c,t,"\"Bobby Bonilla Day\"",1340,S["s8b"]+0.6,e,80,GOLD)
    e=SE["s9"]
    T(c,t,"Sometimes the smartest",700,S["s9a"],e,74,WHITE)
    T(c,t,"money move is",800,S["s9a"]+0.6,e,74,WHITE)
    T(c,t,"patience.",930,S["s9a"]+1.6,e,140,GOLD)
    if t>=S["s9b"]: pill(c,"FOLLOW FOR MORE MONEY STORIES",W/2,1130,RED,WHITE,clamp((t-S["s9b"])/0.3),44)
    flash(c,t,S["s6b"])
    return shake(c.convert("RGB"),t,S["s6b"])

au=Audio(DUR); crash=S["s6b"]
au.pad([110,164.8,220,261.6],0,crash+0.6,0.10); au.pad([73.4,110,146.8,174.6],crash-0.1,S["s9a"]+0.4,0.11)
au.pad([130.8,196,261.6,329.6],S["s9a"]-0.2,DUR,0.10)
for b in np.arange(S["s2a"],crash-0.1,0.5):
    if abs((b-S["s2a"])%1.0)<1e-6: au.kick(b,0.45)
    if b>=S["s4a"]: au.tick(b,0.04+0.08*(b-S["s4a"])/max(1,crash-S["s4a"]))
for k in ("s2a","s3a","s4a","s5a","s6a","s7a","s8a","s9a"): au.whoosh(S[k])
au.impact(0.0,0.45); au.impact(crash,0.9); au.impact(S["s7b"],0.35)
cd=E["s8a"]-S["s8a"]-0.8
for x in np.linspace(S["s8a"]+0.5,S["s8a"]+0.5+cd,25): au.tick(x,0.10)
au.bell(S["s3a"]+1.0,0.1); au.bell(S["s8b"]+0.6,0.14); au.bell(S["s9b"],0.1)
mix(au,VOICE,SCR+"bonilla_mix.wav")
render(frame,DUR,SCR+"bonilla_mix.wav",OUT,SCR+"bv_")
