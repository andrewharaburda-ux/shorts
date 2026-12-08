import sys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *

beats=[
 ("hook","h1","In sixteen thirty seven, a single flower bulb cost as much as a house."),
 ("s2","s2a","Holland. The Dutch Golden Age."),
 ("s2","s2b","Tulips were new, rare, and the ultimate status symbol."),
 ("s3","s3a","The rarest bulbs had wild, flame-like stripes."),
 ("s3","s3b","Everyone wanted one. So prices kept rising."),
 ("s3","s3c","People traded bulbs that were still in the ground, sometimes several times in one day."),
 ("s4","s4a","The famous Semper Aw-gus-tus bulb was reportedly priced at ten thousand guilders."),
 ("s4","s4b","Enough to buy a grand house on an Amsterdam canal."),
 ("s5","s5a","Then, in February sixteen thirty seven, at a sale in Haarlem,"),
 ("s5","s5b","the buyers didn't show up."),
 ("s5","s5c","Prices collapsed almost overnight."),
 ("s6","s6a","Historians now say the damage was smaller than the legend."),
 ("s6","s6b","But tulip mania became history's most famous bubble."),
 ("s7","s7a","When people buy something just because the price is going up, be careful."),
 ("s7","s7b","Follow for more true money stories."),
]
els={
 "h1":[("1637",560,90,GRAY,"slide"),("ONE FLOWER BULB",1230,90,WHITE,"pop","35%"),("= ONE HOUSE",1350,110,GOLD,"pop","75%")],
 "s2a":[("Holland",700,120,WHITE),("The Dutch Golden Age",830,64,GOLD,"slide","40%")],
 "s2b":[("New. Rare.",1000,80,WHITE,"slide"),("The ultimate status symbol.",1100,64,GOLD,"slide","50%")],
 "s3a":[("Rare striped bulbs",420,80,WHITE,"pop",0,"s3c")],
 "s3b":[("Everyone wanted one.",420,80,WHITE,"pop",0,"s3c")],
 "s3c":[("Bulbs traded while still",420,62,WHITE,"slide"),("in the ground",500,62,WHITE,"slide","10%")],
 "s4a":[("\"Semper Augustus\"",700,90,GOLD),("10,000",880,200,WHITE,"big","55%"),("guilders",1020,64,GRAY,"slide","65%")],
 "s4b":[("= a grand canal house",1180,74,GOLD,"slide")],
 "s5a":[("February 1637",420,80,WHITE,"pop",0,"s5b")],
 "s5b":[("NO BUYERS.",430,120,RED,"pop",0,"s5c")],
 "s5c":[("PRICES COLLAPSED.",430,100,RED)],
 "s6a":[("Historians say the real",760,64,WHITE,"slide"),("damage was smaller",850,64,WHITE,"slide","20%"),("than the legend.",940,64,WHITE,"slide","40%")],
 "s6b":[("History's most famous",1100,72,WHITE),("BUBBLE",1240,170,GOLD,"pop","45%")],
 "s7a":[("Buying just because",760,80,WHITE),("prices are rising?",860,80,WHITE,"pop","25%"),("Be careful.",1010,120,GOLD,"pop","70%")],
 "s7b":[("FOLLOW FOR MORE MONEY STORIES",1200,44,RED,"pill")],
}
def tulip(c,cx,cy,sc,a):
    if a<=0.01: return
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); A=int(255*a)
    dr.line((cx,cy,cx,cy+330*sc),fill=(46,160,90,A),width=int(16*sc))
    dr.ellipse((cx-150*sc,cy+120*sc,cx,cy+190*sc),fill=(46,160,90,A))
    for dx,col in ((-70,(220,40,60)),(70,(220,40,60)),(0,(245,70,80))):
        dr.ellipse((cx+dx*sc-75*sc,cy-200*sc,cx+dx*sc+75*sc,cy+40*sc),fill=col+(A,))
    for i in range(5):  # flame stripes
        x=cx-60*sc+i*30*sc
        dr.line((x,cy-150*sc,x+10*sc,cy+10*sc),fill=(255,220,120,int(A*0.8)),width=int(8*sc))
    c.alpha_composite(L)
def hook_tulip(c,t,S,E,SE):
    s,e=S["h1"]+0.2,SE["hook"]
    if s<=t<=e: tulip(c,W/2,860,0.7+0.3*eback((t-s)/0.5),fade(t,s,e))
# price index (illustrative): day from Nov 1 1636
PTS=[(0,1),(20,1.3),(40,2),(60,3.4),(75,6),(85,10),(94,20),(98,9),(105,4),(120,2),(150,1.3),(180,1)]
X0,X1,Y0,Y1=150,960,1250,620
def pidx(d):
    for (d0,p0),(d1,p1) in zip(PTS,PTS[1:]):
        if d0<=d<=d1: return p0+(p1-p0)*(d-d0)/(d1-d0)
    return PTS[-1][1]
def pxy(d,p): return X0+(X1-X0)*d/180, Y0+(Y1-Y0)*p/21
def chart(c,t,S,E,SE):
    t0,t1=S["s3a"]+0.6,SE["s5"]
    if not (t0<=t<=t1): return
    if SE["s3"]<t<S["s5a"]: return
    A=fade(t,t0,SE["s3"],0.5,0.3) if t<=SE["s3"] else fade(t,S["s5a"],t1,0.4,0.4)
    if t<S["s3b"]: D=0
    elif t<S["s5b"]: D=94*eout((t-S["s3b"])/(E["s3c"]-S["s3b"]))
    else: D=94+86*eout((t-S["s5b"])/2.0)
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L); f=font(FS,32)
    for m,d in (("Nov",0),("Dec",30),("Jan",61),("Feb",92),("Mar",120),("Apr",151)):
        x,_=pxy(d,0); dr.text((x,Y0+40),m,font=f,fill=GRAY+(255,),anchor="mm")
    dr.line((X0,Y0,X1,Y0),fill=(255,255,255,60),width=2)
    dr.text((W/2,Y0+100),"Tulip bulb prices, 1636-37 (illustrative)",font=f,fill=GRAY+(255,),anchor="mm")
    if D>0:
        pts=[pxy(i,pidx(i)) for i in range(int(D)+1)]+[pxy(D,pidx(D))]
        cr=D>94; col=RED if cr else GOLD
        dr.polygon(pts+[(pts[-1][0],Y0),(pts[0][0],Y0)],fill=col+(45,))
        up=[p for i,p in enumerate(pts) if i<=94]; dn=[p for i,p in enumerate(pts) if i>=94]
        dr.line(up,fill=GOLD+(255,),width=9,joint="curve")
        if len(dn)>1: dr.line(dn,fill=RED+(255,),width=9,joint="curve")
        tx,ty=pts[-1]; dr.ellipse((tx-16,ty-16,tx+16,ty+16),fill=col+(255,))
    if A<1: L.putalpha(L.getchannel("A").point(lambda v:int(v*A)))
    c.alpha_composite(L)
build("tulip_short",beats,els,[hook_tulip,chart],crash="s5b",end_chord="dark")
