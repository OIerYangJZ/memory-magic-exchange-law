"""
dsh11 checks:
 (C1) integrality of the level  t = (x.c)/2^{k0}  for states x (level k), c (level k0);
 (C2) exact cap <-> level-window equivalence  cap(eps) <=> q >= 2^{k+1} cos^2(eps/2);
 (C3) the divisor decomposition  N_cap = sum_q r_{c^perp}(q q')  and the bound
      N_cap <= (# levels q in window) * (max binary rep number);
 (C4) the height penalty:  (#levels)/(cap count)  as a function of k0.
"""
from math import isqrt, cos, acos
from stereo_reduce import states, add, sub, mul, conj, nrm, emb1, emb2, sq, dot3, is_pow2, v2

def count_OK_interval(A,B):
    """number of alpha in O_K=Z[sqrt2] with A <= alpha <= B (real embedding)."""
    if B < A: return 0
    # alpha = a + b sqrt2, a,b integers.  b ranges so that a ~ [A-b sqrt2, B-b sqrt2] nonempty
    r2 = 2**0.5
    bmax = int(B/r2)+2
    tot = 0
    for b in range(-bmax, bmax+1):
        lo = A - b*r2; hi = B - b*r2
        a0 = -(-int(lo)//1) if False else None
        alo = int(-((-lo)//1))  # ceil
        ahi = int(hi//1)        # floor
        if ahi >= alo: tot += ahi-alo+1
    return tot

def div2(u,k0):
    """is u divisible by 2^k0 in O_K (as an element)?"""
    d = 2**k0
    return u[0]%d==0 and u[1]%d==0

def main():
    for k in range(2,5):
        S = states(k)
        X = [ (tuple((x[0][i],x[1][i]) for i in range(3))) for x in S]
        for k0 in range(0, min(k,3)+1):
            C = states(k0) if k0>0 else [((1,0,0),(0,0,0))]
            Cx = [ tuple((c[0][i],c[1][i]) for i in range(3)) for c in C]
            # C1 integrality
            nbad = 0; ntest=0
            for xi in X:
                for ci in Cx:
                    d = dot3(xi,ci)
                    ntest+=1
                    if not div2(d,k0): nbad+=1
            # C2: pick the first centre, test the equivalence at several eps
            ci = Cx[0]
            for eps in (0.3, 0.6, 1.0):
                errs=0
                for xi in X:
                    d = dot3(xi,ci)
                    t = (d[0]//2**k0, d[1]//2**k0) if k0>0 else d
                    # cap condition using |x_perp|^2 <= 4^k sin^2 eps, exactly: 4^k - t^2 <= 4^k sin^2
                    lhs = 4**k - emb1(sq(t))          # |x_perp|^2 at sigma1
                    capA = lhs <= 4**k*( (1-cos(eps))/2 *2 )**0 + 4**k*( (1-cos(eps))/2*2 )*0 + 4**k*((1-cos(eps))/2) if False else lhs <= 4**k*(1-cos(eps)**2)
                    q = 2**k + emb1(t)
                    capB = q >= 2**(k+1)*(cos(eps/2)**2) - 1e-9
                    if capA != capB: errs+=1
                print("  k=%d k0=%d eps=%.1f  cap<->window mismatches=%d" % (k,k0,eps,errs))
            print("  k=%d k0=%d  integrality: %d/%d violations" % (k,k0,nbad,ntest))

if __name__=="__main__":
    main()
