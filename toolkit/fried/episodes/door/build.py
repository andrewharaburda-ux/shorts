import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("geeked|door|far|lot|jogging|cool|ninety|mile|ten|shaking|line|band|couch|all|here|yeah|not|doorman|hat|big|years|wedding|plaque|best|inside|store|finally|sweetie|problem|go|shut|automatic|always|guy|anyway","{n:'#fff',y:'#7dffb0',o:'#ff9df0',m:'#ffb04d'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 old:mk({skin:0xf0c4a6,shirt:0xb55bb0,pants:0x4a3a5a,hair:0xe9e2d8,hs:'bun',lash:1,glasses:1}),
 mgr:mk({skin:0xc58a5c,shirt:0x3b4a6b,pants:0x2a3248,hair:0x1a100c,hs:'spike',jacket:0xd8442f}),
 bride:mk({skin:0xf2c39c,shirt:0xf6f4ee,pants:0xf6f4ee,hair:0xc6862a,hs:'long',lash:1}),
 cg1:mk({skin:0x8b5638,shirt:0x4aa35c,pants:0x2c3556,hair:0x120c0c,hs:'none'}),cg2:mk({skin:0xf2c39c,shirt:0xf07f3c,pants:0x3d3d55,hair:0x5a3a24,hs:'mop'})};
const LN=[],BD=[];{const sk=[0xf2c39c,0xc58a5c,0x6f4229,0xe0a070],hr=[0x3a2416,0xc6862a,0x1a100c,0x9a9a9a],hs=['mop','long','spike','bun'];
 for(let i=0;i<4;i++){const c=mk({skin:sk[i],shirt:[0x3f8fd0,0xf0b429,0xd8442f,0x4aa35c][i],pants:0x2c3556,hair:hr[i],hs:hs[i],lash:hs[i]=='long'||hs[i]=='bun'?1:0});LN.push(c);C['l'+i]=c}
 for(let i=0;i<5;i++){const c=mk({skin:sk[(i+1)%4],shirt:0xd8442f,pants:0xf4f1ea,hair:0x1a100c,hs:'none',jacket:0xf0b429});const h=c.userData.hd;const t=mesh(new THREE.CylinderGeometry(.62,.66,1.1,24),M(0xd8442f,.5));t.position.set(0,1.95,0);h.add(t,sp(.16,M(0xf4f1ea,.6),0,2.6,0));BD.push(c);C['b'+i]=c}}
{const tg=pic(.34,.13,tex(256,96,(x,w,h)=>{x.fillStyle='#f4f1ea';x.fillRect(0,0,w,h);x.fillStyle='#1c1c26';x.font='60px Anton';x.textAlign='center';x.fillText('MANAGER',w/2,74)}));tg.position.set(.22,1.12,.47);C.mgr.userData.b.add(tg);
 const h=C.bride.userData.hd;const v=mesh(new THREE.SphereGeometry(1.05,24,16,0,6.283,0,1.6),M(0xffffff,.4));v.material.transparent=true;v.material.opacity=.55;v.position.set(0,.85,-.08);h.add(v)}
