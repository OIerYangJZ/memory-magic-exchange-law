import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from hecke_spectral2 import (DegreeSpace, linform_matrix, invariant_harmonics, OCT, RZ)

def key(g, nd=7):
    return tuple(np.round(np.asarray(g).flatten(), nd))

G1 = {}
for A in OCT:
    for B in OCT:
        M = A @ RZ @ B
        G1[key(M)] = M
G1 = list(G1.values())
reps, used = [], set()
for g in G1:
    if key(g) in used:
        continue
    for B in OCT:
        used.add(key(g @ B))
    reps.append(g)

# closure: vertices at distance <= t as cosets of U in Lambda_t
# build Lambda_t explicitly as rotations (words of T-count <= t): use group generated iteratively
def Lambda(tmax):
    cur = {key(g): g for g in OCT}
    out = [dict(cur)]
    for t in range(tmax):
        nxt = {}
        for k, g in cur.items():
            for h in G1:
                nxt[key(g @ h)] = g @ h
        cur = nxt
        out.append(dict(cur))
    return out

# instead: words of T-count<=t: iterative right multiplication by T-coset reps
sets = Lambda(3)
tmax = 3

for j in [8, 12, 16]:
    S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
    d = Q.shape[1]
    M = linform_matrix(j, RZ)
    S1 = 72.0 * (Q.T @ M @ Q)
    # cumulative word set
    # Lambda_t = set of products of <= t elements of Gamma_1
    Lam = {key(g): g for g in OCT}
    for t in range(1, tmax + 1):
        new = {}
        for k, g in Lam.items():
            for h in G1:
                new[key(g @ h)] = g @ h
        Lam = new
        print("t=%d |Lambda_t| = %d (expected %d)" % (t, len(Lam), 72 * 2 ** t - 48))
        # S_t
        St = np.zeros((d, d))
        for g in Lam.values():
            St += Q.T @ linform_matrix(j, g) @ Q
        err = np.abs(St - (72.0 * (Q.T @ M @ Q) if t == 1 else St)).max()
        if t == 1:
            print("   |S_1 - 72 Q^T M Q| = %.2e" % np.abs(St - S1).max())
        # coset decomposition: S_t = 24 (sum over vertices) P
        # vertices: right cosets of U in Lambda_t
        verts, seen = [], set()
        for g in Lam.values():
            if key(g) in seen:
                continue
            for B in OCT:
                seen.add(key(g @ B))
            verts.append(g)
        Vt = np.zeros((d, d))
        for g in verts:
            Vt += Q.T @ linform_matrix(j, g) @ Q
        # P on V_j^C is identity, so S_t should equal 24*Vt
        print("   #vertices = %d ;  |S_t - 24 V_t| = %.2e" % (len(verts), np.abs(St - 24 * Vt).max()))
