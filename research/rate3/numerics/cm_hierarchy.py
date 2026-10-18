#!/usr/bin/env python3
"""
Round dsh13: the k-point Cayley-Menger hierarchy for the tube count.

Setup (main.tex App. E).  Numerators w in O, coordinates in (1/2)Z[sqrt2] in the
basis 1,i,j,k, with nrd(w) = n_t, |w|_{s1} = |w|_{s2} = R' ~ 2^{t/4}.
Write w = sqrt(n_t) * q with q a unit quaternion.  Differences scale as
    w_i - w_j = sqrt(n_t) (q_i - q_j),      n_t = 2^{t/2} (t even),
so a (k-1)-volume in the w-coordinates equals n_t^{(k-1)/2} times the same
volume in the q-coordinates.

Exact integrality statements used (all for DISTINCT points):
  k=3: A := |v1 ^ v2|^2 = sum_{i<j} (v1i v2j - v1j v2i)^2,  v in (1/2)O_K,
        so A in (1/16) O_K, and A != 0 (three distinct points on a sphere are
        never collinear).  Hence |N_{K/Q}(A)| >= 1/256.
  k=4: V3^2 = Gram(v1,v2,v3) in (1/64) O_K, and |N(V3^2)| >= 1/4096 when the
        four points are not concyclic.  (Not used as a counting bound here.)
  k=5: D = det(v1,v2,v3,v4) in (1/16) O_K, |N(D)| >= 1/256 (>= 1/16 with the
        Gram refinement of dsh2).
  k>=6: the 4-volume in R^4 vanishes identically.

Bounds in the second embedding: all |s2 v| <= 2R', so
  |s2 A| <= (2R')^4 = 16 R'^4,   |s2 D| <= (2R')^4 = 16 R'^4.

Hence, unconditionally, for distinct points at level t:
  |s1 A| * 16 R'^4 >= 1/256    i.e.   |s1 A| >= 1/(4096 R'^4),
  |s1 D| * 16 R'^4 >= 1/256    i.e.   |s1 D| >= 1/(4096 R'^4).

This script
 (a) checks both floors on random triples / 5-tuples at t = 8,10,12;
 (b) checks the k=3 box lemma: three points in a box of core extent h and
     transverse extent w must have  w*(h+w) >= c/R'^2, and reports the
     observed minimum of w*(h+w)*R'^2;
 (c) reports the observed ratio  cap_count / bound  for the three members of
     the hierarchy at a few random critical caps.

Output is captured in scratch/round_dsh13_cm_out.txt.
"""

import math
import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hecke_spectral import word_rotations
from det_saturation import quat_from_R


def quats(t):
    Rs = word_rotations(t)[t]
    Q = np.array([quat_from_R(R) for R in Rs])
    return Q


def core_transverse(Q):
    """Core parameter s and transverse radius r of unit quaternions q=(q0,q1,q2,q3)."""
    r = np.sqrt(Q[:, 1] ** 2 + Q[:, 2] ** 2)
    s = np.arctan2(Q[:, 3], Q[:, 0])
    return s, r


def area2(A, B):
    """Squared area of the triangle 0,A,B  (|A^B|^2), rows of A,B in R^4."""
    G = np.stack([(A * A).sum(1), (B * B).sum(1), (A * B).sum(1)], 1)
    d = G[:, 0] * G[:, 1] - G[:, 2] ** 2
    return np.maximum(d, 0.0)


def vol4(V):
    """|det| of 4 vectors (rows) in R^4."""
    return np.abs(np.linalg.det(V))


def main():
    rng = np.random.default_rng(20261003)
    print("k-point Cayley-Menger hierarchy, exact floors and box lemma")
    print("floors: |s1 A|, |s1 D| >= 1/(4096 R'^4)   [k=3 area^2, k=5 4-volume]")
    print()
    for t in (8, 10, 12):
        Q = quats(t)
        N = len(Q)
        R = 2.0 ** (t / 4.0)
        s, r = core_transverse(Q)
        ntr = 20000
        # (a1) k=3 area floor
        i = rng.integers(0, N, ntr)
        j = rng.integers(0, N, ntr)
        k = rng.integers(0, N, ntr)
        good = (i != j) & (j != k) & (i != k)
        i, j, k = i[good], j[good], k[good]
        # w coordinates: v = sqrt(n_t)(q - q0);  area_w = n_t * area_q = 2^t * area_q
        A = 2.0 ** t * area2(Q[j] - Q[i], Q[k] - Q[i])
        # floor check
        ratioA = A * 4096.0 * R ** 4
        # (a2) k=5 determinant floor
        idx = rng.integers(0, N, (ntr, 5))
        ok = np.array([len(set(row)) == 5 for row in idx])
        idx = idx[ok]
        Ds = np.empty(len(idx))
        for m, row in enumerate(idx):
            V = Q[row[1:]] - Q[row[0]]
            Ds[m] = 2.0 ** t * abs(np.linalg.det(V))
        ratioD = Ds * 4096.0 * R ** 4
        # (b) k=3 box lemma:  w*(h+w) >= c/R'^2 with the explicit c = 1/128
        #     h = core extent, w = transverse extent (Euclidean, on S^3 of radius R')
        #     For a triple with core parameters in an arc of length ds and transverse
        #     radii <= rmax, take h = R'*ds (arc length), w = R'*max transverse span.
        ii = rng.integers(0, N, 20000)
        jj = rng.integers(0, N, 20000)
        kk = rng.integers(0, N, 20000)
        g = (ii != jj) & (jj != kk) & (ii != kk)
        ii, jj, kk = ii[g], jj[g], kk[g]
        ds = np.abs(s[ii] - s[jj])
        ds = np.minimum(ds, 2 * math.pi - ds)
        ds = np.maximum(ds, np.abs(s[ii] - s[kk]))
        # transverse span of the triple (max pairwise, plus radial deviation from core)
        tx = np.stack([Q[:, 1], Q[:, 2]], 1) * R
        tw = np.maximum(np.linalg.norm(tx[ii] - tx[jj], axis=1),
                        np.linalg.norm(tx[ii] - tx[kk], axis=1))
        tw = np.maximum(tw, np.linalg.norm(tx[jj] - tx[kk], axis=1))
        h = R * ds
        w = tw
        boxratio = w * (h + w) * R ** 2
        print("t=%2d  N=%6d  R'=%.3f  eps_crit=2^-8t/40=%.4f" % (t, N, R, 2.0 ** (-2.0 * t / 5.0)))
        print("   k=3 area floor: min |s1 A| * 4096 R'^4 = %.3e   (must be >= 1)"
              % ratioA.min())
        print("                   fraction < 1 : %d / %d" % (int((ratioA < 1).sum()), len(ratioA)))
        print("   k=5 4-vol floor: min |s1 D| * 4096 R'^4 = %.3e   (must be >= 1)"
              % ratioD.min())
        print("                   fraction < 1 : %d / %d" % (int((ratioD < 1).sum()), len(ratioD)))
        print("   k=3 box lemma  : min w(h+w) R'^2 = %.3e   (lemma floor = 1/128 = %.3e)"
              % (boxratio.min(), 1.0 / 128.0))
        print("                   fraction < 1/128: %d / %d"
              % (int((boxratio < 1.0 / 128).sum()), len(boxratio)))
        print()


if __name__ == "__main__":
    main()
