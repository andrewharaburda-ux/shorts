import sys;sys.path.insert(0,'../../lib')
from mixlib import *
q=Mix(9);T,D,S=q.T,q.D,q.S
q.music(108,[(41,[65,69,72]),(38,[62,65,69]),(46,[62,65,70]),(36,[60,64,67])],[77,None,None,76,None,74,72,None,69,None,72,None,74,None,72,None],[(T['a1']+D['a1'],S['fourth']-.02),(S['illegal'],S['letsgo']-.02),(S['nosuit']+.5,S['wedding']-.02),(T['m1']-.1,S['one']-.02),(T['y2']-.1,S['cry']),(T['d1']+D['d1'],S['moon']-.02),(S['truth']+.9,99)],S['moon'],1)
dry={'ask','illegal','sure1','nosuit','best','speech','either','sure2','never','what1','said','what2','sure3','gran'}
for s,b in q.d['shots']:
    if s not in dry:q.whoosh(b)
# muffled gibberish the character never makes out: a line of the same voice, reversed and lowpassed
def mumble(k,t,l,g=.55,sp=1.0):
    a,_=sf.read(k+'.wav');a=a[::-1];a=np.interp(np.arange(0,len(a),.5*sp),np.arange(len(a)),a);a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.17;a=q.lp(q.lp(a,430),620)[:int(l*48000)];n=min(2000,len(a)//3);a[:n]*=np.linspace(0,1,n);a[-n:]*=np.linspace(1,0,n);q.add(q.x,a*g*2.2,t)
mumble('k4',T['a1']+D['a1']+.1,.85);mumble('m1',T['d1']+D['d1']+.12,.95,.55,1.5)
u=None;L=S['fourth']-.0;w=q.tt(L-.2);q.add(q.x,q.lp(np.sign(np.sin(2*np.pi*118*w)),900)*.018*np.minimum(1,w/.3),.1)
for k in range(3):q.tone(S['three']+.02+k*.62,330-40*k,.1,.10)
q.hit(T['a4']+D['a4']+.05,.7);q.hit(T['y1']+D['y1']+.08,.8)
for k in range(12):u=q.tt(.16);q.add(q.x,q.hp(q.nz(.16),900)*np.sin(np.pi*u/.16)*.05,S['letsgo']+k*.14)
q.knock(S['close']+.05,1.1);q.bell(S['close']+.08,1760,.09);q.engine(S['car'],S['suit'],.06);q.honk(S['car']+.55,.12);q.honk(S['car']+.72,.25)
q.hit(T['b4']+D['b4']+.06,.8);q.bell(S['wedding']+.05,784,.14);q.bell(S['wedding']+.5,659,.14)
q.amb(S['wedding'],S['moon'],600,.015);q.hit(S['best'],.8);q.hit(T['c3']+D['c3']+.08,.5)
u=q.tt(.5);q.add(q.x,np.sin(2*np.pi*(2300+60*np.sin(u*20))*u)*np.minimum(1,np.minimum(u/.1,(.5-u)/.2))*.035,S['speech']-.3)
for k in range(5):
    u=q.tt(.34);f=520-60*k%3*20;q.add(q.x,q.lp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1-.35*u/.34))/48000)),1300)*np.sin(np.pi*u/.34)*.05,S['cry']+.05+k*.27)
q.hit(T['d2']+D['d2']+.05,.5);q.hit(T['y3']+D['y3']+.08,.8)
a,b=S['moon'],q.d['dur'];u=q.tt(b-a);q.add(q.x,q.lp(q.nz(b-a),900)*(.035+.03*np.sin(u*1.4)),a)
for t in np.arange(S['moon']+.3,S['truth'],1.3):
    w=q.tt(.4);q.add(q.x,q.hp(q.lp(q.nz(.4),2200),300)*np.sin(np.pi*w/.4)**2*.12,t)
for t,f in((S['moon']+.5,1500),(S['kayak']+.8,1350),(S['never']-.4,1450),(S['what2']+.85,1500)):
    for j in range(2):w=q.tt(.18);q.add(q.x,np.sin(2*np.pi*np.cumsum(f+500*np.sin(np.pi*w/.18))/48000)*np.sin(np.pi*w/.18)*.04,t+j*.24)
q.hit(T['d5']+D['d5']+.08,.8);q.hit(T['k2']+D['k2']+.08,.45);q.hit(T['k4']+D['k4']+.08,.85);q.hit(T['e2']+D['e2']+.08,.95)
q.out()
