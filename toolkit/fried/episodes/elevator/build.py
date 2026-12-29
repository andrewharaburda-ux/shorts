import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("geeked|wrong|close|dentist|appointment|Yeah|not|waiting|2009|Brian|anyway|chair|wide|nothing|looking|bad|fillings|crown|doc|900|pay|guy|elevator|lobby|open|back|six","{n:'#fff',y:'#7dffb0',r:'#ff9df0',d:'#9dd6ff',k:'#ffb04d'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 rec:mk({skin:0xc58a5c,shirt:0x7fd0c8,pants:0x3a3f55,hair:0x1a100c,hs:'long',lash:1}),
 doc:mk({skin:0xf0b78e,shirt:0xf4f4f4,pants:0x8fb0c8,hair:0x6a6460,hs:'spike',glasses:1}),
 br:mk({skin:0xf2c39c,shirt:0xd8442f,pants:0x2f2f45,hair:0xc6602a,hs:'mop'})};
const GOLD=sp(.1,M(0xffd23e,.15,.6,.9),.16,.3,.9);C.me.userData.hd.add(GOLD);
const CHEEK=sp(.34,M(0xe9a779,.6),.58,.4,.6);C.me.userData.hd.add(CHEEK);
{const m=mesh(new THREE.TorusGeometry(.26,.06,10,24),M(0xd0d4da,.2,0,.8));m.position.set(0,1.62,.82);C.doc.userData.hd.add(m);C.doc.userData.hd.add(sp(.2,M(0xffffff,.1,.8),0,1.62,.86,1,1,.3))}
const MAG=pic(1.0,1.3,tex(300,390,(x,w,h)=>{x.fillStyle='#f0b429';x.fillRect(0,0,w,h);x.fillStyle='#d8442f';x.font='70px Anton';x.textAlign='center';x.fillText("WHAT'S",w/2,80);x.fillText('HOT',w/2,150);x.fillStyle='#1c1c26';x.font='120px Anton';x.fillText('2009',w/2,330)}));C.me.userData.b.add(MAG);MAG.position.set(0,1.55,.95);
const CARD_=bx(.5,.32,.03,0x2f4f8a,0,0,0,.03);C.me.userData.L.r.add(CARD_);CARD_.position.set(0,-1.0,.2);
'''
sets=r'''
const DL=bx(1.0,3.6,.1,M(0xb8bec8,.25,0,.8),0,1.8,0,.02),DR=bx(1.0,3.6,.1,M(0xb8bec8,.25,0,.8),0,1.8,0,.02);
const IND=new THREE.Group();
{const g=mkset('dent',0xbfe3e0,0xe8e4da,-4.2);
 g.add(bx(3,7,.3,0xbfe3e0,-6.5,3.5,-3.2,.02),bx(1.4,7,.3,0xbfe3e0,-2.3,3.5,-3.2,.02),bx(2,3.4,.3,0xbfe3e0,-4,5.3,-3.2,.02));
 g.add(bx(2.0,3.6,.1,M(0x9aa0aa,.4,0,.6),-4,1.8,-4.15,.02),bx(.1,3.6,1,M(0x9aa0aa,.4,0,.6),-5,1.8,-3.7,.01),bx(.1,3.6,1,M(0x9aa0aa,.4,0,.6),-3,1.8,-3.7,.01),bx(2,.1,1,M(0xfff4d0,.3,1.2),-4,3.62,-3.7,.01));
 g.add(bx(2.3,.15,.2,0x8a8f96,-4,3.68,-3.06,.02));
 const fl=pic(.7,.4,tex(140,80,(x,w,h)=>{x.fillStyle='#111';x.fillRect(0,0,w,h);x.fillStyle='#ff5a3a';x.font='62px Anton';x.textAlign='center';x.fillText('47',w/2,66)}),.8);fl.position.set(-4,4.1,-3.03);g.add(fl);
 const bt=pic(.3,.5,tex(60,100,(x,w,h)=>{x.fillStyle='#9aa0aa';x.fillRect(0,0,w,h);x.fillStyle='#e8e4da';x.beginPath();x.arc(30,30,16,0,7);x.arc(30,72,16,0,7);x.fill()}));bt.position.set(-2.55,2.0,-3.03);g.add(bt);
 g.add(bx(3.4,1.25,1.0,0xf4f1ea,1.4,.62,-1.6,.06),bx(3.6,.1,1.2,0x5aa8a0,1.4,1.3,-1.6,.03));
 sign(g,'SMILE DENTAL','#2f8a80',1.4,5.0,-4.15,4.6,1.1,.5);
 const tooth=new THREE.Group();tooth.add(sp(.5,M(0xffffff,.3),0,0,0,1,.9,.6),cp(.17,.45,M(0xffffff,.3),-.22,-.45,0),cp(.17,.45,M(0xffffff,.3),.22,-.45,0));tooth.position.set(1.4,3.4,-4.0);g.add(tooth);
 for(let i=0;i<3;i++)g.add(bx(1.0,.15,1.0,0x3f6a8f,5.2,.85,-1.6+i*1.4,.05),bx(.15,1.2,1.0,0x3f6a8f,5.65,1.4,-1.6+i*1.4,.05),bx(.1,.85,.1,0x2b3140,5.2,.42,-1.6+i*1.4,.01));
 g.add(bx(.8,.6,.8,0x8a5a36,5.0,.3,2.6,.04),mesh(new THREE.CylinderGeometry(.4,.4,1.6,16),M(0x3f9a4a,.6)).translateX(-1.3).translateY(.8).translateZ(-3.6));
 for(const d of[DL,DR]){d.visible=true;g.add(d)}}
