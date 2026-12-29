import sys;sys.path.insert(0,'../../lib')
from cutlib import *
L=[('a1','n',"You're so fucking geeked, you got off the elevator on the wrong floor.",0.71,'elev'),
('a2','n',"The doors close behind you.",0.66,'close'),
('a3','n',"It's a dentist.",0.71,'dentist'),
('r1','r',"Hi! Do you have an appointment?",0.66,'hi'),
('y1','y',"Yeah.",0.71,'yeah'),
('a4','n',"You do not.",0.71,'donot'),
('a5','n',"You sit in the waiting room.",0.66,'sit'),
('a6','n',"You read a magazine from 2009.",0.71,'mag'),
('r2','r',"Brian? We're ready for you.",0.66,'brian'),
('a7','n',"You are not Brian.",0.66,'notbrian'),
('a8','n',"You stand up anyway.",0.71,'stand'),
('a9','n',"You lie back in the chair.",0.66,'chair'),
('d1','d',"Open wide.",0.71,'wide'),
('b0','n',"He finds nothing.",0.66,'nothing'),
('b1','n',"He keeps looking.",0.71,'looking'),
('d2','d',"Oh. That's bad.",0.71,'bad'),
('b2','n',"It was not bad.",0.71,'notbad'),
('b3','n',"You get three fillings.",0.66,'fillings'),
('b4','n',"And a fucking crown.",0.71,'crown'),
('y2','y',"Thanks, doc.",0.71,'thanks'),
('b5','n',"The bill is nine hundred dollars.",0.66,'bill'),
('b6','n',"You pay it.",0.71,'pay'),
('b7','n',"Then a guy walks in.",0.66,'guy'),
('k1','k',"Hi, I'm Brian?",0.71,'realbrian'),
('b8','n',"You get back in the elevator.",0.66,'back'),
('b9','n',"You press lobby.",0.66,'lobby'),
('c0','n',"The doors open.",0.66,'open'),
('c1','n',"It's the dentist.",0.71,'again'),
('r3','r',"Welcome back, Brian!",0.71,'welcome'),
('c2','n',"You get your teeth cleaned every six months now.",1.00,'end')]
if __name__=='__main__':
    build(L,{'n':takes('dan'),'y':takes('xander'),'r':takes('goddess'),'d':takes('cobalt'),'k':takes('jerry')},{'n':1.0,'y':1.06,'r':1.0,'d':1.0,'k':1.0})
    import soundfile as sf,numpy as np
    a,sr=sf.read('y1.wav',dtype='float32');e=int(.44*sr);a[e:e+int(.05*sr)]*=np.linspace(1,0,int(.05*sr));a[e+int(.05*sr):]=0;sf.write('y1.wav',a,sr)
    print('y1 check:',tr(a,sr))
