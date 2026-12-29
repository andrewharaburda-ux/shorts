import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
d=json.load(open('tl.json'));T,D=d['T'],d['D'];S_=dict(d['shots']);SR=48000;N=int(d['dur']*SR);r=np.random.default_rng(5)
v=np.zeros(N+SR*3);x=v.copy();m=v.copy();tt=lambda s:np.arange(int(s*SR))/SR
def add(z,s,t):
    i=int(max(0,t)*SR);n=min(len(s),len(z)-i)
    if n>0:z[i:i+n]+=s[:n]
lp=lambda a,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),a);hp=lambda a,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),a)
n=int(1.0*SR);IR=r.normal(size=n)*np.exp(-np.arange(n)/SR*7);IR/=np.sqrt((IR**2).sum())
for k,t in T.items():
    a,sr=sf.read(k+'.wav');a=np.interp(np.arange(len(a)*2)/2,np.arange(len(a)),a);a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.17;w=d['who'][k]
    a=a+.22*lp(a,220) if w=='n' else a+.08*fftconvolve(a,IR)[:len(a)]
    add(v,np.tanh(a*1.5),t)
# original 80s synth-pop loop, 116 bpm
hz=lambda q:440*2**((q-69)/12);B=60/116
saw=lambda f,u,h=14:sum(np.sin(2*np.pi*f*k*u)/k for k in range(1,h) if f*k<12000)
def bass(q,l):u=tt(l);return lp(saw(hz(q),u)+.5*saw(hz(q)*1.006,u),620)*np.exp(-u*5)*.30
def pad(c,l):u=tt(l);e=np.minimum(1,u/.12)*np.minimum(1,(l-u)/.12);return lp(sum(saw(hz(q)*k,u,9) for q in c for k in(.996,1.004)),1500)*e*.020
def pl(q,l=.5):u=tt(l);return lp(np.sign(np.sin(2*np.pi*hz(q)*u))+.6*np.sin(4*np.pi*hz(q)*u),3200)*np.exp(-u*8)*.050
def kick():u=tt(.3);return np.tanh(2*np.sin(2*np.pi*np.cumsum(48+140*np.exp(-u*38))/SR))*np.exp(-u*11)*.62
def snare():u=tt(.26);g=np.where(u<.19,1,np.exp(-(u-.19)*90));return (hp(r.normal(size=len(u)),900)*.24+np.sin(2*np.pi*190*u)*np.exp(-u*18)*.3)*g*(.45+.55*np.exp(-u*14))
def hat(g=.045):u=tt(.05);return hp(r.normal(size=len(u)),7000)*np.exp(-u*85)*g
ch=[(38,[62,65,69]),(34,[62,65,70]),(41,[60,65,69]),(36,[60,64,67])];mel=[74,None,77,None,76,74,None,69,None,72,None,74,None,None,72,None]
sect=lambda a,b=0:(T[a]-.05,T[a]+D[a]+b)
mute=[(T['y1']-.12,T['a5']+D['a5']+.35),(S_['tag']+.75,S_['reg']-.02),(T['m2']-.1,S_['own']-.02),(T['k1']-.1,T['y2']+D['y2']+.5),(T['l2']-.05,999)]
i=0
while i*B/4<d['dur']:
    t=i*B/4;q=i%16;b,c=ch[(i//16)%4];big=t>=S_['own']
    if not any(a<=t<e for a,e in mute):
        if q%4==0:add(m,kick(),t)
        if q in(4,12):add(m,snare(),t)
        if q%2==0:add(m,hat(),t);add(m,bass(b+(12 if q%4==2 else 0),B*.48),t)
        if q==0:add(m,pad(c,B*4),t)
        if (i//64)%2 or big:
            z=mel[q]
            if z:add(m,pl(z+[0,0,-2,-2][(i//16)%4]),t);add(m,pl(z+[0,0,-2,-2][(i//16)%4])*.35,t+B*.75)
        elif q%2:add(m,pl(c[(i//2)%3]+12,.3)*.5,t)
    i+=1
def whoosh(t,g=.2):u=tt(.26);a=hp(lp(r.normal(size=len(u)),3500),400);add(x,a*np.sin(np.pi*u/.26)**2*g,t-.13)
dry={'store1','felt','lady1','yeah','boss2','bren2','you2','bren3','lady2','end','work'}
for s,b in d['shots']:
    if s not in dry:whoosh(b)
def hit(t,g=.8):u=tt(1.4);add(x,np.tanh(3*np.sin(2*np.pi*np.cumsum(38+100*np.exp(-u*12))/SR))*np.exp(-u*3)*g,t)
def tone(t,f,l=.12,g=.12):u=tt(l);add(x,np.sin(2*np.pi*f*u)*np.minimum(1,(l-u)/.02)*g,t)
def bell(t,f,g=.12):u=tt(1.1);add(x,(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u))*np.exp(-u*4)*g,t)
hum=lambda a,b,g=.012:add(x,sum(np.sin(2*np.pi*120*k*tt(b-a))/k for k in(1,2,3))*g+lp(r.normal(size=len(tt(b-a))),500)*.018,a)
hum(0,S_['office']);hum(S_['bren1'],d['dur'])
hit(T['y1']+D['y1']+.1,.55);hit(T['a5']+D['a5']+.08,.8)
u=tt(.3);add(x,lp(r.normal(size=len(u)),1800)*np.sin(np.pi*u/.3)*.35,S_['vest']+.35);hit(S_['tag']+.85,.6)
for k in range(3):tone(S_['reg']+.35+k*.55,880 if k<2 else 330,.12 if k<2 else .45,.10)
for k in range(5):tone(S_['leave']+.15+k*.35,1250,.08,.07)
for k in range(5):tone(S_['line']+.1+k*.4,1250,.08,.05)
bell(S_['eom']+.12,1568);bell(S_['eom']+.28,2093);u=tt(.05);add(x,hp(r.normal(size=len(u)),2500)*np.exp(-u*60)*.3,S_['eom']+.12)
for k in range(3):u=tt(.35);add(x,lp(r.normal(size=len(u)),1300)*np.sin(np.pi*u/.35)*.12,S_['weeks']+.05+k*.45)
bell(S_['chips']+.05,1046,.07);bell(S_['chips']+.2,1318,.07);bell(S_['chips']+.35,1568,.07)
hit(T['m2']+D['m2']+.1,.7);hit(S_['own'],.8);hit(T['c5']+D['c5']+.1,.5)
bell(S_['bren1']+.05,1318,.12);bell(S_['bren1']+.4,1046,.12);hit(T['k1']+D['k1']+.12,.6);hit(T['y2']+D['y2']+.12,.7)
bell(S_['back']+.05,1318,.10);bell(S_['back']+.4,1046,.10);hit(T['y3']+D['y3']+.08,.95)
e=lp(np.abs(v),12);dk=np.minimum(1,e/.05);y=(v*1.15+x*(1-.35*dk)+m*.60*(1-.58*dk))[:N];y=np.tanh(y*1.2);y[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR));sf.write('mix.wav',np.stack([y,y],1)*.95,SR)
