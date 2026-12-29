import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(7);T,D,S=q.T,q.D,q.S
q.music(120,[(40,[64,67,71]),(36,[64,67,72]),(43,[62,67,71]),(38,[62,66,69])],[76,None,79,76,None,74,None,71,None,74,None,76,None,79,None,78],[(S['know']-.02,S['act']-.02),(T['y1']-.3,S['forty']-.02),(S['horse']+.95,S['lift']-.02),(S['gary']+.6,S['knock']),(T['g1']-.1,S['lease']-.02),(S['how'],S['walk']-.02),(T['w1']-.1,S['gwave']+.1),(T['y3']-.1,99)],S['walk'])
dry={'wave1','know','driver','straight','land1','room','land2','how','garyq','end','twice'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
q.amb(0,S['rich'],700,.03);q.amb(S['walk'],q.d['dur'],700,.03)
q.hit(T['a2']+D['a2']+.08,.6);q.hit(T['a3b']+D['a3b']+.03,.6)
u=q.tt(.55);q.add(q.x,q.hp(np.sign(np.sin(2*np.pi*np.cumsum(980-250*u)/48000))*.05+q.nz(.55)*.05,700)*np.minimum(1,(.55-u)/.2),S['taxi']+.15);q.honk(S['taxi']+.75,.14);q.honk(S['taxi']+.95,.3)
q.engine(S['taxi'],S['rich'],.045)
q.knock(S['sold']+.17,1.0);q.knock(S['sold']+.32,.5)
for k in range(9):u=q.tt(.03);q.add(q.x,q.hp(q.nz(.03),1500)*np.exp(-u*100)*.16,T['u1']+D['u1']-.35+k*.085+.02*(k%3))
q.hit(S['horse']+.03,.8);q.hit(T['a9']+D['a9']+.08,.6);q.bell(S['lift']+.06,1318,.12)
for t in(S['lift']+.35,S['lift']+.8,S['gary']+.1):q.clop(t)
for k in range(3):q.knock(S['knock']+.55+k*.17,.75)
q.hit(T['g1']+D['g1']+.1,.5);q.hit(T['y2']+D['y2']+.1,.75);q.hit(T['g2']+D['g2']+.1,.5)
q.knock(S['lease']+.76,1.1);q.bell(S['rent']+.1,1568);q.bell(S['rent']+.22,2093);q.hit(T['b6']+D['b6']+.06,.6)
for k in range(8):q.clop(S['walk']+.05+k*.21,.2-.03*(k%2))
q.hit(T['c3']+D['c3']+.05,.5);q.hit(T['w1']+D['w1']+.1,.8);q.bell(S['gwave']+.35,1046,.08);q.bell(S['gwave']+.5,1318,.08);q.hit(T['y3']+D['y3']+.08,.95)
q.out()
