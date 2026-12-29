import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro-v1.0.int8.onnx','/home/claude/voices-v1.0.bin')
N='am_puck'
L=[("n1",N,"In this town, whatever you say at midnight on New Year's, you have to do. Forever."),
("n2",N,"My dad said,"),("d1",'am_onyx',"I'm gonna spend more time with my kid."),
("n3",N,"I have not been alone since twenty nineteen."),
("n4",N,"My neighbor said,"),("w1",'am_eric',"I'm gonna drink more water!"),
("n5",N,"We used to have a lake."),
("n6",N,"My teacher said,"),("t1",'bf_emma',"I need to touch more grass."),
("n7",N,"She teaches from down there now."),
("n8",N,"My uncle said,"),("u1",'am_fenrir',"New year, new me!"),
("n9",N,"We don't know who that is."),
("n17",N,"The mayor said,"),("y1",'bm_george',"I'm gonna be the bigger person."),("n18",N,"He is still going."),
("n10",N,"And my best friend said,"),("g1",'am_adam',"I'm gonna hit the gym!"),
("n11",N,"So far, the gym is winning."),
("n12",N,"Last year, I panicked. I said,"),("m1",N,"I'm never drinking again!"),
("n13",N,"I meant soda."),
("n14",N,"It did not care what I meant."),
("n15",N,"It's been three hundred sixty four days."),
("n16",N,"But tonight, I get a new one. I just have to say, I'm gonna drink water again. That's it. I practiced all year."),
("c5",'X',"Five!"),("c4",'X',"Four!"),("c3",'X',"Three!"),("c2",'X',"Two!"),("c1",'X',"One!"),
("m2",N,"Wait. What do I say again?"),
("m3",N,"No. No no no. What do I say again?"),
("m4",N,"What do I say again?"),
("d2",'am_onyx',"I'm right here, buddy.")]
D={}
for n,v,t in L:
    if v=='X':
        m=np.zeros(24000); r=np.random.default_rng(ord(n[1]))
        for q in ['am_adam','af_bella','bf_emma','af_nova','bm_george','am_echo']:
            a,sr=k.create(t,voice=q,speed=1.2,lang='en-us'); z=np.nonzero(abs(a)>.02)[0]; a=a[z[0]:][:19000]; o=int(r.uniform(0,900)); m[o:o+len(a)]+=a*.4
        a=m
    else:
        a,sr=k.create(t,voice=v,speed=1.1 if v==N else 1.08,lang='en-us'); z=np.nonzero(abs(a)>.012)[0]; a=a[max(0,z[0]-300):z[-1]+900]
        if v==N: # brighter, younger narrator
            a=np.interp(np.arange(0,len(a),1.09),np.arange(len(a)),a)
    sf.write(f'{n}.wav',a,24000); D[n]=(t,round(len(a)/24000,3)); print(n,D[n])
json.dump(D,open('vo.json','w')); print(sum(d for _,d in D.values()))
