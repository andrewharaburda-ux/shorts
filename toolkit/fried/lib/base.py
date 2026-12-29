"""Shared scene pieces. parts() returns (head, mid, mood, tail) of JS; an episode puts its characters, sets and shots between them."""
import os,shutil
LIB=os.path.dirname(os.path.abspath(__file__));BASE=os.path.join(LIB,'base_main.js')
def prep():
    """Put the page, fonts and three.js next to the episode's main.js. Run from the episode folder."""
    for f in('index.html','p.ttf','anton.ttf'):shutil.copy(os.path.join(LIB,f),f)
    if not os.path.lexists('node_modules'):os.symlink(os.path.join(LIB,'node_modules'),'node_modules')
def parts(hi,wc,extra=''):
    s=open(BASE).read()
    head=s[:s.index("const C={me:mk(")];mid=s[s.index("// ---- sets"):s.index("const wood=M(")];mood=s[s.index("// ---- mood"):s.index("function klass(")];tail=s[s.index("// captions"):]
    a=tail.index("const HI=/");b=tail.index(",WC={");c=tail.index("};",b)
    tail=tail[:a]+"const HI=/^("+hi+")$/i,WC="+wc+";"+tail[c+2:]
    tail=tail.replace("if(n=='fridge'||n=='mom1'&&0){}","").replace("function cap(ws",extra+"\nfunction cap(ws",1).replace("&&q.length>3||/^(94|dog)/.test(q)","")
    lib=r'''
const st=(k,l='cool')=>{sets[k].visible=true;light(l);if(l=='cool'){key.intensity=40;amb.intensity=.32}};
const walkc=(c,t,k=1)=>{const w=c.userData,s=Math.sin(t*8+c.id);w.L.l.rotation.x=s*.6*k;w.L.r.rotation.x=-s*.6*k;w.b.position.y=Math.abs(Math.cos(t*8+c.id))*.07;w.b.rotation.z=s*.04};
const up=(c,t=0,w=0,s='r')=>{const a=c.userData.L[s],g=s=='r'?1:-1;a.rotation.set(0,0,g*(2.5+Math.sin(t*13)*.22*w));a.scale.set(1,2.05,1);a.children[1].scale.y=.52};
const sign=(g,txt_,c,x,y,z,w=3,h=.8,e=.5,f0='Anton')=>{const p=pic(w,h,tex(1024,Math.round(1024*h/w),(k,W_,H_)=>{k.fillStyle=c;k.fillRect(0,0,W_,H_);k.fillStyle='#fff';let f=H_*.72;k.font=f+'px '+f0;while(k.measureText(txt_).width>W_*.9){f*=.95;k.font=f+'px '+f0}k.textAlign='center';k.textBaseline='middle';k.fillText(txt_,W_/2,H_*.54)}),e);p.position.set(x,y,z);g.add(p);return p};
function car(col,taxi){const g=new THREE.Group(),m=M(col,.3),dk=M(0x1c1f28,.5),gl=M(0x2b3140,.4);g.add(bx(6.4,1.15,3.5,m,0,1.05,0,.28),bx(3.7,.22,3.3,m,-.35,3.4,0,.1),bx(3.4,.5,3.2,gl,-.35,1.55,0,.05));for(const z of[-1.5,1.5])for(const x of[-2.1,-.35,1.35])g.add(cp(.085,1.7,m,x,2.45,z,x>1?.12:x<-2?-.1:0));for(const x of[-2.05,2.05])for(const z of[-1.6,1.6]){const w=mesh(new THREE.CylinderGeometry(.62,.62,.42,30),dk);w.rotation.x=Math.PI/2;w.position.set(x,.62,z);const h=mesh(new THREE.CylinderGeometry(.3,.3,.45,20),M(0xd8dce4,.3));h.rotation.x=Math.PI/2;h.position.copy(w.position);g.add(w,h)}for(const z of[-1.15,1.15]){g.add(sp(.24,M(0xfff3c4,.2,.9),3.16,1.2,z,.5,1,1),sp(.2,M(0xe03a30,.2,.5),-3.18,1.2,z,.4,1,1))}g.add(bx(.12,.3,1.5,dk,3.2,.95,0,.04),bx(.2,.2,3.4,0xd8dce4,3.2,.6,0,.08));
 if(taxi){for(let i=0;i<14;i++)g.add(bx(.22,.2,.04,i%2?0x16161c:0xffffff,-1.5+i*.22,1.32,1.76,.01));g.add(bx(1.2,.42,.6,M(0xfff1b8,.3,.6),.5,3.72,0,.08));const p=pic(1.1,.36,tex(512,168,(x,w,h)=>{x.fillStyle='#fff1b8';x.fillRect(0,0,w,h);x.fillStyle='#16161c';x.font='130px Anton';x.textAlign='center';x.fillText('TAXI',w/2,134)}),.6);p.position.set(.5,3.72,.31);g.add(p)}S.add(g);return g}
const PC=[0xd8442f,0xf0b429,0x3f8fd0,0x4aa35c,0xb55bb0,0xf07f3c,0xf1e6cf,0x2fb5a8];
function town(g,z=-7,n=7){for(let i=0;i<n;i++){const h=6+rnd(i+3)*4,c=[0xd98f6a,0x7f9fc4,0xe3c08a,0x9a7fb0,0x86b59a,0xc97b78][i%6];const t=tex(256,512,(x,w,H_)=>{x.fillStyle='#'+c.toString(16);x.fillRect(0,0,w,H_);for(let a=0;a<4;a++)for(let b=0;b<7;b++){x.fillStyle=rnd(a+b*5+i*9)>.45?'#ffe7a8':'#4a5874';x.fillRect(22+a*58,28+b*68,38,44)}});const b=pic(3.4,h,t,.12);b.position.set((i-(n-1)/2)*3.6,h/2,z+.02);g.add(b,bx(3.4,h,1.6,c,(i-(n-1)/2)*3.6,h/2,z-.82,.05))}}
'''
    return head,mid,mood+lib,tail
