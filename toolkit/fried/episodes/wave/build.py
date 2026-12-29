import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("geeked|waved|behind|Tyler|stop|weird|waving|walking|first|hug|long|never|standing|who|told|two|dinner|wrong|dad|watch|Ohio|Christmas|years|back|lesson|mom|now","{n:'#fff',y:'#7dffb0',g:'#ff9df0',k:'#ffb04d',z:'#9dd6ff'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 gi:mk({skin:0xf2c39c,shirt:0xf07fa8,pants:0x3a3f55,hair:0xc6862a,hs:'long',lash:1}),
 ty:mk({skin:0xc58a5c,shirt:0xd8442f,pants:0x2f2f45,hair:0x20140f,hs:'mop'}),
 dad:mk({skin:0xf0b78e,shirt:0x3f6a8f,pants:0x3a3326,hair:0xa8a4a0,hs:'spike',glasses:1}),
 mom:mk({skin:0xe9a779,shirt:0xb55bb0,pants:0x4a3558,hair:0x4a2016,hs:'bun',lash:1})};
const TAG=()=>pic(.42,.3,tex(256,184,(x,w,h)=>{x.fillStyle='#d8442f';x.fillRect(0,0,w,h);x.fillStyle='#fff';x.fillRect(10,64,w-20,h-74);x.font='38px Anton';x.textAlign='center';x.fillText('HELLO MY NAME IS',w/2,48);x.fillStyle='#1c1c26';x.font='78px Anton';x.fillText('TYLER',w/2,158)}));
const TG=[TAG(),TAG()];TG[0].position.set(.22,1.1,.48);TG[1].position.set(.22,1.1,.48);C.me.userData.b.add(TG[0]);C.ty.userData.b.add(TG[1]);
const WATCH=new THREE.Group();{const r=mesh(new THREE.TorusGeometry(.13,.04,10,24),M(0xd9a52e,.3,0,.8));r.rotation.x=Math.PI/2;WATCH.add(r,sp(.08,M(0xf4f1ea,.3),0,0,.12))}C.me.userData.L.l.add(WATCH);WATCH.position.set(0,-.55,.12);WATCH.scale.setScalar(1.5);
const BAG=bx(.9,.7,.3,0x6a4426,0,0,0,.08);C.ty.userData.L.r.add(BAG);BAG.position.set(0,-1.05,0);
'''
sets=r'''
{const g=mkset('st',0x9fd0ee,0x7fbf6a,-11);town(g,-7.5,8);g.add(bx(30,.12,2.6,0xc9c4b8,0,.0,1.6,.03),bx(30,.1,4.4,0x4a4e58,0,-.02,4.9,.02),bx(30,.12,2.6,0xc9c4b8,0,.0,8.2,.03));
 for(let i=0;i<9;i++)g.add(bx(1.0,.02,.16,0xf4f1ea,-12+i*3,.04,4.9,.005));
 for(let i=0;i<6;i++){const h=5+rnd(i)*4;g.add(bx(4.2,h,3,[0xe3c08a,0xb8553e,0x8fb0c8,0xd9c9a8][i%4],-12.5+i*5,h/2,12.6,.06));for(let k=0;k<3;k++)g.add(bx(.9,.9,.1,M(0x9fd0ee,.2,.3),-13.6+i*5+k*1.1,h-1.4,11.06,.02))}
 for(let i=0;i<10;i++)g.add(bx(.12,1.1,.12,0xf4f1ea,-6+i*.7,.55,-.4,.02))}
{const g=mkset('home',0xe8d3a8,0x8a5a36,-4.2);g.add(bx(3.6,1.0,1.8,0x6a4426,0,.6,0,.05),bx(3.8,.1,2.0,0xf4f1ea,0,1.13,0,.02));
 for(const x of[-1.2,0,1.2])g.add(mesh(new THREE.CylinderGeometry(.32,.3,.05,20),M(0xffffff,.3)).translateX(x).translateY(1.21).translateZ(.45));
 const tk=sp(.4,M(0xc9772a,.5),-1.35,1.45,.35,1.3,.9,1);g.add(tk);
 for(let i=0;i<3;i++){const p=pic(1.0,.8,tex(200,160,(k,w,h)=>{k.fillStyle=['#3f5f44','#6a4a2f','#2f4f6a'][i];k.fillRect(0,0,w,h);k.fillStyle='#e8c9a0';k.beginPath();k.arc(w/2,h*.5,38,0,7);k.fill()}));p.position.set(-3+i*3,4.4,-4.15);g.add(bx(1.15,.95,.06,0xd9a52e,-3+i*3,4.4,-4.2,.02),p)}
 g.add(sp(.5,M(0xfff0b0,.3,1.4),0,6.4,-1))}
{const g=mkset('ohio',0x9fd0ee,0x7fbf6a,-30);g.add(bx(40,.1,5,0x4a4e58,0,-.02,0,.02));for(let i=0;i<14;i++)g.add(bx(1.2,.02,.16,0xf4f1ea,-20+i*3,.04,0,.005));
 g.add(bx(.2,3,.2,0x8a8f96,2.4,1.5,-3.2,.02),bx(.2,3,.2,0x8a8f96,5.6,1.5,-3.2,.02));sign(g,'WELCOME TO OHIO','#2f4f8a',4,3.6,-3.08,4.4,1.4,.5);
 for(let i=0;i<8;i++){const t=mesh(new THREE.ConeGeometry(1.6,4.4,10),M(0x3f9a4a,.7));t.position.set(-16+i*4.6,2.2,-14);g.add(t)}}
