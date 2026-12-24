"""Episode 2 (original): cafeteria nugget fight. Voice: Chatterbox lines (cbwav/<key>.wav), pitched up 12%."""
import sys,json; sys.path.insert(0,"/home/user/youtube")
import numpy as np, soundfile as sf
import shortlib
from shortlib import *
D="/home/user/youtube/faded/ep2/"
PITCH=1.12
B=json.load(open(D+"cb_beats.json"))
TXT={k:t for k,t in B}; KEY={t:k for k,t in B}
def tts2(text,voice=None,speed=None):
    a,sr=sf.read(D+f"cbwav/{KEY[text]}.wav")
    idx=np.where(np.abs(a)>0.012)[0]; a=a[max(0,idx[0]-int(0.02*sr)):idx[-1]+int(0.06*sr)]
    n=int(len(a)*SR/sr/PITCH)
    return np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a)
shortlib.tts=tts2
SC={"b1":"A","b2":"B","b3":"T","b4":"U","b5":"Q","b6":"F","b7":"N","b8":"C","b9":"W","b10":"R","b11":"R2"}
BEATS=[(SC[k],k,t) for k,t in B]
S,E,SE,v,dur=shortlib.plan(BEATS,lead=0.15,scene_gap=0.14,gap=0.07,tail=2.6)
json.dump({"S":S,"E":E,"SE":SE,"dur":dur,"text":TXT,"order":[b[1] for b in BEATS]},open(D+"t.json","w"),indent=1)
np.save(D+"voice.npy",v); sf.write(D+"voice_preview.wav",v/np.max(np.abs(v))*0.9,SR)
for k in S: print(k,round(S[k],2),round(E[k],2))
print("dur",dur)
