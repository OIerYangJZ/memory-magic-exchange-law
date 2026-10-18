"""
dsh11: the orthogonal-slab (stereographic) decomposition of a Bloch eps-cap.

For states x at level k (|x|^2 = 4^k) and an arithmetic cap centre c at level k0
(|c|^2 = 4^{k0}), put  t = (x.c)/2^{k0},  q = 2^k + t.  Then
  * angle(x,c) <= eps   <=>   q >= 2^{k+1} cos^2(eps/2)          (exact; sign of t required)
  * within a slab {x.c = alpha} the states lie on a rational circle, so their
    number is a binary-form representation number  <= 2^{o(k)};
hence
  N_cap  <=  (#{alpha in O_K : 2^{k+k0} cos(eps) <= alpha <= 2^{k+k0}}) * max_slab_count.
The first factor is ~ 4^{k+k0} eps^2 /4 ; the true volume is ~ 4^k eps^2 / 4.
=> the bound carries the factor 4^{k0}.
"""
from math import isqrt, cos
from stereo_reduce import states

def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mul(a,b): return (a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def nrm(a): return a[0]*a[0]-2*a[1]*a[1]
def emb1(a): return a[0]+a[1]*2**0.5
def dot3(u,v):
    s=(0,0)
    for i in range(3):
        s=(s[0]+u[i][0]*v[i][0]+2*u[i][1]*v[i][1], s[1]+u[i][0]*v[i][1]+u[i][1]*v[i][0])
    return s

def X(s):  # state -> element of O_K^3
    return tuple((s[0][i],s[1][i]) for i in range(3))

def count_OK_interval(A,B):
    """#{alpha in Z[sqrt2] : A <= alpha <= B}  (real embedding)."""
    if B < A: return 0
    r2 = 2**0.5
    tot = 0
    # alpha = a + b r2, need A <= a+b r2 <= B -> a in [A-b r2, B-b r2]
    # |b| r2 <= |a| + max(|A|,|B|), and a ~ up to B, so bmax = (B + something)/r2; safe:
    bmax = int((abs(A)+abs(B)+4)/r2)+2
    for b in range(-bmax, bmax+1):
        lo = A - b*r2; hi = B - b*r2
        alo = -int((-lo)//1)   # ceil
        ahi = int(hi//1)       # floor
        if ahi >= alo: tot += ahi-alo+1
    return tot

def run(k, k0, rel_eps_list=(0.25,0.5,1.0,2.0)):
    S=[X(s) for s in states(k)]
    C=states(k0) if k0>0 else [((1,0,0),(0,0,0))]
    res=[]
    for ci in [X(C[0]), X(C[len(C)//3]), X(C[2*len(C)//3])]:
        for f in rel_eps_list:
            # eps chosen so that 4^k eps^2 = f * 4^k  -> eps = sqrt(f) * ...
            # use the *critical* scale family: eps^2 = 4^{-2k/5} * f  (vol = 4^k eps^2)
            eps = (4.0**(-2.0*k/5.0))*f**0.5
            thr = 2**(k+k0)*cos(eps)
            cap=[]; slabs={}
            for xi in S:
                d=emb1(dot3(xi,ci))
                if d >= thr-1e-9:
                    cap.append(xi); slabs[round(d,9)]=slabs.get(round(d,9),0)+1
            levels = count_OK_interval(thr, 2**(k+k0))
            maxslab = max(slabs.values()) if slabs else 0
            res.append((k,k0,f,len(cap),levels,maxslab,len(slabs)))
    return res

if __name__=="__main__":
    print(" k  k0   f     N_cap  #levels  maxslab  #slabs   vol=4^k eps^2   penalty=levels/N_cap")
    for k in range(2,5):
        for k0 in range(0, min(k,3)+1):
            for (kk,kk0,f,ncap,lev,ms,ns) in run(k,k0):
                vol = 4.0**kk * (4.0**(-2.0*kk/5.0))*f
                print("%2d  %2d  %5.2f  %6d  %6d   %5d   %5d   %12.2f   %8.2f" % (kk,kk0,f,ncap,lev,ms,ns,vol, lev/max(ncap,1)))
