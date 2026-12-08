"""Reusable bar-chart-race Short."""
import sys, json, math; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
SHORT={"United States":"USA","United Kingdom":"UK","Russian Federation":"Russia","Korea, Rep.":"South Korea","Iran, Islamic Rep.":"Iran","Egypt, Arab Rep.":"Egypt","Viet Nam":"Vietnam","Turkiye":"Turkey","Congo, Dem. Rep.":"DR Congo"}
COL={"USA":(59,110,230),"CHN":(230,57,70),"JPN":(236,72,153),"DEU":(250,204,21),"GBR":(99,102,241),"FRA":(56,189,248),
     "ITA":(34,197,94),"IND":(249,115,22),"CAN":(148,163,184),"BRA":(16,185,129),"RUS":(168,85,247),"ESP":(234,179,8),
     "MEX":(132,204,22),"AUS":(6,182,212),"KOR":(96,165,250),"NLD":(251,146,60),"IDN":(244,63,94),"PAK":(21,128,61),
     "NGA":(74,222,128),"BGD":(45,212,191),"ETH":(253,186,116),"PHL":(129,140,248),"VNM":(252,165,165),"EGY":(217,119,6),
     "IRN":(110,231,183),"TUR":(239,68,68)}
def fmt_big(v):
    return f"{v/1e9:.2f}B" if v>=1e9 else (f"{v/1e6:.0f}M" if v>=1e6 else f"{v/1e3:.0f}K")
def race(name,data_path,title,subtitle,y0,y1,intro,outro,events=(),source="Source: World Bank",fmt=fmt_big,race_secs=40.0,highlight=None):
    SCR="/tmp/claude-0/s/348676788378/scratchpad/"; OUT=f"/home/user/youtube/shorts/{name}.mp4"
    D=json.load(open(data_path))
    for k in D: D[k]["v"]={int(y):v for y,v in D[k]["v"].items()}
    def val(code,y):
        g=D[code]["v"]; a=int(math.floor(y)); b=a+1; f=y-a
        if a in g and b in g and g[a]>0 and g[b]>0: return math.exp(math.log(g[a])*(1-f)+math.log(g[b])*f)
        return g.get(a) if f<0.5 else g.get(b)
    S,E,SE,V0,_=plan([("i",f"i{i}",x) for i,x in enumerate(intro)],speed=1.1,tail=0)
    R0=max(3.0,E[f"i{len(intro)-1}"]-1.0); R1=R0+race_secs
    S2,E2,SE2,V1,d2=plan([("o",f"o{i}",x) for i,x in enumerate(outro)],speed=1.1,lead=0,tail=2.0)
    OS=R1+0.6; DUR=OS+d2
    for k in S2: S2[k]+=OS; E2[k]+=OS
    VOICE=np.zeros(int(SR*DUR)+1); VOICE[:len(V0)]+=V0; i=int(OS*SR); VOICE[i:i+len(V1)]+=V1[:len(VOICE)-i]
    def year_at(t): return y0+(y1-y0)*clamp((t-R0)/(R1-R0))
    def t_of(year): return R0+(year-y0)/(y1-y0)*(R1-R0)
    pos={}; BX0,BXMAX,BY0,BH,GAP=70,860,640,74,92
    def frame(t):
        c=BG.copy(); brand(c)
        put(c,text_img(title,FB,74 if len(title)<24 else 62,WHITE),W/2,360,1,clamp(t/0.4))
        put(c,text_img(subtitle,FS,40,GRAY),W/2,440,1,clamp(t/0.4))
        y=year_at(t); put(c,text_img(str(int(y)),FD,150,GOLD),W/2,545,1,1)
        vals=sorted([(val(k,y),k) for k in D if val(k,y)],reverse=True)[:11]
        if not vals: return c.convert("RGB")
        mx=vals[0][0]
        L=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
        for rank,(v,k) in enumerate(vals):
            p=pos.get(k,rank+1.0); p+=(rank-p)*0.18; pos[k]=p
            if p>9.6: continue
            a=clamp(9.6-p); yy=BY0+p*GAP; w=max(6,(BXMAX-BX0)*v/mx)
            col=COL.get(k,(120+hash(k)%80,130,150))
            dr.rounded_rectangle((BX0,yy,BX0+w,yy+BH),radius=12,fill=col+(int(255*a),))
            nm=SHORT.get(D[k]["name"],D[k]["name"]); vt=fmt(v); fN=font(FB,40); fV=font(FS,34)
            if w>430: dr.text((BX0+w-18,yy+BH/2),f"{nm}  {vt}",font=fN,fill=(10,14,26,int(255*a)),anchor="rm")
            else:
                dr.text((BX0+w+16,yy+BH/2),nm,font=fN,fill=WHITE+(int(255*a),),anchor="lm")
                dr.text((BX0+w+16+fN.getbbox(nm)[2]+14,yy+BH/2+2),vt,font=fV,fill=GRAY+(int(255*a),),anchor="lm")
            if highlight and k==highlight and t>OS:
                g=0.5+0.5*math.sin(t*5); dr.rounded_rectangle((BX0-6,yy-6,BX0+w+6,yy+BH+6),radius=16,outline=GOLD+(int(200*g),),width=5)
        c.alpha_composite(L)
        for ey,txt,col in events:
            te=t_of(ey)
            if te<=t<=te+2.6: pill(c,txt,W/2,1610,col,WHITE if col==RED else NAVY,fade(t,te,te+2.6,0.2,0.4),46)
        ImageDraw.Draw(c).text((W/2,1545),source,font=font(FS,26),fill=GRAY+(255,),anchor="mm")
        if t>=S2[f"o{len(outro)-1}"]: pill(c,"FOLLOW FOR MORE",W/2,1690,RED,WHITE,clamp((t-S2[f"o{len(outro)-1}"])/0.3),40)
        return c.convert("RGB")
    au=Audio(DUR)
    au.pad([110,164.8,220,261.6],0,R1+0.8,0.09); au.pad([130.8,196,261.6,329.6],R1+0.4,DUR,0.10)
    for b in np.arange(R0,R1,0.5):
        if abs((b-R0)%1.0)<1e-6: au.kick(b,0.45)
        au.tick(b+0.25,0.05)
    for ey,_,_ in events: au.impact(t_of(ey),0.4); au.bell(t_of(ey)+0.05,0.12)
    au.impact(0.0,0.4); au.bell(R1,0.15)
    mix(au,VOICE,SCR+name+"_mix.wav",duck=0.5)
    render(frame,DUR,SCR+name+"_mix.wav",OUT,SCR+name+"_")
