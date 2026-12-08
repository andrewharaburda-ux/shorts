import sys, json, math; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT="/home/user/youtube/shorts/gdp_race.mp4"
D=json.load(open("/home/user/youtube/data/gdp_countries.json"))
for _k in D: D[_k]["gdp"]={int(y):v for y,v in D[_k]["gdp"].items()}
SHORT={"United States":"USA","United Kingdom":"UK","Russian Federation":"Russia","Korea, Rep.":"South Korea"}
COL={"USA":(59,110,230),"CHN":(230,57,70),"JPN":(236,72,153),"DEU":(250,204,21),"GBR":(99,102,241),"FRA":(56,189,248),
     "ITA":(34,197,94),"IND":(249,115,22),"CAN":(148,163,184),"BRA":(16,185,129),"RUS":(168,85,247),"ESP":(234,179,8),
     "MEX":(132,204,22),"AUS":(6,182,212),"KOR":(96,165,250),"NLD":(251,146,60)}
Y0,Y1=1960,2024
def val(code,y):
    g=D[code]["gdp"]; a=int(math.floor(y)); b=a+1; f=y-a
    if a in g and b in g: return math.exp(math.log(g[a])*(1-f)+math.log(g[b])*f)
    return g.get(a) if f<0.5 else g.get(b)
beats=[("intro","i1","The world's biggest economies, from nineteen sixty to today."),
       ("intro","i2","Keep your eye on China.")]
S,E,SE,VOICE0,_=plan(beats,speed=1.1,tail=0)
R0=3.8; R1=R0+44.0  # race window
beats2=[("outro","o1","In nineteen ninety, China's economy was smaller than Italy's."),
        ("outro","o2","Today, it's second only to the United States."),
        ("outro","o3","Follow for more money stories.")]
S2,E2,SE2,VOICE1,d2=plan(beats2,speed=1.1,lead=0,tail=2.0)
DUR=R1+0.6+d2
VOICE=np.zeros(int(SR*DUR)+1); VOICE[:len(VOICE0)]+=VOICE0
i=int((R1+0.6)*SR); VOICE[i:i+len(VOICE1)]+=VOICE1[:len(VOICE)-i]
for k in S2: S2[k]+=R1+0.6; E2[k]+=R1+0.6
def year_at(t): return Y0+(Y1-Y0)*clamp((t-R0)/(R1-R0))
pos={}
BX0,BXMAX,BY0,BH,GAP=70,860,640,74,92
def frame(t):
    c=BG.copy(); brand(c)
    put(c,text_img("World's Biggest Economies",FB,74,WHITE),W/2,360,1,clamp(t/0.4))
    put(c,text_img("GDP, current US dollars",FS,40,GRAY),W/2,440,1,clamp(t/0.4))
    y=year_at(t); yi=int(y)
    put(c,text_img(str(yi),FD,150,GOLD),W/2,545,1,1)
    vals=[(val(k,y),k) for k in D if val(k,y)]
    vals.sort(reverse=True); top=vals[:11]; mx=top[0][0]
    L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
    for rank,(v,k) in enumerate(top):
        p=pos.get(k,rank+1.0); p+= (rank-p)*0.18; pos[k]=p
        if p>9.6: continue
        a=clamp(9.6-p)
        yy=BY0+p*GAP; w=max(6,(BXMAX-BX0)*v/mx)
        col=COL.get(k,(120,130,150))
        dr.rounded_rectangle((BX0,yy,BX0+w,yy+BH),radius=12,fill=col+(int(255*a),))
        name=SHORT.get(D[k]["name"],D[k]["name"]); vt=f"${v/1e12:.1f}T" if v>=1e12 else f"${v/1e9:.0f}B"
        fN=font(FB,40); fV=font(FS,34)
        if w>430:
            dr.text((BX0+w-18,yy+BH/2),f"{name}  {vt}",font=fN,fill=(10,14,26,int(255*a)),anchor="rm")
        else:
            dr.text((BX0+w+16,yy+BH/2),name,font=fN,fill=WHITE+(int(255*a),),anchor="lm")
            nb=fN.getbbox(name)[2]
            dr.text((BX0+w+16+nb+14,yy+BH/2+2),vt,font=fV,fill=GRAY+(int(255*a),),anchor="lm")
        if k=="CHN" and t>R1+0.6:  # highlight China at the end
            g=0.5+0.5*math.sin(t*5); dr.rounded_rectangle((BX0-6,yy-6,BX0+w+6,yy+BH+6),radius=16,outline=GOLD+(int(200*g),),width=5)
    c.alpha_composite(L)
    c.alpha_composite(Image.new("RGBA",(W,H),(0,0,0,0)))
    ImageDraw.Draw(c).text((W/2,1560),"Source: World Bank. Countries without data for a year are not shown.",font=font(FS,26),fill=GRAY+(255,),anchor="mm")
    if t>=S2["o3"]: pill(c,"FOLLOW FOR MORE MONEY STORIES",W/2,1660,RED,WHITE,clamp((t-S2["o3"])/0.3),40)
    return c.convert("RGB")
au=Audio(DUR)
au.pad([110,164.8,220,261.6],0,R1+0.8,0.09); au.pad([130.8,196,261.6,329.6],R1+0.4,DUR,0.10)
for b in np.arange(R0,R1,0.5):
    if abs((b-R0)%1.0)<1e-6: au.kick(b,0.45)
    au.tick(b+0.25,0.05)
for yr in range(Y0,Y1+1,10): au.whoosh(R0+(yr-Y0)/(Y1-Y0)*(R1-R0)+0.3,0.15)
au.impact(0.0,0.4); au.bell(R1,0.15)
mix(au,VOICE,SCR+"gdp_mix.wav",duck=0.5)
render(frame,DUR,SCR+"gdp_mix.wav",OUT,SCR+"gdp_race_")
