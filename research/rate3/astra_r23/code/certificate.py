import ctypes as ct
import math
import numpy as np
from flint import arb,ctx
from slice import grid_size
from study import BUILD, CASES, CODE, WORK, build

ctx.prec=112

def dbl(a):
    x=float(a)
    assert abs(a-arb(x)) < arb(2)**-51
    return x


def lower_integer(curve,t,J,mesh_value):
    n=int(J)//2*2
    p=n//4+1
    eps=arb(2)**-30;d=3*arb(p).sqrt()*eps
    e=(t+1)*(d+2*eps)+arb(t*(t+1))/2*(6*d+eps)*(t+3)+(t+3)*3*eps
    exact_j=arb(2)**(arb(t)*(1 if curve==3 else 2)/curve)
    root=(arb(mesh_value)*(1-2*eps)).sqrt()-e*(arb((n+1)*(n+2)//2-1)/exact_j).sqrt()
    return int(((root**2)*1000000).lower().floor().unique_fmpz()) if root>0 else 0


def upper_integer(curve,t,J,raw,rho,product):
    n=int(J)//2*2
    eps=arb(2)**-30;d=3*arb(n//4+1).sqrt()*eps
    e=(t+1)*(d+2*eps)+arb(t*(t+1))/2*(6*d+eps)*(t+3)+(t+3)*3*eps
    exact_j=arb(2)**(arb(t)*(1 if curve==3 else 2)/curve)
    mass=arb((n+1)*(n+2)//2-1)/exact_j
    upper=((arb(raw)*(1+eps)/exact_j).sqrt()+mass.sqrt()*e)**2
    upper/= (1-(n*rho)**2/2)**(4 if product else 2)
    return int((upper*1000000).upper().ceil().unique_fmpz())


def verify(case,product,lib):
    k,t,J=case;n=int(J)//2*2;m=n//4+1
    if product:
        b=math.ceil(n*.95); f=b
        ij=[(i,h) for i in range(b+1) for h in range(i+1)]
        zs=[];cs=np.empty((m,len(ij)))
        for l,(i,h) in enumerate(ij):
            r=arb(b*b+i*i+h*h).sqrt()
            zs.append((dbl(arb(h)/r),dbl(arb(b*b+i*i).sqrt()/r)))
            phi=(arb(i)/b).atan()
            for j in range(m): cs[j,l]=dbl((4*j*phi).cos())
        nr=nc=len(ij);rho=arb(2).sqrt()/(2*b)
    else:
        b,f=grid_size(n) if n<=2400 else (math.ceil(.43*n),2048)
        limit=(1/arb(3).sqrt()).asin()
        zs=[(dbl((limit*i/b).sin()),dbl((limit*i/b).cos())) for i in range(b+1)]
        trig=np.array([dbl((arb.pi()*i/f).cos()) for i in range(2*f)])
        cs=trig[(np.arange(m)[:,None]*np.arange(f+1))%(2*f)]
        nr,nc=b+1,f+1
        rho=((limit/b)**2+(arb.pi()/(4*f))**2).sqrt()/2
    out=np.zeros(5)
    lib.certify(n,t,nr,nc,product,np.array(zs),cs,out)
    raw,res,norm,im,jm=out
    assert max(res,norm)<2**-34 and n<=4096 and t<=40
    ceiling=upper_integer(k,t,J,raw,rho,product)
    row=[k,t,J,int(product),b,f,nr*nc,float(rho),int(im),int(jm),raw/J,res,norm,ceiling]
    np.save(WORK/f"cert_{k}_{t}_{int(product)}.npy",row)


if __name__=="__main__":
    dst=build(CODE/"certificate.c","cert.dylib",True)
    lib=ct.CDLL(str(dst))
    arr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    lib.certify.argtypes=[ct.c_int]*5+[arr]*3
    for case in sorted(CASES,key=lambda v:v[2]):
        if case[2]>4096: break
        for product in ([False,True] if case[2]<=148 else [False]):
            if not (WORK/f"cert_{case[0]}_{case[1]}_{int(product)}.npy").exists():
                verify(case,product,lib)
