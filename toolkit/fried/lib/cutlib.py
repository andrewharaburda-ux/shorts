"""Cuts one long voice take per character into single lines and writes <id>.wav + tl.json (timing the scenes read)."""
import os,json,re,difflib,glob,numpy as np,soundfile as sf
import scipy.signal as ss
PD=os.path.join(os.getcwd(),'takes','');W=json.load(open(PD+'words.json')) if os.path.exists(PD+'words.json') else {}
def f0(a,sr):
    n=int(.04*sr);h=int(.01*sr);o=[]
    for i in range(0,len(a)-n,h):
        x=a[i:i+n]-a[i:i+n].mean()
        if np.sqrt((x**2).mean())<.02:continue
        r=np.correlate(x,x,'full')[n-1:];lo,hi=int(sr/350),int(sr/65);k=lo+r[lo:hi].argmax()
        if r[k]>.5*r[0]:o.append(12*np.log2(sr/k/100))
    o=np.array(o);return round(100*2**(np.median(o)/12)),round(float(np.percentile(o,90)-np.percentile(o,10)),1)
_R=None
def tr(a,sr):
    """Transcribe with Whisper small.en (see setup.sh). Returns None if the model isn't installed, so lines are then NOT checked."""
    global _R
    if _R is None:
        d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'whisper');p=lambda s:(glob.glob(d+'/**/*'+s,recursive=True) or [None])[0]
        if not p('encoder.int8.onnx'):print('WARNING: no whisper model, lines are not being checked');_R=False
        else:
            import sherpa_onnx as so
            _R=so.OfflineRecognizer.from_whisper(encoder=p('encoder.int8.onnx'),decoder=p('decoder.int8.onnx'),tokens=p('tokens.txt'),num_threads=2)
    if not _R:return None
    q=_R.create_stream();q.accept_waveform(sr,np.concatenate([a,np.zeros(sr//2)]).astype(np.float32));_R.decode_stream(q);return q.result.text.strip()
nr=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('raphael','rafael').replace('forty','40').replace('ninety four','94').replace('ten ','10 ').replace('register four','register 4'))
def spoken(take):
    o=[];b=0
    for w in W[take]:
        if w.get('type')!='word':continue
        if '[' in w['text']:b=1
        if not b:o.append(w)
        if ']' in w['text']:b=0
    return o
def takes(prefix):return sorted(k for k in W if k.startswith(prefix))
def cut(take,lines):
    a,sr=sf.read(PD+take+'.wav',dtype='float32');ws=spoken(take);env=np.convolve(np.abs(a),np.ones(720)/720,'same');i=0;b=[]
    for id_,x in lines:n=len(x.split());b.append((id_,x,ws[i]['start'],ws[i+n-1]['end']));i+=n
    assert i==len(ws),(take,i,len(ws))
    cp=[0]
    for p,q in zip(b,b[1:]):
        lo,hi=int(max(p[2]+.15,p[3]-.18)*sr),int((q[2]+.06)*sr);cp.append((lo+int(env[lo:hi].argmin()))/sr)
    cp.append(len(a)/sr);out={}
    for j,(id_,x,s,e) in enumerate(b):
        q=a[int(cp[j]*sr):int(cp[j+1]*sr)].copy();ev=np.convolve(np.abs(q),np.ones(240)/240,'same');z=np.nonzero(ev>.007)[0];q=q[max(0,z[0]-300):z[-1]+900];q[:100]*=np.linspace(0,1,100);k=min(500,len(q)//3);q[-k:]*=np.linspace(1,0,k)
        h=tr(q,sr);m=1.0 if h is None else difflib.SequenceMatcher(None,nr(x).split(),nr(h).split()).ratio()
        try:r=f0(q,sr)[1]
        except Exception:r=0
        out[id_]=(q,m,r,h)
    return out
def build(L,TK,UP,casefix=lambda x:x):
    C={}
    for w,ts in TK.items():
        ln=[(l[0],l[2]) for l in L if l[1]==w]
        for t_ in ts:
            for k,v in cut(t_,ln).items():
                if k not in C or v[1]*10+min(v[2],16)*.12>C[k][1]*10+min(C[k][2],16)*.12:C[k]=v+(t_,)
    T={};D={};E={};sh=[];t=.12
    for id_,w,x,g,shot in L:
        q,m,r,h,tk=C[id_]
        if UP[w]!=1:q=ss.resample_poly(q,100,int(round(UP[w]*100))).astype(np.float32)
        sf.write(id_+'.wav',q,24000);d=len(q)/24000;print(id_,tk,round(d,2),round(m,2),r,'|',h,flush=True)
        if shot:sh.append([shot,0 if not sh else round(t-.06,3)])
        T[id_]=round(t,3);D[id_]=round(d,3);en=np.array([np.sqrt((q[i:i+800]**2).mean()) for i in range(0,len(q),800)]);en/=np.percentile(en,94);E[id_]=[round(float(min(1,v)),2) for v in en];t+=d+g
    json.dump(dict(T=T,D=D,E=E,who={q[0]:q[1] for q in L},txt={q[0]:q[2].replace('fucking','f*cking').replace('fuck ','f*ck ') for q in L},shots=sh,dur=round(t,2)),open('tl.json','w'));print('DUR',round(t,2),flush=True)