const HAT=new THREE.Group();{const c=mesh(new THREE.CylinderGeometry(1.15,1.2,.9,30),M(0x26304a,.5));c.position.y=.45;const b=mesh(new THREE.CylinderGeometry(1.3,1.3,.12,30),M(0x1c1c26,.4));b.position.set(0,.06,.25);HAT.add(c,b,bx(.5,.3,.05,0xd9a52e,0,.45,1.17,.03))}C.me.userData.hd.add(HAT);HAT.position.set(0,1.1,0);
const BEARD=new THREE.Group();{const bm=M(0xc9c5bd,.8);for(let i=0;i<9;i++){const a=-1+i/8*2;BEARD.add(sp(.2,bm,Math.sin(a)*.62,.22-Math.cos(a)*.18-(1-Math.abs(a))*.28,.62+Math.cos(a)*.22))}BEARD.add(sp(.3,bm,0,-.12,.78,1.1,1.2,.7),sp(.12,bm,-.16,.42,.92,1.4,.6,.6),sp(.12,bm,.16,.42,.92,1.4,.6,.6))}C.me.userData.hd.add(BEARD);
const DRUM=[];for(const c of BD.slice(0,3)){const d=mesh(new THREE.CylinderGeometry(.42,.42,.5,20),M(0xf4f1ea,.4));d.rotation.x=Math.PI/2;d.position.set(0,.9,.65);c.userData.b.add(d);DRUM.push(d)}
'''
sets=r'''
{const g=mkset('lot',0x9fd0ee,0x5a5e66,-4.2);
 g.add(bx(26,7,.5,0xb8553e,0,3.5,-3.2,.02),bx(3.4,4,.55,0x16161c,0,2,-3.15,.01),bx(26,.3,.7,0x8a3a2a,0,7,-3.1,.02));for(const x of[-1.8,1.8])g.add(bx(.25,4.2,.7,0x9aa0aa,x,2.1,-2.9,.04));g.add(bx(3.85,.3,.7,0x9aa0aa,0,4.15,-2.9,.04));
 for(const x of[-6.5,6.5]){g.add(bx(4,3,.1,M(0x9fd0ee,.15,.25),x,2.4,-2.92,.02));g.add(bx(4.2,.2,.3,0x9aa0aa,x,.85,-2.85,.02))}
 sign(g,'STORE','#2f6a4a',0,5.55,-2.84,4.6,1.3,.6);
 g.add(bx(.5,.18,.12,0x2b3140,0,4.45,-2.72,.02),sp(.06,M(0x3fd06a,.2,1.4),.12,4.45,-2.65));
 g.add(bx(40,.2,70,0x3f434a,0,-.1,30,.02),bx(200,80,.4,0x9fd0ee,0,20,62,.02),sp(4,M(0xfff0a0,.3,1.5),20,30,60));
 for(let r=0;r<4;r++)for(let i=-3;i<=3;i++)g.add(bx(.14,.03,4.2,0xf4f1ea,i*3.2,.01,6+r*10,.005));
 for(let i=0;i<8;i++){const t=mesh(new THREE.ConeGeometry(2.2,6,10),M(0x3f9a4a,.7));t.position.set(-24+i*7,3,58);g.add(t)}}
