import math, random, sys
CX,CY=540,1050; R=190.0; SP=5.0; BR=11; G=1400.0; GAP=0.9
def build(N,seed):
    rnd=random.Random(seed*7+1)
    spin=[];phase=[];grp=[]
    i=0;g=0
    while i<N:
        k=rnd.choice([1,1,2,3,4,6,8,12,18,25]); s=(1.0+0.6*rnd.random())*(1 if g%2==0 else -1); p=rnd.uniform(0,2*math.pi)
        for _ in range(min(k,N-i)): spin.append(s);phase.append(p);grp.append(g);i+=1
        g+=1
    return spin,phase,grp
def simulate(N,seed,maxt=60):
    spin,phase,grp=build(N,seed); rnd=random.Random(seed)
    x,y=CX+40.0,CY-30.0; vx,vy=420.0,-260.0
    dt=1/1200; t=0.0; ring=0; samp=[]; bounces=[]; breaks=[]; k=0; zs=R/(R+SP); tend=None
    while t<maxt:
        vy+=G*dt; x+=vx*dt; y+=vy*dt
        if ring<N:
            dx,dy=x-CX,y-CY; d=math.hypot(dx,dy)
            if d+BR>=R:
                a=(math.atan2(dy,dx)-(spin[ring]*t+phase[ring]))%(2*math.pi); m=BR/R*0.8
                if m<a<GAP-m and d>R:
                    breaks.append(t); ring+=1; x,y=CX+dx*zs,CY+dy*zs; vx*=zs; vy*=zs
                elif not (m<a<GAP-m):
                    nx,ny=dx/d,dy/d; vn=vx*nx+vy*ny
                    if vn>0:
                        vx-=2*vn*nx; vy-=2*vn*ny; sp=math.hypot(vx,vy); tg=max(sp,820)
                        ang=math.atan2(vy,vx)+rnd.uniform(-0.08,0.08); vx,vy=math.cos(ang)*tg,math.sin(ang)*tg
                        bounces.append(t)
                    x,y=CX+nx*(R-BR-0.3),CY+ny*(R-BR-0.3)
        else:
            if tend is None: tend=t
            if t>tend+6: break
        if k%10==0: samp.append((x,y,ring))
        k+=1; t+=dt
    return samp,bounces,breaks,(spin,phase,grp)
def combos(breaks):
    out=[];run=[breaks[0]] if breaks else []
    for b in breaks[1:]:
        if b-run[-1]<0.08: run.append(b)
        else: out.append(run); run=[b]
    if run: out.append(run)
    return out
if __name__=="__main__":
    for N in (100,150,200):
        for s in range(1,9):
            _,b,br,_=simulate(N,s)
            if len(br)<N: print(N,s,"no escape"); continue
            c=combos(br); mx=max(len(r) for r in c)
            print(N,s,"t",round(br[-1],1),"bounces",len(b),"maxcombo",mx,"combos>=5",sum(len(r)>=5 for r in c))
