import sys, math; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
beats=[
 ("hook","h1","P O V: It's twenty ten. You just paid for two pizzas... with ten thousand Bitcoin."),
 ("s2","s2a","Back then, Bitcoin was almost worthless."),
 ("s2","s2b","Your ten thousand coins? About forty dollars."),
 ("s3","s3a","So you post online: who'll trade me two pizzas for ten thousand Bitcoin?"),
 ("s3","s3b","Someone says yes. Dinner is served."),
 ("s4","s4a","Three years later, those coins are worth over ten million dollars."),
 ("s4","s4b","In twenty seventeen? Nearly two hundred million."),
 ("s4","s4c","In twenty twenty one? Almost seven hundred million."),
 ("s5","s5a","And at Bitcoin's peak in twenty twenty five..."),
 ("s5","s5b","over one point two billion dollars."),
 ("s6","s6a","The most expensive pizza in history."),
 ("s6","s6b","Every May twenty second, people now celebrate Bitcoin Pizza Day."),
 ("s6","s6c","Follow for more true money stories."),
]
els={
 "h1":[("POV:",520,110,GOLD),("You paid for 2 pizzas",660,76,WHITE,"slide","25%"),("with 10,000 BITCOIN",760,86,GOLD,"pop","60%")],
 "s2a":[("2010",560,180,WHITE,"big"),("Bitcoin is almost worthless",720,62,GRAY,"slide","30%")],
 "s2b":[("10,000 BTC",900,110,GOLD),("≈ $40",1040,150,GREEN,"big","45%")],
 "s3a":[("\"Who'll trade me 2 pizzas",520,64,WHITE,"italic"),("for 10,000 Bitcoin?\"",600,64,WHITE,"italic","30%")],
 "s3b":[("DEAL.",1350,140,GREEN,"pop","20%")],
 "s5a":[("Bitcoin's peak, 2025",560,72,WHITE,"slide")],
 "s5b":[("$1.2 BILLION",760,150,GOLD,"big"),("for two pizzas",900,70,WHITE,"slide","50%")],
 "s6a":[("The most expensive",680,84,WHITE),("PIZZA",820,190,GOLD,"pop","40%"),("in history",960,74,WHITE,"slide","60%")],
 "s6b":[("May 22: Bitcoin Pizza Day",1110,60,GRAY,"slide")],
 "s6c":[("FOLLOW FOR MORE MONEY STORIES",1240,44,RED,"pill")],
}
def draw_pizza(c,cx,cy,r,a,rot=0):
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); A=int(255*a)
    dr.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(214,150,70,A))
    dr.ellipse((cx-r*0.86,cy-r*0.86,cx+r*0.86,cy+r*0.86),fill=(235,190,70,A))
    for i in range(8):
        ang=rot+i*math.pi/4
        dr.line((cx,cy,cx+r*0.86*math.cos(ang),cy+r*0.86*math.sin(ang)),fill=(200,150,60,A),width=4)
    for i in range(9):
        ang=rot+i*0.7+0.3; rr=r*(0.3+0.45*((i*37)%10)/10)
        px,py=cx+rr*math.cos(ang),cy+rr*math.sin(ang)
        dr.ellipse((px-r*0.1,py-r*0.1,px+r*0.1,py+r*0.1),fill=(190,40,40,A))
    c.alpha_composite(L)
def pizzas(c,t,S,E,SE):
    for s,e,y in ((S["h1"]+1.2,SE["hook"],1060),(S["s3b"],SE["s3"],950)):
        if s<=t<=e:
            a=fade(t,s,e); sc=0.7+0.3*eback((t-s)/0.5)
            draw_pizza(c,W/2-170,y,150*sc,a,t*0.3); draw_pizza(c,W/2+170,y,150*sc,a,-t*0.3)
def value(c,t,S,E,SE):
    s,e=S["s4a"],SE["s4"]
    if not (s<=t<=e): return
    a=fade(t,s,e)
    steps=[(S["s4a"],2013,11e6),(S["s4b"],2017,197e6),(S["s4c"],2021,690e6)]
    yr,v=steps[0][1],steps[0][2]; prev=0; ts=s
    for st,y,val in steps:
        if t>=st: yr,v,ts=y,val,st
    idx=[x[0] for x in steps].index(ts); pv=steps[idx-1][2] if idx>0 else 40
    p=eout((t-ts)/1.2); cur=pv+(v-pv)*p
    put(c,text_img(str(yr),FD,170,WHITE),W/2,640,1,a)
    txt=f"${cur/1e6:,.0f} MILLION" if cur>=1e6 else f"${cur:,.0f}"
    put(c,text_img(txt,FD,120,GREEN),W/2,840,1.0+0.06*max(0,1-abs(t-ts-1.2)/0.2),a)
    put(c,text_img("value of those 10,000 BTC",FS,52,GRAY),W/2,960,1,a)
    put(c,text_img("(approx., at that year's peak)",FS,38,GRAY),W/2,1030,1,a)
build("pizza_pov",beats,els,[pizzas,value],crash=None,speed=1.15)
