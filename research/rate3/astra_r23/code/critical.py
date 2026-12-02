import sys
import numpy as np
from orbits import PERIOD,exact_axes
from optimize4 import ascend
from pairs import evaluate
from slice import fold,POLE
from study import CASES,WORK


def run(case):
    k,t,J=case;file=WORK/f"critical_{k}_{t}.npz"
    if file.exists():return
    s=np.load(WORK/f"s_{k}_{t}.npz");p=np.load(WORK/f"period_{k}_{t}.npz")
    xy=fold(p['points']);vals=p['values'];ar=exact_axes()
    seeds=[]
    def add(typ,pt):
        if all(np.linalg.norm(pt-w)*J>.08 for _,w in seeds):seeds.append((typ,pt))
    cert=WORK/f"cert_{k}_{t}_1.npy"
    if cert.exists():
        cr=np.load(cert);b=int(cr[4])
        def node(i):
            v=int((np.sqrt(8*i+1)-1)//2)
            return fold([b,v,i-v*(v+1)//2])
        add(0,np.array([node(i) for i in cr[8:10].astype(int)]))
    ids=np.flatnonzero(np.min(np.linalg.norm(xy-POLE,axis=2),axis=1)*J>1.)
    add(1,xy[ids[vals[ids].argmax()]]);add(2,np.stack((PERIOD,PERIOD)))
    if len(seeds)<3:
        near=ids[(p['family'][ids,0]==1)&(p['family'][ids,3]<=2)]
        add(3,xy[near[vals[near].argmax()]])
    hist=np.array(ascend(case,seeds,s['row'][-2]))
    end=hist[:,7:13].reshape(-1,2,3)
    full=np.full(len(hist),np.nan)
    if J<=4200:
        full=evaluate(t,J,end,int(J),0)[0]
    np.savez(file,rows=hist,full=full)


if __name__=="__main__":
    for c in sorted(CASES,key=lambda a:a[2]):
        if float(sys.argv[1])<=c[2]<=float(sys.argv[2]) and (WORK/f"period_{c[0]}_{c[1]}.npz").exists():run(c)
