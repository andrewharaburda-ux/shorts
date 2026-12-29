import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(11);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(112,[(45,[64,69,72]),(41,[65,69,72]),(43,[62,67,71]),(40,[64,68,71])],[76,None,72,None,74,76,None,79,None,77,None,76,74,None,72,None],
 [(S['nomeal']-.02,S['standing']-.02),(S['same']-.02,S['tip']-.02),(S['twenty']-.02,S['nowork']+.9),(S['month']-.02,S['month']+.8),(S['nomeal2']-.02,S['stand2']-.02),(T['m3']+D['m3']+.2,99)],S['inkitchen'])
dry={'nomeal','same','twenty','nomeal2','month'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
# restaurant murmur and kitchen hum
for a,b in[(0,S['chef']),(S['serve'],end)]:q.amb(a,b,600,.035)
q.amb(S['chef'],S['serve'],1800,.02)
def clink(t,g=.06):q.bell(t,2637,g);q.bell(t+.05,3520,g*.6)
for k in range(5):clink(.4+k*1.9+.3*(k%2),.035)
clink(S['fork']+.45,.09)
q.hit(T['a2']+D['a2']+.06,.6);q.hit(T['a6']+D['a6']+.05,.45)
for k in range(5):q.clop(S['every']+.15+k*.3,.18)
q.hit(T['a9b']+D['a9b']+.05,.45);q.hit(T['y2']+D['y2']+.08,.8)
u=q.tt(.25);q.add(q.x,q.hp(q.nz(.25),2500)*np.exp(-u*14)*.12,S['tip']+.55)
q.hit(T['b2']+D['b2']+.06,.9);q.hit(T['b2b']+D['b2b']+.06,.5)
q.bell(S['chef']+.05,2093,.16);q.bell(S['chef']+.12,2093,.12)
q.hit(T['c1']+D['c1']+.05,.6)
# sizzle then fire roar
q.add(q.x,q.hp(q.nz(S['fire']-S['cook']),3000)*.03,S['cook'])
l=S['taste']-S['fire'];u=q.tt(l);q.add(q.x,q.lp(q.nz(l),900)*np.minimum(1,u/.15)*np.minimum(1,(l-u)/.3)*.16,S['fire'])
for k in range(14):u=q.tt(.03);q.add(q.x,q.hp(q.nz(.03),1800)*np.exp(-u*90)*.2,S['fire']+.08+k*.17+.05*(k%3))
q.hit(T['b5']+D['b5']+.05,.7)
q.hit(T['m2']+D['m2']+.08,.6)
for k,f in enumerate([1046,1318,1568,2093]):q.bell(S['month']+.1+k*.12,f,.11)
q.hit(T['b8']+D['b8']+.06,.5)
for k in range(6):clink(S['eating']+.25+k*.3,.04)
q.hit(T['d2b']+D['d2b']+.06,.6)
q.hit(T['w2']+D['w2']+.08,.7);q.hit(T['d4']+D['d4']+.08,.6)
q.hit(T['m3']+D['m3']+.1,.95)
q.out()
