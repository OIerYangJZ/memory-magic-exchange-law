# Copied from research/rate3/Astra/ on 2026-10-06; unchanged (see ASTRA_README.md).
"""Integer-pair arithmetic validation of distinct-state balls and Q_t.
A point is (a_i+b_i*sqrt(2))/2^k.  No floating deduplication is used.
Floating arithmetic occurs only when testing the final spherical-harmonic sum.
"""
from collections import Counter
from math import sqrt
import json
import numpy as np
from scipy.special import eval_legendre
from hecke_spectral import build,harmonics_D4
from probe_supnorm import Qpoly

def canonical(k,v):
    while k and all(n%2==0 for n in v):
        k-=1;v=tuple(n//2 for n in v)
    return (k,*v)

def T(p):
    k,a,b,c,d,e,f=p
    return canonical(k+1,(2*(b-d),a-c,2*(b+d),a+c,2*e,2*f))
def H(p):
    k,a,b,c,d,e,f=p;return(k,e,f,-c,-d,a,b)
def S(p):
    k,a,b,c,d,e,f=p;return(k,-c,-d,a,b,e,f)
def xyz(p):
    k,*v=p
    return [(v[i]+sqrt(2)*v[i+1])/2**k for i in (0,2,4)]
def normcheck(p):
    k,*v=p
    assert sum(v[i]**2+2*v[i+1]**2 for i in (0,2,4))==4**k
    assert sum(v[i]*v[i+1] for i in (0,2,4))==0

def run(tmax=10):
    axes=[]
    for i in (0,2,4):
        for s in (-1,1):
            v=[0]*6;v[i]=s;axes.append((0,*v))
    # Each of the six source axes occurs four times under C.
    level=axes*4;ball=Counter(level);previous=set()
    rng=np.random.default_rng(20261005)
    targets=rng.normal(size=(4,3));targets/=np.linalg.norm(targets,axis=1)[:,None]
    degrees=[0,4,6,12,40]
    models={j:build(j) for j in degrees}
    rows=[];maxerror=0.
    for t in range(tmax+1):
        if t:
            extra=[T(p) for p in level]
            h=[H(T(p)) for p in level];level=h+[S(p) for p in h]
            ball.update(extra+level)
        current=set(ball);outer=current-previous
        assert len(current)==12*2**t-6
        assert sum(ball.values())==72*2**t-48
        assert all(ball[p]==4 for p in outer)
        assert all(ball[p]==8 for p in previous)
        for p in current:normcheck(p)
        pts=np.array([xyz(p) for p in sorted(current)])
        dots=np.clip(targets@pts.T,-1,1)
        for j in degrees:
            d=models[j];f=d['F'].T@harmonics_D4(j,targets)
            root=sqrt(2*j+1)*d['F'][0]
            spectral=6*((Qpoly(d['lam'],t)*root)@f)
            direct=(2*j+1)*np.sum(eval_legendre(j,dots),axis=1)
            er=float(np.max(abs(direct-spectral)))/max(1.,(2*j+1)*sqrt(len(pts)))
            maxerror=max(maxerror,er)
            assert er<1e-9
        rows.append({'t':t,'distinct_states':len(current),'outer_states':len(outer),
                     'word_multiplicities':dict(Counter(ball.values()))})
        previous=current
    return {'exact_integer_deduplication':True,'states_formula':'12*2**t-6',
            'distinct_state_operator':'6 Q_t(A)','max_scaled_spectral_error':maxerror,
            'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2))
