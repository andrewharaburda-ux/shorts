import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
class Mix:
    def __init__(s,seed=5):
        s.d=json.load(open('tl.json'));s.T,s.D=s.d['T'],s.d['D'];s.S=dict(s.d['shots']);s.SR=48000;s.N=int(s.d['dur']*48000);s.r=np.random.default_rng(seed);s.v=np.zeros(s.N+48000*3);s.x=s.v.copy();s.m=s.v.copy()
        n=48000;IR=s.r.normal(size=n)*np.exp(-np.arange(n)/48000*7);s.IR=IR/np.sqrt((IR**2).sum())
        for k,t in s.T.items():
            a,_=sf.read(k+'.wav');a=np.interp(np.arange(len(a)*2)/2,np.arange(len(a)),a);a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.17
            a=a+.22*s.lp(a,220) if s.d['who'][k]=='n' else a+.08*fftconvolve(a,s.IR)[:len(a)]
            s.add(s.v,np.tanh(a*1.5),t)
    def tt(s,l):return np.arange(int(l*48000))/48000
    def add(s,z,q,t):
        i=int(max(0,t)*48000);n=min(len(q),len(z)-i)
        if n>0:z[i:i+n]+=q[:n]
    def lp(s,a,f):return sosfilt(butter(2,f,'low',fs=48000,output='sos'),a)
    def hp(s,a,f):return sosfilt(butter(2,f,'high',fs=48000,output='sos'),a)
    def nz(s,l):return s.r.normal(size=len(s.tt(l)))
    def whoosh(s,t,g=.2):u=s.tt(.26);s.add(s.x,s.hp(s.lp(s.nz(.26),3500),400)*np.sin(np.pi*u/.26)**2*g,t-.13)
    def hit(s,t,g=.8):u=s.tt(1.4);s.add(s.x,np.tanh(3*np.sin(2*np.pi*np.cumsum(38+100*np.exp(-u*12))/48000))*np.exp(-u*3)*g,t)
    def tone(s,t,f,l=.12,g=.1):u=s.tt(l);s.add(s.x,np.sin(2*np.pi*f*u)*np.minimum(1,(l-u)/.02)*g,t)
    def bell(s,t,f,g=.1):u=s.tt(1.1);s.add(s.x,(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u))*np.exp(-u*4)*g,t)
    def knock(s,t,g=.5):u=s.tt(.12);s.add(s.x,(np.sin(2*np.pi*170*u)+.6*s.lp(s.nz(.12),900))*np.exp(-u*45)*g,t)
    def clop(s,t,g=.22):u=s.tt(.08);s.add(s.x,(np.sin(2*np.pi*820*u)+.5*np.sin(2*np.pi*1250*u))*np.exp(-u*70)*g,t)
    def honk(s,t,l=.3,g=.09):u=s.tt(l);s.add(s.x,s.lp(np.sign(np.sin(2*np.pi*392*u))+np.sign(np.sin(2*np.pi*494*u)),2500)*np.minimum(1,np.minimum(u/.01,(l-u)/.03))*g,t)
    def engine(s,a,b,g=.05):
        u=s.tt(b-a);s.add(s.x,s.lp(sum(np.sin(2*np.pi*58*k*u+np.sin(u*9)*.6)/k for k in(1,2,3,4,5)),420)*g*np.minimum(1,np.minimum(u/.1,(u[-1]-u)/.1+.001))+s.lp(s.nz(b-a),350)*g*1.2,a)
    def amb(s,a,b,f=500,g=.02):s.add(s.x,s.lp(s.nz(b-a),f)*g,a)
    def music(s,bpm,ch,mel,mute,lead_from,style=0):
        B=60/bpm;SR=48000;hz=lambda q:440*2**((q-69)/12);tt,lp,hp=s.tt,s.lp,s.hp
        saw=lambda f,u,h=14:sum(np.sin(2*np.pi*f*k*u)/k for k in range(1,h) if f*k<12000)
        def bass(q,l):u=tt(l);return lp(saw(hz(q),u)+.5*saw(hz(q)*1.006,u),620)*np.exp(-u*5)*.30
        def pad(c,l):u=tt(l);e=np.minimum(1,u/.12)*np.minimum(1,(l-u)/.12);return lp(sum(saw(hz(q)*k,u,9) for q in c for k in(.996,1.004)),1500)*e*.020
        def pl(q,l=.5):u=tt(l);f=hz(q);w=np.sign(np.sin(2*np.pi*f*u))+.6*np.sin(4*np.pi*f*u) if style==0 else 1.6*np.sin(2*np.pi*f*u+2.2*np.exp(-u*9)*np.sin(4*np.pi*f*u));return lp(w,3400)*np.exp(-u*(8 if style==0 else 5))*.05
        def kick():u=tt(.3);return np.tanh(2*np.sin(2*np.pi*np.cumsum(48+140*np.exp(-u*38))/SR))*np.exp(-u*11)*.62
        def snare():u=tt(.26);g=np.where(u<.19,1,np.exp(-(u-.19)*90));return (hp(s.nz(.26),900)*.24+np.sin(2*np.pi*190*u)*np.exp(-u*18)*.3)*g*(.45+.55*np.exp(-u*14))
        def hat():u=tt(.05);return hp(s.nz(.05),7000)*np.exp(-u*85)*.045
        i=0;tr=[0,0,-2,-2]
        while i*B/4<s.d['dur']:
            t=i*B/4;q=i%16;b,c=ch[(i//16)%4];big=t>=lead_from
            if not any(a<=t<e for a,e in mute):
                if (q%4==0 if style==0 else q in(0,6,8,14)):s.add(s.m,kick()*(1 if style==0 else .85),t)
                if q in(4,12):s.add(s.m,snare(),t)
                if q%2==0:s.add(s.m,hat(),t);s.add(s.m,bass(b+(12 if q%4==2 else 0),B*.48),t)
                if q==0:s.add(s.m,pad(c,B*4),t)
                if (i//64)%2 or big:
                    z=mel[q]
                    if z:s.add(s.m,pl(z+tr[(i//16)%4]),t);s.add(s.m,pl(z+tr[(i//16)%4])*.35,t+B*.75)
                elif q%2:s.add(s.m,pl(c[(i//2)%3]+12,.3)*.5,t)
            i+=1
    def out(s,mg=.60):
        N=s.N;e=s.lp(np.abs(s.v),12);dk=np.minimum(1,e/.05);y=(s.v*1.15+s.x*(1-.35*dk)+s.m*mg*(1-.58*dk))[:N];y=np.tanh(y*1.2);y[-int(.12*48000):]*=np.linspace(1,0,int(.12*48000));sf.write('mix.wav',np.stack([y,y],1)*.95,48000)
