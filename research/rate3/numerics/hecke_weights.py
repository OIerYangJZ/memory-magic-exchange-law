import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from hecke_spectral2 import (DegreeSpace, linform_matrix, perm_matrix_signed,
                             invariant_harmonics, OCT, RZ)

def spectral(j):
    S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
    d = Q.shape[1]
    M = linform_matrix(j, RZ)
    A = Q.T @ M @ Q               # compression of Rz(pi/4)
    A = (A + A.T) / 2
    mu, V = np.linalg.eigh(A)     # mu_F, eigenvectors
    # evaluation vectors
    ez = np.zeros(S.N); ez[S.index[(0, 0, j)]] = 1.0 / S.nrm[S.index[(0, 0, j)]]
    ezQ = Q.T @ ez
    w_z = (V.T @ ezQ) ** 2        # |F(zhat)|^2 for each eigenvector
    return S, Q, mu, V, w_z, d, tinv

def main(jmax=48):
    print(" j  dim   max|mu|   2sqrt2/3   ||w||_2^2/mean^2  max/mean  min/mean   Tr(72Q^TMQ)")
    for j in range(4, jmax + 1, 2):
        S, Q, mu, V, w_z, d, tinv = spectral(j)
        mean = w_z.mean()
        cv = (w_z ** 2).sum() / mean ** 2 / d      # = 1 + (rel std)^2
        print("%2d  %3d  %.6f  %.6f      %.4f        %.3f    %.3f    %.6f" %
              (j, d, np.abs(mu).max(), 2 * math.sqrt(2) / 3, cv, w_z.max() / mean,
               w_z.min() / mean, 72.0 * mu.sum()))

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 48)
