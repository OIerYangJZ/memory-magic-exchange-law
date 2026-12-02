import argparse
import ctypes as ct
import math
import os
import time
from functools import lru_cache

import numpy as np
from scipy.fft import dct
from scipy.spatial import cKDTree
from study import BUILD, CASES, CODE, DATA, R21, WORK, build, table, vecpath

PHIS = (.173, 1.037)
KS = (.25,.5,1.,2.,4.,8.,16.,32.,64.)
POLE = np.array([1.,0.,0.])


def unit(a):
    return a / np.linalg.norm(a,axis=-1,keepdims=True)


def fold(a):
    return np.sort(abs(unit(np.asarray(a,dtype=float))),axis=-1)[...,::-1].copy()


@lru_cache(None)
def axes():
    level={((1,0),(0,0),(0,0))}
    points=[]; heights=[]
    root=math.sqrt(2)
    for h in range(13):
        children=set()
        for v in sorted(level):
            points.append([(a+b*root)*2**(-h/2) for a,b in v])
            heights.append(h)
            for i in range(3):
                a,b=v[i];c,d=v[(i+1)%3];e,f=v[(i+2)%3]
                w=((2*b,a),(c+e,d+f),(c-e,d-f))
                if any(p%2 for p,q in w):
                    pos=[(p,q) if p+q*root>=0 else (-p,-q) for p,q in w]
                    children.add(tuple(sorted(pos,key=lambda item:-(item[0]+item[1]*root))))
        level=children
    return fold(points),np.array(heights)


def tangent(v):
    e=np.eye(3)[np.argmin(abs(v),axis=-1)]
    a=unit(np.cross(v,e))
    return a,np.cross(v,a)


def move(v,d,phi):
    a,b=tangent(v)
    return unit(math.cos(d)*v+math.sin(d)*(math.cos(phi)*a+math.sin(phi)*b))


@lru_cache(None)
def tree():
    return cKDTree(axes()[0])


def nearest(x,J):
    pts,h=axes()
    dist,i=tree().query(fold(x))
    return (int(i),int(h[i]),*pts[i],J*2*math.asin(min(1.,dist/2)))


@lru_cache(None)
def kernel():
    dst=BUILD/"synthesis.dylib"
    if not dst.exists() or dst.stat().st_mtime < (CODE/"synthesis.c").stat().st_mtime:
        build(CODE/"synthesis.c",dst.name,True)
    lib=ct.CDLL(str(dst))
    darr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    iarr=np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")
    lib.scatter.argtypes=[ct.c_int,ct.c_int,darr,iarr,darr,darr]
    lib.rings.argtypes=[ct.c_int,ct.c_int,ct.c_int,darr,darr,darr]
    return lib


