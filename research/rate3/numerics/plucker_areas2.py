"""
dsh12: how many distinct Pluecker areas Z(x,y) fall in the cap disk?
Fix x (a centre), y runs over ALL states.  Count distinct Z with |Z| <= R^2 sin(eps).
This is an upper bound for the number of distinct areas of a cap, hence a
pigeonhole bound on the cap count (fibres are bounded by the divisor bound).
"""
import cmath
from math import isqrt, sin
exec(open('plucker_areas.py').read().split('for k in [2,3,4]:')[0])

for k in [2,3,4]:
    X=states(k); W=[spin(x) for x in X]; n=len(X); R2=4**k
    eps=4**(-2*k/5); vol=4**(k/5); thr=R2*sin(eps)
    print(f"k={k} n={n} eps={eps:.5f} vol={vol:.3f} thr={thr:.4f}", flush=True)
    for ci in [0, n//3, n//2]:
        w=W[ci]
        allz=set(); disc=set()
        for j in range(n):
            z=det(w,W[j]); key=(round(z.real,9),round(z.imag,9))
            allz.add(key)
            if abs(z)<=thr+1e-9: disc.add(key)
        # cap count
        cap=sum(1 for j in range(n) if abs(det(w,W[j]))<=thr+1e-9)
        print(f"   c={ci}: capcount={cap} possibleZ_in_disk={len(disc)} distinctZ_all={len(allz)} "
              f"ratio_possible/cap={len(disc)/max(cap,1):.2f} possible/vol={len(disc)/vol:.2f}", flush=True)
