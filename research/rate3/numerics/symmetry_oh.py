#!/usr/bin/env python3
"""
Round dsh14, numerics: the full octahedral symmetry O_h (order 48) of the Clifford+T state set,
the parity selection rule it forces on the spectral expansion, and the lift-ambiguity of the
Galois (sigma_2) action on the numerators.

(a) Enumerate the Bloch points of all words of T-count exactly t (t = 2,4,6,8) and test
    invariance under the 24 rotations of the octahedral group O and under the full group
    O_h of 48 signed permutation matrices (which includes the conjugation reflection
    (x,y,z) -> (x,-y,z) and the antipodal map -I = the X gate).
(b) Dimensions of the O-invariant and O_h-invariant harmonic subspaces of degree j,
    j <= 24 (exact linear algebra with the monomial basis of hecke_spectral.py).
(c) Galois lift ambiguity: the state -> numerator lift is a torsor under the Hopf fibre;
    sigma_2 depends on the lift.  Example: the T gate has the two numerators
        1 + zeta_8^{-1}   (u-part only)          -> sigma_2 = 1 - zeta_8^{-1},  rotation T^{-3}
        1 + sqrt2/2, i sqrt2/2                   -> sigma_2 (canonical lift) has T-count 1.
    We compute the T-count of the sigma_2 image of the canonical lift for all 72 T-count-1
    words and for the T-count <= 4 shells.

Usage: python3 symmetry_oh.py  (about 2-4 minutes; k <= 8 for (a))
"""
import itertools
import math
import sys
import os

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hecke_spectral import word_rotations, octahedral_group, DegreeSpace


# ---------------------------------------------------------------- groups
def full_octahedral():
    G = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product([1, -1], repeat=3):
            M = np.zeros((3, 3))
            for i, p in enumerate(perm):
                M[i, p] = signs[i]
            G.append(M)
    return G


OH = full_octahedral()
OCT = octahedral_group()
assert len(OH) == 48 and len(OCT) == 24


# ---------------------------------------------------------------- (a) O_h invariance
def states(t, decimals=9):
    k = t // 2
    S = set()
    for R in word_rotations(t)[t]:
        v = R @ np.array([0.0, 0.0, 1.0])
        S.add(tuple(round(float(x), decimals) for x in v))
    return np.array(sorted(S))


def invariance_test(t):
    pts = states(t)
    out = []
    for name, G in (("O (24 rotations)", OCT), ("O_h (48 signed perms)", OH)):
        found = 0
        total = 0
        for M in G:
            Q = pts @ M.T
            d = np.abs(Q[:, None, :] - pts[None, :, :]).max(axis=2)
            found += int((d.min(axis=1) < 1e-7).sum())
            total += len(pts)
        out.append((name, found, total))
    return pts, out


# ---------------------------------------------------------------- (b) invariant dimensions
def dim_inv(j, G, tol=1e-7):
    S = DegreeSpace(j)
    rows = [S.laplacian()]
    for g in G:
        rows.append(S.perm_matrix(g) - np.eye(S.N))
    A = np.vstack(rows)
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < tol * max(1.0, sv[0])))


# ---------------------------------------------------------------- (c) Galois lift ambiguity
def q_from_R(R):
    tr = R[0, 0] + R[1, 1] + R[2, 2]
    if tr > 0:
        q0 = 0.5 * math.sqrt(1 + tr)
        q1 = (R[2, 1] - R[1, 2]) / (4 * q0)
        q2 = (R[0, 2] - R[2, 0]) / (4 * q0)
        q3 = (R[1, 0] - R[0, 1]) / (4 * q0)
    elif R[0, 0] >= R[1, 1] and R[0, 0] >= R[2, 2]:
        q1 = 0.5 * math.sqrt(1 + R[0, 0] - R[1, 1] - R[2, 2])
        q0 = (R[2, 1] - R[1, 2]) / (4 * q1)
        q2 = (R[0, 1] + R[1, 0]) / (4 * q1)
        q3 = (R[0, 2] + R[2, 0]) / (4 * q1)
    elif R[1, 1] >= R[2, 2]:
        q2 = 0.5 * math.sqrt(1 + R[1, 1] - R[0, 0] - R[2, 2])
        q0 = (R[0, 2] - R[2, 0]) / (4 * q2)
        q1 = (R[0, 1] + R[1, 0]) / (4 * q2)
        q3 = (R[1, 2] + R[2, 1]) / (4 * q2)
    else:
        q3 = 0.5 * math.sqrt(1 + R[2, 2] - R[0, 0] - R[1, 1])
        q0 = (R[1, 0] - R[0, 1]) / (4 * q3)
        q1 = (R[0, 2] + R[2, 0]) / (4 * q3)
        q2 = (R[1, 2] + R[2, 1]) / (4 * q3)
    return np.array([q0, q1, q2, q3])


