import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve
d=json.load(open('tl.json')); T,S_,ST=d['T'],dict((a,b) for a,b in d['shots']),d['stamps']; SR=48000; N=int(d['dur']*SR); v=np.zeros(N+SR*3); x=np.zeros_like(v); m=np.zeros_like(v); r=np.random.default_rng(1)
tt=lambda s:np.arange(int(s*SR))/SR
def add(z,s,t):
    i=int(max(0,t)*SR); n=min(len(s),len(z)-i); z[i:i+n]+=s[:n]
for k,t in T.items():
    a,sr=sf.read(k+'.wav'); a=np.interp(np.arange(int(len(a)*2))/2,np.arange(len(a)),a); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.15; add(v,np.tanh(a*1.3),t)
hz=lambda n:440*2**((n-69)/12)
def pluck(n,g=.1,dec=9): u=tt(.45); f=hz(n); return (np.sin(2*np.pi*f*u)+.5*np.sin(4*np.pi*f*u)*np.exp(-u*14)+.25*np.sin(6*np.pi*f*u)*np.exp(-u*25))*np.exp(-u*dec)*g
B=60/118; ch=[[60,64,67],[57,60,64],[65,69,72],[67,71,74]]; mel=[72,None,76,74,72,None,67,None,69,72,None,69,67,None,None,64]
mid=S_['mid']; n=0; dry=S_['dry']
while n*B/2<mid-.02:
    t=n*B/2; c=ch[(n//8)%4]; q=n%8
    if not dry<=t<S_['walk']:
        if q%2==0: add(m,pluck(c[0]-24+(7 if q==4 else 0),.20,7),t)
        else: [add(m,pluck(z,.055),t) for z in c]
        z=mel[n%16]
        if z and t>4: add(m,pluck(z,.06,8),t)
        if q in(2,6): u=tt(.06); add(m,r.normal(size=len(u))*np.exp(-u*70)*.05,t)
    n+=1
t=S_['walk'] # tension under finale
u=tt(mid-t); add(m,np.sin(2*np.pi*np.cumsum(np.linspace(55,110,len(u)))/SR)*np.linspace(0,.13,len(u)),t)
def whoosh(t,g=.12): u=tt(.32); a=np.convolve(r.normal(size=len(u)),np.ones(12)/12,'same'); add(x,a*np.sin(np.pi*u/.32)**2*g*3,t-.16)
for s,b in d['shots'][1:]: whoosh(b)
for i,t in enumerate(ST):
    L=i==len(ST)-1; u=tt(.9); add(x,np.sin(2*np.pi*np.cumsum(45+130*np.exp(-u*28))/SR)*np.exp(-u*(4 if L else 8))*(.85 if L else .55),t+.05); u=tt(.12); add(x,r.normal(size=len(u))*np.exp(-u*40)*.3,t+.05)
    for j,z in enumerate((79,84) if not L else (72,66,60)): add(x,pluck(z,.16,5),t+.10+j*(.09 if not L else .16))
def boing(t,f0=180,g=.2): u=tt(.6); add(x,np.sin(2*np.pi*np.cumsum(f0+90*np.sin(2*np.pi*9*u)*np.exp(-u*5))/SR)*np.exp(-u*5)*g,t)
boing(S_['dad2']+.02,240,.13); boing(S_['dad2']+.8,280,.13); boing(S_['dad2']+1.6,320,.13)
for i in range(4): u=tt(.2); add(x,np.sin(2*np.pi*np.cumsum(160+500*u*3)/SR)*np.exp(-u*14)*.16,S_['water2']+.1+i*.42)
u=tt(.5); add(x,np.convolve(r.normal(size=len(u)),np.ones(20)/20,'same')*np.exp(-u*9)*1.0,S_['teach2']+.05)
t=S_['uncle2']; [add(x,pluck(z,.10,2.2),t+.25+i*.02) for i,z in enumerate((51,57,60,66))]
t=S_['mayor2']
for i in range(5): u=tt(.6); add(x,np.sin(2*np.pi*np.cumsum(30+70*np.exp(-u*16))/SR)*np.exp(-u*6)*.6,t+.15+i*.5)
u=tt(1.8); add(x,np.sin(2*np.pi*np.cumsum(70+130*(u/1.8)**2)/SR)*.10*np.sin(np.pi*u/1.8),t)
t=S_['gym2']
for i in range(9): u=tt(.16); add(x,(np.sin(2*np.pi*np.cumsum(60+120*np.exp(-u*50))/SR)+.4*r.normal(size=len(u))*np.exp(-u*60))*np.exp(-u*22)*.5,t+.05+i*.185)
u=tt(.5); add(x,np.sin(2*np.pi*np.cumsum(40+60*np.exp(-u*12))/SR)*np.exp(-u*8)*.7,t+1.98)
t=dry; u=tt(S_['walk']-dry); w=np.convolve(r.normal(size=len(u)),np.ones(60)/60,'same'); add(x,w*.5*(.6+.4*np.sin(u*3)),t); [add(x,np.sin(2*np.pi*4200*tt(.03))*np.exp(-tt(.03)*60)*.05,t+.2+i*.09) for i in range(14)]
for k in('c5','c4','c3','c2','c1'): u=tt(.5); add(x,np.sin(2*np.pi*np.cumsum(50+90*np.exp(-u*25))/SR)*np.exp(-u*7)*.55,T[k])
u=tt(.35); add(x,np.sign(np.sin(2*np.pi*np.cumsum(900-2200*u+500*np.sin(60*u))/SR))*np.exp(-u*7)*.09,mid) # scratch
[add(x,np.sin(2*np.pi*3900*tt(.05))*np.exp(-tt(.05)*50)*.05,mid+.35+i*.11) for i in range(3)]
add(x,pluck(48,.2,3),S_['end']); boing(S_['end']+.02,220,.2)
# crowd murmur/cheer on vows
for a in('hook','dad','water','teach','uncle','mayor','gym','me'):
    b=S_[a]; L=1.7; u=tt(L); c=np.convolve(r.normal(size=len(u)),np.ones(26)/26,'same')*(1+.5*np.sin(u*38))*np.sin(np.pi*np.clip(u/L,0,1))**.5; add(x,c*.16,b)
e=np.convolve(np.abs(v),np.ones(2400)/2400,'same'); duck=1-.55*np.minimum(1,e/.05); y=(v*1.25+x*.8*(1-.3*np.minimum(1,e/.05))+m*.75*duck)[:N]; y=np.tanh(y*1.3); sf.write('mix.wav',np.stack([y,y],1)*.95,SR)
