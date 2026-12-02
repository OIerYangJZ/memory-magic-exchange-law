# Copied from research/rate3/Astra/ on 2026-10-07; only data/output paths changed (see ASTRA_README.md).
"""Actual cached Hecke kernels at finitely many axes. Not a supremum certificate."""
import json, math, sys, os
from pathlib import Path
import numpy as np
PREVIOUS=Path(__file__).resolve().parent/'data'/'astra_spectral'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hecke_spectral import harmonics_D4
rng=np.random.default_rng(20261006)
points=np.vstack(([0.,0.,1.],[1.,1.,1.],[1.,1.,0.],
 [math.sin(math.pi/8),0.,math.cos(math.pi/8)],
 [0.001,0.,1.],[0.01,0.,1.],[0.1,0.,1.],rng.normal(size=(25,3))))
points/=np.linalg.norm(points,axis=1)[:,None]
TIMES=[6,9,12,15,18];M=1000
S=np.zeros((len(TIMES),len(points),len(points)));D=np.zeros_like(S)
for j in range(2,M+1,2):
 with np.load(PREVIOUS/'spectral_data'/f'j{j:04d}.npz') as zz: lam=zz['lam'];F=zz['F']
 if len(lam)==0: continue
 vals=F.T@harmonics_D4(j,points);sq=vals*vals
 X=lam/math.sqrt(2);aa=np.ones_like(lam);bb=X.copy();U={0:aa,1:bb}
 for t in range(2,max(TIMES)+1): aa,bb=bb,X*bb-aa;U[t]=bb
 for a,t in enumerate(TIMES):
  J=2**(t/3);p=U[t];ker=vals.T@(p[:,None]*vals);factor=math.exp(-j/J)/(2*j+1)
  S[a]+=factor*ker**2;D[a]+=factor*(sq.T@((p*p)[:,None]*sq))
 if j%200==0: print('degree',j,flush=True)
rows=[]
for a,t in enumerate(TIMES):
 J=2**(t/3);ix=np.unravel_index(np.argmax(S[a]),S[a].shape);rr=math.exp(-2/J);start=M+2
 tail=(t+1)**2*math.exp(-start/J)*((2*start+1)/(1-rr)+4*rr/(1-rr)**2)/J
 rows.append(dict(t=t,J=J,cutoff=M,number_of_axis_pairs=len(points)**2,
  max_truncated_S_over_NJ=float(S[a][ix]/J),argmax=list(map(int,ix)),
  spectral_diagonal_at_argmax_over_NJ=float(D[a][ix]/J),cross_at_argmax_over_NJ=float((S[a]-D[a])[ix]/J),
  uniform_analytic_tail_over_NJ=tail,max_sample_upper_with_tail_over_NJ=float(S[a][ix]/J+tail)))
res={'points':points.tolist(),'rows':rows,'roundoff_certified':False,'supremum_certified':False}
(Path(__file__).resolve().parent/'data'/'astra_endpoint'/'axes_results.json').write_text(json.dumps(res,indent=2))
np.savez_compressed((Path(__file__).resolve().parent/'data'/'astra_endpoint'/'axes_matrices.npz'),points=points,S_over_N=S,D_over_N=D,times=TIMES)
print(json.dumps(rows,indent=2))
