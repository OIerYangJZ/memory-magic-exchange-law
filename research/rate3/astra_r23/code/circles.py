import ctypes as ct
import math
import sys
import numpy as np
from scipy.fft import dct
from slice import Slice,fold
from study import CODE,WORK,CASES,build


def run(case,lib):
    k,t,J=case;name=WORK/f"ring_{k}_{t}.npz"
    if name.exists():return
    eng=Slice(t,J);n=eng.n
    lat=np.array([0.,1/J,8/J,math.asin(1/math.sqrt(3))])
    f=2**math.ceil(math.log2(4*n))
    a=np.zeros((len(lat),n//2+1))
    lib.circles(n,len(lat),lat,eng.v,a)
    buf=np.zeros((len(lat),f+1));buf[:,:a.shape[1]]=a/J;buf[:,1:-1]*=.5
    score=dct(buf,type=1,axis=1,overwrite_x=True)
    ih=score.argmax(axis=1);ph=ih*np.pi/(4*f)
    pts=fold(np.column_stack((np.cos(lat)*np.cos(ph),np.cos(lat)*np.sin(ph),np.sin(lat))))
    full=eng.value(pts)
    np.savez(name,lat=lat,f=f,ih=ih,points=pts,values=score[np.arange(len(lat)),ih],independent=full)


if __name__=="__main__":
    lib=ct.CDLL(str(build(CODE/"circles.c","circles.dylib",True)))
    dbl=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    lib.circles.argtypes=[ct.c_int,ct.c_int,dbl,dbl,dbl]
    for case in sorted(CASES,key=lambda c:c[2]):
        if float(sys.argv[1])<=case[2]<=float(sys.argv[2]):run(case,lib)
