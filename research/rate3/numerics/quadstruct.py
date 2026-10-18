import numpy as np, math, collections
sq2=math.sqrt(2.0)
def quads(P):
    As=[];Bs=[]
    R=int(math.isqrt(P))+1
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            ab=a*a+b*b
            if ab>P: continue
            M=int(math.isqrt(P-ab))
            cc=np.arange(-M,M+1,dtype=np.int64)
            C=np.repeat(cc,(2*M+1))
            D=np.tile(cc,(2*M+1))
            A=ab+C*C+D*D
            B=a*b+b*C+C*D-D*a
            keep=A<=P
            As.append(A[keep]); Bs.append(B[keep])
    return np.concatenate(As),np.concatenate(Bs)

for k in [8,9,10,11]:
    P=1<<k
    A,B=quads(P)
    n1=A+B*sq2; n2=A-B*sq2
    print('k',k,'P',P,'quadruples A<=P:',len(A),'min n1,n2:',round(n1.min(),3),round(n2.min(),3))
    keys=A.astype(np.int64)*(2*P+2)+(B+P)
    uk,cnt=np.unique(keys,return_counts=True)
    print('   distinct (A,B):',len(uk),'max r:',cnt.max(),'mean r on represented:',round(float(cnt.mean()),3))
    print('   r-hist:',dict(sorted(collections.Counter(cnt.tolist()).items())[:12]))
    d=dict(zip(uk.tolist(),cnt.tolist()))
    N=0
    for kk,c in d.items():
        Aa, Bb = kk//(2*P+2), kk%(2*P+2)-P
        N+= c*d.get((P-Aa)*(2*P+2)+(-Bb+P),0)
    print('   N =',N,' P^2=',P*P,' N/P^2=',round(N/(P*P),3))
    Rr=math.sqrt(P)
    for a0 in [1.6,1.5,1.0]:
        eps=Rr**(-a0); delta=eps*Rr
        sel=(A+B*sq2)<=delta*delta
        AA,BB=A[sel],B[sel]
        Nc=0
        for x,y in zip(AA.tolist(),BB.tolist()):
            Nc+=d.get((P-x)*(2*P+2)+(-y+P),0)
        vol=N*eps*eps
        print('   a0=%.1f eps=%.4g delta=%.4g  #t in cap=%d  N_c=%d  vol=%.2f'%(a0,eps,delta,sel.sum(),Nc,vol))
