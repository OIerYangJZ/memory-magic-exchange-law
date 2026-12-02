# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
from pathlib import Path
import numpy as np, json, os
base=Path(__file__).resolve().parent
root=base/'data'/'astra_spectral'/'spectral_data'
Js=[20,40,80,100,160,200,256,400,600,800,1000]
T=300
Es=np.zeros((1001,T+1))
for j in range(4,1001,2):
    with np.load(root/f'j{j:04d}.npz') as d:
        lam=d['lam'];w=d['weights']
    if len(lam)==0:continue
    a=np.ones_like(lam); b=lam/np.sqrt(2.)
    Es[j,0]=(w@a)**2/(2*j+1)
    Es[j,1]=(w@b)**2/(2*j+1)
    for t in range(2,T+1):
        a,b=b,lam/np.sqrt(2.)*b-a
        Es[j,t]=(w@b)**2/(2*j+1)
Es=np.cumsum(Es,axis=0)
np.savez(base/'data'/'astra_sf'/'root_energy.npz',energy_div_N=Es)
for J in Js:
    t=round(2.5*np.log2(J))
    print(J,t,'critical',Es[J,t]/J,'max20-100',np.max(Es[J,20:101])/J,'maxt',20+np.argmax(Es[J,20:101]),'mean20-100',np.mean(Es[J,20:101])/J)
print('table: t then E/(NJ), J=100,200,400,800,1000')
for t in [12,16,18,20,22,24,25,28,30,40,50,100,200,300]:
    print(t,*[round(Es[J,t]/J,6) for J in [100,200,400,800,1000]])
