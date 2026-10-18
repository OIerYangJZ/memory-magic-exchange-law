"""dsh round 7: metric (Gram/Pluecker) structure of the cap count.
States: (u,t) in Z[zeta_8]^2 with |s1 u|^2+|s1 t|^2 = P = 2^k in both embeddings,
i.e. A_u+A_t=P, B_u+B_t=0, A=a^2+b^2+c^2+d^2, B=ab+bc+cd-da, |s1 x|^2=A+B sqrt2.
Checks (i) Pluecker identity |s1(u_i t_j-u_j t_i)|^2 = n^2 |z_i-z_j|^2/4,
(ii) Clifford slab formula, (iii) general caps: count and occupied fibre cells.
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
            C=np.repeat(cc,(2*M+1)).astype(np.int64)
            D=np.tile(cc,(2*M+1)).astype(np.int64)
            A=ab+C*C+D*D; B=a*b+b*C+C*D-D*a
            keep=A<=P
            As.append(A[keep]);Bs.append(B[keep])
            Qs.append(np.stack([np.full(int(keep.sum()),a),np.full(int(keep.sum()),b),C[keep],D[keep]],1))
    return np.concatenate(As),np.concatenate(Bs),np.concatenate(Qs)

def ev(X): return X[:,0]+X[:,1]*z8+X[:,2]*z8*z8+X[:,3]*z8**3
def s1sq(X):
    a,b,c,d=X[:,0],X[:,1],X[:,2],X[:,3]
    return (a*a+b*b+c*c+d*d)+(a*b+b*c+c*d-d*a)*sq2

def run(k,a0=1.6):
    P=1<<k; n=P; Rr=math.sqrt(P); eps=Rr**(-a0)
    A,B,Q=quads(P)
    K=A.astype(np.int64)*(2*P+2)+(B+P)
    o=np.argsort(K,kind='stable'); Ks=K[o]; Ao,Bo,Qo=A[o],B[o],Q[o]
    half=np.where(2*Ao<=P)[0]
    rng=np.random.default_rng(7)
    U=[];T=[]
    for _ in range(400):
        i=rng.choice(half)
        kq=int((P-Ao[i])*(2*P+2)+(-Bo[i]+P))
        lo=np.searchsorted(Ks,kq,'left'); hi=np.searchsorted(Ks,kq,'right')
        if hi<=lo: continue
        j=rng.integers(lo,hi)
        U.append(Qo[i]); T.append(Qo[j])
    U=np.array(U); T=np.array(T)
    su,st=ev(U),ev(T); nu=(su*np.conj(su)).real; nt=(st*np.conj(st)).real
    print('k=%d P=%d #quadruples=%d #sampled states=%d  max|nu+nt-P|=%.2e'%(k,P,len(A),len(U),np.abs(nu+nt-P).max()))
    ii=rng.integers(0,len(U),500); jj=rng.integers(0,len(U),500)
    Dlt=su[ii]*st[jj]-su[jj]*st[ii]
    Bv=np.stack([2*(su*np.conj(st)).real/n,2*(su*np.conj(st)).imag/n,(nu-nt)/n],1)
    d2=((Bv[ii]-Bv[jj])**2).sum(1); lhs=(Dlt*np.conj(Dlt)).real
    print('   (i) max |lhs - n^2|dz|^2/4|/n^2 = %.2e ; min|s1 D| = %.3f ; 1/(2n)=%.2e ; n*eps/2=%.2e'
          %(np.abs(lhs-n*n*d2/4).max()/n**2,np.sqrt(lhs.min()),1/(2*n),n*eps/2))
    s1=s1sq(Q)
    print('   (ii) Clifford cap: #t in slab=%d  vol=%.1f'%(int((s1<=eps*eps*n).sum()),len(U)*eps*eps))
    BvU=np.stack([2*(su*np.conj(st)).real/n,2*(su*np.conj(st)).imag/n,(nu-nt)/n],1)
    for trial in range(3):
        zc=BvU[rng.integers(len(U))]
        m0=n*(1+zc[2])/2
        cand=np.where(np.abs((n-s1)-m0)<=3*eps*n)[0]
        cnt=0; cells=set()
        for it in cand:
            kq=int((P-A[it])*(2*P+2)+(-B[it]+P))
            lo=np.searchsorted(Ks,kq,'left'); hi=np.searchsorted(Ks,kq,'right')
            for ii2 in range(lo,hi):
                uu=ev(Qo[ii2][None,:])[0]; tt=ev(Q[it][None,:])[0]
                mn=(uu*np.conj(uu)).real
                bv=np.array([2*(uu*np.conj(tt)).real/n,2*(uu*np.conj(tt)).imag/n,(mn-(tt*np.conj(tt)).real)/n])
                if ((bv-zc)**2).sum()<=eps*eps:
                    cnt+=1
                    th=(2*np.angle(uu)-np.angle(uu*np.conj(tt)))%(2*math.pi)
                    cells.add(int(th//eps))
        print('   (iii) N_c=%d  vol=%.1f  occupied fibre cells=%d  (1/eps=%.0f)'%(cnt,len(U)*eps*eps,len(cells),1/eps))

for k in [8,9,10,11]:
    run(k)
