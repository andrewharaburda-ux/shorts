import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("dessert|none|even|meal|too|standing|fork|seat|shift|nowhere|sit|kitchen|work|late|six|every|salmon|hour|same|tips|anyway|twenty|dollars|fuck|fire|tastes|best|month|night|still|food|eating","{n:'#fff',y:'#7dffb0',w:'#8fd8ff',m:'#ffb04d',l:'#ff9df0',c:'#ff7a6a'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 wtr:mk({skin:0xc58a5c,shirt:0xf4f1ea,pants:0x1c1c26,hair:0x1a100c,hs:'spike',jacket:0x1c1c26,apron:1}),
 mgr:mk({skin:0xf0c4a6,shirt:0x3b4a6b,pants:0x2a3248,hair:0x6a4a3a,hs:'mop',jacket:0x26304a,glasses:1}),
 lady:mk({skin:0xf2c39c,shirt:0xb55bb0,pants:0x4a3a5a,hair:0xe9e2d8,hs:'bun',lash:1,glasses:1}),
 chef:mk({skin:0x8b5638,shirt:0xf6f4ee,pants:0x3a3a48,hair:0x120c0c,hs:'none'}),
 d1:mk({skin:0xe0a070,shirt:0x3f8fd0,pants:0x26324f,hair:0x3a2416,hs:'mop'}),d2:mk({skin:0x6f4229,shirt:0xf0b429,pants:0x3d3d55,hair:0x1c1218,hs:'long',lash:1}),
 d3:mk({skin:0xf2c39c,shirt:0x4aa35c,pants:0x2b2440,hair:0xc6602a,hs:'spike'}),d4:mk({skin:0xc58a5c,shirt:0xd8442f,pants:0x2c3556,hair:0x20140f,hs:'bun',lash:1})};
{const h=C.chef.userData.hd;h.add(mesh(new THREE.CylinderGeometry(.62,.55,.75,30),M(0xffffff,.6)));h.children[h.children.length-1].position.set(0,1.78,-.05);for(let i=0;i<6;i++){const a=i/6*6.283;h.add(sp(.38,M(0xffffff,.6),Math.cos(a)*.42,2.25,Math.sin(a)*.42-.05))}h.add(sp(.45,M(0xffffff,.6),0,2.35,-.05));
 for(const s of[-1,1])h.add(cp(.07,.18,0x120c0c,s*.2,.48,.93,Math.PI/2+s*.25));
 const b=C.wtr.userData.b;for(const s of[-1,1]){const q=mesh(new THREE.ConeGeometry(.1,.2,12),M(0x8a1f2a,.4));q.rotation.z=s*Math.PI/2;q.position.set(s*.1,1.36,.43);b.add(q)}b.add(sp(.05,M(0x8a1f2a,.4),0,1.36,.45));
 const tg=pic(.32,.12,tex(256,96,(x,w,h)=>{x.fillStyle='#f4f1ea';x.fillRect(0,0,w,h);x.fillStyle='#1c1c26';x.font='64px Anton';x.textAlign='center';x.fillText('MANAGER',w/2,74)}));tg.position.set(.2,1.15,.47);C.mgr.userData.b.add(tg)}
