# Copied from research/rate3/Astra/ on 2026-10-06; only data/output paths changed (see ASTRA_README.md).
"""Exact Q(sqrt(2)) gate arithmetic checks of parity-ball intersections.
No floating-point equality or approximate deduplication is used here.
"""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import json

# A 3x3 matrix is a common denominator exponent followed by 9 (a,b) pairs.
def canon(k, v):
    v=tuple(v)
    while k and all(a%2==0 for a in v):
        k-=1;v=tuple(a//2 for a in v)
    return (k,*v)
def transpose(A):
    k,*v=A
    return (k, *(n for i in range(3) for j in range(3) for n in v[2*(3*j+i):2*(3*j+i)+2]))
def mul(A,B):
    ka,*a=A;kb,*b=B;out=[]
    for i in range(3):
        for j in range(3):
            c=d=0
            for l in range(3):
                aa,ab=a[2*(3*i+l):2*(3*i+l)+2]
                ba,bb=b[2*(3*l+j):2*(3*l+j)+2]
                c+=aa*ba+2*ab*bb;d+=aa*bb+ab*ba
            out.extend((c,d))
    return canon(ka+kb,out)
def from_int(M):
    return (0, *(q for v in M for q in (v,0)))
I=from_int([1,0,0,0,1,0,0,0,1])
H=from_int([0,0,1,0,-1,0,1,0,0])
S=from_int([0,-1,0,1,0,0,0,0,1])
T=canon(1,[0,1,0,-1,0,0,0,1,0,1,0,0,0,0,0,0,2,0])
HT=mul(H,T);SHT=mul(S,HT)
def cliffords():
    out=[]
    for p in permutations(range(3)):
        sg=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        for v in product([-1,1],repeat=3):
            if sg*v[0]*v[1]*v[2]!=1:continue
            M=[0]*9
            for i in range(3):M[3*i+p[i]]=v[i]
            out.append(from_int(M))
    assert len(set(out))==24
    return out

def shells(max_t):
    lev=cliffords();out=[set(lev)]
    for t in range(1,max_t+1):
        extra=[mul(T,g) for g in lev]
        lev=[mul(a,g) for a in (HT,SHT) for g in lev]
        sh=set(extra+lev)
        assert len(sh)==36*2**t
        assert not any(sh.intersection(prior) for prior in out)
        out.append(sh)
    return out

def run():
    sh=shells(6)
    costs={g:s for s,ss in enumerate(sh) for g in ss}
    for g in costs:
        assert mul(g,transpose(g))==I
    records=[]
    for t in (1,2):
        G=set().union(*sh[t::-2]);counts=Counter()
        for g in G:
            gi=transpose(g)
            for h in G:
                counts[costs[mul(h,gi)]]+=1
        expected={2*s:len(sh[2*s])*24*(2**(t-s+1)-1) for s in range(t+1)}
        assert dict(sorted(counts.items()))==expected
        records.append({'t':t,'parity_ball_size':len(G),'quotient_histogram':dict(sorted(counts.items()))})
    checked=0
    for t in (1,2,3):
        G=set().union(*sh[t::-2])
        for s in range(t+1):
            ks=sorted(sh[2*s])
            ks=ks[::max(1,len(ks)//8)][:8]
            for k in ks:
                intersection={g for g in G if mul(k,g) in G}
                expected_size=24*(2**(t-s+1)-1)
                assert len(intersection)==expected_size
                a=next(a for a in sorted(sh[s]) if costs.get(mul(k,a))==s)
                small=set().union(*sh[t-s::-2])
                translated={mul(a,w) for w in small}
                assert intersection==translated
                checked+=1
    return {'exact_arithmetic':True,'matrices_checked':len(costs),
            'intersection_set_checks':checked,'pair_histograms':records}

if __name__=='__main__':
    result=run()
    (Path(__file__).resolve().parent/'data'/'astra_offdiag'/'midpoint_validation.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
