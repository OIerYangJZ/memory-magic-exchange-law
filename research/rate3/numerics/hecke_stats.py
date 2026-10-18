import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from fractions import Fraction
from hecke_spectral2 import (DegreeSpace, linform_matrix, invariant_harmonics, OCT, RZ)

def spectral(j):
    S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
    d = Q.shape[1]
    M = linform_matrix(j, RZ)
    A = Q.T @ M @ Q
    A = (A + A.T) / 2
    mu, V = np.linalg.eigh(A)
    ez = np.zeros(S.N); ez[S.index[(0, 0, j)]] = 1.0 / S.nrm[S.index[(0, 0, j)]]
    ezQ = Q.T @ ez
    w = (V.T @ ezQ) ** 2
    return S, Q, mu, V, w, d

def lam(t, mu):
    """eigenvalues of the cumulative S_t on V_j^C, k = 3 mu:
       L_0 = 24, L_1 = 24(1+k), L_2 = 24(k^2+k-2), L_{t+1} = k L_t - 2 L_{t-1} (t >= 2).
       (t = 1 gives the shell trace 72 mu used in the table.)"""
    k = 3.0 * mu
    if t == 0:
        return np.full_like(mu, 24.0)
    if t == 1:
        return 72.0 * mu
    a, b = 24.0 * (1 + k), 24.0 * (k ** 2 + k - 2)
    for s in range(2, t):
        a, b = b, k * b - 2 * a
    return b

rows = []
print(" j  d   max|mu|  <w^2>/<w>^2  maxw/<w> minw/<w>   corr(w,mu)   TrS1        TrS2        TrS3")
for j in range(4, 57, 2):
    S, Q, mu, V, w, d = spectral(j)
    mean = w.mean()
    cv = (w ** 2).sum() / mean ** 2 / d
    corr = np.corrcoef(w, mu)[0, 1] if d > 1 and np.std(w) > 0 and np.std(mu) > 0 else 0.0
    tr = [lam(t, mu).sum() for t in (1, 2, 3)]
    print("%2d %3d  %.5f   %.4f      %.4f    %.4f     %+.3f     %10.4f %10.4f %10.4f" %
          (j, d, np.abs(mu).max(), cv, w.max() / mean, w.min() / mean, corr, tr[0], tr[1], tr[2]))
    rows.append((j, d, np.abs(mu).max(), cv, w.max() / mean, w.min() / mean, corr, tr))

np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hecke_rows.npy"),
        np.array([(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7][0], r[7][1], r[7][2]) for r in rows]))
