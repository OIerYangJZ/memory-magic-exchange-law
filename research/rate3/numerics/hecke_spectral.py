# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Clifford-invariant spherical harmonics and the normalized Hecke operator.

Even degrees only.  C is the 24-element rotation group of the cube.
On the D4-invariant real cosine basis m=0,4,..., the C projector is
  Q=(I+2 U^T D_j(R_y(pi/2)) U)/3.
The one-step tree adjacency operator is A=3 V^T diag((-1)^(m/4)) V,
where the columns of V are an orthonormal basis for range(Q).
Harmonics are orthonormal for normalized area dOmega/(4*pi).
No network, external data, or repository modifications are used.
"""
from __future__ import annotations
import argparse, json, math, time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from stable_harmonics import d4_polar


def molien_even(j: int) -> int:
    if j < 0 or j % 2:
        return 0
    return sum(1 for b in range(j // 6 + 1) if (j - 6*b) % 4 == 0)


def build(j: int) -> dict:
    if j < 0 or j % 2:
        raise ValueError('j must be an even nonnegative integer')
    mm = np.arange(-j, j+1, dtype=float)
    off = 0.5*np.sqrt((j-mm[:-1])*(j+mm[:-1]+1))
    kval, eigx = eigh_tridiagonal(np.zeros(2*j+1), off,
                                 lapack_driver='stemr')
    pos = np.arange(0, j+1, 4, dtype=int)
    rows = eigx[j+pos].copy()
    rows[1:] = (rows[1:] + eigx[j-pos[1:]]) / math.sqrt(2)
    kk = np.arange(-j,j+1)
    phase = np.zeros_like(kk, dtype=float)
    even = kk % 2 == 0
    phase[even] = np.where((kk[even]//2)%2 == 0,1.,-1.)
    rot = (rows*phase) @ rows.T
    Q = (np.eye(len(pos))+2*rot)/3
    qe, qv = eigh(Q)
    keep = qe > 0.5
    V = qv[:,keep]
    target = molien_even(j)
    if V.shape[1] != target:
        raise AssertionError(f'j={j}: dimension {V.shape[1]} != {target}')
    d = np.where((pos//4)%2==0,1.,-1.)
    A = 3*(V.T*d)@V
    lam, ev = eigh(A)
    F = V @ ev
    weights = (2*j+1)*F[0]**2
    norm_pred = (1+(-1)**j)/6 + (2/3)*legendre_zero(j)
    err = max(float(np.max(np.minimum(abs(qe),abs(qe-1)))),
              float(abs(Q[0,0]-norm_pred)))
    if j and len(lam) and np.max(abs(lam))>2*math.sqrt(2)+1e-9:
        raise AssertionError(f'j={j}: nontrivial spectrum outside Ramanujan interval')
    return {'j':j,'m':pos,'Q':Q,'V':V,'A':A,'lam':lam,'F':F,
            'weights':weights,'projector_error':err,
            'jx_eigenvalue_error':float(np.max(abs(kval-kk)))}


def legendre_zero(j: int) -> float:
    if j%2:
        return 0.
    n=j//2
    return (-1)**n * math.exp(math.lgamma(2*n+1)-2*math.lgamma(n+1)-n*math.log(4))


def harmonics_D4(j: int, xyz: np.ndarray) -> np.ndarray:
    xyz=np.asarray(xyz,dtype=float)
    if xyz.ndim==1:
        xyz=xyz[None,:]
    norm=np.linalg.norm(xyz,axis=1)
    if np.any(norm==0):
        raise ValueError('zero vector is not a point on the sphere')
    z=np.clip(xyz[:,2]/norm,-1.,1.)
    polar=np.arccos(z)
    azim=np.arctan2(xyz[:,1],xyz[:,0])
    ms=np.arange(0,j+1,4)
    h=d4_polar(j,polar)*np.cos(ms[:,None]*azim[None,:])
    if not np.all(np.isfinite(h)):
        raise ArithmeticError("non-finite harmonic values")
    return h


def sphere_polynomial(lam: np.ndarray, t: int) -> np.ndarray:
    """Tree shell: P0=1, P1=x, P2=x*x-3, Pt=x P(t-1)-2 P(t-2)."""
    if t<0:
        return np.zeros_like(lam)
    if t==0:
        return np.ones_like(lam)
    if t==1:
        return lam.copy()
    a=np.ones_like(lam); b=lam.copy(); c=lam*b-3*a
    for _ in range(3,t+1):
        b,c=c,lam*c-2*b
    return c


def ball_polynomial(lam: np.ndarray,t: int) -> np.ndarray:
    return sum((sphere_polynomial(lam,k) for k in range(t+1)),np.zeros_like(lam))


def zonal_sum(model:dict,t:int,xyz:np.ndarray,ball:bool=False)->np.ndarray:
    H=harmonics_D4(model['j'],xyz)
    vals=model['F'].T@H
    root=math.sqrt(2*model['j']+1)*model['F'][0]
    poly=ball_polynomial(model['lam'],t) if ball else sphere_polynomial(model['lam'],t)
    return (poly*root)@vals


def scan(max_j:int,out:Path)->None:
    out.mkdir(parents=True,exist_ok=True)
    rows=[]; start=time.monotonic()
    for j in range(0,max_j+1,2):
        cache=out/f'j{j:04d}.npz'
        if cache.exists():
            with np.load(cache) as old:
                d={k:old[k] for k in old.files}
        else:
            d=build(j)
            np.savez_compressed(cache,**{k:v for k,v in d.items() if k not in ['Q','V']})
        rows.append({'j':j,'dimension':len(d['lam']),
          'max_abs_eigenvalue':float(max(abs(d['lam']),default=0.)),
          'trace':float(sum(d['lam'])),'weight_sum':float(sum(d['weights'])),
          'weight_max':float(max(d['weights'],default=0.)),
          'projector_error':float(d['projector_error']),
          'jx_eigenvalue_error':float(d['jx_eigenvalue_error'])})
        if j%40==0:
            print(f'j={j}, dim={len(d["lam"])}, elapsed={time.monotonic()-start:.2f}s',flush=True)
    (out/'summary.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps({'degrees':len(rows),'max_error':max(r['projector_error'] for r in rows),
                      'elapsed_seconds':time.monotonic()-start},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--max-j',type=int,default=80)
    p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'data'/'astra_spectral'/'spectral_data')
    args=p.parse_args(); scan(args.max_j,args.out)
