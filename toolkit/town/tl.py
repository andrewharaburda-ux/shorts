import json
D=json.load(open('vo.json')); T={}; t=.15; sh=[]
def say(k,gap=.12):
    global t; T[k]=t; t+=D[k][1]+gap
def shot(n): sh.append([n,t])
st=[]
def stamp(d=.62): 
    global t; st.append(t); t+=d
sh.append(['hook',0]); say('n1',.25)
shot('dad'); say('n2',.05); say('d1',.08); stamp(); shot('dad2'); say('n3',.75)
shot('water'); say('n4',.05); say('w1',.08); stamp(); shot('water2'); t+=.35; say('n5',.75)
shot('teach'); say('n6',.05); say('t1',.08); stamp(); shot('teach2'); t+=.25; say('n7',.7)
shot('uncle'); say('n8',.05); say('u1',.08); stamp(); shot('uncle2'); t+=.75; say('n9',.75)
shot('mayor'); say('n17',.05); say('y1',.08); stamp(); shot('mayor2'); t+=1.1; say('n18',.8)
shot('gym'); say('n10',.05); say('g1',.08); stamp(); shot('gym2'); t+=.9; say('n11',.75)
shot('me'); say('n12',.05); say('m1',.10); stamp(.8); shot('me2'); say('n13',.55); say('n14',.35)
shot('dry'); say('n15',.6)
shot('walk'); say('n16',.25)
shot('count')
for k in ('c5','c4','c3','c2','c1'): T[k]=t; t+=.92
shot('mid'); t+=.75; say('m2',.12); stamp(1.15); shot('mid2'); say('m3',.35)
shot('table'); t+=.25; say('m4',.3); shot('end'); say('d2',.45)
json.dump(dict(T=T,shots=sh,stamps=st,D={k:v[1] for k,v in D.items()},txt={k:v[0] for k,v in D.items()},dur=t),open('tl.json','w')); print(t,sh)
