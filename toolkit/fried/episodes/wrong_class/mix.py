import json,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
d=json.load(open('tl.json'));T,D=d['T'],d['D'];S_=dict(d['shots']);SR=48000;N=int(d['dur']*SR);r=np.random.default_rng(5)
v=np.zeros(N+SR*3);x=v.copy();m=v.copy();tt=lambda s:np.arange(int(s*SR))/SR
def add(z,s,t):
    i=int(max(0,t)*SR);n=min(len(s),len(z)-i)
    if n>0:z[i:i+n]+=s[:n]
lp=lambda a,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),a);hp=lambda a,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),a)
n=int(1.1*SR);IR=r.normal(size=n)*np.exp(-np.arange(n)/SR*6);IR/=np.sqrt((IR**2).sum())
for k,t in T.items():
    a,sr=sf.read(k+'.wav');a=np.interp(np.arange(len(a)*2)/2,np.arange(len(a)),a);a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.17;w=d['who'][k]
    if w=='n':a=a+.35*lp(a,220)
    else:a=a+.10*fftconvolve(a,IR)[:len(a)]
    add(v,np.tanh(a*1.5),t)
hz=lambda q:440*2**((q-69)/12);B=60/84
def ep(q,g,l=1.6):u=tt(l);f=hz(q);return lp((np.sin(2*np.pi*f*u+1.3*np.sin(2*np.pi*f*u)*np.exp(-u*4)))*np.exp(-u*2.0)*(1+.15*np.sin(2*np.pi*5*u)),1800)*g
def kick(g=.75):u=tt(.4);return np.tanh(2*np.sin(2*np.pi*np.cumsum(46+130*np.exp(-u*35))/SR))*np.exp(-u*9)*g
def sub(q,l,g=.42):u=tt(l);return np.tanh(1.6*np.sin(2*np.pi*hz(q)*u))*np.exp(-u*1.4)*np.minimum(1,(l-u)/.04)*g
def snap():u=tt(.18);return hp(r.normal(size=len(u)),1500)*np.exp(-u*28)*.22
def hat(g=.05):u=tt(.05);return hp(r.normal(size=len(u)),6000)*np.exp(-u*80)*g
mute=[(T['a4'],T['a6']+D['a6']+.35),(T['a8']+D['a8'],S_['lunch1']-.02),(T['b5']-.22,T['b5']+D['b5']+.3),(T['c3'],T['c4']-.15),(T['e1']-.05,999)]
ch=[(33,[57,60,64,67]),(29,[53,57,60,64]),(36,[55,60,64,67]),(31,[55,59,62,65])];i=0
while i*B/4<S_['door']:
    t=i*B/4+(.03 if i%2 else 0);q=i%16;b,c=ch[(i//16)%4]
    if not any(a<=t<e for a,e in mute):
        if q in(0,7,10):add(m,kick(),t);add(m,sub(b+12 if b<30 else b,B*.9),t)
        if q in(4,12):add(m,snap(),t)
        if q%2==0:add(m,hat(.05 if q%4 else .035),t)
        if q in(0,6):[add(m,ep(z,.045),t+j*.012) for j,z in enumerate(c)]
    i+=1
def whoosh(t,g=.10):u=tt(.26);a=hp(lp(r.normal(size=len(u)),3500),400);add(x,a*np.sin(np.pi*u/.26)**2*g*2.4,t-.13)
for s,b in d['shots'][1:]:
    if s not in('raf1','you4','raf2','two','raf3','raf4','you5','raf5','teach','you1','movie'):whoosh(b)
def hit(t,g=.8):u=tt(1.4);add(x,np.tanh(3*np.sin(2*np.pi*np.cumsum(38+100*np.exp(-u*12))/SR))*np.exp(-u*3)*g,t)
def pop(t,f=700,g=.14):u=tt(.09);add(x,np.sin(2*np.pi*np.cumsum(f+900*u*8)/SR)*np.exp(-u*38)*g,t)
def ding(t,g=.12):u=tt(1.2);add(x,(np.sin(2*np.pi*1568*u)+.6*np.sin(2*np.pi*2093*u))*np.exp(-u*4)*g,t)
crk=lambda l,g=.018:np.sin(2*np.pi*4300*tt(l))*(np.sin(2*np.pi*26*tt(l))>0)*(np.sin(2*np.pi*1.3*tt(l))>.1)*g
add(x,lp(r.normal(size=int(S_['lunch1']*SR)),500)*.02,0)
add(x,crk(T['a6']-T['a4']-D['a4']),T['a4']+D['a4'])
hit(T['a6']+D['a6']+.05,.55);u=tt(.25);add(x,hp(r.normal(size=len(u)),900)*np.sin(np.pi*u/.25)*.16,S_['test'])
hit(S_['grade'],.35);ding(S_['grade']+.2)
L=S_['hall']-S_['lunch1'];u=tt(L);add(x,lp(r.normal(size=len(u)),900)*(1+.5*np.sin(u*17)*np.sin(u*5.1))*.05,S_['lunch1'])
for q in range(3):pop(S_['lunch3']+.1+q*.09,500+q*150,.07)
for q in range(8):u=tt(.08);add(x,lp(r.normal(size=len(u)),700)*np.exp(-u*45)*.35,S_['hall']+.1+q*.39)
u=tt(1.3);add(x,(np.sin(2*np.pi*3150*u)+.7*np.sin(2*np.pi*4720*u)+.4*np.sin(2*np.pi*6300*u))*np.exp(-u*5)*.10,S_['fence1']+.02);hit(S_['fence1'],.4)
L=S_['mom1']-S_['fence2'];u=tt(L+.2);add(x,hp(lp(r.normal(size=len(u)),2600),350)*(.8+.3*np.sin(u*31))*np.minimum(1,u*8)*np.minimum(1,(L+.2-u)*6)*.34,S_['fence2'])
u=tt(.12);add(x,np.sin(2*np.pi*np.cumsum(900+2600*u*6)/SR)*np.sin(np.pi*u/.12)*.2,S_['mom1']+1.95)
add(x,crk(T['c4']-T['c3']-D['c3']),T['c3']+D['c3'])
for q in range(5):u=tt(.06);add(x,lp(r.normal(size=len(u)),1500)*np.exp(-u*60)*.22,S_['rice']+.4+q*.33)
u=tt(1.3);add(x,hp(np.sign(np.sin(2*np.pi*np.cumsum(150+90*u+25*np.sin(40*u))/SR)),300)*np.sin(np.pi*u/1.3)*.035,S_['door']+.5)
L=d['dur']-S_['door'];u=tt(L);w=lp(r.normal(size=len(u)),260)*(1+.4*np.sin(u*.9));add(x,w*.09,S_['door']);add(x,crk(L,.010),S_['door'])
for k in('raf1','raf2'):hit(S_[k],.45)
t=T['e6']+D['e6'];hit(t+.04,1.0);u=tt(.85);add(x,np.sin(2*np.pi*2900*u)*.022*np.minimum(1,u*5),t+.1)
for q,f in((1.08,520),(1.36,470)):u=tt(.16);a=np.sign(np.sin(2*np.pi*np.cumsum(f-900*u)/SR))+r.normal(size=len(u))*.8;add(x,lp(hp(a,300),2200)*np.sin(np.pi*u/.16)*.30,S_['raf4']+q)
for q in range(12):u=tt(.03);add(x,lp(r.normal(size=len(u)),900)*np.exp(-u*90)*.16,S_['raf4']+1.7+q*.143)
hit(T['e8']-.05,.35);hit(T['e9']+D['e9']+.05,.9)
e=lp(np.abs(v),12);dk=np.minimum(1,e/.05);y=(v*1.15+x*(1-.35*dk)+m*.62*(1-.55*dk))[:N];y=np.tanh(y*1.25);y[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR));sf.write('mix.wav',np.stack([y,y],1)*.95,SR)
