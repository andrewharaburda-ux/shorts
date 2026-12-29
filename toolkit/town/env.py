import json,numpy as np,soundfile as sf
D=json.load(open('vo.json')); E={}
for k in D:
    a,sr=sf.read(k+'.wav'); n=sr//30; e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]); e=e/np.percentile(e,95); E[k]=[round(float(min(1,x))**.8,2) for x in e]
json.dump(E,open('env.json','w'))