const CARS=[];for(let i=0;i<8;i++){const c=car([0xd8442f,0x3f8fd0,0xf0b429,0xf4f1ea,0x4aa35c,0x2b2b35][i%6],0);c.rotation.y=Math.PI/2;c.scale.setScalar(.8);c.position.set((i%2?1:-1)*(4.8+(i%3)*3.2),0,6+Math.floor(i/2)*10);CARS.push(c)}
const GLS=M(0xa8d4ee,.08,.25);GLS.transparent=true;GLS.opacity=.62;
const DL=new THREE.Group(),DR=new THREE.Group();for(const d of[DL,DR]){d.add(bx(1.62,3.9,.08,GLS,0,1.95,0,.01),bx(1.66,.12,.12,0x5a606a,0,3.9,0,.02),bx(1.66,.12,.12,0x5a606a,0,.06,0,.02),bx(.12,3.9,.12,0x5a606a,.78,1.95,0,.02),bx(.12,3.9,.12,0x5a606a,-.78,1.95,0,.02));S.add(d)}
{const st=pic(1.1,.42,tex(512,196,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#d8442f';x.font='62px Anton';x.textAlign='center';x.fillText('AUTOMATIC',w/2,86);x.fillText('DOOR',w/2,160)}),.5);st.position.set(0,2.4,.06);DL.add(st)}
const door=(o,r=o)=>{DL.visible=DR.visible=true;DL.position.set(-.8-o*1.5,0,-2.78);DR.position.set(.8+r*1.5,0,-2.78)};
const COUCH=new THREE.Group();COUCH.add(bx(3.0,.7,1.1,0x7a4a8a,0,.35,0,.2),bx(3.0,.9,.3,0x7a4a8a,0,1.0,-.45,.15),bx(.35,.6,1.1,0x6a3a7a,-1.4,.75,0,.12),bx(.35,.6,1.1,0x6a3a7a,1.4,.75,0,.12));S.add(COUCH);
const PLQ=new THREE.Group();{PLQ.add(bx(1.5,1.1,.1,0x6a4426,0,0,0,.04));const p=pic(1.25,.85,tex(400,272,(x,w,h)=>{x.fillStyle='#d9a52e';x.fillRect(0,0,w,h);x.fillStyle='#3a2a10';x.font='44px Anton';x.textAlign='center';x.fillText('DOORMAN',w/2,80);x.fillText('OF THE',w/2,140);x.fillText('DECADE',w/2,200)}),.6);p.position.z=.06;PLQ.add(p)}S.add(PLQ);
const CAL=new THREE.Group();S.add(CAL);const calT=[2027,2028,2029,2030,2031,2032,2033].map(y=>tex(300,300,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#d8442f';x.fillRect(0,0,w,80);x.fillStyle='#fff';x.font='56px Anton';x.textAlign='center';x.fillText('YEAR',w/2,62);x.fillStyle='#1c1c26';x.font='120px Anton';x.fillText(String(y),w/2,230)}));const calP=pic(1.4,1.4,calT[0],.6);CAL.add(calP);
const SNOW=new THREE.Group();for(let i=0;i<60;i++)SNOW.add(sp(.06,M(0xffffff,.4,.6),(rnd(i)-.5)*12,rnd(i+1)*8,(rnd(i+2)-.5)*6));S.add(SNOW);
const LEAF=new THREE.Group();for(let i=0;i<30;i++)LEAF.add(bx(.14,.02,.1,[0xd8742a,0xc94a2a,0xe8b23a][i%3],(rnd(i+7)-.5)*12,rnd(i+8)*8,(rnd(i+9)-.5)*6,.01));S.add(LEAF);
const CAKE=new THREE.Group();CAKE.add(mesh(new THREE.CylinderGeometry(.6,.6,.5,24),M(0xfff4e6,.5)),mesh(new THREE.CylinderGeometry(.42,.42,.45,24),M(0xfff4e6,.5)));CAKE.children[0].position.y=.25;CAKE.children[1].position.y=.72;S.add(CAKE);
'''
shots=r'''
const hold=(t,shake=0,x=2.1)=>{door(1,.55);P(C.me,x,0,-2.15,-.35);const a=C.me.userData.L.l;a.rotation.set(-.35,0,-1.25+(shake?Math.sin(t*40)*.06:0));a.scale.set(1,1.35,1);F(C.me,{lid:.6})};
const lotCars=()=>CARS.forEach(c=>c.visible=true);
const far=(c,z,t,k=.25)=>{P(c,0,0,z,Math.PI);walkc(c,t,k);F(c,{lid:.2,mood:1})};
const X={
door(t,u,p){st('lot','warm');lotCars();hold(t);F(C.me,{lid:.6,lx:.3});far(C.old,lp(30,29,p),t);look(lp(2.8,2.4,p),2.8,lp(5.4,4.6,p),.9,2.0,-2.4,44,t)},
lot(t,u,p){st('lot','warm');lotCars();far(C.old,30,t);look(1.6,2.4,-1.2,0,1.2,30,lp(30,18,es(p)),t)},
jog(t,u,p){st('lot','warm');lotCars();P(C.old,0,0,29.6-u*.2,Math.PI);const w=C.old.userData;w.L.l.rotation.x=Math.sin(t*10)*.9;w.L.r.rotation.x=-Math.sin(t*10)*.9;w.b.position.y=Math.abs(Math.sin(t*10))*.08;F(C.old,{lid:.15,mood:1});look(0,2.4,24.6,0,2.0,29.4,40,t)},
havent(t,u,p){st('lot','warm');lotCars();P(C.old,0,0,29.4,Math.PI);walkc(C.old,t,.5);up(C.old,t,1,'l');F(C.old,{m:vol('o1',t),lid:.1,mood:1,b:.5});look(0,2.4,25.4,0,2.3,29.4,40,t)},
cool(t,u,p){st('lot','warm');hold(t);F(C.me,{m:vol('y1',t),lid:.6,lx:.2});look(2.0,2.45,lp(1.8,1.3,p),2.1,2.3,-2.15,42,t)},
notcool(t,u,p){st('lot','cool');lotCars();hold(t);far(C.old,29,t);look(4.4,3.0,6.0,1.0,1.8,-2,44,t)},
ninety(t,u,p){st('lot','warm');lotCars();P(C.old,0,0,28.8,Math.PI);walkc(C.old,t,.4);F(C.old,{lid:.25,mood:1});look(0,2.4,lp(25.2,25.8,p),0,2.3,28.8,40,t)},
mile(t,u,p){st('lot','warm');lotCars();P(C.old,0,0,28.6-u*.1,Math.PI);walkc(C.old,t*.6,.6);F(C.old,{lid:.25,mood:1});look(-2.0,2.2,lp(25.2,25.8,p),0,1.8,28.6,42,t)},
ten(t,u,p){st('lot','cool');lotCars();hold(t);CAL.visible=false;const k=es(p);light(k>.5?'night':'warm');far(C.old,28,t);look(4.6,3.2,6.4,1.0,1.8,-2,44,t)},
arm(t,u,p){st('lot','drama');hold(t,1);look(2.6,1.9,lp(-.2,-.6,p),1.2,1.5,-2.4,40,t)},
line(t,u,p){st('lot','warm');lotCars();far(C.old,26,t);LN.forEach((c,i)=>{P(c,(i%2-.5)*.6,0,27.5+i*1.5,Math.PI);sway(c,t+i);F(c,{lid:.3})});look(1.6,2.4,-1.2,0,1.6,28,lp(20,17,p),t)},
band(t,u,p){st('lot','warm');lotCars();BD.forEach((c,i)=>{P(c,(i-2)*1.4,0,30+Math.sin(i)*.3,Math.PI);walkc(c,t+i*.2,.4);c.userData.b.position.y=Math.abs(Math.sin(t*8+i))*.12;F(c,{lid:.2,mood:.8})});look(0,2.6,23.6,0,2.4,30,44,t)},
couch(t,u,p){st('lot','warm');lotCars();COUCH.visible=true;COUCH.position.set(0,1.3,30);COUCH.rotation.y=Math.PI/2*0;P(C.cg1,-1.8,0,30,Math.PI/2);P(C.cg2,1.8,0,30,-Math.PI/2);[C.cg1,C.cg2].forEach(c=>{up(c,t,.2);up(c,t,.2,'l');F(c,{lid:.4,b:.7});walkc(c,t,.3)});look(0,3.0,23.8,0,2.0,30,44,t)},
all(t,u,p){st('lot','warm');hold(t);const q=[C.old,...LN,C.cg1,C.cg2,...BD.slice(0,3)];q.forEach((c,i)=>{const z=lp(6,-6,((u*.9+i*.55)%5)/5);P(c,.2+(i%2)*.4-.2,0,z,Math.PI);walkc(c,t+i,.5);F(c,{lid:.3,mood:.5});c.visible=z>-2.4});look(5.0,3.4,7.4,.6,2.0,-1,44,t)},
workhere(t,u,p){st('lot','warm');door(1);P(C.mgr,-.9,0,-1.9,.3);up(C.mgr,t,.5);F(C.mgr,{m:vol('m1',t),lid:.1,mood:1,b:.6});look(-.6,2.6,lp(3.4,2.9,p),-.6,2.4,-1.9,42,t)},
yeah(t,u,p){st('lot','warm');hold(t);F(C.me,{m:vol('y2',t),lid:.6,lx:-.5});look(2.0,2.45,lp(1.8,1.4,p),2.1,2.3,-2.15,42,t)},
donot(t,u,p){st('lot','cool');hold(t);P(C.mgr,-1.2,0,-1.6,.4);F(C.mgr,{lid:.1,mood:1,lx:.6});look(.6,3.0,lp(5.4,4.8,p),.6,2.1,-2,44,t)},
doorman(t,u,p){st('lot','warm');hold(t);HAT.visible=true;HAT.scale.setScalar(.8);HAT.position.y=1.25;look(lp(4.0,3.0,es(p)),3.0,lp(4.0,3.0,es(p)),2.0,2.6,-2.15,42,t)},
hat(t,u,p){st('lot','warm');hold(t);HAT.visible=true;const k=es(Math.min(1,u/.6));HAT.position.y=lp(3.0,.92,k);HAT.scale.setScalar(1);look(2.0,2.8,lp(1.4,1.1,p),2.1,2.6,-2.15,44,t)},
big(t,u,p){st('lot','warm');hold(t);HAT.visible=true;HAT.position.y=.5;HAT.scale.setScalar(1.05);F(C.me,{lid:.6});look(2.0,2.5,lp(1.6,1.3,p),2.1,2.4,-2.15,42,t)},
years(t,u,p){const k=Math.min(6,Math.floor(p*7));st('lot',k%2?'cool':'warm');hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=k>2;BEARD.scale.setScalar(.55+k*.08);CAL.visible=true;CAL.position.set(-1.0,4.0,-2.5);calP.material.map=calT[k];SNOW.visible=k%2==1;LEAF.visible=k%2==0;[SNOW,LEAF].forEach(g=>g.children.forEach((s,i)=>{s.position.y=8-((t*1.4+rnd(i)*8)%8)}));look(1.8,3.2,6.2,.6,2.6,-2.2,44,t)},
wedding(t,u,p){st('lot','warm');hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);P(C.bride,-.6,0,-1.4,.5);const w=C.bride.userData;w.L.l.rotation.set(-1.3,0,.9);w.L.r.rotation.set(-1.3,0,-.9);F(C.bride,{lid:.35,b:.9,lx:.8});CAKE.visible=true;CAKE.position.set(-2.4,0,-1.6);look(.8,3.0,lp(6.0,5.4,p),.6,2.2,-2,44,t)},
plaque(t,u,p){st('lot','warm');door(1);PLQ.visible=true;PLQ.position.set(3.6,3.0,-2.9);look(3.6,3.0,lp(2.6,2.1,es(p)),3.6,3.0,-2.9,40,t)},
best(t,u,p){st('lot','warm');hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);P(C.mgr,-.8,0,-1.6,.35);up(C.mgr,t,1);up(C.mgr,t,1,'l');F(C.mgr,{m:vol('m2',t),lid:.05,mood:1,b:.7});PLQ.visible=true;PLQ.position.set(3.6,3.0,-2.9);look(.8,2.8,lp(5.4,4.8,p),.6,2.3,-2,44,t)},
inside(t,u,p){st('lot','cool');hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);look(lp(.4,.1,p),2.4,lp(3.6,2.4,es(p)),0,2.0,-3.4,44,t)},
store(t,u,p){st('lot','warm');door(1);const k=es(p);look(0,lp(3.0,5.4,k),lp(6.0,4.6,k),0,lp(2.4,5.55,k),-2.84,44,t)},
arrives(t,u,p){st('lot','warm');hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);const k=es(p);P(C.old,0,0,lp(4.0,-1.1,k),Math.PI*(1-k)+0);walkc(C.old,t,.4);F(C.old,{lid:.3,mood:1});look(4.6,3.2,6.6,.6,2.0,-1.6,44,t)},
thanks(t,u,p){st('lot','warm');door(1);P(C.old,0,0,-1.1,.1);up(C.old,t,.3,'l');F(C.old,{m:vol('o2',t),lid:.25,mood:1});look(0,2.45,lp(2.6,2.1,p),0,2.3,-1.1,42,t)},
noprob(t,u,p){st('lot','warm');hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);F(C.me,{m:vol('y3',t),lid:.6,lx:-.5});look(2.0,2.4,lp(1.9,1.5,p),2.1,2.3,-2.15,42,t)},
letgo(t,u,p){st('lot','warm');const k=es(Math.min(1,u/.5));door(1);P(C.me,2.1,0,-2.15,-.35);const a=C.me.userData.L.l;a.rotation.set(-.35*(1-k),0,-1.25*(1-k)-.16*k);a.scale.set(1,lp(1.35,1,k),1);F(C.me,{lid:.6});HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);look(2.6,2.6,lp(2.6,2.2,p),1.6,2.2,-2.3,42,t)},
slides(t,u,p){st('lot','cool');const k=es(Math.min(1,u/.5));door(1-k);P(C.me,2.1,0,-2.15,-.35);F(C.me,{lid:.6,lx:-.6});HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);look(.8,2.8,5.4,.6,2.0,-2.6,44,t)},
auto(t,u,p){st('lot','drama');const k=es(Math.min(1,u/.6));door(k);look(0,4.3,lp(1.8,1.4,p),0,4.4,-2.7,40,t)},
always(t,u,p){st('lot','drama');door(0);look(-.8,2.4,lp(1.6,1.1,es(p)),-.8,2.4,-2.72,40,t)},
hired(t,u,p){st('lot','warm');door(1);P(C.mgr,-.9,0,-1.9,.3);F(C.mgr,{m:vol('m3',t),lid:.15,b:.9,lx:.5});const w=C.mgr.userData;w.L.l.rotation.set(-1.3,0,.9);w.L.r.rotation.set(-1.3,0,-.9);look(-.6,2.6,lp(3.4,2.9,p),-.6,2.4,-1.9,42,t)},
end(t,u,p){st('lot','warm');lotCars();hold(t);HAT.visible=true;HAT.position.y=.92;HAT.scale.setScalar(1.0);BEARD.visible=true;BEARD.scale.setScalar(1.0);far(C.old,lp(24,20,p),t,.2);const k=es(Math.min(1,u/3));look(lp(3.0,6.0,k),lp(2.8,4.4,k),lp(2.4,9.0,k),lp(2.0,.8,k),lp(2.4,2.0,k),-2.2,44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0);c.userData.b.rotation.set(0,0,0)}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[DL,DR,COUCH,PLQ,CAL,SNOW,LEAF,CAKE,HAT,BEARD,...CARS])g.visible=false}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