const door=(o)=>{DL.position.set(-4.5-o*1.0,0,-3.02);DR.position.set(-3.5+o*1.0,0,-3.02)};
{const g=mkset('room',0xdfeaf2,0xc9d3da,-4.2);g.add(mesh(new THREE.CylinderGeometry(.5,.7,.8,20),M(0xd0d4da,.3,0,.6)).translateY(.4).translateZ(-1),bx(1.6,.3,2.2,0x5aa8a0,0,.95,-.6,.1));
 const bk=bx(1.6,.3,2.0,0x5aa8a0,0,0,0,.1);bk.position.set(0,1.45,-2.3);bk.rotation.x=-1.25+Math.PI/2-.2;g.add(bk);
 g.add(bx(.12,4.6,.12,0xd0d4da,-1.6,2.3,-2.6,.02),bx(1.8,.12,.12,0xd0d4da,-.8,4.6,-2.6,.02),sp(.36,M(0xfff6d0,.2,1.6),-.1,4.3,-2.4,1.3,.5,1));
 g.add(bx(1.2,.08,.8,0xd0d4da,1.8,2.0,-.6,.02),bx(.08,2,.08,0xd0d4da,1.8,1.0,-.6,.01));for(let i=0;i<4;i++)g.add(bx(.06,.03,.6,0x9aa0aa,1.5+i*.2,2.06,-.6,.005));
 const p=pic(2.4,1.6,tex(360,240,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#2f8a80';x.font='40px Anton';x.textAlign='center';x.fillText('FLOSS DAILY',w/2,50);for(let i=0;i<8;i++){x.fillStyle='#f4f1ea';x.strokeStyle='#999';x.lineWidth=3;x.beginPath();x.ellipse(40+i*40,150,16,30,0,0,7);x.fill();x.stroke()}}));p.position.set(1.8,4.2,-4.15);g.add(p)}
const BILL=pic(1.4,2.0,tex(420,600,(x,w,h)=>{x.fillStyle='#fffdf6';x.fillRect(0,0,w,h);x.fillStyle='#2f8a80';x.font='46px Anton';x.textAlign='center';x.fillText('SMILE DENTAL',w/2,70);x.fillStyle='#1c1c26';x.font='30px Poppins, sans-serif';x.textAlign='left';[['Exam','$120'],['Filling x3','$390'],['Crown','$390']].forEach(([a,b],i)=>{x.fillText(a,40,170+i*60);x.textAlign='right';x.fillText(b,w-40,170+i*60);x.textAlign='left'});x.fillRect(40,380,w-80,4);x.font='64px Anton';x.fillText('TOTAL',40,470);x.textAlign='right';x.fillStyle='#d8442f';x.fillText('$900',w-40,470);x.textAlign='center';x.fillStyle='#888';x.font='28px Poppins, sans-serif';x.fillText('Patient: BRIAN',w/2,560)}),.15);S.add(BILL);
const PANEL=pic(1.4,2.4,tex(280,480,(x,w,h)=>{x.fillStyle='#9aa0aa';x.fillRect(0,0,w,h);const L=[['50','49'],['48','47'],['46','45'],['2','L']];x.textAlign='center';L.forEach((r,i)=>r.forEach((n,j)=>{const cx=80+j*120,cy=70+i*110,on=n=='L';x.fillStyle=on?'#ffe27a':'#e8e4da';x.beginPath();x.arc(cx,cy,42,0,7);x.fill();x.fillStyle=on?'#a05a00':'#3a3f4a';x.font='44px Anton';x.fillText(n,cx,cy+16)}))}),.25);S.add(PANEL);
'''
shots=r'''
const LK=(x,y,z,a,b,c,f,t)=>{const dx=x-a,dy=y-b,dz=z-c,d=Math.hypot(dx,dy,dz),n=d<6?d+(6-d)*.55:d,k=n/d;look(a+dx*k,b+dy*k,c+dz*k,a,b,c,f,t)};
const lie=(c)=>{c.rotation.x=-1.25;c.position.set(0,.95,-.15)};
const dr=(t)=>{P(C.doc,1.1,0,-1.9,-1.2);C.doc.userData.hd.rotation.x=.35;C.doc.userData.b.rotation.z=.15};
const X={
elev(t,u,p){st('dent','warm');door(1);const k=es(Math.min(1,u/1.6));P(C.me,-4,0,lp(-3.7,-1.4,k),0);walkc(C.me,t,k<1?.5:0);F(C.me,{lid:.6});LK(-3.4,2.6,lp(2.4,3.2,p),-4,2.0,-2.2,44,t)},
close(t,u,p){st('dent','warm');door(1-es(Math.min(1,u/.8)));P(C.me,-4,0,-1.4,0);F(C.me,{lid:.6,lx:-.3});LK(-3.8,2.5,1.6,-4,2.3,-1.6,42,t)},
dentist(t,u,p){st('dent','warm');door(0);P(C.me,-4,0,-1.4,.9);P(C.rec,1.4,0,-2.5,0);sway(C.rec,t);F(C.rec,{mood:1,lid:.1});const k=es(p);LK(lp(-3,1.0,k),3.4,lp(4.4,6.6,k),lp(-3.6,1.2,k),2.6,-2.4,46,t)},
hi(t,u,p){st('dent','warm');P(C.rec,1.4,0,-2.5,-.2);up(C.rec,t,.4,'l');F(C.rec,{m:vol('r1',t),mood:1,lid:.05,b:.4});LK(1.0,2.6,lp(.6,.2,p),1.4,2.3,-2.5,40,t)},
yeah(t,u,p){st('dent','warm');P(C.me,.9,0,-.3,.2);F(C.me,{m:vol('y1',t),lid:.62,lx:.4});LK(.9,2.45,lp(2.6,2.3,p),.9,2.3,-.3,38,t)},
donot(t,u,p){st('dent','cool');P(C.me,.9,0,-.3,-.3);F(C.me,{lid:.62});P(C.rec,1.4,0,-2.5,0);F(C.rec,{mood:1,lid:.1});LK(-2.0,3.2,4.6,1.0,1.9,-1.4,44,t)},
sit(t,u,p){st('dent','warm');P(C.me,5.0,-.42,-.2,-Math.PI/2);F(C.me,{lid:.62,lx:-.5});LK(lp(1.0,1.8,p),2.8,3.6,5.0,1.6,-.4,44,t)},
mag(t,u,p){st('dent','warm');P(C.me,5.0,-.42,-.2,-Math.PI/2);MAG.visible=true;for(const k of['l','r']){const a=C.me.userData.L[k];a.rotation.set(-1.2,0,k=='l'?.3:-.3)}F(C.me,{lid:.7,ly:-.6});LK(2.4,1.9,lp(-.6,-.3,p),5.0,1.6,-.2,40,t)},
brian(t,u,p){st('dent','warm');P(C.rec,1.4,0,-2.5,.5);F(C.rec,{m:vol('r2',t),mood:1,lid:.05,lx:.6});LK(.6,2.6,lp(.8,.4,p),1.4,2.3,-2.5,40,t)},
notbrian(t,u,p){st('dent','cool');P(C.me,5.0,-.42,-.2,-Math.PI/2);F(C.me,{lid:.62,lx:.5});LK(2.8,1.9,-.1,5.0,1.85,-.2,38,t)},
stand(t,u,p){st('dent','warm');const k=es(Math.min(1,u/.6));P(C.me,5.0,lp(-.42,0,k),-.2,-Math.PI/2);F(C.me,{lid:.62});P(C.rec,1.4,0,-2.5,.5);LK(1.4,3.0,4.6,3.6,1.8,-.8,44,t)},
chair(t,u,p){st('room','cool');P(C.me,0,0,0,0);lie(C.me);F(C.me,{lid:.62});dr(t);LK(lp(4.6,4.0,p),3.8,3.4,0,1.6,-1.4,44,t)},
wide(t,u,p){st('room','cool');P(C.me,0,0,0,0);lie(C.me);dr(t);C.doc.userData.hd.rotation.x=0;F(C.doc,{m:vol('d1',t),lid:.2});look(lp(-2.8,-2.4,p),2.5,-.6,1.1,2.25,-1.9,40,t)},
nothing(t,u,p){st('room','warm');P(C.me,0,0,0,0);lie(C.me);F(C.me,{m:1,lid:.62});LK(.3,4.2,lp(-1.0,-1.3,p),0,1.6,-2.2,40,t)},
looking(t,u,p){st('room','drama');P(C.me,0,0,0,0);lie(C.me);F(C.me,{m:1,lid:.62,lx:.6});dr(t);C.doc.userData.hd.rotation.x=.5;C.doc.position.x=lp(1.1,.8,p);F(C.doc,{lid:.05,b:.6});LK(-1.8,3.4,.6,.4,2.0,-1.9,42,t)},
bad(t,u,p){st('room','drama');dr(t);C.doc.userData.hd.rotation.x=0;F(C.doc,{m:vol('d2',t),lid:.1,b:.9,lx:-.6});LK(-.4,2.6,lp(-.2,-.5,p),1.1,2.3,-1.9,38,t)},
notbad(t,u,p){st('room','cool');P(C.me,0,0,0,0);lie(C.me);F(C.me,{m:1,lid:.62});dr(t);LK(-3.4,3.0,2.0,0,1.6,-1.4,44,t)},
fillings(t,u,p){st('room','drama');P(C.me,0,0,0,0);lie(C.me);F(C.me,{m:1,lid:.3+Math.abs(Math.sin(t*20))*.2,b:.6});dr(t);C.doc.userData.L.l.rotation.set(-1.0+Math.sin(t*40)*.05,0,.4);LK(lp(-2.4,-2.0,p),3.2,-.4,.2,1.7,-1.9,42,t)},
crown(t,u,p){st('room','warm');P(C.me,.2,0,-.4,0);GOLD.visible=true;F(C.me,{m:.55,lid:.6,mood:1});GOLD.material.emissiveIntensity=.6+Math.sin(t*8)*.4;LK(.2,2.35,lp(1.8,1.5,p),.2,2.25,-.4,38,t)},
thanks(t,u,p){st('room','warm');P(C.me,.2,0,-.4,-.2);GOLD.visible=true;CHEEK.visible=true;F(C.me,{m:vol('y2',t),lid:.65});dr(t);C.doc.userData.hd.rotation.x=0;C.doc.position.set(1.6,0,-.8);LK(.6,2.5,lp(2.8,2.4,p),.6,2.2,-.6,42,t)},
bill(t,u,p){st('dent','warm');BILL.visible=true;BILL.position.set(1.4,2.6,-.6);BILL.rotation.set(-.08,0,Math.sin(t)*.02);look(1.4,2.6,lp(1.6,1.1,es(p)),1.4,2.6,-.6,40,t)},
pay(t,u,p){st('dent','warm');P(C.me,1.4,0,-.3,Math.PI);CHEEK.visible=true;CARD_.visible=true;const a=C.me.userData.L.r;a.rotation.set(-1.3,0,.1);P(C.rec,1.4,0,-2.5,0);F(C.rec,{mood:1,lid:.1});LK(3.6,3.0,1.4,1.4,1.9,-1.4,42,t)},
guy(t,u,p){st('dent','warm');door(1);const k=es(Math.min(1,u/1.2));P(C.br,-4,0,lp(-3.7,-1.6,k),0);walkc(C.br,t,k<1?.5:0);F(C.br,{lid:.2});P(C.me,1.4,0,-.3,-1.0);CHEEK.visible=true;LK(-1.0,2.8,3.4,-3.2,2.0,-1.8,44,t)},
realbrian(t,u,p){st('dent','warm');door(1);P(C.br,-4,0,-1.6,.3);up(C.br,t,.3,'l');F(C.br,{m:vol('k1',t),lid:.1,b:.7,lx:.5});LK(-3.6,2.5,lp(.8,.4,p),-4,2.3,-1.6,40,t)},
back(t,u,p){st('dent','cool');door(1-es(Math.min(1,u/1.0)));P(C.me,-4,0,-3.7,0);CHEEK.visible=true;F(C.me,{lid:.62});LK(-4,2.4,lp(1.2,.8,p),-4,2.2,-3.6,42,t)},
lobby(t,u,p){st('dent','cool');PANEL.visible=true;PANEL.position.set(0,2.4,-3);const k=es(Math.min(1,u/.5));look(.25,lp(2.0,1.6,k),lp(-.6,-1.4,k),.25,1.7,-3,40,t)},
open(t,u,p){st('dent','warm');door(es(Math.min(1,u/.8)));P(C.me,-4,0,-3.7,0);CHEEK.visible=true;F(C.me,{lid:.62});LK(-4,2.4,2.0,-4,2.1,-3.6,44,t)},
again(t,u,p){st('dent','warm');door(1);P(C.rec,1.4,0,-2.5,-.5);up(C.rec,t,1,'l');F(C.rec,{mood:1,lid:.05});P(C.me,-4,0,-3.7,.6);CHEEK.visible=true;F(C.me,{lid:.62,lx:.6});look(-1.6,3.0,4.6,-1.2,2.2,-2.6,46,t)},
welcome(t,u,p){st('dent','warm');P(C.rec,1.4,0,-2.5,-.5);up(C.rec,t,1,'l');F(C.rec,{m:vol('r3',t),mood:1,lid:.05,lx:-.5});LK(.6,2.6,lp(.8,.4,p),1.4,2.3,-2.5,40,t)},
end(t,u,p){st('room','warm');P(C.me,0,0,0,0);lie(C.me);GOLD.visible=true;F(C.me,{m:.5,lid:.62,mood:1});dr(t);const k=es(Math.min(1,u/3));LK(lp(.4,4.6,k),lp(4.0,4.8,k),lp(-1.2,4.4,k),0,lp(1.6,1.8,k),lp(-2.1,-1.4,k),44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);c.rotation.set(0,0,0);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0);c.userData.b.rotation.set(0,0,0)}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[GOLD,CHEEK,MAG,CARD_,BILL,PANEL])g.visible=false;door(0)}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
