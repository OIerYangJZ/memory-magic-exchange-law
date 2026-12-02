import math
import sys
import numpy as np
from slice import axes,fold,KS,local_slice,move,Slice
from study import CASES,WORK


def run(case):
    k,t,J=case;name=WORK/f"rays_{k}_{t}.npz"
    if name.exists():return
    a,h=axes();pts=[];lab=[]
    def ray(indices,K,phi):
        pts.append(move(a[indices],K/J,phi))
        lab.extend((i,K,phi) for i in indices)
    for phi in (math.pi+.173,1.5*math.pi+.31):
        for K in KS: ray(np.arange(len(a)),K,phi)
    low=np.flatnonzero(h<=8)
    for l in range(8):
        phi=(l+.31)*math.pi/4
        for p in range(17):ray(low,.25*2**(p/2),phi)
    pts=np.vstack(pts);eng=Slice(t,J)
    v=eng.value(pts)
    chosen=fold(pts[v.argmax()])
    loc=local_slice(eng,[(3,chosen)])
    np.savez(name,points=pts,family=lab,values=v,local=loc)


if __name__=="__main__":
    for c in sorted(CASES,key=lambda a:a[2]):
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]):run(c)
