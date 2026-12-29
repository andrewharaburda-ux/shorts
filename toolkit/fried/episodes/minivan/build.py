import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("knows|asleep|grandma|frames|lifeguard|photo|either|wrong|uber|minivan|family|buckle|snacks|kid|nobody|juice|going|six|hours|beach|swimsuit|hoodie|ours|vacation|photo|middle|smiling|drive|license|pool|claps|home|mom|believe|outside|birthday|in","{n:'#fff',y:'#7dffb0',d:'#ffb04d',m:'#8fd8ff',g:'#ff9df0'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 dad:mk({skin:0xf2c39c,shirt:0xf07f3c,pants:0x4a6a8a,hair:0x5a3a24,hs:'mop'}),
 mom:mk({skin:0xf2c39c,shirt:0x3f8fd0,pants:0x2b2440,hair:0xc6862a,hs:'long',lash:1}),
 k1:mk({skin:0xf2c39c,shirt:0x4aa35c,pants:0x2c3556,hair:0xc6862a,hs:'spike'}),
 k2:mk({skin:0xf2c39c,shirt:0xf0b429,pants:0x4a3a5a,hair:0x5a3a24,hs:'bun',lash:1}),
 gma:mk({skin:0xf0c4a6,shirt:0xb55bb0,pants:0x4a3a5a,hair:0xe9e2d8,hs:'bun',lash:1,glasses:1}),
 rmom:mk({skin:0xe9a779,shirt:0xd8442f,pants:0x2c3556,hair:0x2a1712,hs:'long',lash:1})};
{const d=C.dad.userData.b;for(let i=0;i<9;i++)d.add(sp(.07,M([0xffe066,0x4aa35c,0xffffff][i%3],.5),(rnd(i)-.5)*.6,.75+rnd(i+9)*.45,.42+rnd(i+3)*.02,1,1,.4))}
'''
sets=r'''
const VAN=car(0x8fb6c9,0);VAN.scale.set(1.25,1.18,1.1);
{const g=mkset('st',0x9fd0ee,0x6a6f7a,-11);town(g,-7.5,8);g.add(bx(30,.24,5.2,0xc9c4b8,0,.0,-4.2,.04),bx(30,.24,4,0xc9c4b8,0,.0,3.6,.04));for(let i=0;i<9;i++)g.add(bx(1.4,.02,.18,0xf4f1e6,-12+i*3,.015,-.6,.005))}
{const g=mkset('beach',0x8fd3f5,0xf1d79a,-12);const w=M(0x2f9bd8,.15,.25);g.add(bx(40,.4,7,w,0,.05,-7.5,.02),bx(40,.08,.6,0xffffff,0,.28,-4.1,.03),sp(1.4,M(0xfff0a0,.3,1.5),6,8.5,-11.5));
 for(const [x,c] of[[-4.5,0xd8442f],[4.2,0x3f8fd0]]){g.add(cp(.06,3.4,0xf4f1ea,x,1.7,-1.6));const u=mesh(new THREE.ConeGeometry(1.7,.8,16),M(c,.6));u.position.set(x,3.6,-1.6);g.add(u)}
 g.add(bx(1.6,.05,.9,0xf07f3c,-4.4,.05,-.6,.02),bx(1.6,.05,.9,0x4aa35c,4.0,.05,-.4,.02))}
const SEA=bx(30,1.4,4,M(0x2f9bd8,.12,.2),0,.2,0,.02);S.add(SEA);
{const g=mkset('pool',0xf3e6d0,0xd9d4c8,-7);for(let i=0;i<6;i++)for(let j=0;j<3;j++)g.add(bx(1.1,1.3,.1,M(0x7fb2d8,.2,.15),-7+i*2.8,3.2+j*2.6,-7.1,.03));sign(g,'HOTEL','#2f3f6a',0,10.6,-7.0,4,1,.6);
 g.add(bx(12,.3,6.4,0xffffff,0,.0,-2.2,.03),bx(11,.25,5.4,M(0x3fc6e8,.1,.35),0,.08,-2.2,.02));for(const x of[-7.5,7.5]){g.add(cp(.22,5,0x8a6a44,x,2.5,-4.5));for(let k=0;k<6;k++){const l=cp(.18,2.2,0x3f9a4a,x+Math.cos(k)*1.1,5.2,-4.5+Math.sin(k)*1.1,Math.cos(k)*1.1,Math.sin(k)*1.1);g.add(l)}}}
