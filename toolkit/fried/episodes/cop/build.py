import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("geeked|cop|gas|partner|never|life|long|car|front|retired|rough|badge|dave|not|anyway|north|know|left|correct|natural|catch|shopping|cart|medal|thank|crying|tuesdays|shit","{n:'#fff',y:'#7dffb0',c:'#9dd6ff',k:'#ffb04d'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 cop:mk({skin:0xf2c39c,shirt:0x2a3d6e,pants:0x1e2a4a,hair:0x4a3020,hs:'spike'}),
 mayor:mk({skin:0xf0c4a6,shirt:0x30303a,pants:0x30303a,hair:0xd8d4cc,hs:'mop',glasses:1}),
 thief:mk({skin:0xc58a5c,shirt:0x8a8f96,pants:0x3a3f55,hair:0x1a100c,hs:'mop'})};
{const h=C.cop.userData.hd;const cap=new THREE.Group();cap.add(cp(.66,.32,M(0x1e2a4a,.5),0,0,0),bx(1.1,.06,.7,M(0x111318,.3),0,-.14,.45,.02),sp(.1,M(0xffd23e,.2,.4,.9),0,.02,.66,1,1,.4));cap.position.set(0,1.2,0);cap.scale.setScalar(1.25);h.add(cap);
 C.cop.userData.b.add(sp(.09,M(0xffd23e,.2,.4,.9),-.28,1.25,.44,1,1,.4));
 for(const x of[-.2,.2])h.add(bx(.18,.05,.04,0x3a2414,x,.62,.82,.01))}
{const b=C.mayor.userData.b;const s=bx(.16,1.3,.06,0xd8442f,0,1.0,.44,.01);s.rotation.z=.6;b.add(s)}
const TEAR=[0,1].map(i=>{const m=sp(.08,M(0x8fd8ff,.1,.6),i?.32:-.32,0,.8,1,1.4,1);C.cop.userData.hd.add(m);return m});
const MEDAL=new THREE.Group();MEDAL.add(bx(.14,.5,.03,0x3f8fd0,0,.25,0,.01),cp(.2,.06,M(0xffd23e,.15,.5,.9),0,-.08,0,0,0,Math.PI/2));MEDAL.children[1].rotation.x=Math.PI/2;C.me.userData.b.add(MEDAL);MEDAL.position.set(0,1.05,.5);
const BADGE=sp(.11,M(0xffd23e,.15,.5,.9),.28,1.3,.47,1,1,.4);C.me.userData.b.add(BADGE);
'''
sets=r'''
const CAR=car(0xf4f4f4,0);
{CAR.add(bx(6.42,.7,3.52,M(0x16161c,.4),0,.95,0,.2),bx(1.6,.6,3.54,M(0x16161c,.4),2.5,1.6,0,.1));
 const lb=new THREE.Group();lb.add(bx(1.6,.18,.7,0x2b2b33,0,0,0,.05));
 const R=sp(.26,M(0xff3030,.2,2.5),-.45,.2,0,1.3,.7,1),B=sp(.26,M(0x3070ff,.2,2.5),.45,.2,0,1.3,.7,1);lb.add(R,B);lb.position.set(-.35,3.62,0);CAR.add(lb);CAR.userData.R=R;CAR.userData.B=B;
 const p=pic(2.6,.6,tex(512,118,(x,w,h)=>{x.fillStyle='#f4f4f4';x.fillRect(0,0,w,h);x.fillStyle='#1e2a4a';x.font='96px Anton';x.textAlign='center';x.fillText('POLICE',w/2,100)}),.3);p.position.set(-.3,1.55,1.77);CAR.add(p)}
