import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(29);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(112,[(45,[64,69,72]),(41,[65,69,72]),(48,[64,67,72]),(43,[62,67,71])],[76,None,74,72,None,72,None,74,76,None,79,None,76,None,74,None],
 [(S['cant']-.02,S['keep']-.02),(S['um']-.02,S['never']-.02),(S['toldtyler']-.02,S['two']-.02),(S['dont']-.02,S['lesson']-.02),(S['mom']-.02,S['end']-.02),(T['c5']+D['c5']+.2,99)],S['keep'])
dry={'cant','weird','um','toldtyler','dont','mom','momtyler'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
q.amb(0,end,700,.014)
q.honk(S['wave']+1.2,.25);q.engine(S['walking'],S['first'],.05)
for k in range(6):q.clop(S['you']+.1+k*.18,.08)
q.hit(T['a2']+D['a2']+.06,.8)
q.hit(T['a4']+D['a4']+.06,.6)
q.tone(S['hug']+.1,520,.06,.25)
q.hit(T['g2']+D['g2']+.06,.7)
q.hit(T['y2']+D['y2']+.08,.9)
q.hit(T['b4']+D['b4']+.06,.8)
q.bell(S['dinner']+.15,1046,.06)
q.bell(S['watch']+.3,1568,.08)
q.honk(S['ohio']+.4,.2)
for k in range(4):q.bell(S['card']+.1+k*.2,880+k*110,.05)
q.hit(T['c2']+D['c2']+.06,.7)
q.hit(T['c4']+D['c4']+.06,.95)
q.hit(T['c5']+D['c5']+.1,.95)
q.out()
