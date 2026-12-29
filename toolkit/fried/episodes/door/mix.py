import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(23);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(116,[(43,[62,67,71]),(48,[64,67,72]),(45,[64,69,72]),(41,[65,69,72])],[74,None,76,79,None,76,None,74,72,None,74,None,76,None,79,None],
 [(S['notcool']-.02,S['ninety']-.02),(S['arm']-.02,S['line']-.02),(S['donot']-.02,S['doorman']-.02),(S['inside']-.02,S['arrives']-.02),(S['auto']-.02,S['hired']-.02),(T['c6']+D['c6']+.2,99)],S['doorman'])
dry={'notcool','arm','donot','inside','store','auto','always'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
q.amb(0,end,900,.012)
def slide(t,l=.5):u=q.tt(l);q.add(q.x,q.lp(q.nz(l),1200)*np.sin(np.pi*u/l)**2*.12,t)
slide(S['door']+.05)
for k in range(10):q.clop(S['jog']+.1+k*.32,.08)
for k in range(8):q.clop(S['mile']+.1+k*.42,.07)
q.hit(T['a4']+D['a4']+.06,.7)
q.tone(S['ten']+.1,880,.06,.05);q.tone(S['ten']+.6,880,.06,.05)
# band: drums
for k in range(16):q.knock(S['band']+.05+k*.13,.5 if k%4==0 else .3)
for k in range(5):q.knock(S['couch']+.2+k*.4,.35)
q.hit(T['b3']+D['b3']+.06,.8)
q.knock(S['hat']+.55,.7)
q.hit(T['b6']+D['b6']+.06,.6)
for k in range(7):q.bell(S['years']+(S['wedding']-S['years'])*k/7,660+k*40,.05)
q.hit(T['b8']+D['b8']+.06,.8)
q.bell(S['plaque']+.2,1320,.08)
for k in range(14):u=q.tt(.03);q.add(q.x,q.hp(q.nz(.03),1500)*np.exp(-u*100)*.16,S['best']+.3+k*.09)
q.hit(T['b11']+D['b11']+.08,.7)
slide(S['slides']+.05,.6);q.knock(S['slides']+.6,.6)
q.hit(T['c4']+D['c4']+.06,.9)
slide(S['auto']+.1,.6);q.tone(S['auto']+.05,1320,.08,.06)
q.hit(T['c5']+D['c5']+.06,.95)
q.hit(T['c6']+D['c6']+.1,.95)
q.out()