const CARD=new THREE.Group();{CARD.add(pic(2.2,3.0,tex(700,950,(x,w,h)=>{x.fillStyle='#b3202c';x.fillRect(0,0,w,h);x.fillStyle='#fff';for(let i=0;i<50;i++){x.beginPath();x.arc(rnd(i)*w,rnd(i+9)*h,3+rnd(i+3)*5,0,7);x.fill()}x.fillStyle='#ffe08a';x.textAlign='center';x.font='86px Anton';x.fillText('MERRY',w/2,130);x.fillText('CHRISTMAS',w/2,230);x.font='130px Anton';x.fillStyle='#fff';x.fillText('TYLER!',w/2,880);x.fillStyle='#f4f1ea';x.fillRect(110,290,480,420);x.fillStyle='#9fd0ee';x.fillRect(130,310,440,380);
 const fc=(cx,sk,hr)=>{x.fillStyle=hr;x.beginPath();x.arc(cx,470,92,0,7);x.fill();x.fillStyle=sk;x.beginPath();x.arc(cx,490,80,0,7);x.fill();x.fillStyle='#1c1c26';x.beginPath();x.arc(cx-26,480,10,0,7);x.arc(cx+26,480,10,0,7);x.fill();x.fillRect(cx-20,530,40,6)};fc(250,'#e9a779','#2a1712');fc(450,'#f2c39c','#c6862a');x.fillStyle='#1fa68f';x.fillRect(180,590,140,100);x.fillStyle='#f07fa8';x.fillRect(380,590,140,100)}),.15))}S.add(CARD);
