import sys; sys.path.insert(0,"/home/user/youtube")
from shortlib import *

beats=[
 ("hook","h1","In nineteen nineteen, the Boston Red Sox made one of the worst deals in sports history."),
 ("s2","s2a","They had the best young player in baseball. Babe Ruth."),
 ("s2","s2b","And they'd just won the World Series."),
 ("s3","s3a","But the owner, Harry Fray-zee, needed money."),
 ("s3","s3b","So he sold Ruth to the New York Yankees,"),
 ("s3","s3c","for one hundred thousand dollars, plus a big loan."),
 ("s4","s4a","In New York, Ruth became a legend."),
 ("s4","s4b","He hit six hundred and fifty nine home runs as a Yankee."),
 ("s4","s4c","And the Yankees won their first World Series in nineteen twenty three."),
 ("s5","s5a","The Red Sox? They didn't win another World Series for eighty six years."),
 ("s5","s5b","Fans called it the Curse of the Bambino."),
 ("s6","s6a","The curse finally broke in two thousand and four."),
 ("s7","s7a","One hundred thousand dollars. Maybe the most expensive sale ever made."),
 ("s7","s7b","Follow for more true money stories."),
]
els={
 "h1":[("1919",620,110,GRAY,"slide"),("One of the worst deals",800,84,WHITE,"pop","30%"),("in sports history",910,84,WHITE,"pop","50%")],
 "s2a":[("The best young player",700,72,WHITE,"slide"),("in baseball:",790,72,WHITE,"slide","15%"),("BABE RUTH",950,150,GOLD,"pop","70%")],
 "s2b":[("1918 World Series Champions",1110,60,GREEN,"slide")],
 "s3a":[("But the owner",640,72,WHITE,"slide"),("needed money.",740,90,WHITE,"pop","50%")],
 "s3b":[("SOLD TO THE YANKEES",900,84,GOLD,"pop","50%")],
 "s3c":[("$100,000",1080,190,GREEN,"big","15%"),("+ a big loan",1220,64,GRAY,"slide","70%")],
 "s4a":[("In New York,",700,72,WHITE,"slide"),("Ruth became a LEGEND",800,84,GOLD,"pop","45%")],
 "s4b":[("659",1000,220,WHITE,"big","50%"),("home runs as a Yankee",1140,60,GRAY,"slide","70%")],
 "s4c":[("1923: Yankees' first title",1290,64,GREEN,"slide","40%")],
 "s5a":[("The Red Sox?",470,90,WHITE),("NO TITLE FOR",640,80,RED,"pop","40%")],
 "s5b":[("\"The Curse",1280,90,GOLD,"pop","50%"),("of the Bambino\"",1390,90,GOLD,"pop","50%")],
 "s6a":[("2004",780,240,GREEN,"big"),("The curse is broken.",960,72,WHITE,"slide","40%")],
 "s7a":[("$100,000",760,170,GOLD,"big"),("Maybe the most expensive",920,66,WHITE,"slide","45%"),("sale ever made.",1010,66,WHITE,"slide","60%")],
 "s7b":[("FOLLOW FOR MORE MONEY STORIES",1180,44,RED,"pill")],
}
def years(c,t,S,E,SE):
    s,e=S["s5a"]+(E["s5a"]-S["s5a"])*0.5,SE["s5"]
    if not (s<=t<=e): return
    a=fade(t,s,e,0.2); p=eout((t-s)/max(1.5,E["s5a"]-s+0.5)); n=int(round(86*p))
    put(c,text_img(f"{n} YEARS",FD,190,RED),W/2,820,1.0+0.08*max(0,1-abs(p-1)*10) if p>=1 else 1,a)
    put(c,text_img(f"1918 → {1918+n}",FS,64,GRAY),W/2,980,1,a)
build("ruth_short",beats,els,[years],crash="s5a",end_chord="bright")
