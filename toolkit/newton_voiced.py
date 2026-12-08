import sys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"
OUT="/home/user/youtube/newton_short_voiced.mp4"

BEATS=[
 ("hook","h1","Isaac Newton lost a fortune in the stock market."),
 ("s2","s2a","London. Seventeen twenty."),
 ("s2","s2b","Newton is the smartest man alive."),
 ("s2","s2c","He discovered gravity. He invented calculus."),
 ("s3","s3a","And everyone wants one stock. The South Sea Company."),
 ("s3","s3b","Newton buys in early."),
 ("s4","s4a","Then he sells, and doubles his money."),
 ("s4","s4b","Smart, right?"),
 ("s5","s5a","But the price keeps climbing."),
 ("s5","s5b","His friends are getting rich, and Newton can't stand it."),
 ("s5","s5c","So he buys back in. Near the very top."),
 ("s6","s6a","And then..."),
 ("s6","s6b","It crashed."),
 ("s6","s6c","The stock fell nearly ninety percent, in just a few months."),
 ("s7","s7a","Newton lost twenty thousand pounds."),
 ("s7","s7b","That's millions of dollars in today's money."),
 ("s8","s8a","He reportedly said: I can calculate the motions of heavenly bodies, but not the madness of people."),
 ("s9","s9a","Even geniuses get FOMO."),
 ("s9","s9b","Follow for more true money stories."),
]
S,E,SE,VOICE,DUR=plan(BEATS,speed=1.1)
print("duration",round(DUR,1))

DATA=[(0,128),(31,160),(60,200),(91,310),(110,335),(121,400),(152,600),(176,1050),(196,1000),(213,950),(232,850),(244,775),(258,400),(274,200),(305,170),(335,125)]
CX0,CX1,CY0,CY1=150,960,1240,700
def px(day,price): return CX0+(CX1-CX0)*day/335, CY0+(CY1-CY0)*price/1150
def price_at(day):
    for (d0,p0),(d1,p1) in zip(DATA,DATA[1:]):
        if d0<=day<=d1: return p0+(p1-p0)*(day-d0)/(d1-d0)
    return DATA[-1][1]
CH_IN, CH_OUT = S["s3a"]+0.8, SE["s6"]
def reveal_day(t):
    if t<S["s3b"]: return 0
    if t<S["s5a"]: return 110*eout((t-S["s3b"])/max(1.2,E["s3b"]-S["s3b"]))
    if t<S["s6b"]: return 110+86*eout((t-S["s5a"])/(E["s5a"]-S["s5a"]+0.5))
    return 196+139*eout((t-S["s6b"])/2.0)

def chart(c,t):
    if t<CH_IN or t>CH_OUT: return
    A=fade(t,CH_IN,CH_OUT,0.5,0.4)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); f=font(FS,32)
    for v in (250,500,750,1000):
        _,y=px(0,v); dr.line((CX0,y,CX1,y),fill=(255,255,255,28),width=2)
        dr.text((CX0-20,y),f"£{v:,}",font=f,fill=GRAY+(255,),anchor="rm")
    for m,dd in (("Jan",0),("Apr",91),("Jul",182),("Oct",274),("Dec",335)):
        x,_=px(dd,0); dr.text((x,CY0+40),m,font=f,fill=GRAY+(255,),anchor="mm")
    dr.text((W/2,CY0+100),"South Sea Company share price, 1720 (approx.)",font=f,fill=GRAY+(255,),anchor="mm")
    D=reveal_day(t)
    if D>0:
        pts=[px(i,price_at(i)) for i in range(int(D)+1)]+[px(D,price_at(D))]
        crashing=D>176
        dr.polygon(pts+[(pts[-1][0],CY0),(pts[0][0],CY0)],fill=(RED if crashing else GOLD)+(45,))
        up=[p for i,p in enumerate(pts) if i<=176]; down=[p for i,p in enumerate(pts) if i>=176]
        dr.line(up,fill=GOLD+(255,),width=9,joint="curve")
        if len(down)>1: dr.line(down,fill=RED+(255,),width=9,joint="curve")
        tx,ty=pts[-1]; col=RED if crashing else GOLD
        dr.ellipse((tx-16,ty-16,tx+16,ty+16),fill=col+(255,))
        dr.text((min(tx+20,CX1-40),ty-50),f"£{int(round(price_at(D))):,}",font=font(FB,48),fill=col+(255,),anchor="mm",stroke_width=4,stroke_fill=NAVY+(255,))
    if A<1: L.putalpha(L.getchannel("A").point(lambda v:int(v*A)))
    c.alpha_composite(L)
    if t>=S["s4a"]:
        x,y=px(110,335); pill(c,"NEWTON SELLS",x,y-110,GREEN,NAVY,A*clamp((t-S["s4a"])/0.3),34)
    if t>=S["s5c"]:
        x,y=px(196,1000); pill(c,"BUYS BACK IN",x+10,y-115,WHITE,NAVY,A*clamp((t-S["s5c"])/0.3),34)

