import sys,json,numpy as np,soundfile as sf
src=open('vo.py').read();exec(src[src.index('L=['):src.index("if __name__")])
sents=[x for i,w,x,g,sh in L if w=='n']
W=json.load(open('takes/words.json'))
for tk in ['dan3','dan4']:
    a,sr=sf.read(f'takes/{tk}.wav',dtype='float32')
    env=np.convolve(np.abs(a),np.ones(480)/480,'same')
    idx=np.nonzero(env>.01)[0];gap=int(.09*sr);G=[]
    for p,q in zip(idx,idx[1:]):
        if q-p>gap:G.append((p/sr,q/sr))
    t0,t1=idx[0]/sr,idx[-1]/sr
    L_=[len(s)+6 for s in sents];c=np.cumsum(L_)/sum(L_);exp=t0+(t1-t0)*c[:-1]
    n,m=len(exp),len(G);INF=1e9
    dp=np.full((n+1,m+1),INF);dp[0,:]=0;bk={}
    for i in range(1,n+1):
        for j in range(i,m+1):
            best=dp[i,j-1];arg=('skip',)
            gl=G[j-1][1]-G[j-1][0];mid=(G[j-1][0]+G[j-1][1])/2
            v=dp[i-1,j-1]+(mid-exp[i-1])**2*4-gl*6
            if v<best:best=v;arg=('take',)
            dp[i,j]=best;bk[i,j]=arg
    # backtrack
    i,j=n,m;ch=[]
    while i>0:
        if bk[i,j][0]=='take':ch.append(G[j-1]);i-=1;j-=1
        else:j-=1
    ch=ch[::-1]
    bounds=[t0]+[x for g in ch for x in g]+[t1]
    ws=[]
    for k,snt in enumerate(sents):
        s,e=bounds[2*k],bounds[2*k+1];wd=snt.split();d=(e-s)/len(wd)
        for q,w_ in enumerate(wd):ws.append({'text':w_,'type':'word','start':round(s+q*d,3),'end':round(s+(q+1)*d,3)})
        print(tk,f'{s:5.2f}-{e:5.2f}',snt[:40])
    W[tk]=ws
json.dump(W,open('takes/words.json','w'))
