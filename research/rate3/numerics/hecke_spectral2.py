import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from hecke_spectral import (octahedral_group, rot_z, monomials, sphere_moment,
                            DegreeSpace, GENERATORS)

OCT = octahedral_group()
RZ = rot_z(math.pi / 4)


def linform_matrix(j, A):
    """matrix of f -> f(A x) in the L2-normalised monomial basis (A a 3x3 matrix)."""
    S = DegreeSpace(j)
    # rows of A: (Ax)_i = sum_k A[i,k] x_k
    # expand prod_i (sum_k A[i,k] x_k)^{m_i}
    # do it combinatorially per monomial
    M = np.zeros((S.N, S.N))
    coeff_cache = {}
    for i, m in enumerate(S.mons):
        # multinomial expansion of three linear forms to powers m
        poly = {(0, 0, 0): 1.0}
        for k in range(3):  # three linear forms, exponent m[k]
            if m[k] == 0:
                continue
            # raise the k-th form to power m[k] and multiply into poly:
            # treat incrementally by repeated expansion (m[k] small for j<=~40)
            for _ in range(m[k]):
                new = {}
                for ex, c in poly.items():
                    for kk in range(3):
                        if abs(A[k, kk]) < 1e-15:
                            continue
                        e2 = list(ex)
                        e2[kk] += 1
                        e2 = tuple(e2)
                        new[e2] = new.get(e2, 0.0) + c * A[k, kk]
                poly = new
        for ex, c in poly.items():
            M[S.index[ex], i] += c * S.nrm[S.index[ex]] / S.nrm[i]
    return M


def perm_matrix_signed(S, g):
    """fast substitute for a signed permutation g (exact)."""
    gi = np.linalg.inv(g)
    coef = []
    for i in range(3):
        nz = np.nonzero(np.abs(gi[i]) > 0.5)[0]
        coef.append((nz[0], gi[i, nz[0]]))
    P = np.zeros((S.N, S.N))
    for m, i in S.index.items():
        out = [0, 0, 0]
        eps = 1.0
        for k in range(3):
            src, s = coef[k]
            out[src] += m[k]
            if m[k] % 2 == 1:
                eps *= s
        out = tuple(out)
        P[S.index[out], i] = eps * S.nrm[S.index[out]] / S.nrm[i]
    return P


def invariant_harmonics(j, tol=1e-9, verbose=False):
    S = DegreeSpace(j)
    L = S.laplacian()
    rows = [L]
    P = np.zeros((S.N, S.N))
    for g in OCT:
        P += perm_matrix_signed(S, g)
    P /= 24.0
    rows.append(P - np.eye(S.N))
    A = np.vstack(rows)
    U, sv, Vt = np.linalg.svd(A, full_matrices=True)
    scale = max(1.0, sv[0])
    rank = int(np.sum(sv > tol * scale))
    Q = Vt[rank:].T
    if verbose:
        # dim of invariants by trace of P (Molien check)
        tinv = np.trace(P)
        return S, Q, sv, rank, tinv
    return S, Q, sv, rank


def main(jmax=24):
    print("j   dimV^C(SVD)  dim(Sym^j)^O  dimV(expect)   max|mu|   2sqrt2/3")
    for j in range(0, jmax + 1, 2):
        S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
        d = Q.shape[1]
        # expected: dim invariants j minus dim invariants j-2
        if j >= 2:
            S2, Q2, sv2, rank2, tinv2 = invariant_harmonics(j - 2, verbose=True)
        else:
            tinv2 = 0.0
        expect = round(tinv) - round(tinv2)
        M = linform_matrix(j, RZ)
        Ared = 72.0 * (Q.T @ M @ Q)
        ev = np.linalg.eigvalsh((Ared + Ared.T) / 2)
        mu = ev / 72.0
        print("%2d   %5d        %8.4f       %5d       %.6f" % (j, d, tinv, expect, np.abs(mu).max()))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 24)
