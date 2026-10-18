import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from collections import Counter
from hecke_spectral2 import OCT, RZ
from hecke_spectral import rot_z

def key(g):
    return tuple(np.round(g.flatten(), 7))

def word_sets(jmax=4):
    sets = [list(OCT)]
    for t in range(1, jmax + 1):
        cur = {}
        for g in sets[-1]:
            for B in OCT:
                M = g @ RZ @ B
                cur[key(M)] = M
        sets.append(list(cur.values()))
    return sets

sets = word_sets(4)
K = [set(key(g) for g in s) for s in sets]
Gmin, seen = [], set()
for t in range(5):
    new = {k for k in K[t] if k not in seen}
    Gmin.append(new); seen |= new
print("minimal sizes:", [len(g) for g in Gmin])
print("cumulative:", [len(set().union(*K[:t+1])) for t in range(5)])

# convolution f1 * f2 and f1 * f1
bykey = {}
for t in range(5):
    for g in sets[t]:
        bykey[key(g)] = g
rev = {k: t for t in range(5) for k in Gmin[t]}

for (i, j) in [(1, 1), (1, 2), (1, 3)]:
    hist = Counter()
    for ka in Gmin[i]:
        A = bykey[ka]
        for kb in Gmin[j]:
            B = bykey[kb]
            hist[key(A @ B)] += 1
    # group the histogram by which Gamma_s the product lies in
    buckets = Counter()
    unknown = 0
    perclass = {}
    for k, cnt in hist.items():
        s = rev.get(k, None)
        if s is None:
            unknown += 1
        else:
            perclass.setdefault(s, Counter())[cnt] += 1
    print("f_%d * f_%d : total pairs %d ; classes %s ; unknown %d" %
          (i, j, len(Gmin[i]) * len(Gmin[j]),
           {s: dict(c) for s, c in perclass.items()}, unknown))
