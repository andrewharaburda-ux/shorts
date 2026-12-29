import sys;sys.path.insert(0,'../../lib')
from base import parts,prep
head,mid,mood,tail=parts("geeked|phone|call|neighbor|waves|meeting|chips|vinegar|ceo|ringing|on|anyway|offer|yeah|suit|top|twelve|look|numbers|six|stock|up|company|genius|corner|office|sit|best|walks|too|boss|another|rings|him","{n:'#fff',y:'#7dffb0',k:'#ffb04d',c:'#8fd8ff'}")
chars=r'''
const C={me:mk({skin:0xe9a779,shirt:0x1fa68f,pants:0x2c3556,hair:0x2a1712,hs:'curl',red:.62,hood:1}),
 meS:mk({skin:0xe9a779,shirt:0x23232e,pants:0x23232e,hair:0x2a1712,hs:'curl',red:.62,jacket:0xd8442f}),
 nb:mk({skin:0xc58a5c,shirt:0xf0b429,pants:0x4a6a8a,hair:0x3a2416,hs:'mop'}),
 nbS:mk({skin:0xc58a5c,shirt:0x3b4a6b,pants:0x2a3248,hair:0x3a2416,hs:'mop',jacket:0xf0b429,glasses:1}),
 bz:mk({skin:0xf0c4a6,shirt:0x26304a,pants:0x26304a,hair:0xcfcfcf,hs:'spike',jacket:0x3f8fd0,glasses:1})};
const EX=[];{const sk=[0xf2c39c,0xc58a5c,0x8b5638,0xf0c4a6,0xe0a070,0x6f4229],hr=[0x3a2416,0x1a100c,0xc6862a,0x9a9a9a,0x5a3a24,0x20140f],hs=['mop','spike','none','bun','long','mop'],su=[0x26304a,0x2b2b35,0x4a3a5a,0x2f4f3f,0x3b4a6b,0x5a4030];
 for(let i=0;i<11;i++){const c=mk({skin:sk[i%6],shirt:su[(i*5)%6],pants:su[(i*5)%6],hair:hr[(i*7)%6],hs:hs[(i*5)%6],jacket:[0xd8442f,0x3f8fd0,0xf0b429,0x4aa35c][i%4],lash:hs[(i*5)%6]=='long'||hs[(i*5)%6]=='bun'?1:0,glasses:i%3==0?1:0});EX.push(c);C['e'+i]=c}}
{const tg=pic(.34,.13,tex(256,96,(x,w,h)=>{x.fillStyle='#f4f1ea';x.fillRect(0,0,w,h);x.fillStyle='#1c1c26';x.font='70px Anton';x.textAlign='center';x.fillText('BOSS',w/2,76)}));tg.position.set(.22,1.12,.47);C.nbS.userData.b.add(tg)}
const scr=(txt,col)=>tex(160,320,(k,w,h)=>{k.fillStyle=col;k.fillRect(0,0,w,h);k.fillStyle='#fff';k.font='34px Anton';k.textAlign='center';k.fillText(txt,w/2,140);k.beginPath();k.arc(w/2,230,26,0,7);k.fillStyle='#3fd06a';k.fill()});
const PHT={unk:scr('UNKNOWN','#2f3f6a'),nb:scr('NEIGHBOR','#6a2f4a')};
const PH={};for(const k of['me','meS','nb','nbS','bz']){const g=new THREE.Group();g.add(bx(.12,.62,.32,0x1c1c26,0,0,0,.04));const s=pic(.27,.54,PHT.unk,.8);s.rotation.y=Math.PI/2;s.position.x=.065;g.add(s);g.userData.s=s;g.position.set(1.02,.72,.18);g.visible=false;C[k].userData.hd.add(g);PH[k]=g}
const ear=(k,t=0,buzz=0)=>{const c=C[k],a=c.userData.L.r;a.rotation.set(-.15,0,2.63);a.scale.set(1,1.6,1);a.children[1].scale.y=.62;PH[k].visible=true;PH[k].position.set(1.02+(buzz?Math.sin(t*90)*.025:0),.72,.18);PH[k].rotation.set(0,0,0)};
'''
sets=r'''
{const g=mkset('st',0x9fd0ee,0x7fbf6a,-11);town(g,-7.5,8);g.add(bx(30,.12,2.6,0xc9c4b8,0,.0,1.6,.03),bx(30,.1,3,0x6a6f7a,0,-.02,4.4,.02));for(let i=0;i<14;i++)g.add(bx(.12,1.1,.12,0xf4f1ea,-9+i*.7,.55,-.4,.02));g.add(bx(9.4,.12,.08,0xf4f1ea,-4.45,.9,-.4,.01),bx(9.4,.12,.08,0xf4f1ea,-4.45,.45,-.4,.01));
 g.add(bx(5,3.6,3,0xe3c08a,-4.5,1.8,-4.2,.1),mesh(new THREE.ConeGeometry(4.0,1.9,4),M(0x8a4a3a,.6)));g.children[g.children.length-1].position.set(-4.5,4.55,-4.2);g.children[g.children.length-1].rotation.y=Math.PI/4;g.add(bx(.9,1.8,.1,0x7a4526,-4.5,.9,-2.68,.02),bx(1,.8,.1,M(0x9fd0ee,.2,.3),-6,2.2,-2.68,.02));
 g.add(sp(1.4,M(0xfff0a0,.3,1.5),8,9,-10.5))}
{const g=mkset('city',0x8fc4ea,0x6a6f7a,-16);town(g,-12,10);const tw=tex(256,1024,(x,w,h)=>{x.fillStyle='#3d4d66';x.fillRect(0,0,w,h);for(let a=0;a<5;a++)for(let b=0;b<30;b++){x.fillStyle=rnd(a*3+b*7)>.3?'#9fd0ee':'#2b3a52';x.fillRect(12+a*48,10+b*34,36,24)}});const p=pic(5.2,26,tw,.2);p.position.set(0,13,-3.4);g.add(p,bx(5.2,26,4,0x3d4d66,0,13,-5.5,.05));g.add(bx(80,60,.4,0x8fc4ea,0,25,-16.4,.02));sign(g,'MEGA CORP','#d8442f',0,25.4,-3.3,4.6,1.1,.6)}
{const g=mkset('board',0x3a4258,0x585e70,-6);const sky=tex(1024,400,(x,w,h)=>{const gr=x.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#7fb8ea');gr.addColorStop(1,'#cfe6f8');x.fillStyle=gr;x.fillRect(0,0,w,h);for(let i=0;i<22;i++){const bh=60+rnd(i)*230;x.fillStyle=['#5a6c8a','#6a7c9a','#4a5a78'][i%3];x.fillRect(i*47,h-bh,44,bh);x.fillStyle='#cfe6f8';for(let j=0;j<bh/26-1;j++)x.fillRect(i*47+8,h-bh+10+j*26,10,12)}});
 const win=pic(22,6,sky,.35);win.position.set(0,4.4,-5.95);g.add(win);for(let i=0;i<8;i++)g.add(bx(.18,6.2,.12,0x23283a,-10.5+i*3,4.4,-5.9,.01));g.add(bx(22,.25,.2,0x23283a,0,1.3,-5.9,.01),bx(22,.25,.2,0x23283a,0,7.5,-5.9,.01));
 const ch=tex(800,500,(x,w,h)=>{x.fillStyle='#10141f';x.fillRect(0,0,w,h);x.strokeStyle='#2a3348';x.lineWidth=2;for(let i=1;i<6;i++){x.beginPath();x.moveTo(0,i*h/6);x.lineTo(w,i*h/6);x.stroke()}x.strokeStyle='#3fd06a';x.lineWidth=14;x.beginPath();const P_=[[40,430],[160,400],[260,415],[360,380],[460,390],[560,300],[650,160],[740,20]];P_.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.stroke();x.fillStyle='#3fd06a';x.font='90px Anton';x.fillText('+6000%',60,120)});
 const sc=pic(5.6,3.5,ch,.6);sc.position.set(7.4,4.2,-5.8);g.add(bx(5.9,3.8,.1,0x1c1c26,7.4,4.2,-5.88,.02),sc)}
const TB=new THREE.Group();TB.add(bx(9.6,.18,3.4,M(0x5a3a26,.35),0,1.15,0,.06));for(const x of[-4,4])TB.add(bx(.3,1.1,2.4,0x3a2618,x,.55,0,.03));S.add(TB);
const PADS=new THREE.Group();for(let i=0;i<5;i++){const pd=pic(.55,.42,tex(160,120,(k,w,h)=>{k.fillStyle='#fffbe6';k.fillRect(0,0,w,h);k.strokeStyle='#9fc0e8';for(let j=1;j<5;j++){k.beginPath();k.moveTo(0,j*24);k.lineTo(w,j*24);k.stroke()}k.fillStyle='#1c1c26';k.font='96px Anton';k.textAlign='center';k.fillText('6',w/2,104)}),.4);pd.rotation.x=-Math.PI/2;pd.position.set(-3.2+i*1.6,1.26,-.9);pd.rotation.z=(rnd(i)-.5)*.3;PADS.add(pd)}S.add(PADS);
const ARW=new THREE.Group();{const m=M(0x3fd06a,.4,.5);ARW.add(bx(.6,4,.4,m,0,2,0,.1));const h=mesh(new THREE.ConeGeometry(.9,1.2,4),m);h.position.y=4.6;h.rotation.y=Math.PI/4;ARW.add(h)}S.add(ARW);
{const g=mkset('corner',0xe8e4da,0x9a948a,-4.2);g.add(bx(.4,14,12,M(0xdcd7cb,.9),-4.6,7,1.6,.02),bx(9,.3,.3,0xcfc9bb,0,.15,-4.2,.02),bx(.3,.3,12,0xcfc9bb,-4.4,.15,1.6,.02));
 const n=pic(1.6,.6,tex(512,192,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#1c1c26';x.font='64px Anton';x.textAlign='center';x.fillText('CORNER OFFICE',w/2,96);x.font='44px Anton';x.fillStyle='#d8442f';x.fillText('(just the corner)',w/2,160)}),.4);n.position.set(-2.6,3.6,-3.98);n.rotation.z=.04;g.add(n);g.add(bx(.06,.9,.06,0xd9a52e,-2.6,3.95,-3.97,.01))}
const STOOL=new THREE.Group();STOOL.add(mesh(new THREE.CylinderGeometry(.5,.5,.12,20),M(0x2b2b35,.4)));STOOL.children[0].position.y=1.0;for(let i=0;i<3;i++){const a=i/3*6.283;STOOL.add(cp(.04,1.0,0x9a9a9a,Math.cos(a)*.35,.5,Math.sin(a)*.35))}S.add(STOOL);
const CH=new THREE.Group();{const b=pic(.62,.9,tex(256,372,(k,w,h)=>{const g=k.createLinearGradient(0,0,w,0);g.addColorStop(0,'#3fae4a');g.addColorStop(.5,'#6ad070');g.addColorStop(1,'#3fae4a');k.fillStyle=g;k.fillRect(0,0,w,h);k.fillStyle='#fff';k.font='72px Anton';k.textAlign='center';k.fillText('CHIPS',w/2,110);k.font='34px Anton';k.fillStyle='#fffbe0';k.fillText('SALT &',w/2,200);k.fillText('VINEGAR',w/2,244);k.fillStyle='#f0c45a';k.beginPath();k.ellipse(w/2,310,60,30,.2,0,7);k.fill()}),.4);b.position.z=.085;CH.add(bx(.66,.94,.14,0x3fae4a,0,0,0,.05),b)}S.add(CH);
const RING=new THREE.Group();for(let i=0;i<3;i++){const r=mesh(new THREE.TorusGeometry(.3,.025,8,30),M(0xffffff,.3,1.2));RING.add(r)}S.add(RING);
const ringAt=(x,y,z,t)=>{RING.visible=true;RING.position.set(x,y,z);RING.children.forEach((r,i)=>{const k=((t*1.6+i/3)%1);r.scale.setScalar(.6+k*2.2);r.material.opacity=1-k;r.material.transparent=true})};
'''
shots=r'''
const chips=(c,x,y,z,k=.72)=>{CH.visible=true;CH.scale.setScalar(k);CH.position.set(x,y-.12,z);const a=C[c].userData.L.l;a.rotation.set(-.9,0,-.25)};
const brd=(t,lt='cool')=>{st('board',lt);TB.visible=true;TB.position.set(0,0,-1.6)};
const ring12=(t,lx=0)=>{const seats=[[-3.6,-3.3,0],[-2.2,-3.3,0],[-.75,-3.3,0],[.75,-3.3,0],[2.2,-3.3,0],[3.6,-3.3,0],[-5.4,-2.4,1.2],[-5.4,-.9,1.4],[5.4,-2.4,-1.2],[5.4,-.9,-1.4]];
 seats.forEach(([x,z,r],i)=>{const c=EX[i];P(c,x,-.42,z,r,.95);sway(c,t+i,.4);F(c,{lid:.3,lx:-x/7+lx,ly:-.1})});P(C.bz,0,0,-4.4,0);F(C.bz,{lid:.25,mood:.4})};
const X={
fake(t,u,p){st('st');P(C.me,.7,0,1.6,-.25);walkc(C.me,t,.3);ear('me',t);chips('me',.15,1.15,2.05);F(C.me,{lid:.58,lx:-.6});P(C.nb,-2.4,0,-1.3,.5);up(C.nb,t,1,'l');F(C.nb,{lid:.15,mood:1,lx:.6});look(-.4,2.9,lp(8.4,7.4,p),-.4,2.0,0,44,t)},
wave(t,u,p){st('st');P(C.nb,0,0,-1.2,.1);up(C.nb,t,1,'l');up(C.nb,t,1);F(C.nb,{lid:.1,mood:1,b:.5});look(0,2.6,lp(4.6,4.0,p),0,2.3,-1.2,42,t)},
hello(t,u,p){st('st');P(C.me,0,0,0,-.2);ear('me',t);chips('me',-.55,1.2,.5);F(C.me,{m:vol('y1',t),lid:.58,lx:-.4});look(-.1,2.45,lp(4.2,3.7,p),-.1,2.3,0,42,t)},
notmeeting(t,u,p){st('st');P(C.me,0,0,1.6,0);ear('me',t);chips('me',-.55,1.2,2.1);F(C.me,{lid:.6});look(0,3.0,lp(9.2,8.4,p),0,2.0,1.0,44,t)},
chips(t,u,p){st('st');P(C.me,0,0,0,0);ear('me',t);chips('me',-.55,1.25,.5);F(C.me,{lid:.6,lx:-.3,ly:-.6});look(-.4,1.9,lp(4.2,3.6,p),-.45,1.5,.3,40,t)},
salt(t,u,p){st('st');P(C.me,0,0,0,0);ear('me',t);chips('me',-.55,1.37,.75,1);look(-.55,1.3,lp(2.4,2.0,es(p)),-.55,1.25,.75,40,t)},
who(t,u,p){st('st');P(C.nb,-.3,0,-1.0,.15);F(C.nb,{m:vol('k1',t),lid:.2,mood:.6,b:.6,lx:.4});C.nb.userData.b.rotation.x=.15;look(0,2.5,lp(4.8,4.2,p),-.2,2.2,-1,42,t)},
ceo(t,u,p){st('st');P(C.me,0,0,0,-.25);ear('me',t);chips('me',-.55,1.2,.5);F(C.me,{m:vol('y2',t),lid:.6,lx:-.7});look(-.1,2.45,lp(4.0,3.5,p),-.1,2.3,0,42,t)},
ring(t,u,p){st('st');P(C.me,0,0,0,-.2);ear('me',t,1);chips('me',-.55,1.2,.5);F(C.me,{lid:.6,lx:.6});ringAt(1.15,2.25,.3,t);look(.3,2.45,lp(4.6,3.9,p),.3,2.3,0,42,t)},
while(t,u,p){st('st','drama');P(C.me,0,0,0,-.5);ear('me',t,1);F(C.me,{lid:.62,lx:.9,ly:-.1});ringAt(1.0,2.25,.7,t);look(.6,2.35,lp(2.8,2.3,es(p)),.6,2.25,0,40,t)},
answer(t,u,p){st('st');P(C.me,0,0,0,-.2);const a=C.me.userData.L.r;a.rotation.set(-1.2,0,.5);PH.me.visible=true;PH.me.position.set(1.0,-.15,.85);PH.me.rotation.set(0,-1.2,0);PH.me.userData.s.material.map=PHT.unk;F(C.me,{lid:.6,lx:.3,ly:-.6});ringAt(.55,1.75,1.1,t);look(.3,2.2,lp(3.8,3.2,p),.3,1.9,.4,42,t)},
offer(t,u,p){brd(t);P(C.bz,0,0,-.4,0);ear('bz',t);up(C.bz,t,.3,'l');F(C.bz,{m:vol('c1',t),lid:.2,mood:.8,b:.5});look(0,2.6,lp(5.2,4.6,p),0,2.4,-.4,42,t)},
hellyeah(t,u,p){st('st');P(C.me,0,0,0,-.2);ear('me',t);chips('me',-.55,1.2,.5);F(C.me,{m:vol('y3',t),lid:.58,lx:-.3});look(-.1,2.45,lp(3.9,3.4,p),-.1,2.3,0,42,t)},
what(t,u,p){st('st');P(C.me,1.2,0,1.6,-.2);ear('me',t);chips('me',.65,1.2,2.1);F(C.me,{lid:.62});P(C.nb,-3.2,0,-1.2,.5);F(C.nb,{lid:.3,b:.8,lx:.8});C.nb.userData.hd.rotation.z=.18;look(-.6,3.0,lp(9.4,8.6,p),-.8,2.0,0,44,t)},
suit(t,u,p){brd(t,'warm');P(C.meS,0,0,1.2,0);F(C.meS,{lid:.62});const k=es(p);look(0,lp(1.4,2.6,k),lp(6.2,5.4,k),0,lp(1.2,2.0,k),1.2,42,t)},
top(t,u,p){st('city','cool');const k=es(p);look(0,1.6,15,0,lp(4,23,k),-3,48,t)},
twelve(t,u,p){brd(t);ring12(t);look(0,5.6,lp(7.6,7.0,p),0,1.6,-2.2,46,t)},
look(t,u,p){brd(t,'drama');ring12(t,.0);EX.forEach((c,i)=>{F(c,{lid:.15,lx:0,ly:-.15,b:.5})});F(C.bz,{lid:.1,lx:0});P(C.meS,0,0,1.0,Math.PI);look(lp(1.4,1.1,p),4.4,lp(6.6,6.0,p),0,1.8,-2.4,46,t)},
numbers(t,u,p){brd(t);P(C.bz,0,0,-.6,0);F(C.bz,{m:vol('c2',t),lid:.15,mood:.6,b:.4,lx:.3});const a=C.bz.userData.L.r;a.rotation.set(-1.4,0,.4);look(0,2.6,lp(5.0,4.4,p),0,2.4,-.6,42,t)},
six(t,u,p){brd(t,'drama');P(C.meS,0,0,0,0);F(C.meS,{m:vol('y4',t),lid:.62});look(0,2.4,lp(3.6,3.1,p),0,2.3,0,40,t)},
writes(t,u,p){brd(t);ring12(t);PADS.visible=true;EX.slice(0,6).forEach((c,i)=>{const a=c.userData.L.r;a.rotation.set(-1.1+Math.sin(t*22+i)*.15,0,.2);F(c,{lid:.4,ly:-.9,lx:0});c.userData.hd.rotation.x=.3});look(0,3.6,lp(4.4,3.9,p),0,1.3,-1.6,42,t)},
stock(t,u,p){brd(t);look(lp(5.6,6.4,p),4.2,lp(1.6,.8,p),7.4,4.2,-5.8,44,t)},
wayup(t,u,p){brd(t,'drama');ARW.visible=true;const k=es(Math.min(1,u/1.0));ARW.position.set(3.5,lp(-3,6,k),-3.5);ARW.rotation.z=-.15;ring12(t);EX.forEach(c=>F(c,{lid:.05,b:.9,ly:.8,lx:0}));look(0,3.4,8,2.0,lp(2.5,5.5,k),-3.5,48,t)},
does(t,u,p){brd(t,'warm');P(C.meS,0,0,0,0);F(C.meS,{lid:.6,lx:Math.sin(t*3)*.9});look(0,2.4,lp(4.0,3.5,p),0,2.3,0,40,t)},
genius(t,u,p){brd(t,'warm');P(C.bz,0,0,-.4,0);up(C.bz,t,1);up(C.bz,t,1,'l');F(C.bz,{m:vol('c3',t),lid:.05,mood:1,b:.7});look(0,2.8,lp(5.4,4.8,p),0,2.5,-.4,42,t)},
office(t,u,p){st('corner','cool');P(C.meS,.4,0,-1.0,.2);walkc(C.meS,t,.0);F(C.meS,{lid:.6,lx:-.4});look(.8,3.2,lp(9.0,8.2,p),-.6,2.2,-2,44,t)},
corner(t,u,p){st('corner','cool');P(C.meS,-2.8,0,-2.4,.6);F(C.meS,{lid:.62});look(-1.2,3.0,lp(6.6,6.0,p),-2.8,2.0,-2.6,44,t)},
nooffice(t,u,p){st('corner','cool');look(lp(-1.4,-2.0,es(p)),2.4,lp(3.0,2.2,es(p)),-4.0,2.0,-3.8,46,t)},
sit(t,u,p){st('corner','cool');STOOL.visible=true;STOOL.position.set(-3.2,0,-2.9);P(C.meS,-3.2,-.15,-2.9,.6);F(C.meS,{lid:.62});look(-1.4,2.8,lp(6.2,5.6,p),-3.2,1.8,-2.9,44,t)},
best(t,u,p){st('corner','warm');STOOL.visible=true;STOOL.position.set(-3.2,0,-2.9);P(C.meS,-3.2,-.15,-2.9,.6);F(C.meS,{lid:.6,mood:.25});look(-2.4,2.3,lp(1.2,.6,es(p)),-3.2,2.2,-2.9,40,t)},
walkin(t,u,p){st('corner','cool');STOOL.visible=true;STOOL.position.set(-3.2,0,-2.9);P(C.meS,-3.2,-.15,-2.9,.6);F(C.meS,{lid:.6,lx:.8});const k=es(u/1.0);P(C.nbS,lp(5.5,1.2,k),0,lp(-.4,-1.6,k),-.5);if(u<1)walkc(C.nbS,t);F(C.nbS,{lid:.15,mood:1,lx:-.8});look(-.6,3.2,lp(10.4,9.6,p),-.8,2.0,-2,44,t)},
worktoo(t,u,p){st('corner','cool');P(C.nbS,0,0,-1.2,-.1);up(C.nbS,t,.6);F(C.nbS,{m:vol('k2',t),lid:.15,mood:1,b:.4});look(0,2.6,lp(4.6,4.0,p),0,2.35,-1.2,42,t)},
boss(t,u,p){st('corner','drama');P(C.nbS,0,0,-1.2,0);F(C.nbS,{lid:.25,mood:.4});look(0,lp(1.9,2.2,es(p)),lp(4.4,3.2,es(p)),0,lp(1.6,2.2,es(p)),-1.2,42,t)},
who2(t,u,p){st('corner','cool');P(C.nbS,0,0,-1.2,.1);F(C.nbS,{m:vol('k3',t),lid:.2,mood:.5,b:.6,lx:-.3});C.nbS.userData.b.rotation.x=.12;look(0,2.5,lp(4.6,4.0,p),0,2.3,-1.2,42,t)},
another(t,u,p){st('corner','cool');STOOL.visible=true;STOOL.position.set(-3.2,0,-2.9);P(C.meS,-3.2,-.15,-2.9,.6);ear('meS',t);F(C.meS,{lid:.6,lx:.6});P(C.nbS,1.0,0,-1.4,-.6);F(C.nbS,{lid:.3,lx:-.8,b:.4});look(-.8,3.0,lp(9.0,8.2,p),-1.0,2.0,-2.2,44,t)},
hello2(t,u,p){st('corner','cool');P(C.meS,0,0,0,-.15);ear('meS',t);F(C.meS,{m:vol('y5',t),lid:.6,lx:.5});look(-.1,2.45,lp(4.0,3.5,p),-.1,2.3,0,42,t)},
rings(t,u,p){st('corner','drama');P(C.meS,0,0,0,-.4);ear('meS',t,1);F(C.meS,{lid:.62,lx:.9});ringAt(1.0,2.25,.7,t);look(.5,2.35,lp(3.4,2.8,es(p)),.5,2.25,0,40,t)},
him(t,u,p){st('corner','cool');P(C.nbS,0,0,-1.2,-.2);ear('nbS',t);F(C.nbS,{lid:.15,mood:1,lx:-.6});up(C.nbS,t,1,'l');look(0,2.6,lp(5.0,4.4,p),0,2.35,-1.2,42,t)},
end2(t,u,p){st('corner','cool');P(C.nbS,0,0,-1.2,-.1);ear('nbS',t);F(C.nbS,{m:vol('k4',t),lid:.15,mood:1,b:.4});look(0,2.5,lp(4.2,3.7,p),0,2.35,-1.2,42,t)},
end(t,u,p){st('corner','warm');STOOL.visible=true;STOOL.position.set(-3.2,0,-2.9);P(C.meS,-3.2,-.15,-2.9,.6);ear('meS',t);F(C.meS,{lid:.6,mood:.2});P(C.nbS,1.2,0,-1.4,-.6);ear('nbS',t);F(C.nbS,{lid:.15,mood:1,lx:-.8});const k=es(Math.min(1,u/2.5));look(lp(-1.6,-.6,k),lp(2.6,3.4,k),lp(5.4,10.4,k),lp(-2.8,-1.0,k),2.0,-2.2,44,t)}
};
function reset(){for(const c of Object.values(C)){c.visible=false;c.scale.setScalar(1);for(const k of['l','r']){const a=c.userData.L[k];a.scale.set(1,1,1);a.rotation.set(0,0,0);a.children[1].scale.y=1}c.userData.hd.rotation.set(0,0,0);c.userData.b.rotation.set(0,0,0)}for(const k in PH){PH[k].visible=false;PH[k].userData.s.material.map=PHT.unk}for(const s of Object.values(sets)){s.visible=false;s.position.x=0}for(const g of[TB,PADS,ARW,STOOL,CH,RING])g.visible=false}
'''
open('main.js','w').write(head+chars+mid+mood+sets+shots+tail)
prep()
