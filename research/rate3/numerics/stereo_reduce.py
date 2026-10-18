"""
dsh11: stereographic / orthogonal-slab reduction of a Bloch eps-cap.

Elements of K = Q(sqrt2) are pairs (a,b) meaning a + b*sqrt2 (exact python ints).

Exact identities being tested:
  (I1)  For x, c in O_K^3 with |x|^2 = 4^k, |c|^2 = 4^{k0} (c a state at level k0),
        put  t := (x.c)/2^{k0}  in O_K and  q := 2^k + t.
        Then  q + q' = 2^{k+1},  q q' = |x_perp|^2  with x_perp = x - (x.c)/4^{k0} c,
        and the cap condition  angle(x,c) <= eps  is EXACTLY  q >= 2^{k+1} cos^2(eps/2).
  (I2)  (north pole, c = 2^k0 e3, k0 = 0 case)
        N_cap = sum over q in (2^k + O_K) of r2(q (2^{k+1}-q)),
        r2(m) = #{p in O_K^2 : p1^2+p2^2 = m}.
        More generally each level q contributes at most the number of representations
        of q q' by the binary form on c^perp, so
        N_cap <= (# q in the window) * max rep.
"""
from math import isqrt

# ---------- Z[sqrt2] arithmetic, exact ----------
def add(u,v): return (u[0]+v[0], u[1]+v[1])
def sub(u,v): return (u[0]-v[0], u[1]-v[1])
def mul(u,v): return (u[0]*v[0]+2*u[1]*v[1], u[0]*v[1]+u[1]*v[0])
def conj(u): return (u[0], -u[1])
def nrm(u): return u[0]*u[0]-2*u[1]*u[1]
def emb1(u): return u[0] + u[1]*2**0.5
def emb2(u): return u[0] - u[1]*2**0.5
def sq(u): return mul(u,u)

def is_pow2(n):
    if n<=0: return False
    while n%2==0: n//=2
    return n==1

def v2(n):
    k=0
    while n%2==0: n//=2; k+=1
    return k

# ---------- enumerate states x in O_K^3, |x|^2 = 4^k ----------
def states(k):
    A = 4**k
    amax = isqrt(A)
    out = []
    rng = range(-amax, amax+1)
    for a1 in rng:
        s1 = a1*a1
        for a2 in rng:
            s2 = s1 + a2*a2
            if s2 > A: continue
            for a3 in rng:
                sa = s2 + a3*a3
                if sa > A: continue
                m2 = A - sa
                if m2 % 2: continue
                m = m2//2
                bmax = isqrt(m)
                if bmax == 0:
                    if a1*b1 if False else False: pass
                    # b = 0
                    if a1*0+a2*0+a3*0 == 0:
                        out.append(((a1,a2,a3),(0,0,0)))
                    continue
                rb = range(-bmax, bmax+1)
                for b1 in rb:
                    u1 = b1*b1
                    for b2 in rb:
                        u2 = u1+b2*b2
                        if u2 > m: continue
                        rem = m-u2
                        b3 = isqrt(rem)
                        if b3*b3 != rem: continue
                        for sgn in ((b3,) if b3==0 else (b3,-b3)):
                            b3v = sgn
                            if a1*b1+a2*b2+a3*b3v != 0: continue
                            out.append(((a1,a2,a3),(b1,b2,b3v)))
    return out

def xsq(x):
    a,b = x
    # |x|^2 = sum (a_i^2+2 b_i^2) as an integer, and orthogonality a.b = 0
    A = sum(a[i]*a[i]+2*b[i]*b[i] for i in range(3))
    B = sum(a[i]*b[i] for i in range(3))
    return A,B

# element of O_K^3 as tuple of 3 Z[sqrt2] pairs
def xcoord(x):
    a,b = x
    return tuple((a[i],b[i]) for i in range(3))

def dot3(u,v):
    s=(0,0)
    for i in range(3): s = add(s, mul(u[i],v[i]))
    return s

if __name__ == "__main__":
    for k in range(1,5):
        S = states(k)
        # consistency: A==4^k, B==0
        bad = [x for x in S if xsq(x)!=(4**k,0)]
        print("k=%d  #states=%d  bad=%d" % (k,len(S),len(bad)))