const splash=new THREE.Group();for(let i=0;i<16;i++)splash.add(sp(.18+rnd(i)*.2,M(0xd8f4ff,.1,.3),(rnd(i+1)-.5)*5,rnd(i+2)*2.5,(rnd(i+3)-.5)*2));S.add(splash);
{const g=mkset('home',0x9fb8a8,0x8a6446,-4.2);g.add(bx(3.2,1.0,1.1,0x6a4a7a,-3.4,.5,-3.3,.2),bx(3.2,1.0,.4,0x6a4a7a,-3.4,1.2,-3.8,.15),bx(2.4,2.4,.1,0xf4f1ea,2.8,3.4,-4.25,.02),bx(2.2,2.2,.12,M(0x9fd0ee,.2,.3),2.8,3.4,-4.2,.02),bx(1.4,3.2,.12,0x7a4526,-.3,1.6,-4.25,.03));
 const p=pic(1.0,.7,tex(256,180,(k,w,h)=>{k.fillStyle='#f4f1ea';k.fillRect(0,0,w,h);k.fillStyle='#e9a779';for(let i=0;i<2;i++){k.beginPath();k.arc(80+i*90,90,34,0,7);k.fill()}}));p.position.set(-3.4,3.4,-4.15);g.add(p)}
const PHOTO=mkset('ph',0x8fd3f5,0xf1d79a,-12);{const w=M(0x2f9bd8,.15,.25);PHOTO.add(bx(40,.4,7,w,0,.05,-7.5,.02),sp(1.4,M(0xfff0a0,.3,1.5),-5,8.5,-11.5))}

const PF=new THREE.Group();{PF.add(bx(4.0,2.7,.15,0xd9a52e,0,0,0,.05));const pt=pic(3.6,2.3,tex(900,575,(k,w,h)=>{const g=k.createLinearGradient(0,0,0,h);g.addColorStop(0,'#8fd3f5');g.addColorStop(.6,'#8fd3f5');g.addColorStop(.6,'#2f9bd8');g.addColorStop(.72,'#2f9bd8');g.addColorStop(.72,'#f1d79a');k.fillStyle=g;k.fillRect(0,0,w,h);
 const fig=(x,y,s,sk,sh,hr,smile)=>{k.fillStyle=sh;k.beginPath();k.ellipse(x,y+70*s,48*s,60*s,0,0,7);k.fill();k.fillStyle=sk;k.beginPath();k.arc(x,y,58*s,0,7);k.fill();k.fillStyle=hr;k.beginPath();k.arc(x,y-30*s,52*s,Math.PI,0);k.fill();k.fillStyle='#fff';for(const e of[-1,1]){k.beginPath();k.arc(x+e*20*s,y,14*s,0,7);k.fill()}k.fillStyle='#120808';for(const e of[-1,1]){k.beginPath();k.arc(x+e*20*s,y+2*s,7*s,0,7);k.fill()}
  if(smile==2){k.fillStyle=sk=='#e9a779'?'#e86a5a':'#e86a5a';for(const e of[-1,1]){k.fillStyle='#d9574e';k.beginPath();k.ellipse(x+e*20*s,y-6*s,16*s,8*s,0,Math.PI,0);k.fill()}k.strokeStyle='#3a1616';k.lineWidth=5*s;k.beginPath();k.moveTo(x-14*s,y+32*s);k.lineTo(x+14*s,y+32*s);k.stroke()}else{k.strokeStyle='#3a1616';k.lineWidth=5*s;k.beginPath();k.arc(x,y+20*s,20*s,.3,Math.PI-.3);k.stroke()}};
 fig(150,300,1,'#f0c4a6','#b55bb0','#e9e2d8',1);fig(300,290,1.05,'#f2c39c','#f07f3c','#5a3a24',1);fig(450,290,1.05,'#e9a779','#1fa68f','#2a1712',2);fig(600,290,1.05,'#f2c39c','#3f8fd0','#c6862a',1);fig(730,330,.8,'#f2c39c','#4aa35c','#c6862a',1);fig(830,330,.8,'#f2c39c','#f0b429','#5a3a24',1)}),.15);pt.position.z=.09;PF.add(pt)}S.add(PF);