def R_from_q(q):
    q0, q1, q2, q3 = q / np.linalg.norm(q)
    return np.array([
        [1 - 2 * (q2 * q2 + q3 * q3), 2 * (q1 * q2 - q0 * q3), 2 * (q1 * q3 + q0 * q2)],
        [2 * (q1 * q2 + q0 * q3), 1 - 2 * (q1 * q1 + q3 * q3), 2 * (q2 * q3 - q0 * q1)],
        [2 * (q1 * q3 - q0 * q2), 2 * (q2 * q3 + q0 * q1), 1 - 2 * (q1 * q1 + q2 * q2)]])


def round_half(x, kmax=14):
    """round x to (a + b sqrt2)/2 with integers a,b; returns (err,a,b)."""
    best = None
    for b in range(-kmax, kmax + 1):
        a = round(2 * x - b * math.sqrt(2))
        err = abs(x - (a / 2 + b * math.sqrt(2) / 2))
        if best is None or err < best[0]:
            best = (err, a, b)
    return best


def sigma2_state(R, t):
    """canonical lift w = sqrt(n_t) q, round to (1/2)Z[sqrt2]^4, apply sigma_2, return rotation."""
    nt = 2.0 ** ((t - (t % 2)) // 2)
    if t % 2:
        nt *= 2 + math.sqrt(2)
    Rp = math.sqrt(nt)
    w = Rp * q_from_R(R)
    coords = []
    err = 0.0
    for c in w:
        e, a, b = round_half(c)
        err = max(err, e)
        coords.append((a, b))
    w2 = np.array([(a - b * math.sqrt(2)) / 2 for (a, b) in coords])
    return R_from_q(w2), err


def galois_tcounts(t, tmax=None, cap=400):
    """T-count of the sigma_2 image of the canonical lift, looked up in the word shells <= tmax."""
    if tmax is None:
        tmax = t
    sets = word_rotations(max(tmax, t))
    allR = []
    allT = []
    for s in range(tmax + 1):
        for M in sets[s]:
            allR.append(M.flatten())
            allT.append(s)
    allR = np.array(allR)
    allT = np.array(allT)
    from collections import Counter
    cnt = Counter()
    fails = 0
    errs = []
    for R in sets[t][:cap]:
        R2, err = sigma2_state(R, t)
        errs.append(err)
        d = np.abs(allR - R2.flatten()).max(axis=1)
        i = int(d.argmin())
        if d[i] < 1e-5:
            cnt[int(allT[i])] += 1
        else:
            fails += 1
    return cnt, fails, max(errs)


def main():
    print("=" * 78)
    print("(a) O_h invariance of the Clifford+T state set (Bloch points, float enumeration)")
    for t in (2, 4, 6, 8):
        pts, out = invariance_test(t)
        print("t=%2d  #distinct Bloch points = %d" % (t, len(pts)))
        for name, found, total in out:
            print("      %-26s : %5d / %5d images found" % (name, found, total))
    print()
    print("=" * 78)
    print("(b) dimensions of invariant harmonic subspaces, degree j on S^2")
    print(" j   dim P_j   dim(O-inv)   dim(O_h-inv)")
    for j in range(0, 25):
        print("%2d   %5d      %5d        %5d"
              % (j, len(DegreeSpace(j).mons), dim_inv(j, OCT), dim_inv(j, OH)))
    print()
    print("=" * 78)
    print("(c) Galois (sigma_2) lift ambiguity: T-count of sigma_2(canonical lift)")
    for t in (1, 2, 3, 4):
        cnt, fails, err = galois_tcounts(t, tmax=t, cap=400)
        print("t=%d: lookup radius %d, max rounding err %.1e, fails %d" % (t, t, err, fails))
        print("      T-count histogram of sigma_2 images:",
              sorted(cnt.items()))
    print()
    print("explicit lift dependence at t=1 (T gate):")
    print("  lift 1: w = 1 + zeta8^{-1}  (u-part only) -> sigma_2(w) = 1 - zeta8^{-1};")
    print("          arg(1-zeta8^{-1}) = 3pi/8, so the unitary is R_z(-3pi/4) = T^{-3},")
    print("          T-count 3.")
    print("  lift 2 (canonical quaternion lift, used above): T-count 1 (all 72 T-count-1 words).")


if __name__ == "__main__":
    main()
