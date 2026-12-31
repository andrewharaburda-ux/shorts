import sys;sys.path.insert(0,'../../lib')
from cutlib import *
L=[('a1','n',"You're so fucking geeked, everyone at work laughed at a joke, so you laughed too.",0.71,'laugh'),
('a2','n',"You did not hear the joke.",0.81,'didnot'),
('b1','b',"Haha. What part got you?",0.71,'whatpart'),
('y1','y',"The ending.",0.81,'ending'),
('a3','n',"There was no ending.",0.71,'noend'),
('b2','b',"It was a knock knock joke.",0.71,'knockjoke'),
('a4','n',"Everyone is looking at you now.",0.9,'looking'),
('b3','b',"Tell it back to us.",0.71,'tellit'),
('y2','y',"Knock knock.",0.66,'knock'),
('k1','k',"Who's there?",0.81,'who'),
('a5','n',"You do not know who's there.",1.1,'dontknow'),
('y3','y',"Me.",1.3,'me'),
('a6','n',"Silence.",1.2,'silence'),
('a7','n',"Then Linda from accounting laughs so hard she cries.",0.66,'linda'),
('l1','l',"Oh my god. Me!",0.81,'ohmygod'),
('a8','n',"Now the whole office is laughing.",0.71,'office'),
('a9','n',"Someone records it.",0.71,'record'),
('c1','n',"It gets four million views.",0.71,'views'),
('c2','n',"You get a fucking comedy special.",0.71,'special'),
('c3','n',"It's one hour long.",0.71,'hour'),
('c4','n',"You just say knock knock and walk off.",0.9,'walkoff'),
('c5','n',"It wins an award.",0.71,'award'),
('y4','y',"Thank you.",0.9,'thanks'),
('c6','n',"You still don't know what the first joke was.",1.0,'end')]
if __name__=='__main__':
    build(L,{'n':takes('dan'),'y':takes('xander'),'b':takes('cobalt'),'k':takes('jerry'),'l':takes('linda')},{'n':1.0,'y':1.06,'b':1.0,'k':1.0,'l':1.0})
