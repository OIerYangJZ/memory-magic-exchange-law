# Copied from research/rate3/Astra/ on 2026-10-07; only data/output paths changed (see ASTRA_README.md).
"""Finite root-source/root-target probes; includes an analytic truncation bound.

No interval arithmetic, no supremum certification, no asymptotic assertion.
"""
from pathlib import Path
import json, math, os
import numpy as np
PREVIOUS=Path(__file__).resolve().parent/'data'/'astra_spectral'
ROOT=PREVIOUS/'spectral_data'
OUT=(Path(__file__).resolve().parent/'data'/'astra_endpoint'/'root_results.json')
M=1000
TIMES=[3,6,9,12,15,18,21,24]
full=np.zeros(len(TIMES));diag=np.zeros(len(TIMES)); quad=np.zeros(len(TIMES))
for j in range(2,M+1,2):
    with np.load(ROOT/f'j{j:04d}.npz') as d:
        lam=d['lam']; w=d['weights']
    if not len(lam): continue
    # u_t = Q_t(lambda) / sqrt(2^t)
    x=lam/math.sqrt(2); a=np.ones_like(lam); b=x.copy()
    by_t={0:a.copy(),1:b.copy()}
    for t in range(2,max(TIMES)+1):
        a,b=b,x*b-a
        by_t[t]=b.copy()
    for k,t in enumerate(TIMES):
        J=2**(t/3); u=by_t[t]
        coef=math.exp(-j/J)/(2*j+1)
        full[k]+=coef*float(u@w)**2
        diag[k]+=coef*float((u*u)@(w*w))
        quad[k]+=coef*float(np.sum(w*w))
rows=[]
for k,t in enumerate(TIMES):
    J=2**(t/3); r=math.exp(-1/J)
    # M is even; exact upper bound on the omitted EVEN degrees.
    a=M+2; rr=r*r
    geom=r**a*((2*a+1)/(1-rr)+4*rr/(1-rr)**2)
    tail=(t+1)**2*geom/J
    rows.append(dict(t=t,J=J,cutoff=M,
      truncated_S_over_NJ=float(full[k]/J),
      spectral_diagonal_over_NJ=float(diag[k]/J),
      spectral_cross_over_NJ=float((full[k]-diag[k])/J),
      tail_upper_over_NJ=float(tail),
      full_root_upper_including_tail_over_NJ=float(full[k]/J+tail),
      square_weight_sum_over_J=float(quad[k]/J)))
OUT.write_text(json.dumps({'roundoff_certified':False,'scope':'one fixed source and target',
    'tail_uses':'Ramanujan and full harmonic evaluation norm','rows':rows},indent=2))
print(json.dumps(rows,indent=2))
