import csv
import ctypes
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
for name in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
from remainder import HERE, DATA, RATE, cap_power, axes
from check_midpoints import cliffords

def matrices(t,n,rng):
    base=np.array([g[1:] for g in cliffords()],dtype=np.int32).reshape(24,3,3,2)
    lengths=np.arange(t%2,t+1,2)
    counts=np.where(lengths==0,24,36*(2**lengths.astype(np.int64)))
    choice=lengths[np.searchsorted(counts.cumsum(),rng.integers(counts.sum(),size=n),side='right')]
    m=np.empty((n,3,3,2),dtype=np.int32)
    for h in lengths:
        select=choice==h
        u=base[rng.integers(24,size=select.sum())]
        for i in range(h):
            op=rng.integers(0 if i+1==h else 1,3,size=len(u))
            a=u[:,0].copy()
            b=u[:,1].copy()
            c=u[:,2, :,::-1].copy()
            c[:,:,0]*=2
            v,w=a-b,a+b
            u[:,0]=v;u[:,1]=w;u[:,2]=c
            ht=op==1
            u[ht,0]=c[ht];u[ht,1]=-w[ht];u[ht,2]=v[ht]
            sht=op==2
            u[sht,0]=w[sht];u[sht,1]=c[sht];u[sht,2]=v[sht]
        m[select]=u*(1<<((t-h)//2))
    return m

def measure(lib, times, reps):
    header='tag t axis batch n seed J degree phi_radius fold_over_W L_over_W Phi_over_W short_over_W ambiguous_over_W n_fold n_L n_Phi n_short n_ambiguous'.split()
    outpath=DATA/'remainder_samples.csv'
    with outpath.open('w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(header)
        for t in times:
            N=2**t
            J=N**(4/11)
            n=max(512,round(1.5*math.sqrt(N)))
            deg=2*math.ceil(4*J)
            coeff=(2*np.arange(deg+1)+1)*cap_power(1/J,deg)
            fronts=[]
            radius=512.
            for axis,x in axes(t):
                x=x/np.linalg.norm(x)
                front=np.empty((512,2))
                nc=lib.frontier(np.sort(abs(x))[::-1].copy(),radius,N**(1/11),front,len(front))
                fronts.append((axis,x,front[:nc]))
            for rep in range(reps):
                seed=202611300000+t*100+rep
                rng=np.random.default_rng(seed)
                left=matrices(t,n,rng)
                right=matrices(t,n,rng)
                for axis,x,front in fronts:
                    sums=np.zeros(10)
                    lib.sample(t,n,left,right,x,radius,len(front),front,deg,coeff,sums)
                    norm=(2*N-1)**2/(n*n*N**(16/11))
                    wr.writerow(('[NUMERICAL]',t,axis,rep,n,seed,J,deg,radius,*(sums[:5]*norm),*sums[5:].astype(int)))
                f.flush()

def summarize():
    with (DATA/'remainder_samples.csv').open() as f:
        samples=list(csv.DictReader(f))
    with (DATA/'remainder_modes.csv').open() as f:
        ref={(int(r['t']),int(r['axis'])):r for r in csv.DictReader(f)}
    with (DATA/'remainder_estimates.csv').open('w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('tag t axis batches n S_trunc_over_W S_tail_over_W H_tail_over_W R_lower_est_over_W lower_se_over_W R_upper_est_over_W upper_se_over_W'.split())
        for t,ax in sorted({(int(r['t']),int(r['axis'])) for r in samples}):
            q=2**(t+1)-1
            N=2**t
            J=N**(4/11)
            selected=[r for r in samples if int(r['t'])==t and int(r['axis'])==ax]
            values=np.array([[float(r[k+'_over_W']) for k in ['fold','L','Phi','short','ambiguous']] for r in selected])
            nk=values.shape[0]
            ed=ref[t,ax]
            S=float(ed['S_trunc_over_W'])
            et=float(ed['tail_over_W'])
            deg=int(selected[0]['degree'])
            M=2*math.ceil(30*J)
            tail=(np.dot(2*np.arange(deg+1,M+1)+1,cap_power(1/J,M)[deg+1:])+(2*J)**16/(7*M**14))*q*q/N**(16/11)
            low=S-values.sum(axis=1)-tail
            up=S+et-values[:,:4].sum(axis=1)+tail
            wr.writerow(('[NUMERICAL]',t,ax,nk,selected[0]['n'],S,et,tail,low.mean(),low.std(ddof=1)/math.sqrt(nk),up.mean(),up.std(ddof=1)/math.sqrt(nk)))

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='summarize':
        summarize()
    else:
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            so=Path(tmp)/'sample.dylib'
            subprocess.run(['clang','-O3','-fno-modules','-dynamiclib',HERE/'remainder_phi.c',
                            HERE/'remainder_sample.c','-o',so],check=True,
                           env=dict(os.environ,TMPDIR=tmp,CLANG_MODULE_CACHE_PATH=tmp))
            lib=ctypes.CDLL(str(so))
            arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
            ia=np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS')
            lib.frontier.argtypes=[arr,ctypes.c_double,ctypes.c_double,arr,ctypes.c_int]
            lib.sample.argtypes=[ctypes.c_int,ctypes.c_int,ia,ia,arr,ctypes.c_double,ctypes.c_int,arr,ctypes.c_int,arr,arr]
            measure(lib,range(3,31),24)
        summarize()
