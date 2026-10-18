#!/usr/bin/env python3
"""dsh round 6: rational-jet fibration of the critical tube.

States are (u,t) in Z[zeta_8]^2 with |u|^2+|t|^2 = 2^k in both embeddings, parametrised by
integer quadruples (a,b,c,d) with A = a^2+b^2+c^2+d^2, B = ab+bc+cd-da and
   |sigma_1(x)|^2 = A + B*sqrt2,   |sigma_2(x)|^2 = A - B*sqrt2.
For the identity coset (core plane Pi = span_R{1,i}) the state is the quaternion w = u + j t,
the transverse coordinates ("jets") are t, and the tube of radius delta is |sigma_1 t| <= delta.

We count: occupied jets, max fibre (= max number of u over a fixed t), and compare with
vol = R'^{4-2 a0} at the critical scale a0 = 8/5.
"""
import sys, math
from collections import Counter
import numpy as np

def enumerate_states(k):
    P = 1 << k
    R = int(math.isqrt(P)) + 1
    r = np.arange(-R, R+1, dtype=np.int64)
    a,b,c,d = np.meshgrid(r,r,r,r, indexing='ij')
    a,b,c,d = a.ravel(), b.ravel(), c.ravel(), d.ravel()
    A = a*a + b*b + c*c + d*d
    B = a*b + b*c + c*d - d*a
    # okAB: |B| sqrt2 <= A and <= P-A  <=>  2 B^2 <= A^2 and 2 B^2 <= (P-A)^2
    m = (A > 0) & (A < P) & (2*B*B <= A*A) & (2*B*B <= (P-A)*(P-A))
    a,b,c,d,A,B = a[m], b[m], c[m], d[m], A[m], B[m]
    key = A.astype(np.int64)* (2*P+2) + (B + P)          # unique key for (A,B)
    # split u (2A<=P) and t (2A>=P) -- matching needs (A_u + A_t = P, B_t = -B_u)
    idx = {}
    for i in range(len(a)):
        idx.setdefault(int(key[i]), []).append(i)
    # faster: build dict of t by (A,B)
    tkey = {}
    for i in range(len(a)):
        if 2*int(A[i]) >= P:
            tkey.setdefault((int(A[i]), int(B[i])), []).append(i)
    states = []
    for i in range(len(a)):
        if 2*int(A[i]) > P:
            continue
        lst = tkey.get((P-int(A[i]), -int(B[i])))
        if lst:
            for j in lst:
                states.append((int(a[i]),int(b[i]),int(c[i]),int(d[i]),
                               int(a[j]),int(b[j]),int(c[j]),int(d[j]),
                               int(A[i]),int(B[i]),int(A[j]),int(B[j])))
    return P, R, states

def main():
    k = int(sys.argv[1]) if len(sys.argv)>1 else 8
    P, R, states = enumerate_states(k)
    RP = math.sqrt(P)          # R' = 2^{k/2}
    vol = RP**(4-2*1.6)        # = R'^{4-2a0}, a0=8/5
    delta = RP**(1-1.6)        # = R'^{1-a0}
    # tube around the identity coset: |sigma_1 t| <= delta
    jets = Counter()
    nt = 0
    for s in states:
        At,Bt = s[10], s[11]
        n1sq = At + Bt*math.sqrt(2.0)
        if n1sq <= delta*delta + 1e-9:
            nt += 1
            jets[(s[4],s[5],s[6],s[7])] += 1
    maxfib = max(jets.values()) if jets else 0
    print(f"k={k} P={P} R'={RP:.3f} delta={delta:.6g} vol={vol:.1f} #states={len(states)}")
    print(f"  identity coset: tube count={nt}  occupied jets={len(jets)}  max fibre={maxfib}")
    # whole-sphere sanity: number of distinct t and max fibre over all states
    allj = Counter((s[4],s[5],s[6],s[7]) for s in states)
    print(f"  full sphere: distinct t={len(allj)}  max fibre={max(allj.values())}  avg={len(states)/len(allj):.2f}")
    # fibre multiplicity distribution
    cnt = Counter(allj.values())
    print("  fibre multiplicity histogram (m: #fibres):", dict(sorted(cnt.items())[:12]), "...")

if __name__ == "__main__":
    main()
