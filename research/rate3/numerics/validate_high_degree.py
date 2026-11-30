# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Independent high-degree checks for the scaled harmonic evaluator."""
import json,math
import numpy as np
from scipy.special import eval_legendre,roots_legendre
from stable_harmonics import d4_polar
from hecke_spectral import harmonics_D4
from validate_orbit import cliffords
from pathlib import Path as _Path
_SPEC=_Path(__file__).resolve().parent/'data'/'astra_spectral'/'spectral_data'

def run():
    rng=np.random.default_rng(20261005)
    points=np.vstack([[0.,0.,1.],[1.,1.,1.],rng.normal(size=(6,3))])
    points/=np.linalg.norm(points,axis=1)[:,None]
    C=cliffords();records=[]
    for j in [100,400,600,800,1000]:
        d=dict(np.load(_SPEC/f'j{j:04d}.npz'))
        h=harmonics_D4(j,points);f=d['F'].T@h
        diagonal=np.sum(f*f,axis=0)
        dots=np.einsum('ni,cij,nj->nc',points,C,points)
        exact=(2*j+1)*np.mean(eval_legendre(j,np.clip(dots,-1,1)),axis=1)
        projerr=float(np.max(abs(diagonal-exact)/(1+abs(exact))))
        x,w=roots_legendre(j+1);hh=d4_polar(j,np.arccos(x))
        norms=(hh*hh)@w/4;norms[0]*=2
        ortherr=float(np.max(abs(norms-1)))
        z=eval_legendre(j,0);s=eval_legendre(j,1/math.sqrt(2))
        mean=(1+4*z+4*s)/(1+2*z)
        specmean=float(d['weights']@d['lam']/d['weights'].sum())
        assert projerr<1e-8 and ortherr<1e-8 and abs(mean-specmean)<1e-8
        records.append({'j':j,'projector_diagonal_scaled_error':projerr,
          'Gauss_exact_degree_norm_error':ortherr,
          'exact_first_moment_error':abs(mean-specmean)})
    return {'roundoff_certified':False,'records':records}
if __name__=='__main__':print(json.dumps(run(),indent=2))
