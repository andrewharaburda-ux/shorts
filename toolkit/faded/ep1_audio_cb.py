"""Episode 1 (original): science class volcano. Voice: am_fenrir pitched up (meme narrator)."""
import sys,json; sys.path.insert(0,"/home/user/youtube")
import numpy as np, soundfile as sf
import shortlib
from shortlib import *
VOICE="am_fenrir"; TSPEED=0.95; PITCH=1.42
D="/home/user/youtube/faded/ep1/"
# Chatterbox lines (expressive) from cbwav/<key>.wav, pitched up 12% (younger, faster)
PITCH=1.12
CB={}
def tts2(text,voice=VOICE,speed=TSPEED):
    a,sr=sf.read(D+f"cbwav/{CB[text]}.wav")
    idx=np.where(np.abs(a)>0.012)[0]; a=a[max(0,idx[0]-int(0.02*sr)):idx[-1]+int(0.06*sr)]
    n=int(len(a)*SR/sr/PITCH)
    return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
shortlib.tts=tts2
BEATS=[("A","b1","It's science class, and you and your boy Tyler are so fucking fried."),
("P","b2","Mr. Pruitt says, today we're making volcanoes."),
("P","b3","One spoon of baking soda. Only one."),
("T","b4","Tyler looks at you. You look at Tyler."),
("A2","b5","So you, being deep fried, dump in the whole fucking box."),
("Y","b6","Hell yeah!"),
("V","b7","The volcano starts shaking. Mr. Pruitt dives under his desk."),
("V2","b8","Then it blows so hard you rocket straight through the fucking roof."),
("X1","b9","You're so high up you can see the whole school."),
("X2","b10","Coach Dale blows his whistle at you from the football field."),
("X3","b11","So you tuck into a cannonball, and land right in the principal's convertible."),
("X4","b12","The airbags go off, and the whole school runs outside and goes fucking crazy."),
("F","b13","Then Mr. Pruitt crawls out the window, covered in foam, and says..."),
("F2","b14","A plus!")]
for _,k_,t_ in BEATS: CB[t_]=k_
S,E,SE,v,dur=shortlib.plan(BEATS,voice=VOICE,speed=TSPEED,lead=0.15,scene_gap=0.16,gap=0.07,tail=2.6)
json.dump({"S":S,"E":E,"SE":SE,"dur":dur,"text":{k:t for _,k,t in BEATS},"order":[b[1] for b in BEATS]},open(D+"t.json","w"),indent=1)
np.save(D+"voice.npy",v); sf.write(D+"voice_preview.wav",v/np.max(np.abs(v))*0.9,SR)
for k in S: print(k,round(S[k],2),round(E[k],2))
print("dur",dur)
