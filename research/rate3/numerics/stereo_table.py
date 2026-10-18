"""
dsh11: quantitative table for the orthogonal-slab bound
  N_cap  <=  (# levels q in window) * (max number of states per slab),
at the critical scale eps = 4^{-2k/5} (= 2^{-4k/5}), for frame heights k0 = 0..k.
"""
from math import cos
from stereo_reduce import states

def dot3(u,v):
    s=(0,0)
    for i in range(3):
        s=(s[0]+u[i][0]*v[i][0]+2*u[i][1]*v[i][1], s[1]+u[i][0]*v[i][1]+u[i][1]*v[i][0])
    return s
def X(s): return tuple((s[0][i],s[1][i]) for i in range(3))
def emb1(a): return a[0]+a[1]*2**0.5

def count_OK_interval(A,B):
    if B < A: return 0
    r2=2**0.5; tot=0
    bmax=int((abs(A)+abs(B)+4)/r2)+2
    for b in range(-bmax,bmax+1):
        lo=A-b*r2; hi=B-b*r2
        alo=-int((-lo)//1); ahi=int(hi//1)
        if ahi>=alo: tot+=ahi-alo+1
    return tot

def table(k, k0):
    S=[X(s) for s in states(k)]
    C=states(k0) if k0>0 else [((1,0,0),(0,0,0))]
    eps = 4.0**(-2.0*k/5.0)
    out=[]
    for ci in [X(C[0]), X(C[len(C)//2]), X(C[-1])]:
        thr = 2**(k+k0)*cos(eps)
        slabs={}
        for xi in S:
            d = dot3(xi,ci)
            if emb1(d) >= thr-1e-9:
                key = d   # exact element of O_K (the slab label alpha)
                slabs[key]=slabs.get(key,0)+1
        ncap=sum(slabs.values())
        lev=count_OK_interval(thr, 2**(k+k0))
        ms=max(slabs.values()) if slabs else 0
        out.append((ncap,lev,ms,len(slabs)))
    return eps,out

if __name__=="__main__":
    print("k  k0    eps      1/eps    vol      N_cap  #lev   maxslab  bound   bound/N_cap   4^k0")
    for k in range(2,6):
        for k0 in range(0,min(k,4)+1):
            eps,rows=table(k,k0)
            for (ncap,lev,ms,ns) in rows[:1]:
                vol=4.0**k*eps*eps
                print("%d  %2d  %8.4f  %7.2f  %7.2f  %5d  %5d   %4d   %6d   %8.2f     %4d" %
                      (k,k0,eps,1/eps,vol,ncap,lev,ms,lev*ms,(lev*ms)/max(ncap,1),4**k0))
