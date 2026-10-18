"""
Verification of the cumulative (Theorem-S) operator identities.

Group level (exact, fast): with f_t = 1_{Gamma_t} and S_t = sum_{s<=t} f_s,
    S_1 * S_t = 24 S_t + 48 S_{t-1} + 24 S_{t+1}      (t >= 2)
    S_1 * S_1 = 24 S_1 + 24 S_2 + 48 f_0 .
Matrix level (small j): S_1^2 - 24 S_1 - 24 S_2 - 48 I = 0 on V_j^C,
and the eigenvalue recursion Lambda_0 = 24, Lambda_1 = 24(1+k), Lambda_2 = 24(k^2+k-2),
Lambda_{t+1} = k Lambda_t - 2 Lambda_{t-1} for t >= 2, with k = 3 mu.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from collections import Counter
from hecke_spectral2 import (DegreeSpace, linform_matrix, invariant_harmonics, OCT, RZ)

def key(g, nd=8):
    return tuple(np.round(np.asarray(g).flatten(), nd))

def build_shells(tmax=4):
    G1 = {}
    for A in OCT:
        for B in OCT:
            M = A @ RZ @ B
            G1[key(M)] = M
    K = [{key(g): g for g in OCT}]
    cur = K[0]
    for t in range(1, tmax + 1):
        nxt = {}
        for k, g in cur.items():
            for kk, h in G1.items():
                nxt[key(g @ h)] = g @ h
        K.append(nxt)
        cur = nxt
    Gamma, seen = [], set()
    for t in range(tmax + 1):
        new = {k: g for k, g in K[t].items() if k not in seen}
        Gamma.append(new)
        seen |= set(new)
    Lam, acc = [], {}
    for t in range(tmax + 1):
        acc = dict(acc)
        acc.update(Gamma[t])
        Lam.append(dict(acc))
    return G1, Gamma, Lam

def conv(A, B):
    h = Counter()
    for ka, a in A.items():
        for kb, b in B.items():
            h[key(a @ b)] += 1
    return h

if __name__ == "__main__":
    G1, Gamma, Lam = build_shells(4)
    print("|Gamma_t| =", [len(g) for g in Gamma], " (expected 24, 72*? )")
    print("|Lambda_t| =", [len(l) for l in Lam], " (expected 72*2^t - 48)")
    for t in [1, 2, 3]:
        h = conv(Lam[1], Lam[t])
        ref = Counter()
        for k in Lam[t]:
            ref[k] += 24
        if t == 1:
            for k in Gamma[0]:
                ref[k] += 48
            for k in Lam[2]:
                ref[k] += 24
        else:
            for k in Lam[t - 1]:
                ref[k] += 48
            for k in Lam[t + 1]:
                ref[k] += 24
        bad = {k: h.get(k, 0) - ref.get(k, 0) for k in set(h) | set(ref)}
        bad = {k: v for k, v in bad.items() if v != 0}
        print("group level t=%d: #bad = %d, max |diff| = %d" %
              (t, len(bad), max([abs(v) for v in bad.values()] or [0])))

    for j in [6, 8]:
        S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
        d = Q.shape[1]
        A = np.zeros((d, d))
        B = np.zeros((d, d))
        for g in Lam[1].values():
            A += Q.T @ linform_matrix(j, g) @ Q
        for g in Lam[2].values():
            B += Q.T @ linform_matrix(j, g) @ Q
        err = np.abs(A @ A - 24 * A - 24 * B - 1152 * np.eye(d)).max()
        print("matrix level j=%d (dim %d): |S1^2 - 24S1 - 24S2 - 48*S_0| = %.3e" % (j, d, err))
        ev = np.linalg.eigvalsh((A + A.T) / 2)
        mu = (ev - 24) / 72
        print("   Lambda_1 = 24 + 72 mu ; k = 3mu in [%.4f, %.4f]" % ((3 * mu).min(), (3 * mu).max()))
        print("   k = 3mu in [%.4f, %.4f]" % ((3 * mu).min(), (3 * mu).max()))
