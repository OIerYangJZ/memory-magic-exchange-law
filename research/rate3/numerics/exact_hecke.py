# Copied from research/rate3/Astra/ on 2026-10-06; unchanged (see ASTRA_README.md).
"""Exact rational Hecke matrices using the cubic invariant quotient.

Set X=x^2,Y=y^2,Z=z^2, X+Y+Z=0, E=XY+YZ+ZX, F=XYZ.
In even degree j the quotient basis is E^a F^b with 4a+6b=j.
The induced Hecke operator is
  H(E^a F^b) = sum_{z in {X,Y,Z}} (-E-7*z^2/4)^a (-F+z^3/4)^b.
Newton sums satisfy p_0=3,p_1=0,p_2=-2E,p_n=-E*p_(n-2)+F*p_(n-3).
Fischer decomposition identifies this quotient with harmonic invariants.
"""
from __future__ import annotations
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
import json
import numpy as np

@lru_cache(None)
def power_sum(n:int)->dict[tuple[int,int],int]:
    if n==0:return {(0,0):3}
    if n==1:return {}
    if n==2:return {(1,0):-2}
    out={}
    for (a,b),c in power_sum(n-2).items():
        key=(a+1,b);out[key]=out.get(key,0)-c
    for (a,b),c in power_sum(n-3).items():
        key=(a,b+1);out[key]=out.get(key,0)+c
    return {k:v for k,v in out.items() if v}


def basis(j:int)->list[tuple[int,int]]:
    return [((j-6*b)//4,b) for b in range(j//6+1) if (j-6*b)%4==0]


def matrix(j:int)->list[list[Q]]:
    bb=basis(j);idx={x:k for k,x in enumerate(bb)}
    M=[[Q(0) for _ in bb] for _ in bb]
    for col,(a,b) in enumerate(bb):
        for r in range(a+1):
            for s in range(b+1):
                coeff=Q(comb(a,r)*comb(b,s)*(-1)**(a+b-s)*7**r,4**(r+s))
                for (u,v),c in power_sum(2*r+3*s).items():
                    out=(a-r+u,b-s+v)
                    M[idx[out]][col]+=coeff*c
    return M


def trace_power(M:list[list[Q]],p:int)->Q:
    n=len(M)
    B=[[Q(int(i==k)) for k in range(n)] for i in range(n)]
    for _ in range(p):
        B=[[sum((B[i][k]*M[k][l] for k in range(n)),Q(0))
            for l in range(n)] for i in range(n)]
    return sum((B[i][i] for i in range(n)),Q(0))


def run()->None:
    from hecke_spectral import build
    records=[];worst=0.
    for j in range(0,122,2):
        M=matrix(j);d=build(j);lam=d['lam']
        for p in (1,2,3,4):
            exact=trace_power(M,p)
            actual=float(np.sum(lam**p))
            rel=abs(actual-float(exact))/max(1.,abs(float(exact)))
            worst=max(worst,rel)
            if rel>1e-9:raise AssertionError((j,p,exact,actual))
        if j<=24:
            records.append({'j':j,'basis':basis(j),
              'matrix':[[str(c) for c in row] for row in M],
              'spectrum':[float(x) for x in lam]})
    print(json.dumps({'validated_even_degrees':[0,120],
                      'max_relative_trace_error':worst,
                      'low_degrees':records},indent=2))

if __name__=='__main__':run()
