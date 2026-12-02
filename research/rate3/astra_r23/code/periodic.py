import sys
import numpy as np
from orbits import PERIOD,word_axes
from pairs import evaluate
from slice import fold,KS,move,POLE,Slice
from study import CASES,WORK
from transfer import tree_step


def design(J):
    items=word_axes(6);a=np.array([r[1] for r in items]);h=np.array([r[0] for r in items])
    xy=[];lab=[]
    for i,p in enumerate(a):
        xy.append([p,p]);lab.append((0,i,i,0.))
        for K in (.5,2.,8.):
            xy.append([p,move(p,K/J,.613)]);lab.append((1,i,-1,K))
        if h[i]<=3:
            for j,q in enumerate(a):
                if h[j]<=3 and i<=j:xy.append([p,q]);lab.append((2,i,j,0.))
            rr=np.array([p])
            for l in range(1,4):
                rr=tree_step(rr);_,unique=np.unique(np.round(rr,12),axis=0,return_index=True)
                rr=rr[np.sort(unique)]
                for j,q in enumerate(rr):xy.append([p,q]);lab.append((2+l,i,j,0.))
    return np.array(xy),np.array(lab),a


def run(case):
    k,t,J=case;file=WORK/f"period_{k}_{t}.npz"
    if file.exists():return
    xy,lab,a=design(J)
    strata=int(J) if J<=2400 else 36 if J<=18000 else 24
    q,se,n=evaluate(t,J,xy,strata,260023+100*k+t)
    np.savez(file,points=xy,family=lab,values=q,se=se,nj=n)


def slice_run(case):
    k,t,J=case;file=WORK/f"pslice_{k}_{t}.npz"
    if file.exists():return
    a=np.array([r[1] for r in word_axes(6)])
    pts=[a];fam=[(i,0.,0.) for i in range(len(a))]
    for phi in (.223,2.37):
        for K in KS:
            pts.append(move(a,K/J,phi));fam.extend((i,K,phi) for i in range(len(a)))
    pts=np.vstack(pts);v=Slice(t,J).value(pts)
    np.savez(file,points=pts,family=fam,values=v)


if __name__=="__main__":
    for c in sorted(CASES,key=lambda a:a[2]):
        if float(sys.argv[2])<=c[2]<=float(sys.argv[3]): (run if sys.argv[1]=="mixed" else slice_run)(c)