const siren=(t,on=1)=>{const a=Math.floor(t*6)%2;CAR.userData.R.visible=on&&a==0;CAR.userData.B.visible=on&&a==1};
{const g=mkset('gas',0x9fd0ee,0x7a7f88,-11);town(g,-9,8);
 g.add(bx(14,.6,7,0xf4f4f4,0,6.2,-2.6,.05),bx(14.1,.3,7.1,0xd8442f,0,5.85,-2.6,.02));for(const x of[-5,5])g.add(bx(.5,5.9,.5,0xd8d4cc,x,2.95,-2.6,.05));
 for(const x of[-2.6,2.6]){g.add(bx(1.0,2.4,.7,0xd8442f,x,1.2,-3.2,.08),bx(.7,.5,.05,M(0x223,.3,.4),x,1.9,-2.84,.02),bx(1.2,.25,1.0,0xb0b4ba,x,.12,-3.2,.03))}
 sign(g,'GAS N GO','#d8442f',0,6.25,.92,6,1,.6);
 g.add(bx(8,4.6,.3,0xe8e0cc,0,2.3,-8.0,.03),bx(5,2.4,.2,M(0x9fd0ee,.2,.3),0,2.2,-7.8,.02));sign(g,'SNACKS','#2f8a80',0,4.1,-7.8,3.6,.8,.6)}
{const g=mkset('st',0x9fd0ee,0x6a6f7a,-11);town(g,-7.5,9);g.add(bx(40,.24,5.2,0xc9c4b8,0,.0,-4.2,.04),bx(40,.24,4,0xc9c4b8,0,.0,3.6,.04));for(let i=0;i<13;i++)g.add(bx(1.4,.02,.18,0xf4f1e6,-18+i*3,.015,-.6,.005))}
{const g=mkset('hall',0x7a2a3a,0xa8794e,-4.2);for(let i=0;i<14;i++)g.add(cp(.35,9,M(i%2?0x8a2f42:0x6a2232,.8),-9+i*1.4,4.5,-4.0));
 g.add(bx(9,.8,4,0x6a4428,0,.4,-2,.05));sign(g,'LOCAL HERO','#d9a52e',0,6.0,-3.6,6,1.3,.8);
 g.add(bx(1.0,1.6,.7,0x8a5a36,2.4,1.6,-1.6,.05));for(const x of[-5,5]){g.add(cp(.05,4,0x999,x,2,-3));const f=bx(1.4,.9,.02,0x3f8fd0,x+.7,3.6,-3,.005);g.add(f)}}
{const g=mkset('pd',0x9fb2c2,0x6c727c,-4.2);g.add(bx(3.6,1.4,1.4,0x7a5a3a,0,.7,-1.2,.05),bx(3.8,.12,1.6,0x5a4028,0,1.45,-1.2,.02),bx(.9,.6,.08,M(0x223,.3,.6),.8,1.85,-1.5,.02));
 const cal=pic(2.2,2.6,tex(440,520,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#d8442f';x.fillRect(0,0,w,90);x.fillStyle='#fff';x.font='64px Anton';x.textAlign='center';x.fillText('SCHEDULE',w/2,70);x.fillStyle='#1c1c26';x.font='40px Anton';['MON','TUE','WED','THU','FRI'].forEach((d,i)=>{x.fillText(d,w/2,150+i*78)});x.strokeStyle='#d8442f';x.lineWidth=8;x.beginPath();x.ellipse(w/2,214,90,40,0,0,7);x.stroke();x.fillStyle='#d8442f';x.font='26px Anton';x.fillText('DAVE (YOU)',w/2+150,224)}),.15);cal.position.set(-3.0,3.6,-4.0);g.add(cal);
 sign(g,'PRECINCT 9','#1e2a4a',2.4,5.2,-4.0,3.8,.9,.6)}
const BCARD=pic(1.6,1.0,tex(480,300,(x,w,h)=>{x.fillStyle='#1e2a4a';x.fillRect(0,0,w,h);x.fillStyle='#ffd23e';x.beginPath();for(let i=0;i<10;i++){const r=i%2?38:80,a=i*Math.PI/5-Math.PI/2;x.lineTo(110+Math.cos(a)*r,150+Math.sin(a)*r)}x.fill();x.fillStyle='#fff';x.font='54px Anton';x.textAlign='left';x.fillText('OFFICER',210,130);x.fillStyle='#ffd23e';x.font='86px Anton';x.fillText('DAVE',210,225)}),.25);S.add(BCARD);
const CART=new THREE.Group();{const w=M(0xb8bec8,.3,0,.8);CART.add(bx(1.6,.05,1.0,w,0,1.0,0,.01),bx(1.6,.8,.05,w,0,1.4,.5,.01),bx(1.6,.8,.05,w,0,1.4,-.5,.01),bx(.05,.8,1.0,w,.8,1.4,0,.01),bx(.05,.8,1.0,w,-.8,1.4,0,.01),bx(.05,.05,1.0,M(0xd8442f,.5),-1.1,1.9,0,.01),bx(.35,.05,.05,w,-.95,1.85,.45,.01),bx(.35,.05,.05,w,-.95,1.85,-.45,.01));for(const x of[-.65,.65])for(const z of[-.4,.4]){CART.add(cp(.03,.9,w,x,.5,z),sp(.12,M(0x1c1f28,.5),x,.12,z))}}S.add(CART);
'''
shots=r'''
const LK=(x,y,z,a,b,c,f,t)=>{const dx=x-a,dy=y-b,dz=z-c,d=Math.hypot(dx,dy,dz),n=d<6?d+(6-d)*.55:d,k=n/d;look(a+dx*k,b+dy*k,c+dz*k,a,b,c,f,t)};
const FP=CAR.children.filter(c=>c.position.z>1.4&&c.position.y>1.3);
const carp=(x=0,z=0,ry=0,cut=0)=>{CAR.visible=true;CAR.position.set(x,Math.abs(Math.sin(x*3))*.0,z);CAR.rotation.set(0,ry,0);FP.forEach(c=>c.visible=!cut)};
const seat=(c,x,z,t,o={})=>{P(c,CAR.position.x+x,.72,CAR.position.z+z,0,.82);sway(c,t,.5);F(c,o)};
const inside=(t,l='cool',sp=9)=>{st('st',l);sets.st.position.x=((t*sp)%9)-4.5;carp(0,0,0,1);CAR.position.y=Math.abs(Math.sin(t*9))*.03};
const both=(t,o1={lid:.62},o2={lid:.2})=>{seat(C.me,.2,.6,t,o1);seat(C.cop,1.35,-.3,t,o2)};
const X={
bump(t,u,p){st('gas','warm');const k=Math.min(1,u/1.0);P(C.cop,lp(-5,-.5,es(k)),0,0,Math.PI/2);if(k<1)walkc(C.cop,t);F(C.cop,{lid:.2});const hit=u>1.0?Math.exp(-(u-1)*6)*Math.sin((u-1)*30)*.12:0;P(C.me,.7+hit,0,0,-Math.PI/2);F(C.me,{lid:.62});LK(0,2.6,lp(8.6,7.8,p),0,2.1,-.4,44,t)},
mybad(t,u,p){st('gas','warm');P(C.cop,0,0,0,.25);up(C.cop,t,.2,'l');F(C.cop,{m:vol('c1',t),lid:.2,mood:.6});LK(-.3,2.55,lp(2.6,2.3,p),0,2.35,0,40,t)},
partner(t,u,p){st('gas','warm');P(C.me,0,0,0,-.2);C.me.userData.L.r.rotation.set(0,0,.5);F(C.me,{m:vol('y1',t),lid:.62,lx:-.3});LK(.2,2.45,lp(2.5,2.2,p),0,2.3,0,38,t)},
never(t,u,p){st('gas','cool');P(C.me,0,0,0,0);F(C.me,{lid:.64});LK(0,2.4,lp(2.8,2.2,es(p)),0,2.3,0,38,t)},
partnerq(t,u,p){st('gas','drama');P(C.cop,0,0,0,.2);F(C.cop,{m:vol('c2',t),lid:lp(.2,.02,es(Math.min(1,u))),b:.9});LK(-.2,2.5,lp(2.4,1.9,es(p)),0,2.4,0,38,t)},
stare(t,u,p){st('gas','drama');P(C.cop,-1.0,0,0,Math.PI/2);P(C.me,1.0,0,0,-Math.PI/2);F(C.cop,{lid:.02,b:.7});F(C.me,{lid:.64});look(0,2.6,lp(8.4,7.4,p),0,2.2,0,40,t)},
getin(t,u,p){st('gas','warm');carp(3.2,-1.6,0);siren(t,0);P(C.cop,-1.2,0,.6,.3);const a=C.cop.userData.L.r;a.rotation.set(0,0,1.4);F(C.cop,{m:vol('c3',t),lid:.1,b:.6,lx:.6});P(C.me,-3.0,0,.4,.5);F(C.me,{lid:.62,lx:.5});LK(0,3.0,lp(9.6,8.8,p),.4,2.0,-.6,44,t)},
car(t,u,p){st('gas','warm');carp(.5,-1.2,0);siren(t,0);const k=es(Math.min(1,u/.9));P(C.me,lp(-3.4,.9,k),0,lp(1.6,1.0,k),Math.PI/2);if(k<1)walkc(C.me,t);F(C.me,{lid:.62});LK(-.4,3.0,lp(9.4,8.8,p),.2,2.0,-.6,44,t)},
front(t,u,p){inside(t,'warm',0);sets.st.visible=false;sets.gas.visible=true;both(t,{lid:.62,mood:.25},{lid:.2});LK(.8,2.7,lp(6.4,5.8,p),.8,2.5,0,40,t)},
retired(t,u,p){inside(t);seat(C.cop,.75,-.3,t,{m:vol('c4',t),lid:.25,b:.3});LK(.75,2.75,lp(3.0,2.6,p),.75,2.6,-.3,38,t)},
rough(t,u,p){inside(t);seat(C.me,.75,.6,t,{m:vol('y2',t),lid:.62,lx:-.3});LK(.75,2.7,lp(2.8,2.5,p),.75,2.6,.6,36,t)},
badge(t,u,p){inside(t);both(t);const k=es(Math.min(1,u/.9));BCARD.visible=true;BCARD.scale.setScalar(.35);BCARD.position.set(lp(1.2,.5,k),lp(2.2,2.3,k),1.3);C.cop.userData.L.l.rotation.set(-1.3*(1-k*.5),0,0);LK(.8,2.7,lp(5.2,4.6,p),.8,2.4,0,40,t)},
dave(t,u,p){st('pd','warm');sets.pd.visible=false;S.background&&0;BCARD.visible=true;BCARD.scale.setScalar(1);BCARD.position.set(0,2.4,0);BCARD.rotation.set(0,0,Math.sin(t*2)*.03);look(0,2.4,lp(2.2,1.7,es(p)),0,2.4,0,42,t)},
notdave(t,u,p){inside(t,'cool');seat(C.me,.75,.6,t,{lid:.64});LK(.75,2.7,lp(3.0,2.5,es(p)),.75,2.6,.6,36,t)},
keep(t,u,p){inside(t,'warm');both(t,{lid:.62,mood:.3},{lid:.2});BADGE.visible=u>.6;const a=C.me.userData.L.l;a.rotation.set(u<.6?-1.4:0,0,0);LK(.4,2.6,lp(4.0,3.6,p),.4,2.4,.6,38,t)},
north(t,u,p){inside(t,'drama',22);siren(t);FP.forEach(c=>c.visible=false);seat(C.cop,1.35,-.3,t,{m:vol('c5',t),lid:.02,b:.9});up(C.cop,t,.6,'l');seat(C.me,.2,.6,t,{lid:.62});LK(.8,2.7,lp(5.2,4.6,p),.8,2.5,0,40,t)},
dontknow(t,u,p){inside(t,'drama',22);seat(C.me,.75,.6,t,{lid:.62,lx:Math.sin(t*3)*.9,ly:Math.cos(t*2.3)*.4});LK(.75,2.7,lp(2.8,2.5,p),.75,2.6,.6,36,t)},
point(t,u,p){inside(t,'drama',22);both(t,{lid:.62},{lid:.05,b:.6});const a=C.me.userData.L.r;a.rotation.set(0,0,es(Math.min(1,u/.3))*1.5);LK(.8,2.7,lp(5.4,4.8,p),.6,2.5,0,40,t)},
correct(t,u,p){st('st','warm');sets.st.position.x=0;const k=u/2.2;carp(lp(8,-2,k),-1.2,Math.PI);siren(t);CART.visible=true;CART.position.set(lp(1,-8,k),0,-1.0);P(C.thief,lp(2.1,-6.9,k),0,-1.0,-Math.PI/2);walkc(C.thief,t*1.6);F(C.thief,{lid:.1,b:.8});C.thief.userData.L.l.rotation.x=-1.4;C.thief.userData.L.r.rotation.x=-1.4;look(lp(2,-3,k),3.6,12,lp(1,-4,k),1.8,-1,44,t)},
natural(t,u,p){inside(t,'warm',22);siren(t);seat(C.cop,.75,-.3,t,{m:vol('c6',t),lid:.1,mood:1,b:.5});up(C.cop,t,1,'l');LK(.75,2.75,lp(3.0,2.6,p),.75,2.6,-.3,38,t)},
catch(t,u,p){st('st','warm');sets.st.position.x=0;carp(4.6,-1.6,Math.PI);siren(t);CART.visible=true;CART.position.set(-2.6,0,-.6);P(C.thief,-1.1,0,-.2,.3);const w=C.thief.userData;w.L.l.rotation.set(0,0,-2.5);w.L.r.rotation.set(0,0,2.5);w.L.l.scale.set(1,2,1);w.L.r.scale.set(1,2,1);F(C.thief,{lid:.2,b:.9});P(C.me,.8,0,.4,-.4);BADGE.visible=true;F(C.me,{lid:.62});P(C.cop,2.2,0,.3,-.3);F(C.cop,{lid:.1,mood:1});LK(0,3.0,lp(9.2,8.4,p),.2,2.0,-.4,44,t)},
cart(t,u,p){st('st','cool');sets.st.position.x=0;CART.visible=true;CART.position.set(lp(.6,-.4,p),0,0);CART.rotation.y=.4+Math.sin(t*.7)*.03;look(1.2,2.1,lp(4.6,4.0,p),0,1.2,0,40,t)},
medal(t,u,p){st('hall','warm');P(C.mayor,-1.0,.8,-1.4,.6);P(C.me,.6,.8,-1.2,-.3);BADGE.visible=true;MEDAL.visible=u>.6;const k=es(Math.min(1,u/.6));const a=C.mayor.userData.L.r;a.rotation.set(-1.4*k,0,-.3*k);F(C.mayor,{lid:.2,mood:1});F(C.me,{lid:.62});LK(0,3.4,lp(8.4,7.6,p),0,2.9,-1.3,44,t)},
mayor(t,u,p){st('hall','warm');P(C.mayor,0,.8,-1.4,.2);up(C.mayor,t,.3,'l');F(C.mayor,{m:vol('k1',t),lid:.15,mood:1,b:.4});look(-.2,3.3,lp(2.6,2.2,p),0,3.1,-1.4,40,t)},
again(t,u,p){st('hall','warm');P(C.me,0,.8,-1.2,0);BADGE.visible=true;MEDAL.visible=true;F(C.me,{m:vol('y3',t),lid:.62,lx:-.3});LK(0,3.25,lp(1.4,1.1,p),0,3.1,-1.2,38,t)},
cry(t,u,p){st('hall','drama');P(C.cop,0,.8,-1.4,0);F(C.cop,{lid:.5,b:-.9,mood:.2,m:.3+Math.abs(Math.sin(t*9))*.3});C.cop.userData.hd.rotation.z=Math.sin(t*10)*.04;TEAR.forEach((m,i)=>{m.visible=true;const q=((t*1.2+i*.5)%1);m.position.y=.3-q*1.1});LK(0,3.25,lp(1.5,1.1,es(p)),0,3.15,-1.4,38,t)},
end(t,u,p){st('pd','warm');P(C.me,-.6,0,-.1,0);BADGE.visible=true;MEDAL.visible=true;F(C.me,{lid:.62,mood:.2});P(C.cop,1.4,0,.0,-.3);F(C.cop,{lid:.3,mood:1});up(C.cop,t,.2,'l');C.cop.userData.L.l.rotation.set(0,0,-1.0);const k=es(Math.min(1,u/3.2));LK(lp(-.6,-.8,k),lp(2.4,3.4,k),lp(2.4,8.8,k),lp(-.6,-.8,k),lp(2.3,2.6,k),lp(-.1,-1.6,k),44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);c.rotation.set(0,0,0);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0);c.userData.b.rotation.set(0,0,0)}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[CAR,BCARD,CART,MEDAL,BADGE,...TEAR])g.visible=false;CART.rotation.set(0,0,0);BCARD.rotation.set(0,0,0);siren(0,0)}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
