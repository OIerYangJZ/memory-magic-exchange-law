#!/usr/bin/env python3
"""dsh round 8: is the cap count visible to *class functions* of the state?

States psi = u + j t in O = Z[z8] + Z[z8] j,  u = a+b z+c z^2+d z^3,  nrd psi = M = 2^k
(both embeddings).  Exact reduced trace:  trd(psi) = u + conj(u) = 2a + (b-d) sqrt2.

Every conjugacy-invariant (= class function, Hecke-trace, character) of the norm-M shell
factors through tau = trd(psi), because the characteristic polynomial is x^2 - tau x + M.
The *class-function relaxation* of a cap C is  sum_{tau in trd(C)} r_tau ,  r_tau = |fibre|.

This script measures, exactly, for k = 8,9:
  (1) the trace formula,  (2) r_tau distribution,  (3) for random caps: N_c, #traces,
      max multiplicity, the class-function relaxation, and the comparison numbers
      vol = N eps^2/4, 1/eps, N, sqrt(N).
Output is plain text, suitable for the report.
"""
import numpy as np, math, sys, time
from collections import Counter
sq2 = math.sqrt(2.0); z8 = np.exp(1j*math.pi/4)

def quads(P):
    As=[];Bs=[];Qs=[]
    R=int(math.isqrt(P))+1
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            ab=a*a+b*b
            if ab>P: continue
            M=int(math.isqrt(P-ab))
            cc=np.arange(-M,M+1,dtype=np.int32)
            C=np.repeat(cc,(2*M+1)); D=np.tile(cc,(2*M+1))
            A=(ab+C.astype(np.int64)**2+D.astype(np.int64)**2)
            B=(a*b+b*C.astype(np.int64)+C.astype(np.int64)*D-D.astype(np.int64)*a)
            keep=A<=P
            As.append(A[keep].astype(np.int64));Bs.append(B[keep].astype(np.int64))
            Qs.append(np.stack([np.full(int(keep.sum()),a,dtype=np.int32),
                                np.full(int(keep.sum()),b,dtype=np.int32),C[keep],D[keep]],1))
    return np.concatenate(As),np.concatenate(Bs),np.concatenate(Qs)

def build_states(P,A,B,Q):
    key=A*(2*P+2)+(B+P)
    o=np.argsort(key,kind='stable'); ks=key[o]
    # u side: A <= P/2 ; t side: the complement
    uid=np.nonzero(2*A<=P)[0]
    tk=(P-A[uid])*(2*P+2)+(-B[uid]+P)
    lo=np.searchsorted(ks,tk,'left'); hi=np.searchsorted(ks,tk,'right')
    cnt=(hi-lo).astype(np.int64)
    ui=np.repeat(uid,cnt)
    offs=np.repeat(np.arange(len(uid)),cnt)
    start=np.repeat(lo,cnt)
    ti=o[start+(np.arange(cnt.sum())-np.repeat(np.cumsum(cnt)-cnt,cnt))]
    return ui.astype(np.int32), ti.astype(np.int32)

k=int(sys.argv[1]) if len(sys.argv)>1 else 8
P=1<<k; n=P; Rr=math.sqrt(P); eps=Rr**(-1.6)
t0=time.time()
A,B,Q=quads(P)
ui,ti=build_states(P,A,B,Q)
N=len(ui); del A,B
Us=Q[ui]; Ts=Q[ti]; del ui,ti,Q
print("k=%d P=%d R'=%.3f eps=%.6g  N=%d (32P^2=%d)  [%.1fs]"%(k,P,Rr,eps,N,32*P*P,time.time()-t0))
# exact trace  (a_u, e_u=b_u-d_u)
au=Us[:,0].astype(np.int64); eu=(Us[:,1].astype(np.int64)-Us[:,3].astype(np.int64))
tkey_=au*(2*P+2)+(eu+P)
uk,cnt=np.unique(tkey_,return_counts=True)
print("  distinct traces=%d  r_tau: mean=%.2f max=%d  sqrt(N)=%.1f"%(len(uk),cnt.mean(),cnt.max(),math.sqrt(N)))
print("  r_tau hist:",dict(sorted(Counter(cnt.tolist()).items())[:8]),"...")
# global fibre dict for relaxation
fmap=dict(zip(uk.tolist(),cnt.tolist()))
def ev(X): return X[:,0]+X[:,1]*z8+X[:,2]*z8*z8+X[:,3]*z8**3
Uc=ev(Us); Tc=ev(Ts)
s1U=(Uc*np.conj(Uc)).real; s1T=(Tc*np.conj(Tc)).real
bv=np.stack([2*(Uc*np.conj(Tc)).real/n,2*(Uc*np.conj(Tc)).imag/n,(s1U-s1T)/n],1)
rng=np.random.default_rng(2024)
vol=N*eps*eps/4.0
print("  vol=N eps^2/4=%.2f   1/eps=%.1f   N=%d   sqrt(N)=%.1f"%(vol,1/eps,N,math.sqrt(N)))
rows=[]
for c in range(6):
    v=rng.normal(size=3); v/=np.linalg.norm(v)
    j0=int(np.argmin(((bv-v)**2).sum(1)))
    u0,t0c=Uc[j0],Tc[j0]
    D=Uc*np.conj(t0c)-u0*np.conj(Tc)
    d2=(D*np.conj(D)).real
    idx=np.nonzero(d2<=(n*eps)**2/4.0)[0]
    if len(idx)==0:
        print("   cap %d: empty"%c); continue
    keys=au[idx]*(2*P+2)+(eu[idx]+P)
    uk2,cnt2=np.unique(keys,return_counts=True)
    relax=sum(fmap.get(int(x),0) for x in uk2.tolist())
    tau1=2*au[idx]+eu[idx]*sq2
    rows.append((len(idx),len(uk2),int(cnt2.max()),relax))
    print("   cap %d: N_c=%4d  #traces=%4d  maxmult=%2d  relaxation=%8d   tau1 spread=%.2f"%(
        c,len(idx),len(uk2),int(cnt2.max()),relax,tau1.max()-tau1.min()))
r=np.array(rows,float)
print("  means: N_c=%.1f #traces=%.1f maxmult=%.1f relaxation=%.4g"%(r[:,0].mean(),r[:,1].mean(),r[:,2].mean(),r[:,3].mean()))
print("  ratios: relaxation/vol=%.3g  relaxation/(1/eps)=%.3g  relaxation/N=%.3g"%(
    r[:,3].mean()/vol, r[:,3].mean()/(1/eps), r[:,3].mean()/N))
