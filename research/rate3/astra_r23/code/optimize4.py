import sys
import numpy as np
from pairs import evaluate
from slice import coordinates, fold, POLE
from study import CASES,WORK


def perturb(xy,steps,J):
    return np.stack((coordinates(xy[0],steps[:,:2],J),coordinates(xy[1],steps[:,2:],J)),axis=1)


def ascend(case,seeds,pole):
    k,t,J=case
    strata=(int(J) if J<=1024 else 24 if J<=18000 else 10)
    seed=6400023+t*53+k
    hist=[]
    for origin,center in seeds:
        start=fold(center);cur=start.copy();iters=0;laststep=0.
        if np.linalg.norm(start-POLE)<1e-14:
            hist.append([origin,*start.ravel(),*start.ravel(),0,int(J)//2,pole,0.,0.])
            continue
        h=.04
        directions=np.eye(4)
        axes=np.vstack((np.zeros(4),h*directions,-h*directions))
        for trial in range(7):
            vals,_,nj=evaluate(t,J,perturb(cur,axes,J),strata,seed)
            value=vals[0];grad=(vals[1:5]-vals[5:9])/(2*h)
            curv=(vals[1:5]+vals[5:9]-2*value)/h**2
            if np.linalg.norm(grad)<max(1.,value)*1.e-7 and max(curv)<0: break
            step=grad/np.maximum(-curv,max(.03,value*.02))
            if np.linalg.norm(step)<1.e-8:
                step=directions[np.argmax(curv)]*.3
            step/=max(1.,np.linalg.norm(step)/1.2)
            candidates=perturb(cur,np.array([step,step*.5,step*.125]),J)
            values,_,_=evaluate(t,J,candidates,strata,seed)
            i=values.argmax()
            if values[i]<=value+1e-9*max(value,1.): break
            cur=fold(candidates[i]);value=values[i];iters+=1
            laststep=np.linalg.norm(step)*(1.,.5,.125)[i]
        hist.append([origin,*start.ravel(),*cur.ravel(),iters,nj,value,np.linalg.norm(grad),laststep])
    return hist


def run(case):
    k,t,J=case
    dest=WORK/f"newton_{k}_{t}.npz"
    if dest.exists(): return
    p=np.load(WORK/f"p_{k}_{t}.npz");s=np.load(WORK/f"s_{k}_{t}.npz")
    xy=fold(p['points']);v=p['values'];lab=p['family'][:,0]
    d=J*np.linalg.norm(xy-POLE,axis=2)
    ar=np.flatnonzero((lab==3)|(lab==4)|((lab==13)&(p['family'][:,2]==0)))
    non=ar[np.min(d[ar],axis=1)>2]
    core=xy[non[v[non].argmax()]]
    disp=np.linalg.norm(xy-core[None],axis=2)*J
    near=np.flatnonzero((disp.max(axis=1)>.1)&(disp.max(axis=1)<1.8))
    seeds=[(0,np.array([POLE,s['meshpoints'][s['meshvalues'].argmax()]])),
           (1,xy[v.argmax()]),(2,core)]
    if len(near): seeds.append((3,xy[near[v[near].argmax()]]))
    hist=ascend(case,seeds,s['row'][-2])
    seed=6400023+t*53+k
    np.savez(dest,rows=hist,seed=seed)


if __name__=="__main__":
    for c in sorted(CASES,key=lambda a:a[2]):
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]) and (WORK/f"p_{c[0]}_{c[1]}.npz").exists():
            run(c)
