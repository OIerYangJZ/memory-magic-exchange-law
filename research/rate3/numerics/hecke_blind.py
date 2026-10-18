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
    """cumulative S_t eigenvalues on V_j^C: k = 3 mu,
       L_0=24, L_1=24(1+k), L_2=24(k^2+k-2), L_{t+1}=k L_t - 2 L_{t-1} (t>=2)."""
    k = 3.0 * mu
    L0 = np.full_like(mu, 24.0); L1 = 24.0 * (1 + k); L2 = 24.0 * (k ** 2 + k - 2)
    if t == 0:
        return L0
    if t == 1:
        return L1
    if t == 2:
        return L2
    a, b = L1, L2
    for s in range(2, t):
        a, b = b, k * b - 2 * a
    return b

print(" j   d   t=2.5log2 j   w-bar(mean)  R_j (weighted/trace-only)   max_F Lambda_t / target")
for j in range(8, 65, 4):
    S, Q, mu, V, w, d = spectral(j)
    t = int(round(2.5 * math.log2(j)))
    Lt = lam(t, mu)
    demo = w.mean() * Lt.mean()
    R = (w * Lt).sum() / (d * demo) if demo != 0 else float('nan')
    # critical scale eps = 2^{-2t/5} ~ 1/j ; target count = eps^{-1} = j (determinant level)
    print("%2d  %3d      %2d        %.4e     %12.3e                  %.3e" %
          (j, d, t, w.mean(), R, np.abs(Lt).max() / j))
