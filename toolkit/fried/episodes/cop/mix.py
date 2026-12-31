import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(44);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(112,[(45,[64,69,72]),(41,[65,69,72]),(43,[62,67,71]),(40,[64,67,71])],[76,None,74,None,72,None,74,76,None,79,None,76,74,None,72,None],
 [(S['never']-.02,S['partnerq']-.02),(S['stare']-.02,S['getin']-.02),(S['notdave']-.02,S['keep']-.02),(S['dontknow']-.02,S['point']-.02),(S['cart']-.02,S['medal']-.02),(T['b8']-.3,99)],S['partner'])
dry={'never','stare','notdave','dontknow','cart'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
q.amb(0,end,600,.012)
q.knock(S['bump']+1.0,.6)
q.hit(T['a2']+D['a2']+.06,.8)
q.hit(T['c2']+D['c2']+.06,.75)
q.knock(S['car']+.95,.45)
def siren(a,l,g=.035):u=q.tt(l);f=750+250*np.sign(np.sin(2*np.pi*1.6*u));q.add(q.x,np.sin(2*np.pi*np.cumsum(f)/48000)*g*np.minimum(1,np.minimum(u,l-u)*6),a)
q.engine(S['front'],S['dave'],.03);q.engine(S['notdave'],S['correct'],.03)
siren(S['north'],S['dontknow']-S['north']);siren(S['point'],S['catch']-S['point']+.6,.045)
q.bell(S['dave']+.05,1568,.07)
q.hit(T['a8']+D['a8']+.06,.75)
q.hit(T['b3']+D['b3']+.06,.85)
q.hit(T['b5']+D['b5']+.06,.85)
for k in range(3):q.bell(S['medal']+.4+k*.12,1568+k*200,.06)
for k in range(10):q.clop(S['mayor']+.05+k*.11+np.random.rand()*.03,.12)
q.hit(T['b7']+D['b7']+.06,.7)
q.out()
