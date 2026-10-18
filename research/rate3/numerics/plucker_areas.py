"""
dsh12: Pluecker / symplectic-area test.

State x in O_K^3, |x|^2 = 4^k.  Spinor w = (i x1, x2 + i x3) in C^2,
|w|^2 = x1^2+x2^2+x3^2 = 4^k.  For two states define
    Z(x,y) = det_C(w_x, w_y) = w_x1 w_y2 - w_x2 w_y1  in Z[sqrt2,i].
|Z| = |w_x||w_y| sin(theta), theta the projective angle.  The eps-cap around
x is |Z| <= 4^k sin(eps) (approx).

We test:
 (1) the Pluecker identity for 4 spinors,
 (2) the number of *distinct* Z values in the cap disk vs vol = 4^{k/5},
 (3) the maximum fibre size #{y : Z(x,y)=z}.
"""
import sys, cmath
from math import isqrt, sin

def states(k):
    A = 4**k
    amax = isqrt(A)
    out = []
    rng = range(-amax, amax+1)
    for a1 in rng:
        s1=a1*a1
        for a2 in rng:
            s2=s1+a2*a2
            if s2>A: continue
            for a3 in rng:
                sa=s2+a3*a3
                if sa>A: continue
                m2=A-sa
                if m2%2: continue
                m=m2//2
                bmax=isqrt(m)
                for b1 in range(-bmax,bmax+1):
                    t1=b1*b1
                    for b2 in range(-isqrt(m-t1) if m>=t1 else -1, (isqrt(m-t1) if m>=t1 else -1)+1):
                        t2=t1+b2*b2
                        if t2>m: continue
                        rem=m-t2
                        b3=isqrt(rem)
                        if b3*b3!=rem: continue
                        for b3s in ({b3,-b3} if b3 else {0}):
                            if a1*b1+a2*b2+a3*b3s!=0: continue
                            out.append((a1,b1,a2,b2,a3,b3s))
    # mod +-1
    return out

def spin(x):
    a1,b1,a2,b2,a3,b3=x
    # z1 = i*x1 = i*(a1+b1 s) = i a1 + i b1 s
    # z2 = x2 + i x3 = (a2+b2 s) + i(a3+b3 s)
    # return (Re z1, Im z1, Re z2, Im z2) with s=sqrt2
    s=2**0.5
    return (0.0, a1+b1*s, a2+b2*s, a3+b3*s)

def det(z,w):
    return complex(z[0],z[1])*complex(w[2],w[3]) - complex(z[2],z[3])*complex(w[0],w[1])

for k in [2,3,4]:
    X=states(k)
    R2=4**k
    eps=4**(-2*k/5)
    vol=4**(k/5)
    # exact Z values as (a,b,c,d) in Z[sqrt2]+i Z[sqrt2]? use rounded ints: Z = (real a+b s) + i (c+d s)
    # instead use complex float and bucket by exact representation: compute exact components
    S=2**0.5
    W=[spin(x) for x in X]
    n=len(X)
    print(f"k={k} states={n} eps={eps:.5f} vol={vol:.3f} 1/eps={1/eps:.3f} R2={R2}", flush=True)
    # pick a few centres (including a Clifford one x=(2^k,0,0) if present)
    centres=[0, n//3, n//2, n-1]
    for ci in centres:
        w=W[ci]
        # compute all Z exact-ish as complex; fibre dict with rounding to 1e-9
        vals={}
        capcount=0
        capz={}
        for j in range(n):
            z=det(w,W[j])
            key=(round(z.real,9),round(z.imag,9))
            vals[key]=vals.get(key,0)+1
            if abs(z)<=R2*sin(eps)+1e-9:
                capcount+=1
                capz[key]=capz.get(key,0)+1
        maxfib=max(vals.values())
        capmaxfib=max(capz.values()) if capz else 0
        print(f"  centre {ci}: capcount={capcount} distinctZ_total={len(vals)} maxfib_total={maxfib} "
              f"distinctZ_cap={len(capz)} maxfib_cap={capmaxfib}", flush=True)
