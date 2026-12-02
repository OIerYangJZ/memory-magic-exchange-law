# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Compare unweighted and north-pole weighted spectra to their distinct limits."""
from pathlib import Path
import json, math
import numpy as np
from scipy.integrate import cumulative_trapezoid
from hecke_spectral import sphere_polynomial


def cdf_grid(tilted=False):
    x=np.linspace(-2*math.sqrt(2),2*math.sqrt(2),100001)
    rho=3*np.sqrt(np.maximum(8-x*x,0))/(2*math.pi*(9-x*x))
    if tilted:rho*=1+x/3
    cdf=cumulative_trapezoid(rho,x,initial=0)
    cdf/=cdf[-1]
    return x,cdf


def ks(x,w,tilted=False):
    order=np.argsort(x);x=x[order];w=w[order];w=w/w.sum()
    c=np.cumsum(w);xx,ff=cdf_grid(tilted)
    f=np.interp(x,xx,ff)
    return float(max(np.max(abs(c-f)),np.max(abs(c-w-f))))


def analyze(root:Path):
    groups={};perdegree=[]
    for lower,upper in [(100,298),(300,498),(500,698),(700,1000)]:
        xs=[];ws=[];rs=[];deltas=[]
        for j in range(lower,upper+1,2):
            with np.load(root/f'j{j:04d}.npz') as z:
                lam=z['lam'];w=z['weights'];d=len(lam)
            if not d:continue
            xs.extend(lam);ws.extend(w)
            # Unfold the finite stabilizer's deterministic spectral tilt.
            rs.extend((w/(w.sum()/d))/(1+lam/3))
            t=round(2.5*math.log2(j))
            h=sphere_polynomial(lam,t)
            R=math.sqrt(d)*float(w@h/w.sum())/math.sqrt(3*2**(t-1))
            perdegree.append({'j':j,'t':t,'dimension':d,'normalized_shell_sum':R,
                              'weighted_mean_eigenvalue':float(w@lam/w.sum())})
            deltas.append(R)
        x=np.array(xs);w=np.array(ws);r=np.array(rs);dlt=np.array(deltas)
        r/=r.mean()
        groups[f'{lower}-{upper}']={
            'eigenvalues':len(x),'unweighted_mean':float(x.mean()),
            'weighted_mean':float(w@x/w.sum()),
            'unweighted_KM_KS':ks(x,np.ones(len(x))),
            'weighted_ordinary_KM_KS':ks(x,w),
            'weighted_tilted_KM_KS':ks(x,w,True),
            'weight_eigenvalue_correlation':float(np.corrcoef(w,x)[0,1]),
            'untilted_weight_second_moment':float(np.mean(r*r)),
            'untilted_weight_third_moment':float(np.mean(r**3)),
            'untilted_weight_eigenvalue_correlation':float(np.corrcoef(r,x)[0,1]),
            'critical_shell_RMS':float(np.sqrt(np.mean(dlt*dlt))),
            'critical_shell_max_abs':float(max(abs(dlt)))}
    print(json.dumps({'blocks':groups,'perdegree':perdegree},indent=2))

if __name__=='__main__':analyze(Path(__file__).resolve().parent/'data'/'astra_spectral'/'spectral_data')
