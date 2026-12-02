import sys
import numpy as np
from scipy.sparse import csr_matrix

from slice import axes,fold,kernel,KS,move,parameters,POLE,Slice,unit
from study import CASES,WORK

COEF=((1,),(-1,1),(-2,-1,1),(2,-4,-1,1))


def tree_step(states):
    p=np.asarray(states)
    result=[]
    for i in range(3):
        a,b=(i+1)%3,(i+2)%3
        v=p.copy()
        v[:,a]=(p[:,a]-p[:,b])/np.sqrt(2)
        v[:,b]=(p[:,a]+p[:,b])/np.sqrt(2)
        result.append(v)
    return fold(np.concatenate(result))


def values(level,x,eng):
    j=np.arange(2,eng.n+1,2)
    lib=kernel();lib.moments_at.argtypes=lib.scatter.argtypes
    allp=[];lookup={};rows=[];cols=[];data=[]
    for i,v in enumerate(x):
        points=np.array([v])
        for deg,coef in enumerate(COEF[level]):
            for y in points:
                key=tuple(np.round(y,13)); idx=lookup.get(key)
                if idx is None:
                    idx=len(allp);allp.append(y);lookup[key]=idx
                rows.append(i);cols.append(idx);data.append(coef/2**level)
            if deg<level: points=tree_step(points)
    matrix=csr_matrix((data,(rows,cols)),shape=(len(x),len(allp)))
    matrix.eliminate_zeros()
    active=np.unique(matrix.indices)
    par,cap,ind=parameters(np.array(allp)[active],eng.n)
    moments=np.empty((len(cap),len(j)))
    lib.moments_at(eng.n,len(cap),par,cap,eng.v,moments)
    q=matrix[:,active[ind]]@moments
    return q**2@((2*j+1.)/eng.J)


def run(case):
    k,t,J=case;name=WORK/f"transfer_{k}_{t}.npz"
    if name.exists(): return
    a,h=axes();a=a[h<=8]
    rng=np.random.default_rng(420023)
    rand=fold(rng.normal(size=(24,3)))
    xy=[];val=[];lab=[]
    eng=Slice(t,J)
    for level in range(1,4):
        src=a[level]
        x=fold(np.vstack((a,rand,np.ones(3),*[move(src,d/J,phi) for phi in (.223,1.037) for d in KS])))
        val.extend(values(level,x,eng))
        xy.extend(np.stack((np.broadcast_to(src,x.shape),x),axis=1))
        lab.extend((level,i) for i in range(len(x)))
    np.savez(name,points=xy,values=val,family=lab)


if __name__=="__main__":
    for c in CASES:
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]):run(c)
