import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(31);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(108,[(48,[64,67,72]),(45,[64,69,72]),(41,[65,69,72]),(43,[62,67,71])],[72,None,76,None,79,77,None,76,74,None,72,None,74,None,76,None],
 [(S['donot']-.02,S['sit']-.02),(S['notbrian']-.02,S['stand']-.02),(S['bad']-.02,S['fillings']-.02),(S['lobby']-.02,S['again']-.02),(T['c2']+D['c2']+.2,99)],S['sit'])
dry={'donot','notbrian','notbad','lobby','open'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
q.amb(0,end,600,.012)
q.bell(S['elev']+.05,1318,.07)
def slide(t,l=.6):u=q.tt(l);q.add(q.x,q.lp(q.nz(l),900)*np.sin(np.pi*u/l)**2*.1,t)
slide(S['close']+.05);q.knock(S['close']+.8,.5)
q.hit(T['a3']+D['a3']+.06,.8)
q.hit(T['a4']+D['a4']+.06,.7)
q.hit(T['a7']+D['a7']+.06,.7)
def drill(t,l):u=q.tt(l);q.add(q.x,np.sin(2*np.pi*1900*u+3*np.sin(2*np.pi*40*u))*.05*np.minimum(1,np.minimum(u,l-u)*20),t)
drill(S['looking']+.1,.7);drill(S['fillings']+.05,1.2)
q.hit(T['b2']+D['b2']+.06,.8)
for k in range(3):q.bell(S['crown']+.1+k*.12,1568+k*200,.06)
q.tone(S['bill']+.1,1046,.06,.08);q.tone(S['bill']+.22,1318,.06,.08)
q.hit(T['b5']+D['b5']+.06,.85)
q.bell(S['realbrian']-.3,1318,.06)
slide(S['back']+.05,.9)
q.tone(S['lobby']+.25,880,.08,.06)
q.bell(S['open']+.05,1318,.08);slide(S['open']+.1,.8)
q.hit(T['c1']+D['c1']+.06,.95)
q.hit(T['c2']+D['c2']+.1,.95)
q.out()
