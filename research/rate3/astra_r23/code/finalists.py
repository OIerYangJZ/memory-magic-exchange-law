import sys
import numpy as np
from pairs import evaluate
from slice import axes,fold,Slice
from study import CASES,WORK
from transfer import values


def run(case):
    k,t,J=case;name=WORK/f"finalists_{k}_{t}.npz"
    if name.exists():return
    p=np.load(WORK/f"p_{k}_{t}.npz");cv=np.load(WORK/f"cv_{k}_{t}.npz")
    ids=np.unique(np.r_[np.argsort(-p["values"])[:12],np.argsort(-cv["values"])[:12]])
    xy=fold(p["points"][ids]);a=axes()[0][:4]
    ds=np.linalg.norm(xy[:,:,None,:]-a[None,None,:,:],axis=-1)
    side,lev=np.unravel_index(ds.reshape(len(ids),-1).argmin(axis=1),(2,4))
    h=np.where(ds.min(axis=(1,2))<1.e-12,lev,-1)
    q=np.zeros(len(h));eng=Slice(t,J)
    for l in range(-1,4):
        take=np.flatnonzero(h==l)
        if len(take)==0:continue
        if l==-1:q[take]=evaluate(t,J,xy[take],int(J),0)[0]
        else:
            targets=xy[take,1-side[take]]
            q[take]=eng.value(targets) if l==0 else values(l,targets,eng)
    np.savez(name,ids=ids,values=q,level=h)


if __name__=="__main__":
    for c in CASES:
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]) and (WORK/f"cv_{c[0]}_{c[1]}.npz").exists():run(c)
