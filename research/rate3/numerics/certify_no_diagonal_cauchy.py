# Copied from research/rate3/Astra/ on 2026-10-07; only data/output paths changed (see ASTRA_README.md).
"""Certified failure of S(x,y)^2 <= S(x,x) S(y,y) for actual words.

Exact Q(sqrt(2)) enumeration and Legendre moments; interval transcendental
arithmetic; analytic tail bound from the inherited Ramanujan input.
This is NOT a counterexample to the endpoint bound.
"""
from collections import Counter
from pathlib import Path
from math import comb
import gzip,json,time
from mpmath import iv
from exact_rotations import shells
iv.dps=100
T=9;J=8;M=160;N=2**T
X=(383,0,924);Y=(-232,-830,508)
D=2**((T+1)//2)
t0=time.monotonic()
SH=shells(T);G=set().union(*SH[T::-2]);assert len(G)==24*(2**(T+1)-1)

def counter(x,y):
    C=Counter();H=D*D*sum(a*a for a in x)*sum(b*b for b in y)
    for g in G:
        kg=g[0];v=g[1:];a=b=0
        for i in range(3):
            for j in range(3):
                c=x[i]*y[j];a+=c*v[2*(3*i+j)];b+=c*v[2*(3*i+j)+1]
        scale=D//2**kg;a*=scale;b*=scale
        C[(a*a+2*b*b,2*a*b)]+=1
    return C,H

def moments(C):
    out=[[0,0] for _ in range(M//2+1)]
    for (a,b),mult in C.items():
        u,v=1,0
        for n in range(M//2+1):
            out[n][0]+=mult*u;out[n][1]+=mult*v
            u,v=u*a+2*v*b,u*b+v*a
    return out

def legendre_sums(mom,H):
    pows=[H**n for n in range(M//2+1)];out=[]
    for n in range(1,M//2+1):
        aa=bb=0
        for k in range(n+1):
            c=(-1)**(n-k)*comb(2*n,n-k)*comb(2*n+2*k,2*n)*pows[n-k]
            aa+=c*mom[k][0];bb+=c*mom[k][1]
        out.append((2*n,aa,bb,2**(2*n)*pows[n]))
    return out

r=iv.exp(-iv.mpf(1)/J);root2=iv.sqrt(2);result={};cert={}
for label,x,y in [('xx',X,X),('xy',X,Y),('yy',Y,Y)]:
    C,H=counter(x,y);mm=moments(C);ls=legendre_sums(mm,H)
    val=iv.mpf(0)
    for j,a,b,den in ls:
        p=(iv.mpf(a)+iv.mpf(b)*root2)/iv.mpf(den)
        val+=r**j*(2*j+1)*p*p/(24**2*N)
    result[label]=val;cert[label]=[[j,str(a),str(b),str(d)] for j,a,b,d in ls]
    print(label,'distinct squared values',len(C),'S_M/N=',val,flush=True)
rr=r*r;a=M+2
tail=(T+1)**2*r**a*((2*a+1)/(1-rr)+4*rr/(1-rr)**2)
upper_det=(result['xx']+tail).b*(result['yy']+tail).b-result['xy'].a**2
assert upper_det.b<0
res={'actual_words':True,'T':T,'J':J,'M':M,'N':N,'x_integer_vector':X,'y_integer_vector':Y,
     'normalization':'Each input vector is divided by its Euclidean norm; displayed S is divided by N.',
     'parity_ball_size':len(G),'interval_precision_decimal_digits':iv.dps,
     'partial_S_over_N':{k:str(v) for k,v in result.items()},
     'analytic_tail_upper_over_N':str(tail),
     'full_determinant_upper_over_N_squared':str(upper_det),
     'negative_determinant_certified':True,
     'conditional_on':'Inherited Ramanujan norm bound for the analytic tail.',
     'not_a_counterexample_to':'EP, equation (13), or exchange rate 3',
     'elapsed_seconds':time.monotonic()-t0}
(Path(__file__).resolve().parent/'data'/'astra_endpoint'/'diagonal_cauchy_certificate.json').write_text(json.dumps(res,indent=2))
with gzip.open((Path(__file__).resolve().parent/'data'/'astra_endpoint'/'exact_legendre_sums.json.gz'),'wt') as fp:json.dump(cert,fp)
print(json.dumps(res,indent=2))
