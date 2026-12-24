import sys,json; sys.path.insert(0,"/home/user/youtube")
import numpy as np
import shortlib
from shortlib import *
VOICE="am_fenrir"; TSPEED=0.92; PITCH=1.45
_orig=shortlib.tts
def tts2(text,voice=VOICE,speed=TSPEED):
    a=_orig(text,voice,speed)
    n=int(len(a)/PITCH)   # resample: pitch up + faster, chipmunk-lite meme narrator
    return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
shortlib.tts=tts2
BEATS=[("A","b1","You're on the field trip bus, and you and your boy are so fucking faded."),
("B","b2","Then Gary the bus driver turns around and says, nobody stand up."),
("C","b3","So you, being completely fried, stand up on the seat."),
("D","b4","Gary hits a speed bump."),
("D2","b5","And you fly straight out the roof hatch like a fucking rocket."),
("S","b6","Your boy screams like a seagull."),
("H","b7","You're so high up you can see your house."),
("H2","b8","So you wave at your mom."),
("E","b9","Then you land right back in your seat like nothing happened."),
("F","b10","And the whole bus goes fucking crazy. Even Gary.")]
S,E,SE,v,dur=shortlib.plan(BEATS,voice=VOICE,speed=TSPEED,lead=0.15,scene_gap=0.18,gap=0.08,tail=2.8)
texts={k:t for _,k,t in BEATS}
json.dump({"S":S,"E":E,"SE":SE,"dur":dur,"text":texts,"order":[b[1] for b in BEATS],"scene":{b[1]:b[0] for b in BEATS}},open("/home/user/youtube/faded/kevin_t.json","w"),indent=1)
np.save("/home/user/youtube/faded/kevin_voice.npy",v)
sf=__import__("soundfile"); sf.write("/home/user/youtube/faded/voice_preview.wav",v/np.max(np.abs(v))*0.9,SR)
for k in S: print(k,round(S[k],2),round(E[k],2))
print("dur",dur)