'''
sets=r'''
const CL=M(0xfbf8f1,.85),RD=M(0xb8322c,.6);
function table(g,x,z,n,food=1){g.add(bx(2.4,1.0,1.6,CL,x,.6,z,.05),bx(2.5,.1,1.7,CL,x,1.13,z,.04));for(const s of[-1,1])g.add(bx(.04,.9,.04,RD,x+s*.6,.62,z+.82,.01));if(n){const c=pic(.32,.38,tex(128,152,(k,w,h)=>{k.fillStyle='#1b1b2a';k.fillRect(0,0,w,h);k.fillStyle='#ffd23e';k.font='120px Anton';k.textAlign='center';k.fillText(n,w/2,128)}),.2);c.position.set(x+.75,1.38,z+.3);g.add(c)}
 if(food)for(const s of[-1,1]){g.add(mesh(new THREE.CylinderGeometry(.34,.26,.05,26),M(0xffffff,.3)));g.children[g.children.length-1].position.set(x+s*.55,1.2,z);g.add(sp(.12,0xc9773a,x+s*.55,1.27,z,1.2,.6,1))}}
{const g=mkset('rest',0x7a2f2c,0x5a3a26,-5);for(let i=0;i<7;i++)g.add(bx(.12,9,.1,M(0x5a1f1d,.7),-9+i*3,4.5,-5.1,.01));for(let i=0;i<4;i++){const x=-6+i*4;g.add(bx(1.5,1.1,.08,0xd9a52e,x,4.6,-5.0,.03));const p=pic(1.3,.9,tex(256,180,(k,w,h)=>{k.fillStyle=['#3f5f44','#2f4f6a','#6a4a2f','#5a3f66'][i];k.fillRect(0,0,w,h);k.fillStyle='#e8c9a0';k.beginPath();k.ellipse(w/2,h*.62,70,34,0,0,7);k.fill()}));p.position.set(x,4.6,-4.94);g.add(p)}
 for(const x of[-4.5,0,4.5]){g.add(cp(.015,2.2,0x222,x,7.2,-1),mesh(new THREE.ConeGeometry(.5,.5,24,1,true),M(0x1b1b2a,.5)));g.children[g.children.length-1].position.set(x,5.95,-1);g.add(sp(.16,M(0xffe6a8,.2,1.6),x,5.72,-1))}
 table(g,-4.2,-2.6,'4');table(g,4.2,-2.6,'9');table(g,-4.6,1.6,'2');table(g,4.8,1.8,'11');
 g.add(bx(2.4,4.4,.3,0xe8dcc6,8.4,2.2,-4.9,.04),bx(2.0,4.1,.32,0x9a6a48,8.4,2.05,-4.85,.04),mesh(new THREE.CylinderGeometry(.32,.32,.36,24),M(0x2b3140,.2)));g.children[g.children.length-1].rotation.x=Math.PI/2;g.children[g.children.length-1].position.set(8.4,2.9,-4.65);sign(g,'KITCHEN','#1b1b2a',8.4,4.75,-4.7,2.2,.5,.6)}
