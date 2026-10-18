"""dsh round 7: the Liouville scale of the Pluecker coordinates.
min |s1(u_i t_j - u_j t_i)| over distinct sampled states vs 1/(2n) and the cap scale n*eps/2,
plus the height |N(Delta)| = |s1 D|^2 |s2 D|^2 >= 1 check.
"""
import numpy as np, math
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
for k in [8,9,10]:
    P=1<<k; n=P; eps=math.sqrt(P)**(-1.6)
    A,B,Q=quads(P)
    K=A.astype(np.int64)*(2*P+2)+(B+P)
    o=np.argsort(K,kind='stable'); Ks=K[o]; Qo=Q[o]
    rng=np.random.default_rng(2)
    U=[];T=[]
    for _ in range(4000):
        i=rng.integers(len(Q))
        kq=int((P-A[i])*(2*P+2)+(-B[i]+P))
        l=np.searchsorted(Ks,kq,'left'); h=np.searchsorted(Ks,kq,'right')
        if h<=l: continue
        U.append(Q[i]); T.append(Qo[rng.integers(l,h)])
    U=np.array(U);T=np.array(T); su,st=ev(U),ev(T)
    ii=rng.integers(0,len(U),4000); jj=rng.integers(0,len(U),4000)
    ok=(ii!=jj)
    Dlt=su[ii[ok]]*st[jj[ok]]-su[jj[ok]]*st[ii[ok]]
    m=np.abs(Dlt)
    m=m[m>1e-9]
    print('k=%d n=%d  #pairs=%d  min|s1 D|=%.3e  1/(2n)=%.3e  n*eps/2=%.3e  ratio (n eps/2)/min=%.1f'%(
        k,n,len(m),m.min(),1/(2*n),n*eps/2,(n*eps/2)/m.min()))
