import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(13);T,D,S=q.T,q.D,q.S
end=q.d['dur']
q.music(118,[(48,[64,67,72]),(43,[62,67,71]),(45,[64,69,72]),(41,[65,69,72])],[79,None,76,None,74,76,None,72,None,74,None,76,79,None,81,None],
 [(S['six']-.02,S['asleep']-.02),(S['smile']-.02,S['frame']-.02),(S['vacation']-.02,S['believe']-.02),(S['either']-.02,S['pullup']-.02),(T['c5']+D['c5']+.2,99)],S['drive'])
dry={'six','smile','vacation','either'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
# road noise while driving
for a,b in[(S['wrong'],S['beach']),(S['drive'],S['pool']),(S['pullup'],end)]:q.engine(a,b,.04)
q.honk(S['wrong']+.9,.14);q.honk(S['wrong']+1.1,.25)
q.knock(S['click']+.35,.9);q.knock(S['click']+.42,.5)
u=q.tt(.4);q.add(q.x,q.hp(q.nz(.4),3000)*np.exp(-u*10)*.08,S['juice']+.75)
q.hit(T['a7']+D['a7']+.06,.8)
# beach: waves
l=S['photo']-S['beach'];u=q.tt(l);q.add(q.x,q.lp(q.nz(l),700)*(.5+.5*np.sin(2*np.pi*u/3.2))**2*.07,S['beach'])
for k in range(6):u=q.tt(.25);q.add(q.x,q.lp(q.nz(.25),1500)*np.exp(-u*8)*.1,S['swim']+.1+k*.35)
q.hit(T['g1']+D['g1']+.06,.5)
def snap(t):u=q.tt(.12);q.add(q.x,q.hp(q.nz(.12),2500)*np.exp(-u*40)*.25,t);q.knock(t+.04,.4)
snap(S['photo']+.5*(S['middle']-S['photo'])/1.0 if False else S['photo']+.55);snap(S['smile']+.35)
q.hit(T['b6']+D['b6']+.05,.7)
q.hit(T['d4']+D['d4']+.06,.6)
# pool: rev, crash, splash
u=q.tt(1.2);q.add(q.x,q.lp(np.sign(np.sin(2*np.pi*np.cumsum(60+90*u)/48000)),800)*.06,S['pool'])
q.hit(S['pool']+1.25,1.0)
l=2.0;u=q.tt(l);q.add(q.x,q.lp(q.nz(l),2500)*np.exp(-u*2.2)*.35,S['pool']+1.25)
for k in range(24):u=q.tt(.03);q.add(q.x,q.hp(q.nz(.03),1500)*np.exp(-u*100)*.18,S['claps']+.05+k*.09+.03*(k%3))
for k in range(10):u=q.tt(.03);q.add(q.x,q.hp(q.nz(.03),1500)*np.exp(-u*100)*.2,S['lifeguard']+.1+k*.11)
q.hit(T['b9b']+D['b9b']+.06,.6)
q.knock(S['home']+.2,.6)
q.hit(T['y3']+D['y3']+.08,.8);q.hit(T['c3c']+D['c3c']+.08,.7)
q.honk(S['pullup']+1.0,.14);q.honk(S['pullup']+1.2,.3)
q.knock(S['end']+.25,.8)
q.hit(T['c5']+D['c5']+.1,.95)
q.out()