const CHAIR=new THREE.Group();for(const x of[-.5,.5])for(const z of[-.4,.4])CHAIR.add(cp(.06,2.0,0xffffff,x,1.0,z));CHAIR.add(bx(1.3,.15,1.1,0xd8442f,0,2.05,0,.03));S.add(CHAIR);
const LG=mk({skin:0xc58a5c,shirt:0xd8442f,pants:0xd8442f,hair:0x120c0c,hs:'spike'});S.add(LG);
const JB=new THREE.Group();JB.add(bx(.3,.45,.18,0xffb020,0,0,0,.03),bx(.3,.12,.19,0x4aa35c,0,.1,0,.01),cp(.015,.25,0xffffff,.08,.32,0,.3));S.add(JB);
const WHEEL=mesh(new THREE.TorusGeometry(.32,.05,10,30),M(0x1c1f28,.4));S.add(WHEEL);
const FL=new THREE.PointLight(0xffffff,0,30);S.add(FL);
'''
shots=r'''
const FP=VAN.children.filter(c=>c.position.z>1.4&&c.position.y>2&&c.position.y<3);
const van=(x=0,y=0,z=0,ry=0)=>{VAN.visible=true;FP.forEach(c=>c.visible=true);VAN.position.set(x,y,z);VAN.rotation.set(0,ry,0)};
const sv=(c,x,t,o={},k=1)=>{P(c,VAN.position.x+x*1.25,VAN.position.y+.85,VAN.position.z+.82,0,.8*k);sway(c,t,.6);F(c,o)};
const inside=(t,cam,lt='cool')=>{st('st',lt);sets.st.position.x=((t*9)%7.2)-3.6;van(0,Math.abs(Math.sin(t*9))*.03,0);FP.forEach(c=>c.visible=false)};
const fam=(t)=>{sv(C.dad,1.15,t,{lid:.25,mood:1});sv(C.mom,.2,t,{lid:.3,mood:.8});sv(C.k1,-1.6,t,{lid:.3},.8);sv(C.me,-.75,t,{lid:.55,lx:.3})};
const X={
knows(t,u,p){inside(t);sv(C.dad,1.15,t,{lid:.15,mood:1,lx:-.8});C.dad.userData.hd.rotation.y=-.5;up(C.dad,t,1);P(C.me,-1.6,0,2.4,.3);F(C.me,{lid:.6,lx:.6});look(-.2,2.9,lp(8.0,7.3,p),-.1,2.3,.8,42,t)},
asleep(t,u,p){st('st','night');sets.st.position.x=((t*9)%7.2)-3.6;van(0,Math.abs(Math.sin(t*9))*.03,0);FP.forEach(c=>c.visible=false);sv(C.gma,-1.6,t,{lid:.4,lx:.6,ly:-.3});sv(C.me,-.75,t,{lid:.98});C.me.userData.hd.rotation.z=.5;C.me.userData.hd.position.x=-.25;look(-1.2,2.7,lp(5.0,4.4,p),-1.2,2.5,.8,40,t)},
frame(t,u,p){st('home','warm');PF.visible=true;PF.position.set(0,3.0,-3.9);PF.rotation.z=Math.sin(t*1.5)*.02;look(0,3.0,lp(5.2,4.3,es(p)),0,3.0,-3.9,42,t)},
lifeguard(t,u,p){st('pool','warm');van(.5,-.9,-2.2,0);VAN.rotation.z=-.18;CHAIR.visible=true;P(C.gma,0,2.1,0,0,1);C.gma.visible=false;P(C.k1,0,0,0,0,1);C.k1.visible=false;LG.visible=true;const a=Math.abs(Math.sin(t*14));LG.userData.L.l.rotation.set(-1.3,0,.6*a);LG.userData.L.r.rotation.set(-1.3,0,-.6*a);P(LG,0,2.1,.2,0);F(LG,{lid:.25,mood:.6});look(0,3.6,lp(7.2,6.4,p),0,3.2,0,42,t)},
show(t,u,p){st('home','warm');P(C.rmom,-1.2,0,-.2,.35);F(C.rmom,{lid:.3,b:.9,lx:.5,ly:-.4});P(C.me,1.1,0,-.1,-.35);C.me.userData.L.l.rotation.set(-1.5,0,.4);PF.visible=true;PF.scale.setScalar(.32);PF.position.set(.15,2.0,.9);PF.rotation.set(0,.25,0);F(C.me,{lid:.6,lx:-.4});look(0,2.6,lp(6.4,5.8,p),0,2.2,0,42,t)},
either(t,u,p){st('home','cool');PF.visible=true;PF.position.set(0,3.0,-3.9);look(-.05,3.0,lp(2.2,1.7,es(p)),-.05,3.0,-3.9,42,t)},
wrong(t,u,p){st('st');const k=es(u/.8);van(lp(-12,-.3,k),0,-1.9);VAN.rotation.z=u>.8?-Math.exp(-(u-.8)*5)*.05*Math.cos((u-.8)*18):0;P(C.me,1.8,0,1.3,-.5);F(C.me,{lid:.55,lx:-.8});look(0,3.0,lp(9.6,8.8,p),.1,2.0,-.8,44,t)},
van(t,u,p){st('st');van(0,0,-.5);sv(C.dad,1.15,t,{lid:.2,mood:1,lx:-.6});sv(C.k2,-1.6,t,{lid:.3,lx:.5},.8);P(C.me,-.4,0,2.2,0);F(C.me,{lid:.55,lx:.2});look(0,3.2,lp(10.6,9.8,p),0,2.2,-.5,44,t)},
family(t,u,p){inside(t);sv(C.dad,1.15,t,{lid:.2,mood:1});sv(C.mom,.2,t,{lid:.3,mood:1});sv(C.k1,-.75,t,{lid:.3,mood:1},.8);sv(C.k2,-1.6,t,{lid:.3,mood:1},.8);sv(C.gma,-2.4,t,{lid:.4});look(-.4,2.9,lp(8.4,7.6,p),-.4,2.5,0,42,t)},
buckle(t,u,p){inside(t);sv(C.dad,1.15,t,{m:vol('d1',t),lid:.15,mood:1,b:.6});up(C.dad,t,1);look(1.4,2.75,lp(4.8,4.2,p),1.4,2.6,.8,40,t)},
click(t,u,p){inside(t);fam(t);C.me.userData.L.r.rotation.x=-.8;look(-.9,2.7,lp(4.6,4.0,p),-.9,2.55,.8,40,t)},
snacks(t,u,p){inside(t);fam(t);F(C.mom,{m:vol('m1',t),lid:.2,mood:1,lx:-.6});look(-.1,2.75,lp(5.6,5.0,p),-.2,2.6,.8,40,t)},
nobody(t,u,p){inside(t);sv(C.me,-.75,t,{m:vol('y1',t),lid:.6});look(-.94,2.65,lp(3.7,3.3,p),-.94,2.6,.8,38,t)},
juice(t,u,p){inside(t);fam(t);const k=es(u/.7);JB.visible=true;JB.position.set(lp(.4,-.75,k),lp(2.3,2.75,k),1.5);F(C.mom,{lid:.2,mood:1,lx:-.7});C.mom.userData.L.l.rotation.x=-1.2*(1-k*.4);if(k>.9){JB.position.set(-.85,2.85,1.55);C.me.userData.L.r.rotation.x=-1.6;F(C.me,{lid:.6,m:.15})}look(-.3,2.8,lp(5.2,4.6,p),-.3,2.6,.8,40,t)},
where(t,u,p){st('st','cool');sets.st.position.x=((t*14)%7.2)-3.6;van(0,Math.abs(Math.sin(t*9))*.04,-1.2);sv(C.dad,1.15,t,{lid:.25,mood:1});sv(C.me,-.75,t,{lid:.6,lx:Math.sin(t*2)*.8});JB.visible=true;JB.position.set(-.85,2.55,.2);look(0,3.2,lp(11,10.2,p),0,2.4,-1,44,t)},
hours(t,u,p){inside(t);sv(C.dad,1.15,t,{m:vol('d2',t),lid:.15,mood:1,b:.5});C.dad.userData.L.l.rotation.x=-1.5;look(1.4,2.75,lp(4.6,4.0,p),1.4,2.6,.8,40,t)},
six(t,u,p){st('st','drama');sets.st.position.x=0;van(0,0,0);FP.forEach(c=>c.visible=false);sv(C.me,-.75,t,{lid:.62,b:-.2});look(-.94,2.62,lp(3.6,3.0,p),-.94,2.6,.8,38,t)},
beach(t,u,p){st('beach','warm');SEA.visible=false;[[C.dad,-1.4],[C.mom,-.4],[C.k1,.6],[C.k2,1.5]].forEach(([c,x],i)=>{P(c,x,0,-.8,0,i>1?.8:1);walkc(c,t+i,.5);F(c,{lid:.25,mood:1})});P(C.me,3.2,0,.4,-.3);F(C.me,{lid:.6,lx:-.5});look(.6,3.4,lp(12.5,11.5,p),.6,2.0,-2,44,t)},
suit(t,u,p){st('beach','warm');P(C.me,0,0,0,0);F(C.me,{lid:.6,lx:.3,ly:-.6});C.me.userData.hd.rotation.x=.25;look(0,2.3,lp(5.6,5.0,p),0,1.9,0,42,t)},
swim(t,u,p){st('beach','warm');SEA.visible=true;SEA.position.set(0,.2+Math.sin(t*2)*.06,-.8);P(C.me,0,-1.0+Math.sin(t*2)*.06,-.3,0);F(C.me,{lid:.6});C.me.userData.L.l.rotation.x=Math.sin(t*4)*.8;C.me.userData.L.r.rotation.x=-Math.sin(t*4)*.8;look(0,2.4,lp(6.0,5.2,p),0,1.6,-.4,42,t)},
grandma(t,u,p){st('beach','warm');P(C.gma,0,0,0,0);F(C.gma,{m:vol('g1',t),lid:.15,b:.9,lx:.5});look(0,2.45,lp(4.2,3.6,p),0,2.3,0,42,t)},
ours(t,u,p){st('beach','warm');P(C.dad,0,0,0,.1);up(C.dad,t,.5,'l');F(C.dad,{m:vol('d3',t),lid:.2,mood:1});look(0,2.45,lp(4.4,3.8,p),0,2.3,0,42,t)},
photo(t,u,p){sets.ph.visible=true;light('warm');const row=[[C.gma,-2.6,0],[C.dad,-1.3,0],[C.me,0,0],[C.mom,1.3,0],[C.k1,2.3,.8],[C.k2,3.1,.8]];row.forEach(([c,x,s])=>{P(c,x-.2,0,0,0,s||1);F(c,{lid:c==C.me?.6:.15,mood:c==C.me?0:1})});C.dad.userData.L.r.rotation.z=-1.2;C.mom.userData.L.l.rotation.z=1.2;FL.intensity=u>.5&&u<.65?400:0;FL.position.set(0,3,6);look(0,3.0,lp(11,10.2,p),.1,2.2,0,42,t)},
middle(t,u,p){sets.ph.visible=true;light('warm');[[C.dad,-1.3],[C.me,0],[C.mom,1.3]].forEach(([c,x])=>{P(c,x,0,0,0);F(c,{lid:c==C.me?.6:.15,mood:c==C.me?0:1})});look(0,2.8,lp(7.4,6.6,p),0,2.4,0,42,t)},
smile(t,u,p){sets.ph.visible=true;light('drama');P(C.me,0,0,0,0);P(C.dad,-1.4,0,-.2,.2);P(C.mom,1.4,0,-.2,-.2);F(C.dad,{lid:.1,mood:1});F(C.mom,{lid:.1,mood:1});F(C.me,{lid:.64,b:-.1});const f=u>.35&&u<.45;FL.intensity=f?500:0;FL.position.set(0,3,5);look(0,2.5,lp(4.4,3.6,es(p)),0,2.4,0,42,t)},
drive(t,u,p){inside(t);sv(C.me,1.15,t,{lid:.6});WHEEL.visible=true;WHEEL.position.set(1.65,2.0,1.55);WHEEL.rotation.set(0,.6,0);sv(C.dad,.2,t,{lid:.1,mood:1});up(C.dad,t,1);look(.8,2.8,lp(5.4,4.8,p),.8,2.5,.8,40,t)},
license(t,u,p){inside(t);sv(C.me,1.15,t,{m:vol('y2',t),lid:.6,lx:-.4});WHEEL.visible=true;WHEEL.position.set(1.65,2.0,1.55);WHEEL.rotation.set(0,.6,0);look(1.44,2.65,lp(3.9,3.4,p),1.44,2.6,.8,38,t)},
nobodydoes(t,u,p){inside(t);sv(C.dad,.2,t,{m:vol('d4',t),lid:.1,mood:1,b:.5});up(C.dad,t,1);up(C.dad,t,1,'l');look(.25,2.7,lp(4.4,3.8,p),.25,2.6,.8,40,t)},
pool(t,u,p){st('pool','warm');const k=es(u/1.2);van(lp(-14,-1,k),u<1.2?0:lp(0,-.9,es((u-1.2)/.5)),-2.2,0);VAN.rotation.z=u>1.2?-.18*es((u-1.2)/.4):0;splash.visible=u>1.25;splash.position.set(1.5,0,-2.2);splash.scale.setScalar(u>1.25?Math.min(1,(u-1.25)*3):0);splash.children.forEach((s,i)=>s.position.y=(rnd(i+2)*2.5)*Math.max(0,1-(u-1.25)*.4));look(0,5.5,lp(15,14,p),0,1.2,-2,44,t)},
claps(t,u,p){st('pool','warm');van(.5,-.9,-2.2,0);VAN.rotation.z=-.18;[[C.dad,-4.2],[C.mom,-3.0],[C.gma,-1.8],[C.k1,4.0],[C.k2,4.9]].forEach(([c,x],i)=>{P(c,x,0,1.6,(x<0?.4:-.4),i>2?.8:1);const a=Math.abs(Math.sin(t*14+i));c.userData.L.l.rotation.set(-1.3,0,.6*a);c.userData.L.r.rotation.set(-1.3,0,-.6*a);F(c,{lid:.15,mood:1})});sv(C.me,1.15,t,{lid:.6});look(0,4.2,lp(13,12,p),0,1.6,-1,44,t)},
home(t,u,p){st('home','warm');const k=es(u/.9);P(C.me,lp(-.3,.6,k),0,lp(-3.4,-.6,k),0);if(u<.9)walkc(C.me,t);F(C.me,{lid:.6});C.me.scale.setScalar(1);look(0,3.0,lp(8.8,8.0,p),.2,2.0,-1.5,44,t)},
realmom(t,u,p){st('home','warm');P(C.rmom,0,0,0,0);const w=C.rmom.userData;w.L.l.rotation.set(-1.4,0,.9);w.L.r.rotation.set(-1.4,0,-.9);F(C.rmom,{lid:.2,b:.9,lx:-.3});look(0,2.45,lp(4.4,3.8,p),0,2.3,0,42,t)},
vacation(t,u,p){st('home','warm');P(C.me,0,0,0,0);F(C.me,{m:vol('y3',t),lid:.6,lx:.2});look(0,2.4,lp(3.8,3.3,p),0,2.3,0,42,t)},
believe(t,u,p){st('home','cool');P(C.rmom,-1.2,0,-.2,.35);const w=C.rmom.userData;w.L.l.rotation.set(-1.4,0,.9);w.L.r.rotation.set(-1.4,0,-.9);F(C.rmom,{lid:.3,b:.9});P(C.me,1.1,0,-.1,-.35);F(C.me,{lid:.6,lx:-.4});look(0,2.6,lp(7.0,6.3,p),0,2.2,0,42,t)},
pullup(t,u,p){st('st');const k=es(u/.9);van(lp(-13,0,k),0,-1.9);VAN.rotation.z=u>.9?-Math.exp(-(u-.9)*5)*.05*Math.cos((u-.9)*18):0;sv(C.dad,1.15,t,{lid:.2,mood:1});sv(C.k2,-1.6,t,{lid:.2,mood:1},.8);P(C.me,0,0,2.4,0);F(C.me,{lid:.6,lx:.1});look(0,3.2,lp(11,10.2,p),0,2.2,-1,44,t)},
getin(t,u,p){st('st');van(0,0,0);FP.forEach(c=>c.visible=false);sv(C.dad,1.15,t,{m:vol('d5',t),lid:.1,mood:1,b:.6});up(C.dad,t,1,'l');look(1.4,2.75,lp(4.8,4.2,p),1.4,2.6,.8,40,t)},
end(t,u,p){st('st');const k=es(Math.max(0,u-.5)/1.6);van(lp(0,13,k*k),0,-1.0);sv(C.dad,1.15,t,{lid:.2,mood:1});sv(C.mom,.2,t,{lid:.2,mood:1});sv(C.me,-.75,t,{lid:.6});sv(C.gma,-2.4,t,{lid:.4});look(0,3.0,lp(10.4,9.8,p),lp(0,3,k),2.2,-1,44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0)}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[VAN,SEA,splash,JB,WHEEL,PF,CHAIR,LG])g.visible=false;PF.scale.setScalar(1);PF.rotation.set(0,0,0);for(const c of Object.values(C))c.userData.hd.position.x=0;FL.intensity=0;VAN.rotation.set(0,0,0)}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
