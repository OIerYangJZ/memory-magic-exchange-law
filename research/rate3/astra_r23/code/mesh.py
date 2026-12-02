import ctypes as ct
import math
import sys
import numpy as np
from pairs import degrees
from slice import axes, fold, Slice
from study import BUILD, CASES, CODE, WORK, build


def run(case,lib):
    k,t,J=case
    name=WORK/f"fine_{k}_{t}.npz"
    if name.exists(): return
    engine=Slice(t,J); n=engine.n
    b=min(8192,math.ceil(.62*n))
    f=min(16384,2**math.ceil(math.log2(.75*n)))
    strata=48 if n<=16384 else 32
    seed=732001+113*k+t
    js,weights,_=degrees(n,strata,seed)
    bins=8
    score=np.zeros((b+1,bins,2))
    lib.fine(b,f,len(js),js,weights/J,engine.v,bins,score)
    assert np.isfinite(score).all()
    keep=np.argsort(-score[:,:,1].ravel())[:500]
    kept=[];values=[]
    for rid in keep:
        i,a=divmod(rid,bins);h,v=score[i,a]
        lam=math.asin(1/math.sqrt(3))*i/b;phi=math.pi*h/(4*f)
        p=fold(np.array([math.cos(lam)*math.cos(phi),math.cos(lam)*math.sin(phi),math.sin(lam)]))
        if all(np.linalg.norm(q-p)*J>.30 for q in kept):
            kept.append(p);values.append(v)
        if len(kept)>=16: break
    pts=np.array(kept);full=engine.value(pts)
    np.savez(name,b=b,f=f,strata=strata,seed=seed,points=pts,screen=values,full=full,
             cells=score[:,:,1].max(axis=0))


if __name__=="__main__":
    dst=build(CODE/"mesh.c","fine.dylib",True)
    lib=ct.CDLL(str(dst));arr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    ia=np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")
    lib.fine.argtypes=[ct.c_int]*3+[ia,arr,arr,ct.c_int,arr]
    for c in sorted(CASES,key=lambda x:x[2]):
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]): run(c,lib)
