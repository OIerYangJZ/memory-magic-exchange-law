#!/usr/bin/env python3
"""dsh round 8: reduced-trace fibration of the Clifford+T state orbit.

States psi = u + j t,  u = a + b z + c z^2 + d z^3  (z = zeta_8),  t likewise.
Exact identity (proved in the report):   trd(psi) = u + conj(u) = 2a + (b-d) sqrt2 .
So the reduced trace is the Z[sqrt2]-valued LINEAR invariant tau = 2a + e sqrt2, e = b-d;
its two embeddings are tau_1,2 = 2a +- e sqrt2.

We enumerate the states exactly (A_u+A_t=P, B_u+B_t=0) and histogram
  (i)   the trace key (a_u, e_u)  -> fibre sizes r_tau,
  (ii)  for random caps: N_c, #distinct traces in the cap, max multiplicity per trace.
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
            cc=np.arange(-M,M+1,dtype=np.int64)
            C=np.repeat(cc,(2*M+1)).astype(np.int64); D=np.tile(cc,(2*M+1)).astype(np.int64)
            A=ab+C*C+D*D; B=a*b+b*C+C*D-D*a; keep=A<=P
            As.append(A[keep]);Bs.append(B[keep])
            Qs.append(np.stack([np.full(int(keep.sum()),a,dtype=np.int64),
                                np.full(int(keep.sum()),b,dtype=np.int64),C[keep],D[keep]],1))
    return np.concatenate(As),np.concatenate(Bs),np.concatenate(Qs)

k=int(sys.argv[1]) if len(sys.argv)>1 else 8
P=1<<k; n=P; Rr=math.sqrt(P); eps=Rr**(-1.6)
t0=time.time()
A,B,Q=quads(P)
K=A.astype(np.int64)*(2*P+2)+(B+P)
o=np.argsort(K,kind='stable'); Ks=K[o]; Ao,Bo,Qo=A[o],B[o],Q[o]
N=0
# build state list with trace keys (a_u, e_u=b_u-d_u), and also the u-quadruple index
tA={}; tB={}
for i in range(len(A)):
    if 2*int(A[i])>=P:
        tA.setdefault((int(A[i]),int(B[i])),[]).append(i)
tr_counts=Counter()      # (a_u, e_u) -> number of states
states_u=[]              # store u quadruple and t quadruple for cap test (k small only)
states_t=[]
for i in range(len(A)):
    if 2*int(A[i])>P: continue
    lst=tA.get((P-int(A[i]),-int(B[i])))
    if not lst: continue
    a_u,b_u,c_u,d_u=Q[i]
    e_u=int(b_u-d_u)
    for j in lst:
        N+=1
        tr_counts[(int(a_u),e_u)]+=1
        states_u.append(tuple(int(x) for x in Q[i]))
        states_t.append(tuple(int(x) for x in Qo[j]))
print("k=%d P=%d R'=%.4f eps=%.5g  #states=%d  (32P^2=%d)  #distinct traces=%d  [%.1fs]"%(
      k,P,Rr,eps,N,32*P*P,len(tr_counts),time.time()-t0))
vals=np.array(list(tr_counts.values()))
print("  fibre size r_tau: mean=%.2f max=%d  hist(top)=%s"%(vals.mean(),vals.max(),
      dict(sorted(Counter(vals.tolist()).items())[:10])))
vol=N*eps*eps/4
print("  vol = N eps^2/4 = %.2f ; #traces in a delta-square ~ vol/16 = %.2f"%(vol,vol/16))

# --- cap statistics with trace multiplicity, for k<=9 (full state list feasible) ---
if k<=9:
    Us=np.array(states_u,dtype=np.int64); Ts=np.array(states_t,dtype=np.int64)
    def ev(X): return X[:,0]+X[:,1]*z8+X[:,2]*z8*z8+X[:,3]*z8**3
    Uc=ev(Us); Tc=ev(Ts)
    s1U=(Uc*np.conj(Uc)).real; s1T=(Tc*np.conj(Tc)).real
    rng=np.random.default_rng(7)
    rows=[]
    for c in range(8):
        # Haar-random Bloch centre; cap condition  |sigma1(u t0 - u0 t)|^2 <= delta^2
        v=rng.normal(size=3); v/=np.linalg.norm(v)
        # choose psi0: a random state with Bloch vector closest to v  (or just use a random state)
        bv=np.stack([2*(Uc*np.conj(Tc)).real/n,2*(Uc*np.conj(Tc)).imag/n,(s1U-s1T)/n],1)
        j0=int(np.argmin(((bv-v)**2).sum(1)))
        u0,t0=Uc[j0],Tc[j0]
        D=Uc*np.conj(t0)-u0*np.conj(Tc)
        d2=(D*np.conj(D)).real
        sel=d2 <= (n*eps)**2/4.0
        idx=np.nonzero(sel)[0]
        if len(idx)==0:
            rows.append((0,0,0)); continue
        keys=Counter(zip(Us[idx,0].tolist(), (Us[idx,1]-Us[idx,3]).tolist()))
        rows.append((len(idx),len(keys),max(keys.values())))
        print("   cap %d: N_c=%d  #traces=%d  max mult=%d"%(c,len(idx),len(keys),max(keys.values())))
    rows=np.array(rows,float)
    print("  caps: mean N_c=%.1f (vol=%.1f)  mean #traces=%.1f  max mult over caps=%d"%(rows[:,0].mean(),vol,rows[:,1].mean(),int(rows[:,2].max())))
