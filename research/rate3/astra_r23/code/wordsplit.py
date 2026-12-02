import itertools
import math
import numpy as np
from orbits import H,S,T,PERIOD
from pairs import evaluate
from slice import POLE,unit
from study import R21,WORK

CAP=32


def harmonic_sums(points):
    x,y,z=points.T
    x4=(x*x-y*y)**2-(2*x*y)**2
    y4=4*x*y*(x*x-y*y)
    re=np.ones_like(z);im=np.zeros_like(z)
    summ=np.zeros((CAP//2+1,CAP//4+1))
    for m in range(0,CAP+1,4):
        scale=math.sqrt(math.comb(2*m,m)/4**m)*(math.sqrt(2) if m else 1.)
        prev=np.zeros_like(z);cur=re*scale
        summ[m//2,m//4]=cur.sum()
        for j in range(m+1,CAP+1):
            a=(2*j-1)/math.sqrt(j*j-m*m)
            b=math.sqrt(((j-1)**2-m*m)/(j*j-m*m))
            prev,cur=cur,a*z*cur-b*prev
            if j%2==0:summ[j//2,m//4]=cur.sum()
        re,im=re*x4-im*y4,re*y4+im*x4
    return summ


def halves(point):
    cs=[]
    for p in itertools.permutations(range(3)):
        for signs in itertools.product((-1,1),repeat=3):
            c=np.eye(3)[list(p)]*np.array(signs)[:,None]
            if np.linalg.det(c)>0:cs.append(c@point)
    v=np.stack(cs)
    neg=(-1.)**np.arange(CAP//4+1)
    moments={s:np.zeros((CAP//2+1,CAP//4+1)) for s in (14,15)}
    for d in range(16):
        w=harmonic_sums(v)
        assert w[0,0]==24*(1<<d)
        for s in moments:
            if s>=d:moments[s]+=w*(neg if (s-d)%2 else 1.)
        if d<15:v=np.concatenate((v@(H@T).T,v@(S@H@T).T))
    for s in moments:
        assert moments[s][0,0]==24*(2**(s+1)-1)
        moments[s]/=24*2**(s/2)
    return moments


def validation():
    path=WORK/"word30.npy"
    p=np.loadtxt(R21/"data/axes.csv",skiprows=1,delimiter=",",usecols=(2,3,4))
    ix=np.loadtxt(R21/"data/pairs.csv",skiprows=1,delimiter=",",usecols=(2,3,4),dtype=int)
    generic=p[ix[ix[:,2]==8][0,:2]]
    xy=np.array([[POLE,POLE],[PERIOD,PERIOD],generic])
    j=np.arange(2,CAP+1,2)
    if path.exists():ref=np.load(path)
    else:
        pts=np.vstack((POLE,PERIOD,generic))
        w=[halves(v) for v in pts]
        ref=[]
        for i,k in ((0,0),(1,1),(2,3)):
            q=(w[i][15]*w[k][15]-w[i][14]*w[k][14]).sum(axis=1)[1:]
            ref.append((2*j+1.)@(q*q)/CAP)
        np.save(path,ref)
    vals=evaluate(30,CAP,xy,CAP,0)[0]
    return [[7,0,30,CAP,i,1,v,r,abs(v-r)] for i,(v,r) in enumerate(zip(vals,ref))]


if __name__=="__main__":validation()
