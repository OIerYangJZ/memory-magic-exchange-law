# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Deterministic angular-mesh probes of one-degree Hecke kernels.

The grid's covering radius is at most 1/(4j).  The spherical Bernstein
inequality implies exact sup <= grid max/(1-j*h), if grid values are exact.
Values here are floating-point: the mesh factor controls discretization only,
not roundoff, and is NOT an interval-arithmetic proof.
"""
from __future__ import annotations
import argparse,json,math,time
from pathlib import Path
import numpy as np
from stable_harmonics import d4_polar
from hecke_spectral import build,harmonics_D4,sphere_polynomial


def Qpoly(lam,t):
    if t<0:return np.zeros_like(lam)
    if t==0:return np.ones_like(lam)
    a=np.ones_like(lam);b=lam.copy()
    for _ in range(2,t+1):a,b=b,lam*b-2*a
    return b


def mesh_max(j,c,chunk=64):
    ntheta=math.ceil(math.pi*math.sqrt(2)*j)
    nphi=1<<math.ceil(math.log2(math.pi*math.sqrt(2)*j))
    theta=np.linspace(0,math.pi/2,ntheta+1)
    m=np.arange(0,j+1,4)
    best=0.;where=None
    for start in range(0,len(theta),chunk):
        th=theta[start:start+chunk]
        Y=d4_polar(j,th)
        amplitudes=(c[:,None]*Y).T
        arr=np.zeros((len(th),nphi//2+1),dtype=complex)
        arr[:,0]=amplitudes[:,0]
        arr[:,1:len(m)]=amplitudes[:,1:]/2
        vals=np.fft.irfft(arr,n=nphi,axis=1)*nphi
        # Full period evaluated; negative and permuted coordinates are
        # covered by the full octahedral symmetry in even degree.
        idx=np.unravel_index(np.argmax(abs(vals)),vals.shape)
        value=float(abs(vals[idx]))
        if value>best:
            best=value;where=[float(th[idx[0]]),float(idx[1]*(math.pi/2)/nphi),float(vals[idx])]
    h=0.5*math.sqrt((math.pi/(2*ntheta))**2+(math.pi/(2*nphi))**2)
    return best,where,h,1/(1-j*h),int((ntheta+1)*nphi)


def probe(j,t,source,root):
    if j<4 or j%2 or t<0:
        raise ValueError('probe requires an even degree >=4 and t>=0')
    path=root/f'j{j:04d}.npz'
    if path.exists():
        with np.load(path) as z:d={k:z[k] for k in z.files}
    else:
        d=build(j)
    fp=d['F'].T@harmonics_D4(j,np.array(source))[:,0]
    co=d['F']@(Qpoly(d['lam'],t)*fp)
    if not np.all(np.isfinite(co)):
        raise ArithmeticError("non-finite coefficients")
    best,where,h,factor,points=mesh_max(j,co)
    baseline=(j+1)+math.sqrt(2.**t*(j+1))
    return {'j':j,'t':t,'source':source,'grid_points':points,
      'grid_max':best,'mesh_only_upper_factor':factor,
      'maximum_location_polar_azimuth_value':where,
      'L2_norm':float(np.linalg.norm(co)),
      'sup_over_L2_grid':float(best/np.linalg.norm(co)),
      'square_root_baseline':baseline,'max_over_baseline_grid':best/baseline,
      'max_over_baseline_mesh_upper':factor*best/baseline,
      'roundoff_certified':False}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--j',type=int,required=True)
    p.add_argument('--t',type=int);p.add_argument('--generic',action='store_true')
    args=p.parse_args();src=[.31,.47,.826] if args.generic else [0.,0.,1.]
    v=np.array(src);v/=np.linalg.norm(v);src=v.tolist()
    t=args.t if args.t is not None else round(2.5*math.log2(args.j))
    before=time.monotonic();result=probe(args.j,t,src,Path(__file__).resolve().parent/'data'/'astra_spectral'/'spectral_data')
    result['elapsed_seconds']=time.monotonic()-before
    print(json.dumps(result,indent=2))
