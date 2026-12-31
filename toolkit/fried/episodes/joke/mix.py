import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(52);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(116,[(48,[64,67,72]),(43,[62,67,71]),(45,[64,69,72]),(41,[65,69,72])],[72,None,74,76,None,79,None,76,74,None,72,None,71,None,72,None],
 [(S['noend']-.02,S['knockjoke']-.02),(S['looking']-.02,S['linda']-.02),(S['hour']-.02,S['walkoff']+.9),(T['c6']-.3,99)],S['whatpart'])
dry={'noend','dontknow','me','silence','hour'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
q.amb(0,end,700,.012)
q.hit(T['a2']+D['a2']+.06,.8)
q.hit(T['a3']+D['a3']+.06,.75)
q.knock(T['y2']+.05,.5);q.knock(T['y2']+.3,.5)
q.hit(T['a5']+D['a5']+.06,.8)
for k in range(14):q.clop(S['office']+.05+k*.1+np.random.rand()*.04,.1)
q.tone(S['record']+.3,1760,.08,.05)
for k in range(6):q.tone(S['views']+.15+k*.18,880+k*110,.05,.05)
for k in range(10):q.clop(S['walkoff']+1.0+k*.12+np.random.rand()*.03,.12)
for k in range(3):q.bell(S['award']+.2+k*.12,1568+k*200,.06)
q.hit(T['c6']+D['c6']+.1,.9)
q.out()
