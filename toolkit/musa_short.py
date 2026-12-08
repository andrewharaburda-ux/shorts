import sys, random as rnd; sys.path.insert(0,"/home/user/youtube")
from shortlib import *

beats=[
 ("hook","h1","This king gave away so much gold, he crashed an entire economy."),
 ("s2","s2a","Mansa Moosa ruled the Mali Empire in the thirteen hundreds."),
 ("s2","s2b","His lands held a huge share of the world's gold."),
 ("s3","s3a","In thirteen twenty four, he set out on a journey to Mecca."),
 ("s3","s3b","With reportedly tens of thousands of people, and camels carrying tons of gold."),
 ("s4","s4a","When he passed through Cairo, he spent and gave away gold everywhere he went."),
 ("s4","s4b","So much gold flooded the city that its value crashed."),
 ("s4","s4c","A writer visiting about twelve years later said gold still hadn't recovered."),
 ("s5","s5a","He's often called the richest person who ever lived."),
 ("s5","s5b","His wealth was so vast, it's impossible to measure."),
 ("s6","s6a","The lesson? When there's too much money, each coin is worth less."),
 ("s6","s6b","That's inflation."),
 ("s6","s6c","Follow for more true money stories."),
]
els={
 "h1":[("THIS KING",620,110,WHITE),("gave away so much gold",780,72,GOLD,"slide","30%"),("he crashed an economy.",870,72,RED,"slide","60%")],
 "s2a":[("MANSA MUSA",700,140,GOLD),("Ruler of the Mali Empire",850,64,WHITE,"slide","40%"),("1300s",940,64,GRAY,"slide","75%")],
 "s2b":[("A huge share of",1100,70,WHITE,"slide"),("the world's gold",1190,80,GOLD,"pop","40%")],
 "s3a":[("1324",560,150,WHITE,"big"),("Journey to Mecca",700,72,GOLD,"slide","45%")],
 "s3b":[("Tens of thousands of people",1250,60,WHITE,"slide","10%"),("Camels carrying TONS of gold",1340,60,GOLD,"slide","55%")],
 "s4a":[("CAIRO",560,140,GOLD),("Gold given away everywhere",700,64,WHITE,"slide","40%")],
 "s4b":[("Too much gold",960,84,WHITE,"pop"),("VALUE CRASHED",1080,110,RED,"pop","50%")],
 "s4c":[("12 years later:",1250,64,GRAY,"slide","35%"),("still not recovered",1340,70,WHITE,"slide","60%")],
 "s5a":[("Often called the",720,72,WHITE,"slide"),("RICHEST PERSON",830,110,GOLD,"pop","35%"),("who ever lived",940,72,WHITE,"slide","65%")],
 "s5b":[("Wealth too vast",1110,72,WHITE,"slide"),("to measure",1200,72,WHITE,"slide","40%")],
 "s6a":[("Too much money",720,90,WHITE),("= each coin worth less",840,70,WHITE,"slide","50%")],
 "s6b":[("INFLATION",1010,170,GOLD)],
 "s6c":[("FOLLOW FOR MORE MONEY STORIES",1200,44,RED,"pill")],
}
R=rnd.Random(7); COINS=[(R.uniform(60,1020),R.uniform(0,1),R.uniform(26,46),R.uniform(0.7,1.3)) for _ in range(70)]
def coins(c,t,S,E,SE):
    for s,e in ((S["s3b"],SE["s3"]),(S["s4a"],S["s4b"]+1.0)):
        if not (s<=t<=e): continue
        a=0.55*fade(t,s,e,0.4,0.5); L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
        for x,ph,r,sp in COINS:
            y=((t-s)*380*sp+ph*H)%(H+200)-100
            sq=abs(math.sin((t+ph*5)*3))  # spinning coin
            dr.ellipse((x-r*sq,y-r,x+r*sq,y+r),fill=(245,197,66,int(220*a)),outline=(180,130,20,int(255*a)),width=4)
        c.alpha_composite(L,(0,0))
        # keep text readable: re-draw darkened band? texts drawn first; coins are subtle on top
coins.under=True
import math
def gold_value(c,t,S,E,SE):
    s,e=S["s4b"],SE["s4"]
    if not (s<=t<=e): return
    a=fade(t,s,e); p=eout((t-s-0.6)/1.5)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    x0,x1,y=240,840,1500
    dr.text((W/2,y-60),"Value of gold in Cairo (illustrative)",font=font(FS,34),fill=GRAY+(int(255*a),),anchor="mm")
    dr.rounded_rectangle((x0,y,x1,y+40),radius=20,fill=(255,255,255,int(40*a)))
    w=(x1-x0)*(1-0.6*p); dr.rounded_rectangle((x0,y,x0+w,y+40),radius=20,fill=(RED if p>0.3 else GOLD)+(int(255*a),))
    c.alpha_composite(L)
build("musa_short",beats,els,[coins,gold_value],crash="s4b",end_chord="dark")
