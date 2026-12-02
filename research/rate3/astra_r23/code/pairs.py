import argparse
import ctypes as ct
import math
from functools import lru_cache

import numpy as np
from slice import axes, coordinates, fold, KS, move, nearest, POLE, tangent, unit
from study import BUILD, CASES, CODE, DATA, R21, WORK, build, table

@lru_cache(None)
def library():
    path=BUILD/"mixed.dylib"
    if not path.exists() or path.stat().st_mtime<(CODE/"mixed.c").stat().st_mtime:
        build(CODE/"mixed.c",path.name,True)
    obj=ct.CDLL(str(path))
    dbl=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    integer=np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")
    obj.mixed.argtypes=[ct.c_int,integer,ct.c_int,ct.c_int,dbl,ct.c_int,dbl,ct.c_int,integer,dbl]
    return obj


def unique(p):
    _,ind,ids=np.unique(np.round(p,14),axis=0,return_index=True,return_inverse=True)
    return np.ascontiguousarray(p[ind]),ids


def pack(xy):
    x,i=unique(fold(xy[:,0]));y,j=unique(fold(xy[:,1]))
    return (x,y,np.ascontiguousarray(np.column_stack([i,j]),dtype=np.int32))


def degrees(n,strata,seed):
    l=n//2
    if l<=2*strata: return 2*np.arange(1,l+1,dtype=np.int32),np.ones(l),np.arange(l)
    edges=np.arange(strata+1,dtype=int)*l//strata
    rng=np.random.default_rng(seed)
    sampled=np.concatenate([rng.choice(np.arange(a+1,b+1),2,replace=False)
                            for a,b in zip(edges[:-1],edges[1:])])
    return (2*sampled).astype(np.int32),np.repeat(np.diff(edges)/2.,2),np.repeat(np.arange(strata),2)


def evaluate(t,J,xy,strata,seed):
    x,y,ids=pack(xy);n=int(J)//2*2
    js,ws,bins=degrees(n,strata,seed)
    total=np.zeros(len(xy));var=total.copy()
    for start in range(0,len(js),128):
        jj=np.ascontiguousarray(js[start:start+128])
        w=ws[start:start+128]
        q=np.zeros((len(jj),len(xy)))
        library().mixed(len(jj),jj,t,len(x),x,len(y),y,len(xy),ids,q)
        terms=q*q*((2.*jj+1.)/J)[:,None]
        total+=w@terms
        if len(js)<n//2:
            diff=(terms[::2]-terms[1::2])**2
            var+=(w[::2]*(w[::2]-1))@diff
    assert np.isfinite(total).all()
    return total,np.sqrt(var),len(js)


def olddesign(n):
    p=np.loadtxt(R21/"data/axes.csv",skiprows=1,delimiter=",",usecols=(2,3,4))
    pairs=np.loadtxt(R21/"data/pairs.csv",skiprows=1,delimiter=",",usecols=(1,2,3,4),dtype=int)
    ids,ix,iy,f=pairs.T
    if n<=1024:
        keep=np.arange(len(f))
    else:
        keep=[]
        for k in range(13):
            rows=np.flatnonzero(f==k)
            if k in (0,3,4,6,10): pick=rows
            elif k in (1,2,5,9): pick=rows[::max(1,len(rows)//10)]
            else: pick=rows[np.linspace(0,len(rows)-1,min(12,len(rows))).astype(int)]
            keep.extend(pick)
        keep=np.array(keep)
    return np.stack((p[ix[keep]],p[iy[keep]]),axis=1),np.column_stack((f[keep],ids[keep],0.*keep))


def design(J):
    xy,lab=olddesign(int(J))
    pts,h=axes();a=pts[h<=8]
    allxy=[xy];labels=list(lab)
    for k in (0.,*KS):
        q=move(a,k/J,.223)
        allxy.append(np.stack((a,q),axis=1))
        labels.extend((13,i,k) for i in range(len(a)))
    rng=np.random.default_rng(230023)
    fresh=unit(rng.normal(size=(32,2,3)))
    allxy.append(fresh);labels.extend((14,i,0.) for i in range(len(fresh)))
    return np.concatenate(allxy),np.asarray(labels)


def run(case,policy):
    k,t,J=case
    xy,lab=design(J)
    target=WORK/f"p_{k}_{t}.npz"
    if target.exists(): return
    strata= (int(J) if J<=policy else (96 if J<=18000 else 48))
    seed=23000000+100*k+t
    val,se,nj=evaluate(t,J,xy,strata,seed)
    np.savez(target,points=xy,family=lab,values=val,se=se,nj=nj,seed=seed)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("min",type=float);parser.add_argument("max",type=float)
    parser.add_argument("--full",type=float,default=4200)
    args=parser.parse_args()
    for c in sorted(CASES,key=lambda x:x[2]):
        if args.min<=c[2]<=args.max: run(c,args.full)
