import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(17);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(112,[(45,[64,69,72]),(41,[65,69,72]),(48,[64,67,72]),(43,[62,67,71])],[76,None,79,None,76,74,None,72,None,74,76,None,79,None,77,None],
 [(S['while']-.02,S['answer']-.02),(S['six']-.02,S['writes']-.02),(S['nooffice']-.02,S['sit']-.02),(S['boss']-.02,S['who2']-.02),(S['rings']-.02,S['him']-.02),(T['d6']+D['d6']+.2,99)],S['suit'])
dry={'while','six','nooffice','boss','rings'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
# suburb birds / office hum
q.amb(0,S['offer'],1800,.012);q.amb(S['suit'],end,300,.02)
def ring(t,n=2):
    for k in range(n):
        for j in range(10):q.tone(t+k*1.0+j*.045,[1320,1660][j%2],.04,.05)
def buzz(t,l=.8):u=q.tt(l);q.add(q.x,np.sign(np.sin(2*np.pi*120*u))*q.lp(np.ones(len(u)),400)*.03*(np.sin(2*np.pi*u/.4)>0),t)
ring(S['ring']+.1,2);buzz(S['while']+.05,.9);ring(S['while']+.1,1)
q.clop(S['answer']+.45,.3)
q.hit(T['a6']+D['a6']+.06,.7)
q.hit(T['a8']+D['a8']+.06,.6)
q.bell(S['top']+.1,880,.08);q.bell(S['top']+.5,1320,.06)
q.hit(T['y4']+D['y4']+.08,.9)
for k in range(12):q.clop(S['writes']+.1+k*.09+.02*(k%3),.12)
for k in range(5):q.bell(S['stock']+.2+k*.16,660*2**(k/4),.06)
q.whoosh(S['wayup']+.3,.35);q.hit(S['wayup']+.9,.6)
for k in range(20):u=q.tt(.03);q.add(q.x,q.hp(q.nz(.03),1500)*np.exp(-u*100)*.18,S['genius']+.4+k*.08+.03*(k%3))
q.hit(T['b10']+D['b10']+.06,.8)
q.knock(S['walkin']+.15,.7);q.knock(S['walkin']+.3,.6)
q.hit(T['d2']+D['d2']+.06,.9)
buzz(S['rings']+.05,.9);ring(S['rings']+.1,1)
q.hit(T['d5']+D['d5']+.06,.8)
q.hit(T['d6']+D['d6']+.1,.95)
q.out()
