#!/usr/bin/env python3
"""
Round dsh2: is the five-point determinant at the 5/2 critical scale saturated?

For five numerators w_0,...,w_4 of Clifford+T words of T-count t, put
    D = det(w_1-w_0, ..., w_4-w_0)  in the sigma_1 embedding,
    D_s2 = the same determinant in the sigma_2 embedding.
Lemma E1 of main.tex uses  D in (1/16) Z[sqrt2]  and hence |N(D)| >= 2^-8.
The Gram determinant of the four differences is D^2 and lies in (1/16) O_K,
hence |N(D)| >= 1/16  (Proposition 1 of the round-dsh2 report).

At the critical scale eps = 2^{-2t/5}, R' = 2^{t/4}:
  * a box of core length eps*R' and transverse size eps*R' has
        |D_s1| <= eps^5 R'^4 = R'^{-4} = 2^{-t},
        |D_s2| <= R'^4 = 2^t,
    so the two-embedding product is <= 1, while the Gram threshold is 1/16;
  * a cap-sized box (core span ~ R') has |D_s1| <= eps^2 R'^4 = 2^{t/5} = vol,
    far above the threshold.

This script checks the two regimes on actual words:
  (A) same fibre eps-arc: 5 words with core parameter in an interval of length eps;
  (B) whole critical cap around a generic centre.

Quaternion lift: the rotation R(W) is lifted to +-q, |q|=1, by the standard
branch formula; w = sqrt(n_t) q with n_t = 2^{t/2} (t even).  The determinant
in the w coordinates is D = n_t^2 det(q_i-q_0) = 2^t det(q_i-q_0).
"""

import sys, os, math
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hecke_spectral import word_rotations


def quat_from_R(R):
    """One of the two unit quaternions mapping to R in SO(3)."""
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
    q = np.array([q0, q1, q2, q3])
    q /= np.linalg.norm(q)
    if q[0] < 0:
        q = -q
    return q


def R_of_q(q):
    q0, q1, q2, q3 = q
    return np.array([
        [1 - 2 * (q2 * q2 + q3 * q3), 2 * (q1 * q2 - q0 * q3), 2 * (q1 * q3 + q0 * q2)],
        [2 * (q1 * q2 + q0 * q3), 1 - 2 * (q1 * q1 + q3 * q3), 2 * (q2 * q3 - q0 * q1)],
        [2 * (q1 * q3 - q0 * q2), 2 * (q2 * q3 + q0 * q1), 1 - 2 * (q1 * q1 + q2 * q2)],
    ])


def detq(Q, sel):
    A = Q[list(sel)[1:]] - Q[list(sel)[0]]
    return abs(np.linalg.det(A))


def main(tlist=(10, 12), ncentre=3, ntrials=200, seed=7):
    rng = np.random.default_rng(seed)
    print("t   N       eps      vol    1/eps   regime        cap  d_q median   d_q max"
          "    D_w median   D_w max    thr=2^-t/16   vol=2^(t/5)")
    for t in tlist:
        Rs = word_rotations(t)[t]
        N = len(Rs)
        eps = 2.0 ** (-2.0 * t / 5.0)
        Q = np.array([quat_from_R(R) for R in Rs])
        X = np.array([R[:, 2] for R in Rs])       # state = R zhat
        # (A) cap at zhat, same core eps-arc
        r = np.sqrt(Q[:, 1] ** 2 + Q[:, 2] ** 2)
        s = np.arctan2(Q[:, 3], Q[:, 0])
        cap = np.nonzero(r <= eps / 2 * 1.0001)[0]
        bins = np.floor((s[cap] + math.pi) / eps).astype(int)
        dd = defaultdict(list)
        for i, b in zip(cap, bins):
            dd[b].append(i)
        best = max(dd.values(), key=len)
        if len(best) >= 5:
            vs = [detq(Q, rng.choice(best, 5, replace=False)) for _ in range(ntrials)]
        else:
            vs = [0.0]
        print("%2d %7d  %.5f  %7.1f  %6.1f  same-arc      %4d  %.3e  %.3e  %.3e  %.3e  %.3e  %.3e"
              % (t, N, eps, N * eps ** 2, 1 / eps, len(best), np.median(vs), max(vs),
                 np.median(vs) * 2 ** t, max(vs) * 2 ** t, 2 ** (-t) / 16, 2 ** (t / 5)))
        # (B) generic caps
        for _ in range(ncentre):
            x = rng.normal(size=3)
            x /= np.linalg.norm(x)
            idx = np.nonzero(X @ x >= 1 - eps ** 2 / 2 * 1.0001)[0]
            if len(idx) < 5:
                print("    generic cap too small: %d" % len(idx))
                continue
            vs = [detq(Q, rng.choice(idx, 5, replace=False)) for _ in range(ntrials)]
            print("   generic        %4d  %.3e  %.3e  %.3e  %.3e  %.3e  %.3e"
                  % (len(idx), np.median(vs), max(vs), np.median(vs) * 2 ** t,
                     max(vs) * 2 ** t, 2 ** (-t) / 16, 2 ** (t / 5)))


if __name__ == "__main__":
    main()
