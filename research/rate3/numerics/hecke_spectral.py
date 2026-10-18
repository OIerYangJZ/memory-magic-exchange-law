#!/usr/bin/env python3
"""
Spectral data of the Hecke operator on Clifford(=octahedral)-invariant harmonics.

Setting (NOTES §16(i), CLOUD_BRIEF round 14):
  V_j^C = octahedral-invariant harmonic polynomials of degree j on S^2.
  Gamma_1 = words of T-count exactly 1 mod phase; as rotations
      Gamma_1 = { A Rz(pi/4) B : A,B in O },  O = octahedral rotation group (24).
  S_t = sum_{g in Gamma_t} rho_j(g),  rho_j(g) f(x) = f(g^{-1}x).
  Tree recursion:  S_1^2 = 24 S_2 + 1152 * Id   on V_j^C   (since S_0 = 24 Id).
  Eigenvalues of S_t:  Lambda_t = 24 * 2^{t/2} U_t(cos theta_F),
  so H := S_1/24 has eigenvalues  lambda_F = 2 sqrt2 cos theta_F (Ramanujan: |cos theta|<=1).

All polynomials are expanded in the monomial basis x^a y^b z^c, L^2(S^2)-normalised,
so that the Gram matrix is the identity and evaluation at a point is a dot product.
"""
import itertools
import math
import numpy as np

# ---------- octahedral rotation group (24 elements) ----------
def octahedral_group():
    G = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product([1, -1], repeat=3):
            M = np.zeros((3, 3))
            for i, p in enumerate(perm):
                M[i, p] = signs[i]
            if abs(np.linalg.det(M) - 1) < 1e-9:
                G.append(M)
    return G

def rot_z(theta):
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])

# ---------- monomials and L^2 norms ----------
def dfact(n):
    # (n)!! with (-1)!! = 1
    r = 1
    while n > 0:
        r *= n
        n -= 2
    return r

def sphere_moment(a, b, c):
    """integral over S^2 of x^{2a} y^{2b} z^{2c} dA."""
    n = 2 * a + 2 * b + 2 * c
    return 4.0 * math.pi * dfact(2 * a - 1) * dfact(2 * b - 1) * dfact(2 * c - 1) / dfact(n + 1)

def monomials(j):
    mons = []
    for a in range(j + 1):
        for b in range(j + 1 - a):
            c = j - a - b
            mons.append((a, b, c))
    return mons

# ---------- substitution/permutation matrices ----------
class DegreeSpace:
    def __init__(self, j):
        self.j = j
        self.mons = monomials(j)
        self.index = {m: i for i, m in enumerate(self.mons)}
        self.N = len(self.mons)
        self.nrm = np.array([math.sqrt(sphere_moment(*m)) for m in self.mons])

    def perm_matrix(self, g):
        """matrix P with (rho_j(g) f) coefficients = P @ f, in the L^2-normalised basis.
        rho_j(g) f(x) = f(g^{-1} x).  For a signed permutation g, x_i -> eps_i X_{p(i)}
        where (eps,p) is read off g^{-1}.  Each monomial maps to +- one monomial."""
        gi = np.linalg.inv(g)
        # gi @ X  has entries  sum_k gi[i,k] X_k ; only one nonzero per row
        coef = []
        for i in range(3):
            nz = np.nonzero(np.abs(gi[i]) > 0.5)[0]
            assert len(nz) == 1
            coef.append((nz[0], gi[i, nz[0]]))
        P = np.zeros((self.N, self.N))
        for m, i in self.index.items():
            out = [0, 0, 0]
            eps = 1.0
            for k in range(3):  # variable x_k with exponent m[k]
                src, s = coef[k]
                out[src] += m[k]
                if m[k] % 2 == 1:
                    eps *= s
            out = tuple(out)
            P[self.index[out], i] = eps * self.nrm[self.index[out]] / self.nrm[i]
        return P

    def eval_vector(self, x):
        """vector e with F(x) = e . (coefficients of F in the normalised basis)."""
        e = np.zeros(self.N)
        for m, i in self.index.items():
            e[i] = (x[0] ** m[0]) * (x[1] ** m[1]) * (x[2] ** m[2]) / self.nrm[i]
        return e

    def laplacian(self):
        """matrix from degree j to degree j-2 (in normalised bases)."""
        if self.j < 2:
            return np.zeros((0, self.N))
        low = DegreeSpace(self.j - 2)
        L = np.zeros((low.N, self.N))
        for m, i in self.index.items():
            a, b, c = m
            for k in range(3):
                if m[k] >= 2:
                    mm = list(m)
                    mm[k] -= 2
                    mm = tuple(mm)
                    coef = m[k] * (m[k] - 1)
                    L[low.index[mm], i] += coef * low.nrm[low.index[mm]] / self.nrm[i]
        return L

# ---------- invariance / harmonic subspace ----------
def invariant_harmonics(j, tol=1e-8):
    S = DegreeSpace(j)
    rows = [S.laplacian()]
    for g in GENERATORS:
        rows.append(S.perm_matrix(g) - np.eye(S.N))
    A = np.vstack(rows)
    # nullspace via SVD of A^T A is unstable; use full SVD of A (A is tall)
    U, sv, Vt = np.linalg.svd(A, full_matrices=True)
    rank = int(np.sum(sv > tol * max(1.0, sv[0])))
    Q = Vt[rank:].T          # N x d orthonormal (columns)
    return S, Q, sv, rank

def word_rotations(jmax=12):
    """Gamma_t as sets of SO(3) matrices, t=0..jmax."""
    Rz = rot_z(math.pi / 4)
    sets = [list(OCT)]
    for t in range(1, jmax + 1):
        prev = sets[-1]
        cur = set()
        for g in prev:
            for B in OCT:
                M = g @ Rz @ B
                key = tuple(np.round(M.flatten(), 9))
                cur.add(key)
        sets.append([np.array(k).reshape(3, 3) for k in cur])
    return sets

OCT = octahedral_group()
GENERATORS = [rot_z(math.pi / 2), np.array([[0., 0., 1.], [1., 0., 0.], [0., 1., 0.]])]

if __name__ == "__main__":
    print("|O| =", len(OCT))
    sets = word_rotations(8)
    for t in range(9):
        print("t=%d  |Gamma_t| = %d   (36*2^t = %s)" % (t, len(sets[t]), 36 * 2 ** t))
