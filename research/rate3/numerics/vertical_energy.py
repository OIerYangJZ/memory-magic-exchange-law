# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Mixed zonal square-function probes.  Finite samples, not uniform bounds."""
import json,math,time
from pathlib import Path
import numpy as np
from hecke_spectral import harmonics_D4
from probe_supnorm import Qpoly
from pathlib import Path as _Path
_SPEC=_Path(__file__).resolve().parent/'data'/'astra_spectral'/'spectral_data'

def run():
    rng=np.random.default_rng(20261005)
    targets=np.vstack([[0,0,1],[1,1,1],[1,0,1],rng.normal(size=(21,3))])
    targets=targets/np.linalg.norm(targets,axis=1)[:,None]
    settings=[(16,84),(18,146),(20,256),(22,444),(24,776),(25,1000)]
    energy={t:np.zeros(len(targets)) for t,J in settings}
    abs_sums={t:np.zeros(len(targets)) for t,J in settings}
    before=time.monotonic()
    for j in range(2,1001,2):
        with np.load(_SPEC/f'j{j:04d}.npz') as z:d={k:z[k] for k in z.files}
        if not len(d['lam']):continue
        h=harmonics_D4(j,targets);f=d['F'].T@h;root=math.sqrt(2*j+1)*d['F'][0]
        for t,J in settings:
            if j>J:continue
            k=(Qpoly(d['lam'],t)*root)@f
            energy[t]+=k*k/(2*j+1)
            abs_sums[t]+=abs(k)
    rows=[]
    for t,J in settings:
        norm=2.**t*J;vals=energy[t]/norm
        rows.append({'t':t,'J':J,'sampled_directions':len(targets),'root_energy_over_NJ':float(vals[0]),
          'max_sampled_energy_over_NJ':float(max(vals)),
          'max_sampled_energy_over_NJ_3halves':float(max(vals)/math.sqrt(J)),
          'all_energy_over_NJ':vals.tolist(),
          'max_sampled_l1_over_sqrtN_J_3halves':float(max(abs_sums[t])/(2.**(t/2)*J**1.5))})
    return {'kernel':'Q_t, root source, no factor 6','targets':targets.tolist(),
            'uniform_in_target_certified':False,'roundoff_certified':False,
            'elapsed_seconds':time.monotonic()-before,'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2))
