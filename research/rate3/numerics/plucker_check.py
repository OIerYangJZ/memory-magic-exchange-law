"""
dsh12: exact checks for the Pluecker / symplectic-area fibration.

 (1) Z(x,y) = det_C(w_x,w_y) is (up to 1/4) an element of Z[zeta_8].
 (2) |Z|^2 + |<w_x,w_y>|^2 = |w_x|^2 |w_y|^2  (Lagrange identity).
 (3) For fixed x the fibre {y : Z(x,y)=z} is the set of states on a rational
     circle; we measure its size for k <= 4.
 (4) cap count = sum over z of fibre size; the number of distinct z and the
     max fibre, for generic and for Clifford/axis centres.
"""
from math import isqrt, sin, gcd
exec(open('plucker_areas.py').read().split('for k in [2,3,4]:')[0])

def inner(z,w):
    return complex(z[0],z[1])*complex(w[0],-w[1]) + complex(z[2],z[3])*complex(w[2],-w[3])

for k in [2,3,4]:
    X=states(k); W=[spin(x) for x in X]; n=len(X); R2=4**k
    eps=4**(-2*k/5); thr=R2*sin(eps)
    print(f"=== k={k} n={n} eps={eps:.6f} thr={thr:.4f} 1/eps={1/eps:.3f}")
    # Lagrange identity on a sample
    ok=0; bad=0
    for i in range(0,n,7):
        for j in range(0,n,11):
            z=det(W[i],W[j]); ip=inner(W[i],W[j])
            if abs(abs(z)**2+abs(ip)**2-R2*R2)<1e-6: ok+=1
            else: bad+=1
    print(f"  Lagrange identity: ok={ok} bad={bad}")
    # fibres for a few centres
    for ci in [0, n//3, n//2]:
        w=W[ci]; fib={}
        for j in range(n):
            z=det(w,W[j]); key=(round(z.real,9),round(z.imag,9))
            fib[key]=fib.get(key,0)+1
        cap={z:c for z,c in fib.items() if abs(complex(*z))<=thr+1e-9}
        capcount=sum(cap.values())
        print(f"  centre {ci}: capcount={capcount}, distinct areas={len(cap)}, "
              f"max fibre={max(cap.values()) if cap else 0}, total distinct={len(fib)}, "
              f"global max fibre={max(fib.values())}")