'''
shots=r'''
const LK=(x,y,z,a,b,c,f,t)=>{const dx=x-a,dy=y-b,dz=z-c,d=Math.hypot(dx,dy,dz),n=d<6?d+(6-d)*.55:d,k=n/d;look(a+dx*k,b+dy*k,c+dz*k,a,b,c,f,t)};
const me=(x,z,ry=0)=>{P(C.me,x,0,z,ry);F(C.me,{lid:.6})};
const WV=(c,t,s='r')=>up(c,t,1,s);
const X={
wave(t,u,p){st('st','warm');me(0,1.6);WV(C.me,t);F(C.me,{lid:.55,mood:.6});P(C.gi,.6,0,8.2,Math.PI);WV(C.gi,t,'l');F(C.gi,{mood:1,lid:.1});LK(.4,2.3,lp(5.0,4.2,p),.2,2.1,1.6,42,t)},
behind(t,u,p){st('st','warm');me(0,1.6);WV(C.me,t);P(C.ty,-.4,0,-1.6,0);WV(C.ty,t);F(C.ty,{mood:1,lid:.1});const k=es(Math.min(1,u/.8));LK(lp(0,1.6,k),2.6,lp(5.4,6.4,k),lp(0,-.4,k),2.1,lp(1.6,-.6,k),44,t)},
tyler(t,u,p){st('st','warm');P(C.gi,0,0,8.2,Math.PI);WV(C.gi,t,'l');F(C.gi,{m:vol('g1',t),mood:1,lid:.05,b:.5});LK(0,2.5,lp(4.6,5.2,p),0,2.3,8.2,40,t)},
cant(t,u,p){st('st','cool');me(0,1.6);WV(C.me,t);F(C.me,{lid:.5,b:.8});LK(0,2.4,lp(4.2,3.6,p),0,2.4,1.6,40,t)},
weird(t,u,p){st('st','drama');me(0,1.6);WV(C.me,t*1.4);F(C.me,{lid:.45,b:.9,lx:.4});LK(.6,2.5,lp(3.0,2.6,p),0,2.5,1.6,40,t)},
keep(t,u,p){st('st','warm');me(0,1.6);WV(C.me,t);up(C.me,t,1,'l');F(C.me,{lid:.5,mood:.5});P(C.ty,-.4,0,-1.6,0);WV(C.ty,t);LK(3.4,2.8,lp(7.4,6.8,p),0,2.0,.4,44,t)},
walking(t,u,p){st('st','warm');P(C.gi,lp(.6,.3,p),0,lp(8.2,6.4,p),Math.PI);walkc(C.gi,t,.6);F(C.gi,{mood:1,lid:.1});LK(-1.4,2.4,lp(3.2,2.4,p),.3,2.1,7.2,42,t)},
you(t,u,p){st('st','warm');me(0,lp(1.6,3.0,p));walkc(C.me,t,.6);WV(C.me,t);LK(1.4,2.5,lp(7.6,7.0,p),0,2.1,2.3,42,t)},
tylerwalk(t,u,p){st('st','warm');P(C.ty,-.4,0,lp(-1.0,1.2,p),0);walkc(C.ty,t,.6);WV(C.ty,t,'l');F(C.ty,{mood:1,lid:.1});LK(-.6,2.5,lp(5.6,5.2,p),-.4,2.1,.2,42,t)},
first(t,u,p){st('st','warm');const k=es(p);me(lp(-1.4,-.5,k),4.9,Math.PI/2);walkc(C.me,t*1.6,1);P(C.gi,.7,0,4.9,-Math.PI/2);F(C.gi,{lid:.2});P(C.ty,-3.6,0,lp(1.4,3.0,k),.6);walkc(C.ty,t,.5);LK(0,2.6,10.4,-.6,2.0,4.6,44,t)},
hug(t,u,p){st('st','warm');me(-.4,4.9,.75);P(C.gi,.4,0,4.9,-.75);const a=C.me.userData.L;a.l.rotation.set(-1.4,0,-.5);a.r.rotation.set(-1.4,0,.5);F(C.me,{lid:.75,mood:1});F(C.gi,{lid:-.1,b:.9});LK(.4,2.6,lp(8.2,7.6,p),0,2.2,4.9,40,t)},
um(t,u,p){st('st','warm');P(C.gi,.4,0,4.9,-.45);F(C.gi,{m:vol('g2',t),lid:-.05,b:.9,lx:-.7});LK(.8,2.45,lp(6.6,6.2,p),.4,2.3,4.9,40,t)},
long(t,u,p){st('st','warm');me(-.35,4.9,.45);up(C.me,t,0);F(C.me,{m:vol('y1',t),lid:.55,mood:.8,lx:.6});LK(-.8,2.45,lp(6.8,6.3,p),-.35,2.3,4.9,40,t)},
never(t,u,p){st('st','cool');me(-.35,4.9,Math.PI/2-.3);P(C.gi,.45,0,4.9,-Math.PI/2+.3);F(C.gi,{lid:.0,b:.9});F(C.me,{lid:.6,mood:.6});LK(0,2.8,lp(8.6,8.0,p),0,2.1,4.9,44,t)},
standing(t,u,p){st('st','cool');P(C.ty,-2.2,0,3.4,.4);F(C.ty,{lid:.25,b:.7});C.ty.userData.L.r.rotation.z=.5;C.ty.userData.L.l.rotation.z=-.5;me(-.35,4.9,Math.PI/2-.3);P(C.gi,.45,0,4.9,-Math.PI/2+.3);LK(-3.4,2.6,lp(7.4,6.8,p),-1.2,2.1,4.2,44,t)},
who(t,u,p){st('st','warm');P(C.ty,-1.1,0,4.4,.9);up(C.ty,t,.2,'l');F(C.ty,{m:vol('k1',t),lid:.1,b:.8,lx:.6});LK(-.2,2.45,lp(7.4,6.9,p),-1.1,2.3,4.4,40,t)},
tylerme(t,u,p){st('st','warm');me(-.2,4.9,-.4);F(C.me,{m:vol('y2',t),lid:.62,lx:-.5});LK(-.2,2.45,lp(7.0,6.6,p),-.2,2.35,4.9,38,t)},
toldtyler(t,u,p){st('st','drama');me(.2,4.9,-.6);P(C.ty,-1.1,0,4.4,.9);F(C.ty,{lid:.0,b:.9});F(C.me,{lid:.6});LK(-.4,2.6,lp(8.6,8.0,p),-.4,2.1,4.6,42,t)},
two(t,u,p){st('st','warm');TG[0].visible=TG[1].visible=true;me(.7,4.9,0);P(C.ty,-.7,0,4.9,0);F(C.ty,{lid:.25,b:.8,lx:.6});const k=es(Math.min(1,u/.6));LK(0,lp(2.2,1.9,k),lp(8.6,7.6,k),0,lp(2.0,1.6,k),4.9,40,t)},
dinner(t,u,p){st('home','warm');P(C.gi,-1.2,-.42,1.4,Math.PI);P(C.dad,1.2,-.42,1.4,Math.PI);F(C.gi,{mood:1,lid:.1});F(C.dad,{lid:.2});me(0,-1.4,0);P(C.me,0,-.42,-1.4,0);F(C.me,{lid:.6,mood:.6});LK(lp(7.8,7.2,p),4.4,3.4,0,1.8,0,44,t)},
wrong(t,u,p){st('home','warm');P(C.me,0,-.42,-1.4,0);F(C.me,{lid:.6,mood:1});TG[0].visible=true;LK(0,2.15,lp(1.4,1.0,p),0,1.95,-1.4,40,t)},
dad(t,u,p){st('home','warm');P(C.dad,.4,0,-1.4,-.3);const a=C.dad.userData.L;a.l.rotation.set(-1.4,0,-.5);a.r.rotation.set(-1.4,0,.5);P(C.me,-.4,0,-1.4,.3);F(C.dad,{lid:.85,mood:1});F(C.me,{lid:.6,b:.7});LK(0,2.6,lp(3.6,3.0,p),0,2.2,-1.4,42,t)},
watch(t,u,p){st('home','warm');P(C.me,0,0,2.2,0);WATCH.visible=true;const a=C.me.userData.L.l;a.rotation.set(-1.4,0,-.15);F(C.me,{lid:.6,lx:-.4,ly:.5});look(-.1,2.1,lp(4.6,4.2,p),-.4,1.6,2.8,40,t)},
ohio(t,u,p){st('ohio','cool');BAG.visible=true;P(C.ty,lp(-3,2,p),0,0,Math.PI/2);walkc(C.ty,t,.4);BAG.visible=true;F(C.ty,{lid:.35,b:.7});LK(1.2,2.6,8.0,1.6,2.2,-1.6,44,t)},
card(t,u,p){st('home','warm');CARD.visible=true;CARD.position.set(0,2.2,-3.6);CARD.rotation.set(0,0,Math.sin(t)*.02);look(0,2.2,lp(.2,-.4,es(p)),0,2.2,-3.6,40,t)},
years(t,u,p){st('st','cool');me(lp(-2.4,-.6,p),1.6,Math.PI/2);walkc(C.me,t,.5);WATCH.visible=true;P(C.mom,1.0,0,8.2,Math.PI);WV(C.mom,t,'l');F(C.mom,{mood:1,lid:.1});LK(-4.2,2.8,lp(-1.8,-1.2,p),0,2.0,5,44,t)},
dont(t,u,p){st('st','cool');me(lp(-.4,.4,p),1.6,.8);walkc(C.me,t,.5);F(C.me,{lid:.62,lx:.8});WATCH.visible=true;LK(-.4,2.4,lp(4.6,4.2,p),0,2.2,1.6,40,t)},
lesson(t,u,p){st('st','warm');me(.4,1.6,.2);F(C.me,{lid:.66,mood:1});WATCH.visible=true;LK(.4,2.45,lp(3.6,3.1,p),.4,2.35,1.6,38,t)},
mom(t,u,p){st('st','drama');P(C.mom,1.0,0,8.2,Math.PI);WV(C.mom,t,'l');F(C.mom,{mood:1,lid:.05,b:.5});const k=es(Math.min(1,u/.6));LK(1.0,2.5,lp(3.6,5.2,k),1.0,2.3,8.2,lp(54,40,k),t)},
momtyler(t,u,p){st('st','warm');P(C.mom,1.0,0,8.2,Math.PI);F(C.mom,{m:vol('z1',t),lid:.15,b:.6});LK(1.0,2.45,lp(5.6,5.9,p),1.0,2.35,8.2,38,t)},
end(t,u,p){st('st','warm');me(.4,1.6,0);WV(C.me,t);F(C.me,{lid:.62});WATCH.visible=true;TG[0].visible=true;P(C.mom,1.0,0,8.2,Math.PI);WV(C.mom,t,'l');F(C.mom,{mood:1,lid:.1});const k=es(Math.min(1,u/3));LK(lp(.4,3.0,k),lp(2.4,4.2,k),lp(-.6,-3.4,k),.6,lp(2.2,1.6,k),lp(4,5,k),44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0);c.userData.b.rotation.set(0,0,0)}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[WATCH,BAG,CARD,...TG])g.visible=false}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
