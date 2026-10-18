import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math, itertools
from hecke_spectral2 import (DegreeSpace, linform_matrix, perm_matrix_signed,
                             invariant_harmonics, OCT, RZ)
from hecke_spectral import rot_z

def keyset(S):
    return set(tuple(np.round(g.flatten(), 9)) for g in S)

def word_rotations(jmax=4):
    sets = [list(OCT)]
    for t in range(1, jmax + 1):
        cur = set()
        for g in sets[-1]:
            for B in OCT:
                M = g @ RZ @ B
                cur.add(tuple(np.round(M.flatten(), 9)))
        sets.append([np.array(k).reshape(3, 3) for k in sorted(cur)])
    return sets

sets = word_rotations(4)
K = [keyset(s) for s in sets]
Gmin, seen = [], set()
for t in range(5):
    new = K[t] - seen
    Gmin.append(new); seen |= new

print("minimal sizes:", [len(g) for g in Gmin])

for j in [4, 6, 8, 10, 12]:
    S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
    d = Q.shape[1]
    M = linform_matrix(j, RZ)
    def red_set(kset):
        A = np.zeros((d, d))
        for k in kset:
            g = np.array(k).reshape(3, 3)
            A += Q.T @ linform_matrix(j, g) @ Q
        return A
    S1 = 72.0 * (Q.T @ M @ Q)
    S2 = red_set(Gmin[2])
    lhs = S1 @ S1
    for c2, c0 in [(24.0, 1152.0)]:
        rhs = c2 * S2 + c0 * np.eye(d)
        err = np.abs(lhs - rhs).max() / max(1.0, np.abs(lhs).max())
        print("j=%2d d=%2d  S1^2 = 24 S2 + 1152 : rel.err = %.3e" % (j, d, err))
