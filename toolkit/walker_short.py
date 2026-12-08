import sys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *

beats=[
 ("hook","h1","This NBA star earned over one hundred million dollars."),
 ("hook","h2","A few years later, he was broke."),
 ("s2","s2a","Meet An-twahn Walker."),
 ("s2","s2b","Three-time All-Star. NBA champion."),
 ("s3","s3a","And he spent like the money would never stop."),
 ("s3","s3b","Cars. Jewelry. Houses."),
 ("s3","s3c","He paid for a whole crowd of friends and family."),
 ("s3","s3d","And he poured millions into real estate."),
 ("s4","s4a","Then came two thousand and eight."),
 ("s4","s4b","The housing market crashed, and took his investments with it."),
 ("s4","s4c","That same year, his NBA career ended."),
 ("s5","s5a","In twenty ten, he filed for bankruptcy."),
 ("s5","s5b","He owed about twelve point seven million dollars, and had only around four million in assets."),
 ("s6","s6a","Today, he teaches young athletes how to avoid his mistakes."),
 ("s7","s7a","Because it's not what you earn."),
 ("s7","s7b","It's what you keep."),
 ("s7","s7c","Follow for more true money stories."),
]
els={
 "h1":[("NBA STAR",640,110,WHITE),("career earnings",1010,60,GRAY,"slide","40%")],
 "h2":[("...and went",1140,70,WHITE,"slide"),("BROKE.",1260,140,RED,"pop","35%")],
 "s2a":[("Antoine Walker",760,110,GOLD)],
 "s2b":[("3x All-Star",920,76,WHITE,"slide"),("2006 NBA Champion",1010,76,WHITE,"slide","45%")],
 "s3a":[("He spent like it",440,80,WHITE),("would never stop.",540,80,WHITE,"pop","30%")],
 "s3b":[("CARS",720,64,GOLD,"pill"),("JEWELRY",840,64,GOLD,"pill","30%"),("HOUSES",960,64,GOLD,"pill","60%")],
 "s3c":[("FRIENDS & FAMILY",1080,64,GOLD,"pill","20%")],
 "s3d":[("REAL ESTATE",1200,64,GOLD,"pill","30%")],
 "s4a":[("2008",760,260,RED,"big")],
 "s4b":[("Housing market crashes",980,68,WHITE,"slide"),("His investments collapse",1070,68,WHITE,"slide","50%")],
 "s4c":[("His NBA career ends",1160,68,RED,"slide","20%")],
 "s5a":[("2010",480,110,WHITE),("BANKRUPT",620,150,RED,"pop","40%")],
 "s5b":[],
 "s6a":[("Today he teaches",780,80,WHITE),("young athletes",880,80,WHITE,"pop","20%"),("how to avoid his mistakes.",1010,60,GOLD,"slide","50%")],
 "s7a":[("It's not what you earn.",760,80,WHITE)],
 "s7b":[("It's what you",880,80,WHITE),("KEEP.",1020,170,GOLD,"pop","35%")],
 "s7c":[("FOLLOW FOR MORE MONEY STORIES",1220,44,RED,"pill")],
}
def counter(c,t,S,E,SE):
    s,e=S["h1"]+0.3,SE["hook"]
    if s<=t<=e:
        cd=max(1.5,E["h1"]-s); p=eout((t-s)/cd); v=108_000_000*p
        put(c,text_img(f"${v/1e6:,.0f} MILLION" if p<1 else "$108 MILLION",FD,140,GREEN),W/2,860,1.0+0.1*max(0,1-abs(t-s-cd)/0.25),fade(t,s,e,0.2))
def debt_bars(c,t,S,E,SE):
    t0,t1=S["s5b"],SE["s5"]
    if not (t0<=t<=t1): return
    A=fade(t,t0,t1); L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); x0,maxw=140,800
    sd=E["s5b"]-t0
    for lab,val,col,y,ts in (("WHAT HE OWED",12.7,RED,860,t0+0.2),("WHAT HE HAD",4.3,GRAY,1120,t0+sd*0.55)):
        if t<ts: continue
        p=eout((t-ts)/1.0); w=maxw*val/12.7*p
        dr.text((x0,y),lab,font=font(FB,44),fill=WHITE+(int(255*A),),anchor="lm")
        if w>4: dr.rounded_rectangle((x0,y+45,x0+w,y+155),radius=18,fill=col+(int(255*A),))
        big=w>=560
        dr.text((x0+w-20 if big else x0+w+20,y+100),f"${val*p:.1f}M",font=font(FB,64),fill=(WHITE if big else WHITE)+(int(255*A),),anchor="rm" if big else "lm")
    c.alpha_composite(L)

build("walker_short",beats,els,[counter,debt_bars],crash="s4b",end_chord="bright")
