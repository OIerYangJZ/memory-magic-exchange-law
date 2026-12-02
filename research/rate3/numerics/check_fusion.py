# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Exact polynomial check of the midpoint main-term assembly identity."""
import json
from pathlib import Path
import sympy as sp
x=sp.Symbol('x')
Q=[sp.Integer(1),x]
for t in range(2,27):Q.append(sp.expand(x*Q[-1]-2*Q[-2]))
P=[Q[0],Q[1]]+[sp.expand(Q[t]-Q[t-2]) for t in range(2,len(Q))]
rows=[]
for t in range(13):
    rhs=sum((2**(t-s+1)-1)*P[2*s] for s in range(t+1))
    assert sp.expand(Q[t]**2-rhs)==0
    rows.append(t)
result={'exact_symbolic_arithmetic':True,'depths_verified':rows,
        'identity':'Q_t(X)^2 = sum_{s=0}^t (2^(t-s+1)-1) P_(2s)(X)'}
(Path(__file__).resolve().parent/'data'/'astra_offdiag'/'fusion_validation.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
