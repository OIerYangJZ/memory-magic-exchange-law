import ctypes as ct
import math
import sys
import numpy as np
from slice import fold,Slice
from study import CODE,WORK,CASES,build


def run(case,lib):
    k,t,J=case;name=WORK/f"wide_{k}_{t}.npz"
    if name.exists():return
    eng=Slice(t,J);n=eng.n
    b=1024 if n<=16384 else 512 if n<=38000 else 384
    f=4096
    score=np.zeros((b+1,f+1));lib.wholemesh(n,b,f,eng.v,score)
    assert np.isfinite(score).all()
    nb=16
    cand=[]
    for h in range(nb):
        sl=score[:,h*(f+1)//nb:(h+1)*(f+1)//nb]
        i,j=np.unravel_index(sl.argmax(),sl.shape)
        cand.append((i,h*(f+1)//nb+j,sl[i,j]/J))
    cand.sort(key=lambda v:-v[2])
    i,j,val=np.array(cand).T
    lam=i*math.asin(1/math.sqrt(3))/b;phi=j*math.pi/(4*f)
    pts=fold(np.column_stack((np.cos(lam)*np.cos(phi),np.cos(lam)*np.sin(phi),np.sin(lam))))
    checks=eng.value(pts)
    assert max(abs(val-checks))<1.e-4
    np.savez(name,b=b,f=f,points=pts,values=val,check=checks)


if __name__=="__main__":
    lib=ct.CDLL(str(build(CODE/"wholemesh.c","wholemesh.dylib",True)))
    arr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    lib.wholemesh.argtypes=[ct.c_int]*3+[arr,arr]
    for c in sorted(CASES,key=lambda a:a[2]):
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]):run(c,lib)
