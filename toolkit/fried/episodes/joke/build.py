import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("geeked|joke|laughed|not|part|ending|no|knock|looking|back|who|me|silence|linda|cries|whole|records|million|special|hour|walk|award|thank|still|fucking","{n:'#fff',y:'#7dffb0',b:'#ffb04d',k:'#9dd6ff',l:'#ff9df0'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 boss:mk({skin:0xf0b78e,shirt:0xf4f4f4,pants:0x30303a,hair:0x5a4a40,hs:'spike'}),
 co:mk({skin:0xc58a5c,shirt:0x7f9fc4,pants:0x3a3f55,hair:0x1a100c,hs:'mop'}),
 lin:mk({skin:0xf2c39c,shirt:0xb55bb0,pants:0x2b2440,hair:0xc6602a,hs:'long',lash:1,glasses:1}),
 o1:mk({skin:0xf2c39c,shirt:0x4aa35c,pants:0x2c3556,hair:0xe3c08a,hs:'bun',lash:1}),
 o2:mk({skin:0x8a5a3c,shirt:0xf0b429,pants:0x3a3f55,hair:0x120c0c,hs:'spike'})};
{const t=bx(.18,.9,.06,0xd8442f,0,1.05,.46,.01);C.boss.userData.b.add(t)}
const TEAR=[0,1].map(i=>{const m=sp(.08,M(0x8fd8ff,.1,.6),i?.32:-.32,0,.8,1,1.4,1);C.lin.userData.hd.add(m);return m});
const PHONE=new THREE.Group();{PHONE.add(bx(.5,.9,.06,0x16161c,0,0,0,.06));const s=pic(.44,.82,tex(176,328,(x,w,h)=>{x.fillStyle='#2a2a33';x.fillRect(0,0,w,h);x.fillStyle='#ff3030';x.beginPath();x.arc(30,30,12,0,7);x.fill();x.fillStyle='#fff';x.font='26px Anton';x.fillText('REC',50,40)}),.6);s.position.z=.04;PHONE.add(s)}S.add(PHONE);
'''
sets=r'''
{const g=mkset('off',0xd9dccf,0x8a8f96,-4.2);for(let i=0;i<5;i++)g.add(bx(2.2,1.4,.12,M(0x9fd0ee,.2,.35),-6+i*3,4.2,-4.15,.02));
 for(const x of[-4.5,4.5]){g.add(bx(2.6,.12,1.4,0xe8e0cc,x,1.5,-2.6,.02),bx(.12,1.5,1.3,0xb0a890,x-1.2,.75,-2.6,.01),bx(.12,1.5,1.3,0xb0a890,x+1.2,.75,-2.6,.01),bx(1.1,.75,.08,0x22252e,x,2.05,-2.9,.03),bx(.6,.04,.3,0x22252e,x,1.58,-2.5,.01))}
 g.add(cp(.4,1.6,0xe8f4ff,0,.8,-3.4),cp(.32,.8,M(0x8fd8ff,.1,.3),0,2.0,-3.4));sign(g,'SYNERGY INC','#2f3f6a',0,6.2,-4.1,4.4,.9,.5)}
{const g=mkset('stage',0x7a3226,0x2a1e1a,-4.2);const br=pic(26,14,tex(1024,560,(x,w,h)=>{x.fillStyle='#7a3226';x.fillRect(0,0,w,h);x.strokeStyle='#4a1e16';x.lineWidth=4;for(let r=0;r<20;r++){x.beginPath();x.moveTo(0,r*28);x.lineTo(w,r*28);x.stroke();for(let c=0;c<26;c++){const X_=c*40+(r%2)*20;x.beginPath();x.moveTo(X_,r*28);x.lineTo(X_,r*28+28);x.stroke()}}}),.1);br.position.set(0,7,-4.15);g.add(br);
 g.add(bx(12,.6,5,0x3a2a24,0,.3,-1.8,.04));const st_=new THREE.Group();st_.add(cp(.04,2.4,0x22252e,0,1.2,0),cp(.3,.05,0x22252e,0,.02,0),sp(.13,M(0x333,.3,0,.6),0,2.5,0,1,1.3,1));st_.position.set(0,.6,-.8);g.add(st_);
 sign(g,'KNOCK KNOCK','#d8442f',0,5.6,-4.0,5.4,1.2,1.4);sign(g,'ONE HOUR SPECIAL','#16161c',0,4.4,-4.0,3.4,.5,.8)}
{const g=mkset('award',0x2a2440,0x3a3050,-4.2);g.add(bx(1.8,1.6,1.0,0x8a5a36,0,.8,-1.4,.05),bx(14,.4,6,0x4a3a60,0,.2,-1.6,.03));for(const x of[-7,-5.4,5.4,7])g.add(cp(.6,9,M(0xd9a52e,.5,.15),x,4.5,-4.0));sign(g,'BEST COMEDY SPECIAL','#16161c',0,5.8,-3.8,6,1,.9)}
const TROPHY=new THREE.Group();{const gd=M(0xffd23e,.15,.5,.9);TROPHY.add(cp(.25,.3,gd,0,.15,0),cp(.08,.5,gd,0,.55,0),cp(.35,.6,gd,0,1.0,0),sp(.18,gd,-.42,1.05,0,.5,1,.3),sp(.18,gd,.42,1.05,0,.5,1,.3));TROPHY.children[2].geometry=new THREE.CylinderGeometry(.42,.18,.65,20)}S.add(TROPHY);
let VW=0;const VTX=document.createElement('canvas');VTX.width=600;VTX.height=260;const VT=new THREE.CanvasTexture(VTX);VT.colorSpace=THREE.SRGBColorSpace;
const VIEWS=mesh(new THREE.PlaneGeometry(3.2,1.4),new THREE.MeshBasicMaterial({map:VT}));S.add(VIEWS);
const drawV=(n)=>{const x=VTX.getContext('2d');x.fillStyle='#16161c';x.fillRect(0,0,600,260);x.fillStyle='#ff3040';x.beginPath();x.roundRect(30,30,120,84,18);x.fill();x.fillStyle='#fff';x.beginPath();x.moveTo(75,50);x.lineTo(115,72);x.lineTo(75,94);x.fill();x.font='78px Anton';x.fillText(Math.floor(n).toLocaleString('en-US'),168,104);x.fillStyle='#aab';x.font='54px Poppins, sans-serif';x.fillText('views',175,200);VT.needsUpdate=true};
'''
shots=r'''
const LK=(x,y,z,a,b,c,f,t)=>{const dx=x-a,dy=y-b,dz=z-c,d=Math.hypot(dx,dy,dz),n=d<6?d+(6-d)*.55:d,k=n/d;look(a+dx*k,b+dy*k,c+dz*k,a,b,c,f,t)};
const lol=(c,t,k=1)=>{const w=c.userData;w.b.position.y=Math.abs(Math.sin(t*14+c.id))*.08*k;w.b.rotation.z=Math.sin(t*7+c.id)*.05*k;F(c,{m:.4+Math.abs(Math.sin(t*14+c.id))*.5*k,mood:1,lid:.5})};
const crowd=(t,l=1,me=1)=>{[[C.boss,-1.6,0,.35],[C.co,-.4,-.9,.1],[C.lin,.8,-1.0,-.15],[C.o1,2.0,-.3,-.4],[C.o2,-2.8,-.6,.5]].forEach(([c,x,z,r])=>{P(c,x,0,z,r);if(l)lol(c,t);else F(c,{lid:.1})});if(me){P(C.me,1.0,0,1.2,-.25)}};
const X={
laugh(t,u,p){st('off','warm');crowd(t);lol(C.me,t,u>1.4?1:0);F(C.me,{m:u>1.4?.5+Math.abs(Math.sin(t*14))*.4:0,mood:u>1.4?1:0,lid:.62});LK(0,3.0,lp(9.4,8.6,p),0,2.1,-.3,44,t)},
didnot(t,u,p){st('off','cool');P(C.me,0,0,0,0);lol(C.me,t,.6);F(C.me,{m:.5,mood:1,lid:.64});LK(0,2.4,lp(2.8,2.3,es(p)),0,2.3,0,38,t)},
whatpart(t,u,p){st('off','warm');P(C.boss,0,0,0,.3);F(C.boss,{m:vol('b1',t),lid:.2,mood:.8,lx:.5});up(C.boss,t,.2,'l');LK(-.3,2.45,lp(2.6,2.3,p),0,2.3,0,38,t)},
ending(t,u,p){st('off','warm');P(C.me,0,0,0,-.2);F(C.me,{m:vol('y1',t),lid:.62,lx:-.4,mood:.3});LK(.2,2.4,lp(2.5,2.2,p),0,2.3,0,38,t)},
noend(t,u,p){st('off','cool');crowd(t,0);[C.boss,C.co,C.lin,C.o1,C.o2].forEach(c=>F(c,{lid:.05,b:.6}));F(C.me,{lid:.62});LK(0,2.9,lp(8.6,8.0,p),0,2.1,-.3,44,t)},
knockjoke(t,u,p){st('off','warm');P(C.boss,0,0,0,.3);F(C.boss,{m:vol('b2',t),lid:.1,b:.5,lx:.5});LK(-.3,2.45,lp(2.4,2.1,p),0,2.3,0,38,t)},
looking(t,u,p){st('off','drama');crowd(t,0);[C.boss,C.co,C.lin,C.o1,C.o2].forEach(c=>{F(c,{lid:.02,b:.7,lx:.4});c.userData.hd.rotation.y=.35});F(C.me,{lid:.64});const k=es(p);LK(lp(-1,1.0,k),2.6,lp(7.2,3.6,k),lp(0,1.0,k),2.3,lp(-.4,1.2,k),44,t)},
tellit(t,u,p){st('off','drama');P(C.boss,0,0,0,.3);F(C.boss,{m:vol('b3',t),lid:.1,mood:.5,lx:.5});C.boss.userData.L.r.rotation.set(0,0,1.3);LK(-.3,2.45,lp(2.6,2.2,p),0,2.3,0,38,t)},
knock(t,u,p){st('off','warm');P(C.me,0,0,0,0);F(C.me,{m:vol('y2',t),lid:.62});const a=C.me.userData.L.r;a.rotation.set(-1.4,0,.2+Math.abs(Math.sin(t*12))*.2);LK(0,2.4,lp(2.6,2.3,p),0,2.3,0,38,t)},
who(t,u,p){st('off','warm');P(C.co,0,0,0,-.2);F(C.co,{m:vol('k1',t),lid:.15,b:.6,lx:-.4});LK(.2,2.45,lp(2.4,2.1,p),0,2.3,0,38,t)},
dontknow(t,u,p){st('off','drama');P(C.me,0,0,0,0);F(C.me,{lid:.64,lx:Math.sin(t*3)*.7});LK(0,2.4,lp(2.6,2.0,es(p)),0,2.3,0,36,t)},
me(t,u,p){st('off','drama');P(C.me,0,0,0,0);F(C.me,{m:vol('y3',t),lid:.64});LK(0,2.35,lp(2.0,1.8,p),0,2.3,0,34,t)},
silence(t,u,p){st('off','cool');crowd(t,0);[C.boss,C.co,C.lin,C.o1,C.o2].forEach(c=>F(c,{lid:.05}));F(C.me,{lid:.64});LK(0,3.4,lp(10.5,10.2,p),0,2.1,-.3,44,t)},
linda(t,u,p){st('off','warm');P(C.lin,0,0,0,0);const k=Math.min(1,u/.6);lol(C.lin,t,k);TEAR.forEach((m,i)=>{m.visible=u>.8;const q=((t*1.4+i*.5)%1);m.position.y=.3-q*1.1});LK(0,2.5,lp(4.0,3.0,es(p)),0,2.25,0,40,t)},
ohmygod(t,u,p){st('off','warm');P(C.lin,0,0,0,0);lol(C.lin,t,1.3);F(C.lin,{m:Math.max(vol('l1',t),.4),mood:1,lid:.6});C.lin.userData.L.r.rotation.set(0,0,2.2);TEAR.forEach((m,i)=>{m.visible=true;const q=((t*1.6+i*.5)%1);m.position.y=.3-q*1.1});LK(0,2.45,lp(2.6,2.3,p),0,2.3,0,38,t)},
office(t,u,p){st('off','warm');crowd(t,1);lol(C.me,t,.3);F(C.me,{lid:.64,mood:.2});TEAR.forEach(m=>m.visible=true);LK(0,3.2,lp(10,9,p),0,2.1,-.3,44,t)},
record(t,u,p){st('off','warm');crowd(t,1,0);P(C.me,0,0,.4,0);F(C.me,{lid:.64});PHONE.visible=true;PHONE.position.set(.75,1.55,3.2+Math.sin(t*9)*.02);PHONE.rotation.set(0,Math.PI,Math.sin(t*5)*.04);LK(.3,2.6,lp(5.4,5.0,p),.1,2.2,.6,40,t)},
views(t,u,p){st('stage','drama');sets.stage.visible=false;VIEWS.visible=true;VIEWS.position.set(0,2.4,0);drawV(4e6*Math.min(1,Math.pow(u/1.3,2)));look(0,2.4,lp(5.6,5.0,es(p)),0,2.4,0,42,t)},
special(t,u,p){st('stage','drama');P(C.me,0,.6,-.6,0);F(C.me,{lid:.64});const k=es(p);LK(0,lp(3.8,3.2,k),lp(10,8.4,k),0,2.8,-1,44,t)},
hour(t,u,p){st('stage','drama');P(C.me,0,.6,-.6,0);F(C.me,{lid:.64,ly:-.2});LK(0,3.2,lp(4.6,4.2,p),0,3.0,-.6,40,t)},
walkoff(t,u,p){st('stage','drama');const k=Math.max(0,u-.9);P(C.me,lp(0,6,Math.min(1,k/1.2)),.6,-.6,k>0?Math.PI/2:0);if(k>0)walkc(C.me,t);F(C.me,{m:u<.9?vol('c4',t)*0:0,lid:.64});LK(0,3.4,lp(8.4,8.0,p),.4,2.9,-.8,44,t)},
award(t,u,p){st('award','warm');P(C.me,0,.4,-1.0,0);F(C.me,{lid:.64});TROPHY.visible=true;const k=es(Math.min(1,u/.5));TROPHY.position.set(1.0,lp(.6,1.25,k),-.5);LK(0,3.2,lp(7.2,6.4,p),0,2.6,-1,44,t)},
thanks(t,u,p){st('award','warm');P(C.me,0,.4,-1.0,0);F(C.me,{m:vol('y4',t),lid:.64});TROPHY.visible=true;TROPHY.position.set(1.0,1.25,-.5);LK(.1,2.75,lp(2.6,2.3,p),.1,2.6,-1.0,38,t)},
end(t,u,p){st('off','warm');crowd(t,1,0);P(C.me,1.0,0,1.2,-.25);lol(C.me,t,.7);F(C.me,{m:.5,mood:1,lid:.64});TROPHY.visible=true;TROPHY.position.set(1.9,1.0,1.5);const k=es(Math.min(1,u/3));LK(lp(1,0,k),lp(2.5,3.6,k),lp(3.8,11,k),lp(1,0,k),lp(2.3,2.2,k),lp(1.2,-.3,k),44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);c.rotation.set(0,0,0);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0);c.userData.b.rotation.set(0,0,0);c.userData.b.position.y=0}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[PHONE,TROPHY,VIEWS,...TEAR])g.visible=false}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
