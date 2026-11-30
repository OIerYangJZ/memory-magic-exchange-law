# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Floating-point consistency tests for the positive two-axis kernel.
These are not interval certificates or tests of the open uniform bound.
"""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ellipe, eval_legendre

def kernel(u,v,r):
    u=np.clip(u,-1,1);v=np.clip(v,-1,1)
    su=np.sqrt(np.maximum(0,1-u*u));sv=np.sqrt(np.maximum(0,1-v*v))
    amin=(1-r)**2+2*r*np.maximum(0,1-u*v-su*sv)
    aplus=(1-r)**2+2*r*np.maximum(0,1-u*v+su*sv)
    return 2/np.pi*(1-r*r)*ellipe(np.clip(1-amin/aplus,0,1))/(amin*np.sqrt(aplus))

def kernel_plus(u,v,r):
    return .5*(kernel(u,v,r)+kernel(-u,v,r))

def riesz(beta,r):
    return .5*((1-2*r*np.cos(beta)+r*r)**(-.5)+(1+2*r*np.cos(beta)+r*r)**(-.5))

def quad(J,beta,nz=640,nphi=2048):
    r=np.exp(-1/J);z,w=leggauss(nz)
    ph=(np.arange(nphi)+.5)*2*np.pi/nphi
    c=np.cos(beta/2);d=np.sin(beta/2)
    mean=norm2=0.
    for start in range(0,nz,16):
        p=z[start:start+16,None]
        q=np.sqrt(1-p*p)*np.cos(ph[None,:])
        u=c*p+d*q;v=c*p-d*q
        f=kernel_plus(u,v,r)
        mean+=float(w[start:start+16]@f.mean(axis=1))/2
        norm2+=float(w[start:start+16]@(f*f).mean(axis=1))/2
    predicted=riesz(beta,r)
    h=1-r;dist=min(np.sin(beta/2),np.cos(beta/2))
    return dict(J=J,beta=beta,mean=mean,exact_mean=predicted,
                mean_relative_error=abs(mean-predicted)/predicted,
                norm2=norm2,scaled_norm2=norm2*h*(dist+h)/np.log(2/h))

def run():
    rng=np.random.default_rng(20261005)
    errors=[]
    r=.55
    for _ in range(24):
        u,v=rng.uniform(-1,1,2)
        a=kernel(u,v,r)
        b=sum((2*j+1)*r**j*eval_legendre(j,u)*eval_legendre(j,v) for j in range(160))
        errors.append(abs(a-b)/max(1,abs(b)))
    assert max(errors)<2e-12
    rows=[quad(J,beta) for J in (4,8,16) for beta in (0.,.002,.1,.5,1.5707963267948966)]
    assert max(x['mean_relative_error'] for x in rows)<2e-8
    result={'floating_point_only':True,'max_elliptic_series_scaled_error':max(errors),
            'max_mean_relative_error':max(x['mean_relative_error'] for x in rows),
            'rows':rows}
    (Path(__file__).resolve().parent/'data'/'astra_offdiag'/'kernel_validation.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))

if __name__=='__main__':run()
