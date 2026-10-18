import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from hecke_spectral import *

sets = word_rotations(4)
def keys(S): return set(tuple(np.round(g.flatten(),9)) for g in S)
K = [keys(s) for s in sets]
print("sizes cum:", [len(k) for k in K])
Gmin = []
seen = set()
for t in range(5):
    new = K[t] - seen
    Gmin.append(new)
    seen |= new
    print("t", t, "minimal size", len(new), "expected 36*2^t =", 36*2**t)

for j in [2, 4, 6, 8, 10, 12]:
    Sp = DegreeSpace(j)
    Sq, Q, sv, rank = invariant_harmonics(j)
    d = Q.shape[1]
    def red(key_set):
        M = np.zeros((Sp.N, Sp.N))
        for k in key_set:
            M += Sp.perm_matrix(np.array(k).reshape(3, 3))
        return Q.T @ M @ Q
    S1 = red(Gmin[1]); S2 = red(Gmin[2])
    lhs = S1 @ S1
    rhs = 24 * S2 + 1152 * np.eye(d)
    err = np.abs(lhs - rhs).max() / max(1.0, np.abs(lhs).max())
    print("j=%2d dimV=%3d  recursion rel.err=%.3e" % (j, d, err))
