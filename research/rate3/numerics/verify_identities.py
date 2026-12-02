# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Numerical cross-checks of the proved finite-dimensional identities.
These checks are not an asymptotic proof of the requested supremum bound.
"""
import sys, json, math, os
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from hecke_spectral import harmonics_D4
from probe_supnorm import Qpoly
from validate_orbit import ma_shells
out=Path(__file__).resolve().parent/'data'/'astra_sf'
rng=np.random.default_rng(20261005)
def load(j):
    with np.load(base/'data'/'astra_spectral'/'spectral_data'/f'j{j:04d}.npz') as f:
        return {k:f[k] for k in f.files}
def sphere_quad(J):
    z,w=leggauss(J+1)
    p=np.arange(2*J+1)*2*np.pi/(2*J+1)
    zz,pp=np.meshgrid(z,p,indexing='ij')
    xyz=np.stack([np.sqrt(1-zz*zz)*np.cos(pp),np.sqrt(1-zz*zz)*np.sin(pp),zz],axis=-1).reshape(-1,3)
    ww=np.repeat(w/2/(2*J+1),2*J+1)
    return xyz,ww
x=np.array([.37,-.41,.832]); x/=np.linalg.norm(x)
records=[]
for J,t in [(20,0),(20,5),(40,12)]:
    ys,ww=sphere_quad(J)
    energy=np.zeros(len(ys)); exact=0.; partial_projector=0.
    for j in range(2,J+1,2):
        d=load(j)
        fx=d['F'].T@harmonics_D4(j,x)[:,0]
        fy=d['F'].T@harmonics_D4(j,ys)
        q=Qpoly(d['lam'],t)
        kval=(q*fx)@fy
        energy+=kval*kval/(2*j+1)
        exact+=np.sum(q*q*fx*fx)/(2*j+1)
        partial_projector+=np.sum(fx*fx)/(2*j+1)
    quad=float(ww@energy)
    bound=(2.**t)*(t+1)**2*(J//2)
    error=abs(quad-exact)/max(1.,abs(exact))
    assert error<2e-10
    assert exact<=bound*(1+1e-10)
    records.append(dict(kind='one_endpoint_integral',J=J,t=t,quadrature=quad,spectral=exact,relative_error=error,ramanujan_bound=bound))
# Positive Legendre-product Poisson kernel: independent angular quadrature.
r=.63; vnodes,vweights=leggauss(512)
phis=np.pi*(vnodes+1)
for _ in range(12):
    u,v=rng.uniform(-1,1,2)
    arg=u*v+np.sqrt((1-u*u)*(1-v*v))*np.cos(phis)
    pois=(1-r*r)/(1-2*r*arg+r*r)**1.5
    integral=float(np.dot(vweights,pois)/2)
    series=sum((2*j+1)*r**j*eval_legendre(j,u)*eval_legendre(j,v) for j in range(180))
    error=abs(integral-series)/max(1.,abs(series))
    assert error<2e-11
    records.append(dict(kind='positive_product_formula',u=float(u),v=float(v),relative_error=error))
# Independent word enumeration vs the smoothed spectral square function.
y=np.array([.23,.51,.828]);y/=np.linalg.norm(y)
t=2;J=100;r=.5
shells=list(ma_shells(y,t))
pts=np.concatenate([p for s,p in enumerate(shells) if s%2==t%2])
u=pts@x
assert len(pts)==24*(2**(t+1)-1)
kernel=np.zeros((len(u),len(u)));spec=0.;direct=0.
for j in range(0,J+1,2):
    p=eval_legendre(j,u)
    kernel+=(2*j+1)*r**j*np.outer(p,p)
    if j:
        d=load(j)
        fx=d['F'].T@harmonics_D4(j,x)[:,0]
        fy=d['F'].T@harmonics_D4(j,y)[:,0]
        val=float((Qpoly(d['lam'],t)*fx)@fy)
        spec+=r**j*val*val/(2*j+1)
        direct+=r**j*(2*j+1)*(sum(p)/24)**2
pair=float(kernel.sum()/24**2-(2**(t+1)-1)**2)
error=max(abs(spec-pair),abs(spec-direct))/max(1,abs(spec))
assert error<1e-10
records.append(dict(kind='centered_positive_pair_identity',t=t,r=r,J=J,word_count=len(pts),spectral=spec,pair_minus_main=pair,direct=direct,error=error))
result={'status':'Identities verified numerically; requested uniform estimate not proved.',
        'max_relative_error':max(v.get('relative_error',v.get('error',0)) for v in records), 'records':records}
(out/'identity_validation.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
