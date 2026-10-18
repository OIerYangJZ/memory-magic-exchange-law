"""dsh round 7: calibration of the moment criteria at the critical scale.
Exact cap counts around random Bloch centres (enumerated through the slab), k=10,11.
Compares sum_c N_c^5 and sum_c (N_c-vol)^4 with the Poisson values, for a family of
caps of angular radius eps (not a partition: centres are i.i.d. Haar).
"""
import numpy as np, math, sys, time
sq2=math.sqrt(2.0); z8=np.exp(1j*math.pi/4)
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
            Qs.append(np.stack([np.full(int(keep.sum()),a),np.full(int(keep.sum()),b),C[keep],D[keep]],1))
    return np.concatenate(As),np.concatenate(Bs),np.concatenate(Qs)
def ev(X): return X[:,0]+X[:,1]*z8+X[:,2]*z8*z8+X[:,3]*z8**3
def s1sq(X):
    a,b,c,d=X[:,0],X[:,1],X[:,2],X[:,3]
    return (a*a+b*b+c*c+d*d)+(a*b+b*c+c*d-d*a)*sq2

k=int(sys.argv[1]); ncap=int(sys.argv[2]); a0=float(sys.argv[3]) if len(sys.argv)>3 else 1.6
P=1<<k; n=P; Rr=math.sqrt(P); eps=Rr**(-a0)
t0=time.time()
A,B,Q=quads(P)
K=A.astype(np.int64)*(2*P+2)+(B+P)
o=np.argsort(K,kind='stable'); Ks=K[o]; Ao,Bo,Qo=A[o],B[o],Q[o]
half=Ks  # for state existence
s1t=s1sq(Q)
os1=np.argsort(s1t); s1s=s1t[os1]; Qs1=Q[os1]; As1=A[os1]; Bs1=B[os1]
N=32*P*P   # empirical #states = 32 n^2
print('k=%d P=%d eps=%.5g #quad=%d  N=%.3g  vol=%.3f 1/eps=%.0f  (%.1fs)'%(k,P,eps,len(A),N,N*eps*eps/4,1/eps,time.time()-t0))
rng=np.random.default_rng(11)
Ns=[]
for c in range(ncap):
    # random Bloch centre
    v=rng.normal(size=3); v/=np.linalg.norm(v)
    m0=n*(1+v[2])/2
    lo=np.searchsorted(s1s,n-m0-3*eps*n,'left'); hi=np.searchsorted(s1s,n-m0+3*eps*n,'right')
    cnt=0
    for it in range(lo,hi):
        kq=int((P-As1[it])*(2*P+2)+(-Bs1[it]+P))
        l=np.searchsorted(Ks,kq,'left'); h=np.searchsorted(Ks,kq,'right')
        if h<=l: continue
        tt=ev(Qs1[it][None,:])[0]; tv=(tt*np.conj(tt)).real
        for jj in range(l,h):
            uu=ev(Qo[jj][None,:])[0]; mn=(uu*np.conj(uu)).real
            bv=np.array([2*(uu*np.conj(tt)).real/n,2*(uu*np.conj(tt)).imag/n,(mn-tv)/n])
            if ((bv-v)**2).sum()<=eps*eps: cnt+=1
    if c<3: print("   cap",c,"cands",hi-lo,"cnt",cnt)
    Ns.append(cnt)
Ns=np.array(Ns,float); vol=N*eps*eps/4
print('  caps=%d mean=%.1f vol=%.1f var/mean=%.2f max=%d'%(ncap,Ns.mean(),vol,Ns.var()/max(Ns.mean(),1e-9),Ns.max()))
print('  E[N^5]=%.3g  vol^5=%.3g   E[(N-vol)^4]=%.3g  3vol^2+vol=%.3g'%(
    (Ns**5).mean(),vol**5,((Ns-vol)**4).mean(),3*vol**2+vol))
print('  ratio 5th=%.2f  ratio centred4=%.2f'%((Ns**5).mean()/vol**5,((Ns-vol)**4).mean()/(3*vol**2+vol)))
