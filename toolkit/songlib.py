"""Original synth track generator (no samples): 117 BPM, F# minor, quiet build then a drop."""
import numpy as np
SR=44100
TR=0
def note(n): return 440.0*2**((n+TR-69)/12)
def env(n,a,d,s,r,sl):
    e=np.full(n,float(s)); ai,di,ri=int(a*SR),int(d*SR),int(r*SR)
    if ai: e[:ai]=np.linspace(0,1,ai)
    if di: e[ai:ai+di]=np.linspace(1,s,len(e[ai:ai+di]))
    if ri and ri<n: e[-ri:]*=np.linspace(1,0,ri)
    return e
def saw(f,ts,det=(0,)):
    out=np.zeros_like(ts)
    for d in det:
        ph=(ts*f*(1+d))%1.0; out+=2*ph-1
    return out/len(det)
def lp(x,k):
    if k<=1: return x
    return np.convolve(x,np.ones(k)/k,mode="same")
def song(dur,drop_t=None,bpm=117,seed=1,end_t=None,tr=0):
    global TR; TR=tr
    rng=np.random.default_rng(seed)
    N=int(dur*SR); mix=np.zeros(N); side=np.ones(N)
    B=60/bpm; bar=4*B
    if drop_t is None: drop_t=6*bar
    # snap drop to the bar grid
    drop_t=round(drop_t/bar)*bar
    end_t=end_t or dur
    prog=[(54,[66,69,73]),(50,[66,69,74]),(57,[69,73,76]),(52,[68,71,76])]  # F#m D A E
    def add(sig,t0,v=1.0):
        i=int(t0*SR); n=min(len(sig),N-i)
        if i<0 or n<=0: return
        mix[i:i+n]+=sig[:n]*v
    nb=int(dur/bar)+2
    # pads
    for b in range(nb):
        t0=b*bar; root,ch=prog[b%4]; n=int(bar*SR); ts=np.arange(n)/SR
        s=sum(saw(note(m),ts,(-0.004,0,0.004)) for m in ch)/3
        s=lp(s,20 if t0<drop_t else 10)*env(n,0.4,0.1,1,0.4,1)
        add(s,t0,0.10 if t0<drop_t else 0.08)
    # arp (pluck) whole song, brighter after drop
    pat=[0,1,2,1,2,0,1,2]
    for b in range(nb):
        root,ch=prog[b%4]
        for k in range(8):
            t0=b*bar+k*B/2; m=ch[pat[k]]+12
            n=int(0.28*SR); ts=np.arange(n)/SR
            s=(np.sin(2*np.pi*note(m)*ts)+0.3*np.sin(2*np.pi*note(m)*2*ts))*np.exp(-ts*12)
            add(s,t0,0.10 if t0<drop_t else 0.07)
    # hats from 2 bars before the drop
    for i in range(int(dur/(B/2))):
        t0=i*B/2
        if t0<drop_t-2*bar: continue
        n=int(0.05*SR); s=rng.normal(0,1,n); s=s-lp(s,3)
        add(s*np.exp(-np.arange(n)/SR*90),t0+(B/2 if False else 0),0.05 if i%2 else 0.03)
    # riser into the drop
    n=int(2*bar*SR); ts=np.arange(n)/SR
    r=lp(rng.normal(0,1,n),3)*(ts/ts[-1])**2*0.10
    r+=np.sin(2*np.pi*np.cumsum(200+1800*(ts/ts[-1])**2)/SR)*(ts/ts[-1])**3*0.04
    add(r,drop_t-2*bar)
    # drop: kick, bass, lead
    t=drop_t
    while t<end_t-0.01:
        n=int(0.4*SR); ts=np.arange(n)/SR
        k=np.sin(2*np.pi*np.cumsum(48+110*np.exp(-ts*28))/SR)*np.exp(-ts*7)
        add(k,t,0.55)
        i=int(t*SR); w=int(0.18*B*SR*2)
        side[i:i+w]=np.minimum(side[i:i+w],np.linspace(0.25,1,len(side[i:i+w])))
        t+=B
    bassmix=np.zeros(N)
    for b in range(nb):
        t0=b*bar
        if t0<drop_t: continue
        root,_=prog[b%4]
        for k in range(8):
            tt=t0+k*B/2; n=int(B/2*SR*0.95); ts=np.arange(n)/SR
            f=note(root-12 if k%2==0 else root)
            s=lp(saw(f,ts,(-0.003,0.003)),6)*env(n,0.005,0.05,0.8,0.03,1)
            i=int(tt*SR); m=min(n,N-i)
            if m>0: bassmix[i:i+m]+=s[:m]*0.22
    mel=[73,76,78,76,73,71,69,71, 74,73,71,69,71,73,76,73, 76,78,81,78,76,73,71,73, 71,73,76,73,71,69,68,69]
    for b in range(nb):
        t0=b*bar
        if t0<drop_t: continue
        for k in range(8):
            tt=t0+k*B/2; m=mel[((b-int(drop_t/bar))%4)*8+k]
            n=int(B/2*SR); ts=np.arange(n)/SR
            s=lp(saw(note(m),ts,(-0.006,0,0.006)),4)*env(n,0.01,0.12,0.5,0.05,1)
            add(s,tt,0.07)
    mix=mix*np.where(np.arange(N)/SR>=drop_t,side,1)+bassmix*side
    # end: cut the beat, final chord + impact
    if end_t<dur:
        i=int(end_t*SR); mix[i:]*=np.linspace(1,0,N-i)**3
        n=N-i; ts=np.arange(n)/SR
        ch=sum(saw(note(m),ts,(-0.004,0.004)) for m in (54,61,66,69,73))/5
        mix[i:]+=lp(ch,12)*np.exp(-ts*0.9)*0.16
        mix[i:]+=np.sin(2*np.pi*np.cumsum(40+70*np.exp(-ts*6))/SR)*np.exp(-ts*2.5)*0.5
    return mix