const T0=new THREE.Group();table(T0,0,0,'',0);S.add(T0);
function plate(){const g=new THREE.Group();g.add(mesh(new THREE.CylinderGeometry(.42,.32,.06,30),M(0xffffff,.3)));const f=bx(.52,.14,.3,0xff8a5c,0,.1,0,.06);g.add(f);for(let i=0;i<3;i++)g.add(bx(.04,.15,.31,0xffc9a8,-.15+i*.15,.1,0,.01));for(let i=0;i<4;i++)g.add(sp(.07,0x4aa35c,-.25+i*.08,.08,.18));S.add(g);g.visible=false;return g}
const PL=plate(),PL2=plate();
const cake=new THREE.Group();cake.add(mesh(new THREE.CylinderGeometry(.42,.32,.06,30),M(0xffffff,.3)),bx(.5,.36,.4,0x6a3a24,0,.22,0,.06),bx(.52,.08,.42,0xfff4e6,0,.42,0,.04),sp(.08,M(0xe0303a,.3),0,.5,0));S.add(cake);
const fork=new THREE.Group();fork.add(bx(.05,.5,.025,0xd8dce4,0,0,0,.01));for(let i=0;i<4;i++)fork.add(bx(.014,.16,.02,0xd8dce4,-.03+i*.02,.32,0,.005));S.add(fork);
const cash=new THREE.Group();for(let i=0;i<4;i++){const q=bx(.7,.05,.32,i%2?0x5aa860:0x6cbd72,(rnd(i)-.5)*.06,i*.05,0,.01);q.rotation.y=(rnd(i+4)-.5)*.2;cash.add(q)}S.add(cash);
const bill=mkset('bill',0x2a3a2a,0x2a3a2a,-2);{const p=pic(4.2,1.9,tex(1024,464,(x,w,h)=>{x.fillStyle='#cfe3c2';x.fillRect(0,0,w,h);x.strokeStyle='#3c6a3a';x.lineWidth=18;x.strokeRect(24,24,w-48,h-48);x.fillStyle='#3c6a3a';x.font='230px Anton';x.textAlign='center';x.fillText('20',150,300);x.fillText('20',w-150,300);x.beginPath();x.ellipse(w/2,h/2,120,150,0,0,7);x.fill();x.fillStyle='#cfe3c2';x.font='150px Anton';x.fillText('$',w/2,h/2+52)}),.15);p.position.set(0,3.2,-1.9);p.rotation.z=-.06;bill.add(p)}
{const g=mkset('kit',0xdfe6e8,0x8a8f96,-4.2);for(let i=0;i<9;i++)for(let j=0;j<6;j++)g.add(bx(.95,.95,.05,M((i+j)%2?0xeef3f4:0xd4dde0,.3),-6+i*1.5,.6+j*1.0,-4.35,.02));
 g.add(bx(9,1.15,1.6,M(0xb8c0c8,.25),0,.58,-3.3,.04),bx(9,.1,1.7,M(0xd8dee4,.2),0,1.18,-3.3,.02));for(let i=0;i<5;i++)g.add(cp(.03,.6,0x6f7886,-3+i*1.5,6.2,-3.9));g.add(bx(5,.12,.6,0xb8c0c8,0,5.2,-3.95,.02));for(let i=0;i<4;i++){const p=pic(.5,.66,tex(128,170,(k,w,h)=>{k.fillStyle='#fffbe6';k.fillRect(0,0,w,h);k.fillStyle='#777';for(let q=0;q<6;q++)k.fillRect(14,24+q*22,w-28-(q%2)*30,7)}));p.position.set(-1.5+i*1,4.8,-3.6);p.rotation.z=(rnd(i)-.5)*.2;g.add(p)}}
