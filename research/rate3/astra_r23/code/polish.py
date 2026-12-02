import ctypes as ct
import hashlib
import sys

import numpy as np
from pairs import library,pack
from slice import axes,fold,Slice
from study import BUILD,CASES,CODE,WORK,build,table
from transfer import values


def run(tail_start=None):
    records=[];ret={};ar=axes()[0][:4]
    for k,t,J in CASES:
        if J<=1024:continue
        n=int(J)//2*2
        for method,prefix in enumerate(("newton","critical")):
            d=np.load(WORK/f"{prefix}_{k}_{t}.npz")
            hist=d["rows"];xy=fold(hist[:,7:13].reshape(-1,2,3))
            F=np.full(len(xy),np.nan)
            ret[k,t,method]=F
            low=[[] for h in range(4)]
            for i,(p,r) in enumerate(zip(xy,hist)):
                if int(r[14])==n//2:
                    F[i]=r[15]
                elif method==1 and np.isfinite(d["full"][i]):
                    F[i]=d["full"][i]
                else:
                    ds=np.linalg.norm(p[:,None]-ar[None],axis=2)
                    side,h=np.unravel_index(ds.argmin(),ds.shape)
                    if ds[side,h]<=5.e-15:low[h].append((i,p[1-side]))
                    else:records.append((k,t,J,method,i,p))
            eng=Slice(t,J)
            for h,entries in enumerate(low):
                if entries:
                    indices,pts=zip(*entries)
                    F[list(indices)]=eng.value(np.array(pts)) if h==0 else values(h,np.array(pts),eng)
    points,inverse=np.unique(np.round(np.array([r[-1] for r in records]).reshape(-1,3),14),
                             axis=0,return_inverse=True)
    points=np.ascontiguousarray(points/np.linalg.norm(points,axis=1,keepdims=True))
    spec=np.ascontiguousarray([[r[1],int(r[2])//2*2,*ij] for r,ij in zip(records,inverse.reshape(-1,2))],dtype=np.int32)
    stamp=hashlib.sha256(points.tobytes()+spec.tobytes()).hexdigest()[:12]
    lib=build(CODE/"polish.c","polish.dylib" if tail_start is None else "polish_tail.dylib",True)
    func=ct.CDLL(str(lib)).polished
    dbl=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    ints=np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")
    func.argtypes=[ct.c_int,ct.c_int,ct.c_int,dbl,ct.c_int,ints,dbl]
    last=spec[:,1].max();total=np.zeros(len(spec));checks=[]
    chunks=range(2,last+1,1024)
    if tail_start is not None:chunks=[lo for lo in reversed(chunks) if lo>=tail_start]
    for lo in chunks:
        hi=min(last,lo+1022)
        path=WORK/f"polish_{stamp}_{lo}.npy"
        if path.exists():
            if tail_start is not None:continue
            raw=np.load(path)
        else:
            raw=np.zeros(((hi-lo)//2+1,len(spec)))
            func(lo,hi,len(points),points,len(spec),spec,raw)
            pending=path.with_suffix(".base.npy" if tail_start is None else ".tail.npy")
            np.save(pending,raw);pending.replace(path)
        if tail_start is not None:continue
        degrees=np.arange(lo,hi+1,2)
        total+=(2*degrees+1.)@(raw*raw)
        for k,t,J in CASES:
            n=int(J)//2*2
            js=np.unique(np.array([n,max(2,n//4*2)],dtype=np.int32))
            js=js[(js>=lo)&(js<=hi)]
            idx=np.array([i for i,r in enumerate(records) if r[:2]==(k,t)],dtype=int)
            if not len(js) or not len(idx):continue
            xy=np.array([records[i][-1] for i in idx]);src,dst,pair=pack(xy)
            ref=np.zeros((len(js),len(idx)))
            library().mixed(len(js),js,t,len(src),src,len(dst),dst,len(idx),pair,ref)
            for l,j in enumerate(js):
                v=raw[(j-lo)//2,idx];d=np.argmax(abs(v-ref[l]));r=records[idx[d]]
                checks.append((k,t,J,j,r[3],r[4],len(idx),v[d],ref[l,d],abs(v[d]-ref[l,d])))
    if tail_start is not None:return
    for r,val in zip(records,total):
        k,t,J,m,i,_=r;ret[k,t,m][i]=val/J
    for k,t,J in CASES:
        if J>1024:
            assert all(np.isfinite(ret[k,t,i]).all() for i in (0,1))
            np.savez(WORK/f"pol_{k}_{t}",newton=ret[k,t,0],critical=ret[k,t,1])
    table("polish_checks.csv","curve t J j method seed count computed independent abs_error",checks)


if __name__=="__main__":run(int(sys.argv[1]) if len(sys.argv)>1 else None)
