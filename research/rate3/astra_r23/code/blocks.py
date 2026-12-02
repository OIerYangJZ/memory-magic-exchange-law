import math
import subprocess
import sys

import numpy as np
from scipy.optimize import minimize
from pairs import olddesign
from slice import axes, fold, move, POLE, unit
from study import CASES,CODE,WORK,build,env

PATCH=7

def controls():
    a,h=axes()
    old,lab=olddesign(512)
    runs=old[lab[:,0]==8][:3]
    bary=unit(np.ones(3))
    src=fold(np.vstack((a[1],a[h==4][0],a[h==8][-1],bary,runs[:,0],move(a[1],.002,.223))))
    dst=fold(np.vstack((POLE,a[h<=8],bary,runs[:,0],runs[:,1],src[-1],move(a[h==8][-1],.002,.223))))
    return src,dst


def generate(lo,hi,threads,orbits=False):
    from orbits import exact_axes
    np.savetxt(WORK/"period_points.txt",exact_axes(),fmt="%.17g")
    src,dst=controls()
    config=f"{len(src)} {len(dst)}\n"
    config+="".join(" ".join(map(str,a))+"\n" for a in np.vstack((src,dst)))
    config+="".join(f"{t} {int(J)//2*2} {WORK/f'b_{k}_{t}.bin'}\n" for k,t,J in CASES)
    exe=build(CODE/"blocks.c","orbit_blocks" if orbits else "blocks")
    for first in range(lo,hi+1,1024):
        last=min(first+1022,hi)
        subprocess.run([exe,str(first),str(last),*(["orbits"] if orbits else [])],input=config,text=True,check=True,env=env(threads),timeout=14000)
        (WORK/("orbit_degree" if orbits else "block_degree")).write_text(str(last)+"\n")


def read(case):
    k,t,J=case;src,dst=controls()
    flat=np.memmap(WORK/f"b_{k}_{t}.bin",mode="r",dtype="d").reshape(int(J)//2,-1)
    m=flat[:,:PATCH*PATCH].reshape(-1,PATCH,PATCH)
    q=flat[:,PATCH*PATCH:]
    j=np.arange(2,2*len(flat)+1,2)
    fixed=((2*j+1.)/J)@(q*q)
    return m,j,fixed.reshape(len(src),len(dst))


def local_basis(j,J,xy):
    h=np.linalg.norm(xy)/J
    f=np.arctan2(xy[1],xy[0]); u=math.sin(h/2.)**2
    result=np.empty((len(j),PATCH))
    amp=np.ones(len(j))
    for m in range(4*(PATCH-1)+1):
        if m:
            amp*=np.sqrt(np.maximum(0.,(j+m)*(j-m+1.).astype(float)))*(math.sin(h)/(2*m))
        if m%4: continue
        term=np.ones(len(j));s=term.copy()
        for l in range(1,19):
            term*=((m-j+l-1.)*(j+m+l))*(u/(l*(m+l)))
            s+=term
        result[:,m//4]=(math.sqrt(2)*math.cos(m*f) if m else 1.)*amp*s
    return result


def near_pair(u,J):
    r=np.linalg.norm(u);d=r/J
    return np.array([math.cos(d),*(np.sinc(d/np.pi)*u/J)])


def optimize(case):
    k,t,J=case
    m,j,fixed=read(case)
    weight=(2*j+1.)/J
    def fun(z):
        x=local_basis(j,J,z[:2]); y=local_basis(j,J,z[2:])
        q=np.einsum("ij,ijk,ik->i",x,m,y)
        return -(weight@(q*q))
    seeds=[np.zeros(4),np.array([.25,0.,.25,0.]),np.array([.52,.13,-.37,.18])]
    broad=np.load(WORK/f"p_{k}_{t}.npz")
    xy=fold(broad["points"])
    angles=np.arctan2(np.linalg.norm(xy[:,:,1:],axis=2),xy[:,:,0])
    uv=xy[:,:,1:]/np.maximum(np.linalg.norm(xy[:,:,1:],axis=2,keepdims=True),1.e-199)*angles[:,:,None]*J
    ok=np.flatnonzero((np.max(angles*J,axis=1)<1.99)&(np.min(angles*J,axis=1)>.09))
    if len(ok): seeds.append(uv[ok[np.argmax(broad["values"][ok])]].ravel())
    rows=[]
    for u in seeds:
        res=minimize(fun,u,method="L-BFGS-B",jac="3-point",bounds=[(-2.,2.)]*4,
                     options=dict(maxiter=20,ftol=1e-14,gtol=2e-8,finite_diff_rel_step=1.e-4))
        rows.append([*u,*res.x,res.nit,-res.fun,*fold(near_pair(res.x[:2],J)),*fold(near_pair(res.x[2:],J))])
    np.savez(WORK/f"local_{k}_{t}",rows=rows,fixed=fixed)


if __name__=="__main__":
    if sys.argv[1] in ("run","orbits"):
        generate(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[1]=="orbits")
    else:
        for c in CASES: optimize(c)
