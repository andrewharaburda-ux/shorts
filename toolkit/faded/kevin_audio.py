import sys,json; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
BEATS=[("A","b1","Kevin showed up to the field trip... completely faded."),
("B","b2","The teacher says, Kevin, sit down."),
("B","b3","Kevin does not sit down."),
("C","b4","Kevin stands up. In the middle of the moving bus."),
("D","b5","Then the bus hits a speed bump."),
("D2","b6","Kevin went flying. Straight out the roof hatch."),
("E","b7","But physics had his back. He kept moving with the bus..."),
("E2","b8","and landed right back in his seat."),
("F","b9","Didn't even notice. Still faded.")]
S,E,SE,v,dur=plan(BEATS,speed=1.05,scene_gap=0.35,gap=0.12,tail=3.0)
texts={k:t for _,k,t in BEATS}
json.dump({"S":S,"E":E,"SE":SE,"dur":dur,"text":texts,"order":[b[1] for b in BEATS],"scene":{b[1]:b[0] for b in BEATS}},open("/home/user/youtube/faded/kevin_t.json","w"),indent=1)
np.save("/home/user/youtube/faded/kevin_voice.npy",v)
for k in S: print(k,round(S[k],2),round(E[k],2))
print("dur",dur)
