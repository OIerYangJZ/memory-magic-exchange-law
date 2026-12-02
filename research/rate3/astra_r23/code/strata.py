import sys

import numpy as np
from pairs import library,pack
from slice import Slice
from study import CASES, WORK


def run(case):
    k,t,J=case;name=WORK/f"cv_{k}_{t}.npz"
    if name.exists():return
    p=np.load(WORK/f"p_{k}_{t}.npz")
    x,y,ids=pack(p['points']);eng=Slice(t,J)
    s=np.arange(eng.n//2,dtype=np.int64)
    pole=((4*s+5.)/J)*eng.v[s+s*s//4]**2
    beta=p['values']/p['values'][0]
    rng=np.random.default_rng(930023+100*k+t)
    selected=[];weights=[]
    for group in np.array_split(s,8):
        ordered=group[np.argsort(pole[group])]
        selected.append(ordered[-2:]);weights.extend([1.,1.])
        for sub in np.array_split(ordered[:-2],6):
            selected.append(rng.choice(sub,2,replace=False));weights.extend([len(sub)/2.]*2)
    l=np.concatenate(selected)
    js=np.ascontiguousarray(2*l+2,dtype=np.int32)
    q=np.zeros((len(js),len(ids)))
    library().mixed(len(js),js,t,len(x),x,len(y),y,len(ids),ids,q)
    r=q**2*((2*js+1.)/J)[:,None]-pole[l,None]*beta[None]
    w=np.array(weights)
    values=pole.sum()*beta+w@r
    var=(w[::2]*(w[::2]-1.))@((r[::2]-r[1::2])**2)
    np.savez(name,values=values,se=np.sqrt(var),js=js,weights=w,beta=beta)


if __name__=="__main__":
    for c in sorted(CASES,key=lambda x:x[2]):
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]) and (WORK/f"p_{c[0]}_{c[1]}.npz").exists():run(c)
