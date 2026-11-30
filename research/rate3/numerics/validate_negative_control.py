# Copied from research/rate3/Astra/ on 2026-10-06; unchanged (see ASTRA_README.md).
"""Exact rational moment checks for the positive-measure counterexample."""
from fractions import Fraction as F
import json

def add(a,b,scale=1):
    c=a+[0]*max(0,len(b)-len(a))
    for i,x in enumerate(b):c[i]+=scale*x
    return c

def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def shells(t):
    if t==0:return [1]
    if t==1:return [0,1]
    p,q=[0,1],[-3,0,1]
    for _ in range(3,t+1):p,q=q,add([0]+q,p,-2)
    return q

def moments(n):
    v=[1]+[0]*(n+2);out=[]
    for _ in range(n+1):
        out.append(v[0]);u=[0]*len(v)
        u[0]=v[1];u[1]=3*v[0]+v[2]
        for d in range(2,n+1):u[d]=2*v[d-1]+v[d+1]
        v=u
    return out

def run():
    mu=moments(50);nu=[F(mu[n])+F(mu[n+1],3) for n in range(48)]
    integ=lambda p:sum((F(c)*nu[n] for n,c in enumerate(p)),F(0))
    rows=[]
    for t in (2,4,8,12,20):
        p=shells(t);M=F(2**(t//2)*(t+3),2);a=F(1,2)
        assert integ(p)==0
        assert integ(multiply(p,p))==3*2**(t-1)
        for k in range(t-1):assert integ([0]*k+p)==0
        coefficient=a*integ(multiply(p,p))/M/F(2**(t//2))
        assert coefficient==3*a/(t+3)
        rows.append({'t':t,'matching_polynomial_degrees_through':t-2,
                     'normalized_moving_shell_moment':str(coefficient)})
    return {'arithmetic':'exact Fraction','a':'1/2','checks':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2))