const stove=new THREE.Group();stove.add(bx(2.2,1.2,1.4,M(0x3a3f48,.4),0,.6,0,.05),mesh(new THREE.CylinderGeometry(.45,.4,.12,28),M(0x1b1b22,.3)));stove.children[1].position.set(0,1.3,.1);stove.add(cp(.05,.9,0x1b1b22,.95,1.33,.1,Math.PI/2));S.add(stove);
const fire=new THREE.Group();for(let i=0;i<9;i++){const q=mesh(new THREE.ConeGeometry(.22+rnd(i)*.15,1.0+rnd(i+3)*.9,14),M([0xff6a1a,0xffb020,0xffe066][i%3],.4,1.3));q.position.set((rnd(i+1)-.5)*.6,.6,(rnd(i+2)-.5)*.4);fire.add(q)}S.add(fire);
const flick=(t)=>fire.children.forEach((q,i)=>{q.scale.y=.8+Math.abs(Math.sin(t*9+i*1.7))*.5;q.rotation.z=Math.sin(t*7+i)*.15});
const em=mkset('eom',0x2f3f6a,0x3a3326,-3);{em.add(bx(3.6,4.4,.2,0xd9a52e,0,3.1,-2.95,.06),bx(3.1,3.9,.1,0x1b1b2a,0,3.1,-2.85,.02));sign(em,'EMPLOYEE OF THE MONTH','#d8322f',0,5.75,-2.9,4.6,.75,.6)}
'''
shots=r'''
const seat=(c,x,z,ry=0)=>{P(c,x,-.42,z,ry);sway(c,0)};
const diners=(t,n=4)=>{[[C.d1,-4.8,-3.4,.3],[C.d2,-3.4,-3.4,-.3],[C.d3,3.6,-3.4,.3],[C.d4,4.9,-3.4,-.2]].slice(0,n).forEach(([c,x,z,r])=>{P(c,x,-.42,z,r);sway(c,t);F(c,{lid:.4,lx:c.id%2?.3:-.3})})};
const T6=(x=0,z=-.6)=>{T0.visible=true;T0.position.set(x,0,z)};
const myPlate=(x=-.45,z=-.4)=>{PL.visible=true;PL.position.set(x,1.2,z)};
const X={
nonesix(t,u,p){st('rest','warm');diners(t);[C.d1,C.d2,C.d3,C.d4].forEach((c,i)=>{c.userData.hd.rotation.y=Math.sin(t*6+i)*.3;F(c,{lid:.3,b:.6})});P(C.me,0,0,-.6,0);F(C.me,{lid:.55});look(0,3.6,lp(9.6,8.8,p),0,1.9,-2,44,t)},
nowork(t,u,p){st('rest','drama');P(C.me,0,0,0,0);C.me.userData.L.r.rotation.x=-1.2;cash.visible=true;cash.position.set(.45,1.6,.55);F(C.me,{lid:.6,lx:.4,ly:-.4});look(0,2.4,lp(4.1,3.4,p),0,2.2,0,42,t)},
stillsix(t,u,p){sets.eom.visible=true;light('warm');P(C.me,0,.55,-2.7,0);C.me.scale.setScalar(.8);F(C.me,{lid:.55,lx:Math.sin(t*3)*.8});C.me.userData.hd.rotation.y=Math.sin(t*3)*.3;look(0,3.6,lp(5.9,5.3,p),0,3.5,-2.8,42,t)},
dessert(t,u,p){st('rest','night');T6(0,-.2);PL.visible=false;cake.visible=true;cake.position.set(0,1.2,.1);seat(C.wtr,0,-.95,0);F(C.wtr,{lid:.25,mood:1});look(0,2.2,lp(4.4,3.6,es(p)),0,1.7,-.5,42,t)},
youtoo(t,u,p){st('rest','warm');diners(t);T6();myPlate(-.5,-.4);seat(C.me,-.6,-1.3,.15);P(C.wtr,1.25,0,.25,-.55);sway(C.wtr,t);const k=u>1.9;F(C.wtr,{lid:.15,mood:1,m:!k&&u<1.6?Math.abs(Math.sin(t*14))*.5:0});F(C.me,{lid:.55,lx:.6,m:k&&u<3.6?Math.abs(Math.sin(t*13))*.55:0,mood:k?.6:0});look(.3,2.6,lp(7.4,6.6,p),.3,1.95,-.6,42,t)},
nomeal(t,u,p){st('rest','drama');P(C.wtr,0,0,0,.05);F(C.wtr,{lid:.02,b:-.4,lx:Math.sin(t*2)*.15});look(0,2.45,lp(4.0,3.3,p),0,2.3,0,42,t)},
standing(t,u,p){st('rest','warm');diners(t);T6();myPlate(-.5,-.4);seat(C.me,-.6,-1.3,.2);F(C.me,{lid:.5,lx:.7});P(C.wtr,1.3,0,.2,-.4);sway(C.wtr,t,.4);F(C.wtr,{lid:.05,mood:.3,lx:-.5});look(.4,2.5,lp(8.6,8.0,p),.4,1.9,-.6,44,t)},
fork(t,u,p){st('rest','warm');T6();myPlate(-.5,-.4);seat(C.me,-.6,-1.3,.3);P(C.wtr,1.0,0,.25,-.5);F(C.wtr,{lid:.05,lx:-.4});const k=es(u/.9);const a=C.me.userData.L.r;a.rotation.x=-1.4*k;a.rotation.z=-.3*k;fork.visible=true;fork.position.set(lp(-.1,.6,k),lp(1.45,1.75,k),lp(-.9,-.2,k));fork.rotation.set(0,0,lp(1.4,.2,k));F(C.me,{lid:.5,lx:.8});if(u>.9){C.wtr.userData.L.l.rotation.x=-1.2}look(.25,2.3,lp(5.6,5.0,p),.25,1.9,-.5,42,t)},
seat(t,u,p){st('rest','warm');diners(t);T6();myPlate(-.5,-.4);seat(C.wtr,-.6,-1.3,.15);C.wtr.userData.L.r.rotation.x=-1.1;fork.visible=true;fork.position.set(-.05,1.55,-.55);fork.rotation.set(0,0,.25);F(C.wtr,{lid:.3,mood:1});P(C.me,1.35,0,.2,-.4);F(C.me,{lid:.55,lx:-.7});look(.4,2.5,lp(7.8,7.0,p),.4,1.9,-.6,42,t)},
thanks(t,u,p){st('rest','warm');T6();myPlate(-.15,-.1);seat(C.wtr,0,-1.0,0);C.wtr.userData.L.r.rotation.x=-1.0;fork.visible=true;fork.position.set(.45,1.65,-.35);fork.rotation.set(0,0,.2);F(C.wtr,{m:vol('w1',t),lid:.45,mood:.8,b:.2});look(0,2.35,lp(4.6,4.0,p),0,1.9,-1,42,t)},
nowhere(t,u,p){st('rest','warm');diners(t);T6();myPlate(-.5,-.4);seat(C.wtr,-.6,-1.3,.15);F(C.wtr,{lid:.35,mood:1});P(C.me,1.4,0,1.2,0);F(C.me,{lid:.5,lx:Math.sin(t*2.2)*.9});C.me.userData.hd.rotation.y=Math.sin(t*2.2)*.35;look(0,4.2,lp(12.5,11.5,p),0,1.7,-1,44,t)},
kitchen(t,u,p){st('rest','warm');P(C.me,7.0,0,-3.6,0);const w=C.me.userData;w.L.l.rotation.set(0,0,.1);w.L.r.rotation.set(0,0,-.1);F(C.me,{lid:.5,lx:Math.sin(t*1.5)*.4});look(lp(5.4,6.2,p),3.1,lp(4.2,2.4,es(p)),7.4,2.4,-4,44,t)},
late(t,u,p){st('rest','cool');P(C.mgr,0,0,0,-.1);const w=C.mgr.userData;w.L.r.rotation.x=-1.6;w.L.r.rotation.z=.25;F(C.mgr,{m:vol('m1',t),lid:.35,b:.8});sway(C.mgr,t,.5);look(0,2.45,lp(4.3,3.6,p),0,2.3,0,42,t)},
yep(t,u,p){st('rest','cool');P(C.me,0,0,0,.05);F(C.me,{m:vol('y1',t),lid:.55,lx:.2});look(0,2.4,lp(3.9,3.4,p),0,2.3,0,42,t)},
where(t,u,p){st('rest','warm');diners(t);P(C.me,0,0,-.2,0);F(C.me,{lid:.5,lx:Math.sin(t*3)*.9});C.me.userData.hd.rotation.y=Math.sin(t*3)*.45;look(0,3.0,lp(7.2,6.4,p),0,2.0,-1.5,44,t)},
every(t,u,p){st('rest','warm');diners(t);const x=lp(-5,4.5,p);P(C.me,x,0,-1.2,Math.PI/2*.6);walkc(C.me,t);F(C.me,{lid:.5,lx:-.6});look(x,2.8,5.6,x,1.9,-2,44,t)},
salmon(t,u,p){st('rest','warm');T6(0,-.2);seat(C.lady,0,-.95,0);const w=C.lady.userData;w.L.l.rotation.set(-1.0,0,.6);w.L.r.rotation.set(-1.0,0,-.6);F(C.lady,{m:vol('l1',t),lid:.3,b:.9});look(0,2.25,lp(4.5,3.8,p),0,1.95,-.9,42,t)},
same(t,u,p){st('rest','drama');P(C.me,0,0,0);F(C.me,{m:vol('y2',t),lid:.6,lx:.1});look(0,2.4,lp(3.6,3.1,p),0,2.3,0,40,t)},
tip(t,u,p){st('rest','warm');T6(-.6,-.4);seat(C.lady,-.6,-1.15,.2);F(C.lady,{lid:.3,b:.6,lx:.6});P(C.me,1.2,0,.3,-.4);F(C.me,{lid:.5,lx:-.5});const k=es((u-.2)/.8);C.lady.userData.L.r.rotation.x=-1.3*k;cash.visible=true;cash.position.set(lp(-.1,.75,k),lp(1.25,1.6,k),lp(-.7,0,k));if(k>.95)C.me.userData.L.l.rotation.x=-1.0;look(.3,2.4,lp(6.4,5.8,p),.3,1.9,-.4,42,t)},
twenty(t,u,p){sets.bill.visible=true;light('warm');look(0,3.25,lp(5.2,3.9,es(p)),0,3.2,-1.9,42,t)},
chef(t,u,p){st('kit','cool');P(C.chef,0,0,-2.5,0);const w=C.chef.userData;w.L.l.rotation.x=w.L.r.rotation.x=u<.6?-1.8:-.3;w.b.position.y=Math.abs(Math.sin(t*9))*.04;F(C.chef,{m:vol('c1',t),lid:u<1?.15:.02,b:u<1?.6:-.9});look(0,2.6,lp(5.0,4.0,es(p)),0,2.3,-2.5,42,t,.02)},
six(t,u,p){st('kit','cool');P(C.me,0,0,0);F(C.me,{m:vol('y3',t),lid:.55});look(0,2.4,lp(3.7,3.2,p),0,2.3,0,42,t)},
inkitchen(t,u,p){st('kit','cool');stove.visible=true;stove.position.set(.6,0,-1.4);P(C.me,-.8,0,-.6,.3);F(C.me,{lid:.5,lx:.5});P(C.chef,2.9,0,-2.6,-.5);F(C.chef,{lid:.6,b:.9,lx:-.7});look(.8,3.0,lp(8.6,7.8,p),.8,1.9,-1.5,44,t)},
cook(t,u,p){st('kit','warm');stove.visible=true;stove.position.set(0,0,-.6);PL2.visible=false;const s=bx;P(C.me,-.15,0,-1.9,0);F(C.me,{lid:.5,lx:.2,ly:-.6});C.me.userData.L.r.rotation.x=-1.0+Math.sin(t*6)*.15;fork.visible=true;fork.position.set(.35,1.75,-.6);fork.rotation.set(.5,0,Math.sin(t*6)*.3);PL.visible=true;PL.position.set(0,1.38,-.5);look(0,3.0,lp(4.8,4.2,p),0,1.9,-1,42,t)},
fire(t,u,p){st('kit','drama');stove.visible=true;stove.position.set(0,0,-.6);PL.visible=true;PL.position.set(0,1.38,-.5);fire.visible=true;fire.position.set(0,1.3,-.5);fire.scale.setScalar(lp(.4,1.3,es(u/.4)));flick(t);P(C.me,-.15,0,-1.9,0);F(C.me,{lid:.55,lx:0,ly:-.3});key.color.set(0xffa060);look(0,2.9,lp(5.2,4.6,p),0,2.2,-1,42,t)},
serve(t,u,p){st('rest','warm');diners(t);const x=lp(5.5,-.5,es(p*1.2));P(C.me,x,0,-.5,-Math.PI/2*.5);walkc(C.me,t);const w=C.me.userData;w.L.l.rotation.x=w.L.r.rotation.x=-1.4;PL.visible=true;PL.position.set(x,1.65,.15);fire.visible=true;fire.scale.setScalar(.55);fire.position.set(x,1.7,.15);flick(t);F(C.me,{lid:.5});look(x*.6,2.6,6.4,x*.8,1.8,-.5,44,t)},
taste(t,u,p){st('rest','warm');T6(0,-.2);PL.visible=true;PL.position.set(0,1.2,.1);P(C.mgr,0,0,-1.15,0);const k=es((u-.2)/.5);C.mgr.userData.L.r.rotation.x=-1.6*k;fork.visible=true;fork.position.set(.3,lp(1.3,2.2,k),lp(.1,-.5,k));fork.rotation.set(1.2*k,0,.3);F(C.mgr,{lid:u>.8?.95:.3,m:u>.6&&u<.9?.5:0});look(0,2.5,lp(4.8,4.2,p),0,2.0,-.7,42,t)},
best(t,u,p){st('rest','warm');P(C.mgr,0,0,0,0);const w=C.mgr.userData;w.L.l.rotation.set(-.4,0,1.2);w.L.r.rotation.set(-.4,0,-1.2);F(C.mgr,{m:vol('m2',t),lid:.2,mood:1,b:-.5});sway(C.mgr,t);look(0,2.45,lp(4.2,3.5,p),0,2.3,0,42,t)},
month(t,u,p){sets.eom.visible=true;light('warm');P(C.me,0,.55,-2.7,0);C.me.scale.setScalar(.8);F(C.me,{lid:.55});const w=C.me.userData;w.L.r.rotation.set(0,0,-.1);look(0,3.6,lp(7.4,5.9,es(p)),0,3.5,-2.8,42,t)},
still(t,u,p){st('rest','night');T6();PL.visible=true;PL.position.set(-.45,1.2,-.4);seat(C.wtr,-.6,-1.3,.15);C.wtr.userData.L.r.rotation.x=-1.1;F(C.wtr,{lid:.4,mood:1});look(0,3.4,lp(9.2,8.2,es(p)),0,1.8,-1,42,t)},
eating(t,u,p){st('rest','night');T6(0,-.2);PL.visible=true;PL.position.set(0,1.2,.1);seat(C.wtr,0,-.95,0);const k=Math.abs(Math.sin(t*3.2));C.wtr.userData.L.r.rotation.x=-.8-k*.9;fork.visible=true;fork.position.set(.38,1.5+k*.55,lp(.05,-.4,k));fork.rotation.set(.9*k,0,.3);F(C.wtr,{lid:.35,mood:1,m:k>.7?.4:0});look(0,2.3,lp(4.6,4.0,p),0,1.95,-.6,42,t)},
enjoy(t,u,p){st('rest','night');P(C.me,0,0,0,.1);F(C.me,{m:vol('y4',t),lid:.5,mood:.5});look(0,2.4,lp(3.9,3.3,p),0,2.3,0,42,t)},
youtoo2(t,u,p){st('rest','night');T6(0,-.2);PL.visible=true;PL.position.set(0,1.2,.1);seat(C.wtr,0,-.95,0);F(C.wtr,{m:vol('w2',t),lid:.3,mood:1,b:-.3});look(0,2.3,lp(4.2,3.7,p),0,1.95,-.6,42,t)},
nomeal2(t,u,p){st('rest','drama');P(C.me,0,0,0,.05);F(C.me,{lid:.4,b:-.3,lx:Math.sin(t*2)*.15});look(0,2.45,lp(4.0,3.3,p),0,2.3,0,42,t)},
stand2(t,u,p){st('rest','night');T6();PL.visible=true;PL.position.set(-.45,1.2,-.4);seat(C.wtr,-.6,-1.3,.15);F(C.wtr,{lid:.4,mood:1});P(C.me,1.3,0,.2,-.4);F(C.me,{lid:.5,lx:-.6});look(.4,2.5,lp(8.4,7.6,p),.4,1.9,-.6,44,t)},
end(t,u,p){st('rest','cool');P(C.mgr,-1.2,0,.4,.5);const w=C.mgr.userData;w.L.r.rotation.x=-1.6;w.L.r.rotation.z=-.6;F(C.mgr,{m:vol('m3',t),lid:.35,b:.8});P(C.me,1.1,0,-.2,-.35);F(C.me,{lid:.55+(u>1.6?.1:0),lx:-.5});if(u>1.6)C.me.userData.hd.rotation.y=-Math.sin((u-1.6)*4)*.1;look(0,2.6,lp(6.6,5.8,es(p)),0,2.2,0,42,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0)}for(const s of Object.values(sets))s.visible=false;for(const g of[T0,PL,PL2,fork,cash,stove,fire,cake])g.visible=false;fire.scale.setScalar(1)}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