def frame(t):
    c=BG.copy(); brand(c)
    h,e=S["h1"],SE["hook"]
    T(c,t,"ISAAC NEWTON",760,h,e,112,GOLD)
    T(c,t,"lost a fortune",900,h+0.5,e,105,WHITE)
    T(c,t,"in the stock market",1020,h+1.2,e,90,WHITE)
    if h+1.8<t<e:
        a=fade(t,h+1.8,e); L=Image.new("RGBA",(W,H)); dr=ImageDraw.Draw(L)
        y=1180-(1-eout((t-h-1.8)/0.5))*60
        dr.polygon([(W/2-70,y),(W/2+70,y),(W/2,y+110)],fill=RED+(int(255*a),)); dr.rectangle((W/2-28,y-90,W/2+28,y),fill=RED+(int(255*a),))
        c.alpha_composite(L)
    e=SE["s2"]
    T(c,t,"London, 1720.",720,S["s2a"],e,90,GRAY,FS)
    T(c,t,"The smartest",870,S["s2b"],e,120,WHITE)
    T(c,t,"man alive.",1000,S["s2b"]+0.4,e,120,GOLD)
    T(c,t,"He discovered gravity.",1180,S["s2c"],e,60,WHITE,FS,pop=False)
    T(c,t,"He invented calculus.",1260,S["s2c"]+1.2,e,60,WHITE,FS,pop=False)
    e=SE["s3"]
    T(c,t,"Everyone wanted one stock:",400,S["s3a"],e,62,WHITE,FS,pop=False)
    T(c,t,"SOUTH SEA COMPANY",500,S["s3a"]+1.3,e,92,GOLD)
    T(c,t,"Newton buys in early...",1440,S["s3b"],e,62,WHITE,FS,pop=False)
    e=SE["s4"]
    T(c,t,"Then he sells.",420,S["s4a"],e,92,WHITE)
    T(c,t,"He doubles his money.",1440,S["s4a"]+0.8,e,72,GREEN)
    T(c,t,"Smart, right?",1540,S["s4b"],e,62,GRAY,FS,pop=False)
    e=SE["s5"]
    T(c,t,"But the price kept climbing...",420,S["s5a"],S["s5b"]-0.05,66,WHITE,FS,pop=False)
    T(c,t,"His friends got rich.",420,S["s5b"],e,80,WHITE)
    T(c,t,"So he bought back in.",1440,S["s5c"],e,72,WHITE)
    T(c,t,"Near the very top.",1540,S["s5c"]+1.0,e,62,GOLD,FS)
    e=SE["s6"]
    T(c,t,"Then...",420,S["s6a"],S["s6b"]-0.02,90,WHITE)
    T(c,t,"IT CRASHED.",430,S["s6b"],e,130,RED)
    T(c,t,"-88%",1450,S["s6c"],e,150,RED)
    T(c,t,"in a few months",1580,S["s6c"]+1.5,e,56,GRAY,FS,pop=False)
    e=SE["s7"]; s=S["s7a"]
    T(c,t,"Newton lost",740,s,e,90,WHITE)
    if s+0.5<=t<=e:
        cd=max(1.2,E["s7a"]-s-0.5); p=eout((t-s-0.5)/cd); v=int(round(20000*p/100))*100
        sc=1.0+0.12*max(0,1-abs(t-(s+0.5+cd))/0.25)
        put(c,text_img(f"£{v:,}",FD,220,GOLD),W/2,940,sc,fade(t,s+0.5,e,0.2))
    T(c,t,"= millions of dollars",1130,S["s7b"],e,64,WHITE,FS,pop=False)
    T(c,t,"in today's money",1210,S["s7b"],e,64,WHITE,FS,pop=False)
    e=SE["s8"]; s=S["s8a"]; qd=E["s8a"]-s
    q=['"I can calculate','the motions of','heavenly bodies,','but not the','madness of people."']
    qt=[0.16,0.34,0.48,0.70,0.80]  # rough positions of each line within the spoken quote
    for i,line in enumerate(q):
        T(c,t,line,640+i*115,s+qt[i]*qd,e,80,GOLD if i==4 else WHITE,FB,pop=False)
    T(c,t,"— Isaac Newton (reportedly)",1300,s+0.2,e,50,GRAY,FSI,pop=False)
    e=SE["s9"]
    T(c,t,"Even geniuses",760,S["s9a"],e,110,WHITE)
    T(c,t,"get FOMO.",890,S["s9a"]+0.6,e,130,GOLD)
    if t>=S["s9b"]: pill(c,"FOLLOW FOR MORE MONEY STORIES",W/2,1120,RED,WHITE,clamp((t-S["s9b"])/0.3),44)
    chart(c,t)
    flash(c,t,S["s6b"])
    return shake(c.convert("RGB"),t,S["s6b"])

au=Audio(DUR); crash=S["s6b"]
au.pad([110,164.8,220,261.6],0,crash+0.6,0.10); au.pad([73.4,110,146.8,174.6],crash-0.1,DUR,0.11)
for b in np.arange(S["s2a"],crash-0.1,0.5):
    if abs((b-S["s2a"])%1.0)<1e-6: au.kick(b,0.45)
    if b>=S["s3a"]: au.tick(b,0.04+0.08*(b-S["s3a"])/max(1,crash-S["s3a"]))
for k in ("s2a","s3a","s4a","s5a","s6a","s7a","s8a","s9a"): au.whoosh(S[k])
au.impact(0.0,0.45); au.impact(crash,0.9)
s=S["s7a"]+0.5; cd=max(1.2,E["s7a"]-S["s7a"]-0.5)
for x in np.linspace(s,s+cd,14): au.tick(x,0.12)
au.bell(s+cd,0.16); au.bell(S["s9b"],0.1)
mix(au,VOICE,SCR+"newton_mix.wav")
render(frame,DUR,SCR+"newton_mix.wav",OUT,SCR+"nv_")
