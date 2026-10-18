#!/usr/bin/env python3
"""
Round dsh13, supplementary table: the four members of the Cayley-Menger hierarchy
against actual cap counts at the critical scale, plus the exponent table.

For level t, R' = 2^{t/4}, critical eps = R'^{-8/5} = 2^{-2t/5}.  The tube of radius
eps has 1/eps = R'^{8/5} critical cubes along the core and volume vol = R'^4 eps^2 =
R'^{4-2a0} points (a0 = 8/5).  The hierarchy gives (derivation in the report):

    k = 3   N_cap <= C R'^{4-a0}          (squared-area integrality)
    k = 4   N_cap <= C R'^{6-2a0}         (squared 3-volume integrality, circle)
    k = 5   N_cap <= C R'^{(8-2a0)/3}     (Lemma E1 hyperplane)
    trivial N_cap <= N = R'^4

This script prints the exponent table and, for t = 6,8, the actual counts in a few
random critical caps against these four bounds (log_2, base 2, exponents in R').
"""

import math
import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hecke_spectral import word_rotations
from det_saturation import quat_from_R


def main():
    rng = np.random.default_rng(1313)
    print("exponent in R' of each hierarchy bound, as a function of a0 (alpha = 4/a0)")
    print(" a0     alpha     vol      k=3      k=4      k=5     target(a0)")
    for a0 in (1.40, 1.50, 1.55, 1.60, 1.65, 1.70, 1.80):
        print(" %.2f   %5.3f   %6.3f   %6.3f   %6.3f   %6.3f   %6.3f"
              % (a0, 4.0 / a0, 4 - 2 * a0, 4 - a0, 6 - 2 * a0, (8 - 2 * a0) / 3, a0))
    print()
    for t in (6, 8):
        Q = np.array([quat_from_R(R) for R in word_rotations(t)[t]])
        N = len(Q)
        R = 2.0 ** (t / 4.0)
        eps = 2.0 ** (-2.0 * t / 5.0)
        X = np.array([R_of_q(q)[:, 2] for q in Q])
        print("t=%d  N=%d  R'=%.3f  eps=%.4f  vol=N eps^2/4=%.2f  1/eps=%.2f"
              % (t, N, R, eps, N * eps * eps / 4.0, 1.0 / eps))
        print("   cap centre        count   trivial N   k=3    k=4    k=5")
        for name, c in [("zhat", np.array([0., 0., 1.]))] + \
                       [("rand%d" % i, (lambda v: v / np.linalg.norm(v))(rng.normal(size=3)))
                        for i in range(4)]:
            cnt = int((X @ c >= 1 - eps ** 2 / 2).sum())
            print("   %-10s      %5d   %7d   %7.1f %7.1f %7.1f"
                  % (name, cnt, N, R ** (4 - 8.0 / 5), R ** (6 - 16.0 / 5),
                     R ** ((8 - 16.0 / 5) / 3)))
        print()


def R_of_q(q):
    q0, q1, q2, q3 = q
    return np.array([
        [1 - 2 * (q2 * q2 + q3 * q3), 2 * (q1 * q2 - q0 * q3), 2 * (q1 * q3 + q0 * q2)],
        [2 * (q1 * q2 + q0 * q3), 1 - 2 * (q1 * q1 + q3 * q3), 2 * (q2 * q3 - q0 * q1)],
        [2 * (q1 * q3 - q0 * q2), 2 * (q2 * q3 + q0 * q1), 1 - 2 * (q1 * q1 + q2 * q2)],
    ])


if __name__ == "__main__":
    main()
