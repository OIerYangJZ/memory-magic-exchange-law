"""
dsh11: exact verification of the stereographic / orthogonal-slab identities.
"""
from math import cos, isqrt
from stereo_reduce import states

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def dot3(u,v):
    s=(0,0)
    for i in range(3):
        s=(s[0]+u[i][0]*v[i][0]+2*u[i][1]*v[i][1], s[1]+u[i][0]*v[i][1]+u[i][1]*v[i][0])
    return s
def X(s): return tuple((s[0][i],s[1][i]) for i in range(3))
def emb1(a): return a[0]+a[1]*2**0.5

def count_OK_interval(A,B):
    if B<A: return 0
    r2=2**0.5; tot=0
    bmax=int((abs(A)+abs(B)+4)/r2)+2
    for b in range(-bmax,bmax+1):
        lo=A-b*r2; hi=B-b*r2
        alo=-int((-lo)//1); ahi=int(hi//1)
        if ahi>=alo: tot+=ahi-alo+1
    return tot

def r2(m):
    """# p in O_K^2 with p1^2+p2^2 = m  (m an element of O_K, both embeddings used)."""
    m0,m1=m
    S1 = m0+m1*2**0.5
    S2 = m0-m1*2**0.5
    if S1 < -1e-12: return 0
    R = isqrt(int(max(abs(S1),abs(S2))))+2
    cnt=0
    for b1 in range(-R,R+1):
        for b2 in range(-R,R+1):
            rem = m0-2*(b1*b1+b2*b2)
            if rem<0: continue
            for a1 in range(-isqrt(rem), isqrt(rem)+1):
                a2sq = rem-a1*a1
                a2=isqrt(a2sq)
                if a2*a2!=a2sq: continue
                for sv in ((a2,) if a2==0 else (a2,-a2)):
                    if 2*(a1*b1+sv*b2)!=m1: continue
                    cnt+=1
    return cnt

def main(out):
    print("=== exact identities: states x (level k), arithmetic centres c (level k0) ===", file=out)
    for k in range(1,5):
        S=[X(s) for s in states(k)]
        for k0 in range(0,min(k,3)+1):
            C=[X(s) for s in states(k0)]
            # (A) exact cap <-> level-window equivalence (sign included)
            nbad=0; ntest=0
            for ci in C:
                for xi in S:
                    d = dot3(xi,ci); t = emb1(d)/2**k0
                    lp2 = 4.0**k - t*t
                    for eps in (0.15,0.3,0.6):
                        ntest+=1
                        cap  = (t >= -1e-12) and (lp2 <= 4.0**k*(1-cos(eps)**2)+1e-7)
                        win  = (2**k + t) >= 2**(k+1)*cos(eps/2)**2 - 1e-9
                        if cap != win: nbad+=1
            print("k=%d k0=%d : cap<->window mismatches %d / %d" % (k,k0,nbad,ntest), file=out)
            # (B) the exact divisor formula for k0=0 (north cap)
            if k0==0:
                for f in (0.5,1.0,2.0):
                    eps = (4.0**(-2.0*k/5.0))*f**0.5
                    thr = 2**k*cos(eps)
                    lhs=0; qs={}
                    for xi in S:
                        if emb1(xi[2])>=thr-1e-9:
                            lhs+=1
                            q=(2**k+xi[2][0], xi[2][1])
                            qs[q]=qs.get(q,0)+1
                    rhs=0
                    for q in qs:
                        qp=(2**(k+1)-q[0], -q[1])
                        rhs+=r2(mul(q,qp))
                    print("   k0=0 f=%.1f eps=%.4f  N_cap=%d  sum_q r2=%d  #occupied q=%d  #geom levels=%d"
                          % (f,eps,lhs,rhs,len(qs),count_OK_interval(thr,2**k)), file=out)
    print("done", file=out)

if __name__=="__main__":
    with open("../scratch/round_dsh11_stereo_out.txt","w") as out:
        main(out)
    print(open("../scratch/round_dsh11_stereo_out.txt").read())
