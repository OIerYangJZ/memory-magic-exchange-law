import csv
import math
import subprocess

import numpy as np
from pairs import evaluate,pack
from slice import fold,Slice
from study import build,CASES,CODE,DATA,env,R21,R22,ROOT,table,WORK


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def main():
    old={}
    for r in rows(R21/"data/energy.csv"):
        if int(r["clipped"])==0:
            old.setdefault((int(r["curve"]),int(r["t"])),[]).append(float(r["E_over_NJ"]))
    pole={(int(r["k_den"]),int(r["k_num"]),int(r["t"])): float(r["U"]) for r in rows(R22/"data/energy.csv")}
    lat={(int(r["k_den"]),int(r["k_num"]),int(r["t"])):float(r["U"])
         for name in ("latitude.csv","latitude_high.csv") for r in rows(R22/"data"/name)}
    result=[]
    for k,t,J in CASES:
        sf=WORK/f"s_{k}_{t}.npz";pf=WORK/f"p_{k}_{t}.npz"
        if not sf.exists():continue
        s=np.load(sf);p0=s['row'][-2]
        key=(k,1 if k==3 else 2,t)
        for method,source in ((1,pole),(2,lat)):
            if key in source: result.append([method,k,t,J,0,1,p0,source[key],abs(p0-source[key])])
        if (k,t) in old and pf.exists():
            p=np.load(pf);f,ids,_=p['family'].T
            take=(f<=12);ind=ids[take].astype(int);w=p['values'][take]
            ref=np.array(old[k,t])[ind];diff=abs(ref-w)
            i=diff.argmax()
            result.append([0,k,t,J,ind[i],len(w),w[i],ref[i],diff[i]])
        tr=WORK/f"transfer_{k}_{t}.npz"
        if tr.exists() and pf.exists():
            pp=np.load(pf);tx=np.load(tr)
            if int(pp['nj'])==int(J)//2:
                def signature(a): return tuple(np.round(fold(a).ravel(),12))
                index={signature(a):v for a,v in zip(pp['points'],pp['values'])}
                matches=[(i,v,index[signature(a)]) for i,(a,v) in enumerate(zip(tx['points'],tx['values']))
                         if signature(a) in index]
                i,a,b=max(matches,key=lambda row:abs(row[1]-row[2]))
                result.append([6,k,t,J,i,len(matches),a,b,abs(a-b)])
    axes=np.loadtxt(R21/"data/axes.csv",skiprows=1,delimiter=",",usecols=(2,3,4))
    pairs=np.loadtxt(R21/"data/pairs.csv",skiprows=1,delimiter=",",usecols=(2,3,4),dtype=int)
    exe=build(R21/"code/zonal.c","words")
    for t,J,idx in ((12,16,0),(15,32,395),(18,64,1602),(21,128,0),(21,128,int(np.flatnonzero(pairs[:,2]==8)[12]))):
        xy=axes[pairs[idx,:2]]
        path=WORK/f"word_{t}_{J}_{idx}.txt"
        if path.exists():
            ref=float(path.read_text())
        else:
            series=np.loadtxt(subprocess.run([exe,str(t),str(J),*map(str,xy.ravel())],capture_output=True,
                                             check=True,text=True,env=env(4),timeout=14000).stdout.splitlines(),delimiter=",")
            assert series[0,1]==24*(2**(t+1)-1)
            ref=series[-1,2]/(2**t*J)
            path.write_text(f"{ref:.17g}\n")
        val=evaluate(t,J,xy[None],J,0)[0][0]
        result.append([3,3,t,J,idx,1,val,ref,abs(val-ref)])
    from pairs import library
    cache=ROOT/"research/rate3/numerics/data/astra_spectral/spectral_data"
    from scipy.special import lpmv,gammaln
    for j in (4,16,64,128,256,512,1000):
        m=np.arange(0,j+1,4)
        xy=fold(axes[pairs[int(np.flatnonzero(pairs[:,2]==8)[0]),:2]])
        def basis(p):
            z=p[2];values=np.ones(len(m))
            for i,order in enumerate(m):
                diag=np.exp(.5*(gammaln(order+.5)-gammaln(order+1)-.5*np.log(np.pi))+
                            order*.5*np.log1p(-z*z))
                a,b=0.,diag
                for l in range(order+1,j+1):
                    a,b=b,((2*l-1)*z*b-np.sqrt((l-1.)**2-order**2)*a)/np.sqrt(l*l-order*order)
                values[i]=b*(1. if order==0 else np.sqrt(2))*np.cos(order*np.arctan2(p[1],p[0]))
            return values
        with np.load(cache/f"j{j:04}.npz") as d: ff,lam=d['F'],d['lam']
        weights=(basis(xy[0])@ff)*(basis(xy[1])@ff)
        for t in (12,30,48):
            a,b=np.ones_like(lam),lam/np.sqrt(2)
            for s in range(t): a,b=b,lam/np.sqrt(2)*b-a
            ref=weights@a
            x,y,ids=pack(xy[None]);q=np.zeros((1,1))
            library().mixed(1,np.array([j],dtype=np.int32),t,1,x,1,y,1,ids,q)
            result.append([4,0,t,j,0,1,q[0,0],ref,abs(q[0,0]-ref)])
    from wordsplit import validation
    result.extend(validation())
    assert max(r[-1] for r in result) < 2.e-6
    table("validation.csv","method curve t J_or_j index count value reference abs_error",result)


if __name__=="__main__":main()