def parameters(x,n):
    x=fold(x)
    theta=np.arctan2(np.hypot(x[:,1],x[:,2]),x[:,0])
    near=theta<.15
    orient=x.copy()
    orient[near]=x[near][:,[1,2,0]]
    s=np.hypot(orient[:,0],orient[:,1])
    z=orient[:,2]
    lg=.5*np.log1p(-np.minimum(z*z,.99))/np.log(2.)
    with np.errstate(divide="ignore"):
        lg[near]=np.log2(s[near])
    cap=np.where(near,np.minimum(n//4,np.ceil(2*math.e*n*theta+64).astype(int)//4),n//4)
    cap[theta==0]=0
    idx=np.lexsort((z,cap))
    return np.ascontiguousarray(np.column_stack((z,lg,np.arctan2(orient[:,1],orient[:,0])))[idx]),np.ascontiguousarray(cap[idx],dtype=np.int32),idx


class Slice:
    def __init__(self,t,J):
        self.t=t;self.J=J;self.n=int(J)//2*2
        self.v=np.memmap(vecpath(t,J),dtype="d",mode="r")

    def value(self,x):
        par,cap,idx=parameters(x,self.n)
        result=np.empty(len(idx))
        kernel().scatter(self.n,len(idx),par,cap,self.v,result)
        return (result/self.J)[np.argsort(idx)]

    def mesh(self,b,f):
        limit=math.asin(1/math.sqrt(3))
        lam=np.linspace(0.,limit,b+1)
        phi=np.linspace(0.,math.pi/4,f+1)
        score=np.empty((b+1,f+1))
        rows=self.n//2+1
        batch=max(1,min(b+1,32,64_000_000//(rows*(f+1))))
        scale=(4*np.arange(rows)+1.)/self.J
        for i in range(0,b+1,batch):
            z=np.sin(lam[i:i+batch])
            a=np.zeros((len(z),rows,f+1))
            kernel().rings(self.n,f,len(z),z,self.v,a)
            a[:,:,1:-1]*=.5
            q=dct(a,type=1,axis=-1,overwrite_x=True,workers=4)
            score[i:i+batch]=np.einsum("ijk,j,ijk->ik",q,scale,q)
        where=np.unravel_index(score.argmax(),score.shape)
        def points(ids):
            u,v=np.unravel_index(ids,score.shape)
            return np.column_stack((np.cos(lam[u])*np.cos(phi[v]),np.cos(lam[u])*np.sin(phi[v]),np.sin(lam[u])))
        keep=np.argpartition(score.ravel(),-min(32,score.size))[-min(32,score.size):]
        return points(keep),score.ravel()[keep],score[where]


def design(J,angles):
    a,h=axes()
    points=[a];family=[(0,i,0.,0.) for i in range(len(a))]
    for phi in angles:
        for k in KS:
            points.append(move(a,k/J,phi))
            family.extend((1,i,k,phi) for i in range(len(a)))
    old=fold(np.loadtxt(R21/"data/axes.csv",delimiter=",",skiprows=1,usecols=(2,3,4)))
    points.append(old);family.extend((2,i,0.,0.) for i in range(len(old)))
    return np.vstack(points),np.array(family)


def coordinates(p,s,J):
    a,b=tangent(p)
    w=s[...,0,None]*a+s[...,1,None]*b
    length=np.linalg.norm(w,axis=-1,keepdims=True)
    return unit(np.cos(length/J)*p+np.sinc(length/(np.pi*J))*w/J)


def local_slice(e,seeds):
    hist=[]
    for klass,p in seeds:
        p=fold(p);start=p.copy()
        h=.055
        val=e.value(p[None])[0]
        steps=0
        for it in range(9):
            shift=np.array([[h,0],[-h,0],[0,h],[0,-h],[h,h],[h,-h],[-h,h],[-h,-h]])
            w=e.value(coordinates(p,shift,e.J))
            grad=(w[[0,2]]-w[[1,3]])/(2*h)
            dxy=(w[4]+w[7]-w[5]-w[6])/(4*h*h)
            hes=np.array([[(w[0]+w[1]-2*val)/h**2,dxy],
                          [dxy,(w[2]+w[3]-2*val)/h**2]])
            if np.linalg.norm(grad)<1e-8*max(1.,val):
                if np.linalg.eigvalsh(hes)[-1]<=0: break
                step=np.linalg.eigh(hes)[1][:,-1]*.4
            elif np.linalg.eigvalsh(hes)[-1]<-1e-9:
                step=-np.linalg.solve(hes,grad)
            else:
                step=grad/np.linalg.norm(grad)*.6
            step=step/max(1.,np.linalg.norm(step)/1.4)
            trial=coordinates(p,step*np.array([[1.],[.5],[.125]]),e.J)
            values=e.value(trial)
            i=values.argmax()
            if values[i]<=val+5e-11*max(1.,val): break
            p=trial[i];val=values[i];steps+=1;h=.025
        hist.append((klass,*start,*fold(p),steps,val))
    return hist


def grid_size(n):
    if n<=1024:
        return max(8,math.ceil(n*.8)),max(8,2**math.ceil(math.log2(n)))
    if n<=2400:
        return math.ceil(n*.53), 2**math.ceil(math.log2(n*.6))
    if n<=5200: return 160,256
    if n<=18000: return 96,128
    return 48,64


def run(case):
    k,t,J=case;e=Slice(t,J)
    a,h=axes(); angels=PHIS if e.n<=16384 else PHIS[:1]
    pts,fam=design(J,angels)
    vals=e.value(pts)
    b,f=grid_size(e.n)
    mp,mv,mesh=e.mesh(b,f)
    seeds=[]
    for label,points,v in ((0,mp,mv),(1,pts[:len(a)],vals[:len(a)]),
                           (2,pts[len(a):],vals[len(a):])):
        for idx in np.argsort(-v):
            p=fold(points[idx])
            if all(np.linalg.norm(fold(q)-p)*J>.32 for l,q in seeds if l==label):
                seeds.append((label,p))
                if sum(l==label for l,q in seeds)==2: break
    loc=local_slice(e,seeds)
    xyz=np.vstack((pts,mp,np.array([r[4:7] for r in loc])))
    allval=np.r_[vals,mv,[r[-1] for r in loc]]
    best=int(np.argmax(allval));p=fold(xyz[best])
    pole=vals[0]
    rho=.5*math.hypot(math.asin(1/math.sqrt(3))/b,math.pi/(4*f))
    factor=1/(1-(e.n*rho)**2/2)**2 if e.n*rho<math.sqrt(2) else math.nan
    sname=f"{k}_{t}"
    np.savez(WORK/("s_"+sname),points=pts, family=fam,values=vals,meshpoints=mp,meshvalues=mv,
             local=loc,row=np.array([k,t,J,e.n,b,f,rho,mesh,factor,len(pts),len(loc),*p,*nearest(p,J),
                                    allval[best],pole,allval[best]/pole]))
    return sname


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("min",type=float);parser.add_argument("max",type=float)
    args=parser.parse_args()
    for case in sorted(CASES,key=lambda v:v[2]):
        if args.min<=case[2]<=args.max and not (WORK/f"s_{case[0]}_{case[1]}.npz").exists(): run(case)
