"""Balls multiply: every hit on a spinning blade spawns a new ball. Real-time physics, 30 fps output."""
import numpy as np, math, sys
from scipy.spatial import cKDTree
CX,CY=540.0,1000.0; R=440.0; BR=6.5; G=900.0
L=R*0.86; AW=7.0               # blade length, half thickness
OMEGA=(1.35,-0.8)              # two blades, clock-hand style
COOL=0.2
FPS=30; SUB=4; DT=1/(FPS*SUB)
def blade_angle(k,t): return OMEGA[k]*t + (0.0 if k==0 else 2.2)
def simulate(cap=4000, p_spawn=0.55, seed=1, tmax=40, burst_hold=0.0):
    rng=np.random.default_rng(seed)
    pos=np.array([[CX+60,CY-150]],float); vel=np.array([[180.0,0.0]]); gen=np.array([0]); cool=np.zeros(1)
    frames=[]; spawns=[]; wall_hits=[]; t=0.0; burst=None
    while t<tmax:
        for _ in range(SUB):
            n=len(pos)
            vel[:,1]+=G*DT; pos+=vel*DT; cool-=DT
            # ball-ball
            if n>1:
                pr=cKDTree(pos).query_pairs(2*BR,output_type='ndarray')
                if len(pr):
                    i,j=pr[:,0],pr[:,1]; d=pos[j]-pos[i]; dist=np.linalg.norm(d,axis=1)+1e-6; nrm=d/dist[:,None]
                    ov=(2*BR-dist)[:,None]*nrm*0.5
                    np.add.at(pos,i,-ov); np.add.at(pos,j,ov)
                    rv=np.einsum('ij,ij->i',vel[j]-vel[i],nrm); m=rv<0
                    imp=(0.9*rv[m])[:,None]*nrm[m]
                    np.add.at(vel,i[m],imp); np.add.at(vel,j[m],-imp)
            if burst is None or t<burst:
                d=pos-[CX,CY]; dist=np.linalg.norm(d,axis=1); out=dist>R-BR
                if out.any():
                    nrm=d[out]/dist[out,None]; pos[out]=[CX,CY]+nrm*(R-BR)
                    vn=np.einsum('ij,ij->i',vel[out],nrm); vel[out]-=(1.85*np.maximum(vn,0))[:,None]*nrm
                    if out.sum(): wall_hits.append((t,int(out.sum())))
            # blades
            new=[]
            for k in range(2):
                th=blade_angle(k,t); u=np.array([math.cos(th),math.sin(th)])
                rel=pos-[CX,CY]; s=np.clip(rel@u,0,L); q=np.outer(s,u)+[CX,CY]
                dd=pos-q; dist=np.linalg.norm(dd,axis=1)+1e-6; hit=dist<BR+AW
                if hit.any():
                    nrm=dd[hit]/dist[hit,None]; pos[hit]=q[hit]+nrm*(BR+AW)
                    va=OMEGA[k]*s[hit,None]*np.array([-u[1],u[0]])
                    vr=vel[hit]-va; vn=np.einsum('ij,ij->i',vr,nrm); m=vn<0
                    vh=vel[hit]; vh[m]-=(1.9*vn[m])[:,None]*nrm[m]; vel[hit]=vh
                    if burst is None:
                        idx=np.nonzero(hit)[0]
                        for a,ii in enumerate(idx):
                            if cool[ii]<=0 and len(pos)+len(new)<cap and rng.random()<p_spawn:
                                cool[ii]=COOL
                                nn=nrm[a]; tang=np.array([-nn[1],nn[0]])
                                new.append((pos[ii]+nn*2.2*BR+tang*rng.uniform(-3,3), vel[ii]+nn*rng.uniform(80,200)+tang*rng.uniform(-120,120), ii))
            if new:
                P=np.array([a for a,_,_ in new]); V=np.array([b for _,b,_ in new])
                g=int(math.log2(len(pos)+len(new)))
                pos=np.vstack([pos,P]); vel=np.vstack([vel,V]); gen=np.concatenate([gen,np.full(len(new),g)]); cool=np.concatenate([cool,np.full(len(new),COOL)])
                spawns.append((t,len(new),len(pos)))
            vel=np.clip(vel,-2600,2600)
            if burst is None and len(pos)>=cap: burst=t+burst_hold
            if burst is not None and t>=burst and t-DT<burst:
                d=pos-[CX,CY]; dist=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; vel+=d/dist*rng.uniform(500,1400,(len(pos),1))
            t+=DT
        frames.append((pos.astype(np.float32).copy(),gen.copy()))
        if burst is not None and t>burst+4.5: break
    return frames,spawns,wall_hits,burst
if __name__=="__main__":
    import time
    for p in [float(a) for a in sys.argv[1:]] or [0.5]:
        t0=time.time(); fr,sp,wh,b=simulate(p_spawn=p,tmax=45)
        print("p",p,"burst at",None if b is None else round(b,1),"frames",len(fr),"balls",len(fr[-1][0]),"cpu",round(time.time()-t0,1))
