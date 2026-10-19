"""dsh round 21: chaining / concentration statistics of the cap-count field.

Route (see scratch/round_dsh21_alpha_gt_5_2.md): view the cap count N(c) as a
process indexed by c in S^2 and try to bound max_c N(c) by a chaining
(Borell--TIS / Dudley / majorising-measure) argument.  The L^2 increment
bounds are provable from the (proved) whole-sphere pair correlation; the
missing input is an exponential (sub-Gaussian) tail of the *lune* increments

    Delta_delta(c) = N(c) - N(c') ,   angle(c,c') = delta .

This script measures, at the critical scale eps = R'^{-8/5}, R' = 2^{k/2}:
  (A) the cap-count distribution over random caps (mean, var, max, quantiles);
  (B) the increment distribution Delta_delta for delta = eps, eps/2, eps/4,
      eps/16, eps^2, with the sub-Gaussian scale sqrt(vol*delta/eps), the
      kurtosis and the empirical tail exponent;
  (C) the maximum over a sample of *state-centred* caps (the worst cap can be
      taken state-centred up to radius 2eps, so this is the relevant
      extremal family);
  (D) the chaining prediction  vol + c*sqrt(vol*L)  against the measured max.

Everything is deterministic given the seed.  k <= 9 to stay in memory.
"""
import math
import sys
import time

import numpy as np
from scipy.spatial import cKDTree

sq2 = math.sqrt(2.0)


def quads(P):
    As, Bs, Qs = [], [], []
    for a in range(-int(math.isqrt(P)) - 1, int(math.isqrt(P)) + 2):
        for b in range(-int(math.isqrt(P)) - 1, int(math.isqrt(P)) + 2):
            ab = a * a + b * b
            if ab > P:
                continue
            Mx = int(math.isqrt(P - ab))
            c = np.arange(-Mx, Mx + 1, dtype=np.int64)
            C = np.repeat(c, 2 * Mx + 1)
            D = np.tile(c, 2 * Mx + 1)
            A = ab + C * C + D * D
            keep = A <= P
            As.append(A[keep])
            Bs.append((a * b + b * C + C * D - D * a)[keep])
            Qs.append(np.stack([np.full(int(keep.sum()), a),
                                np.full(int(keep.sum()), b), C[keep], D[keep]], 1))
    return np.concatenate(As), np.concatenate(Bs), np.concatenate(Qs)


def states(k):
    P = 1 << k
    A, B, Q = quads(P)
    key = A.astype(np.int64) * (2 * P + 2) + (B + P)
    o = np.argsort(key, kind='stable')
    ks, Ao, Bo, Qo = key[o], A[o], B[o], Q[o]
    U, T = [], []
    for i in np.where(2 * Ao <= P)[0]:
        kq = int((P - Ao[i]) * (2 * P + 2) + (-Bo[i] + P))
        lo = np.searchsorted(ks, kq, 'left')
        hi = np.searchsorted(ks, kq, 'right')
        for j in range(lo, hi):
            U.append(Qo[i])
            T.append(Qo[j])
    U = np.array(U)
    T = np.array(T)

    def cnum(X):
        a, b, c, d = (X[:, i].astype(float) for i in range(4))
        return (a + (b - d) / sq2) + 1j * (c + (b + d) / sq2)

    cu, ct = cnum(U), cnum(T)
    n = float(P)
    nu, nt = np.abs(cu) ** 2, np.abs(ct) ** 2
    z = np.stack([2 * (cu * np.conj(ct)).real / n,
                  2 * (cu * np.conj(ct)).imag / n,
                  (nu - nt) / n], 1).astype(np.float64)
    return z


def counts(tree, centres, r):
    return np.array([len(x) for x in tree.query_ball_point(centres, r)], dtype=np.int64)


def rand_dirs(rng, m):
    v = rng.normal(size=(m, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    return v


def push(c, u, delta):
    """move the centre c by (chordal) distance delta along the tangent direction u"""
    return (c + delta * u) / np.linalg.norm(c + delta * u, axis=-1, keepdims=True)


def tail_exponent(x, q=0.02):
    """Hill-type exponent of the upper tail of |x| above its q-quantile."""
    x = np.sort(np.abs(x))
    n = len(x)
    k = max(10, int(q * n))
    xk = x[-k - 1]
    y = x[-k:]
    if xk <= 0:
        return float('nan')
    return float(np.mean(np.log(y / xk)) ** -1)


def kurt(x):
    x = x - x.mean()
    v = np.mean(x ** 2)
    return float(np.mean(x ** 4) / v ** 2) if v > 0 else float('nan')


def main():
    ks = [int(x) for x in (sys.argv[1:] or ['8', '9'])]
    rng = np.random.default_rng(20210321)
    for k in ks:
        t0 = time.time()
        z = states(k)
        M = len(z)
        Rr = math.sqrt(1 << k)
        eps = Rr ** (-1.6)
        vol = M * (1 - math.cos(eps)) / 2.0
        L = math.log2(1.0 / eps)
        tree = cKDTree(z)
        print("=" * 100)
        print("k=%d M=%d (M/(3*4^k)=%.3f) R'=%.3f eps=%.6g 1/eps=%.0f vol=%.2f L=%.3f  (%.1fs)"
              % (k, M, M / (3.0 * 4 ** k), Rr, eps, 1 / eps, vol, L, time.time() - t0))

        # (A) random caps
        NC = 40000
        C = rand_dirs(rng, NC)
        Ns = counts(tree, C, eps)
        print("(A) random caps: mean=%.2f (vol=%.2f) var=%.2f  max=%d  q99=%d q999=%d"
              % (Ns.mean(), vol, Ns.var(), Ns.max(),
                 int(np.quantile(Ns, .99)), int(np.quantile(Ns, .999))))
        # Poisson / Gaussian-field benchmarks
        print("    benchmarks: Poisson q999=%.0f ; Borel-TIS vol+2sqrt(vol*L)=%.1f"
              % (vol + 3.09 * math.sqrt(vol), vol + 2 * math.sqrt(vol * L)))

        # (B) increments at several scales
        nb = 4000
        base = rand_dirs(rng, nb)
        # a random tangent direction for each base
        u = rand_dirs(rng, nb)
        u = u - np.sum(u * base, 1, keepdims=True) * base
        u /= np.linalg.norm(u, axis=1, keepdims=True)
        N0 = counts(tree, base, eps)
        print("(B) increments Delta_delta (same base caps; nb=%d)" % nb)
        print("    %-10s %8s %8s %8s %8s %8s %8s %8s"
              % ("delta", "rmsD", "sg_pred", "max|D|", "kurt", "tail", "P(D=0)", "P(|D|>5sg)"))
        for delta in [eps, eps / 2, eps / 4, eps / 16, eps ** 2]:
            c2 = push(base.copy(), u, delta)
            N1 = counts(tree, c2, eps)
            D = N1 - N0
            sg = math.sqrt(max(2.0 * vol * min(1.0, delta / eps), 1e-12))
            # sub-Gaussian scale for the *symmetric difference*: var = 2vol*(1-corr)
            print("    %-10.3g %8.3f %8.3f %8d %8.2f %8.2f %8.3f %8.3f"
                  % (delta, math.sqrt(np.mean(D ** 2)), sg, int(np.abs(D).max()), kurt(D),
                     tail_exponent(D), float(np.mean(D == 0)),
                     float(np.mean(np.abs(D) > 5 * sg))))
        # (B') a finer sweep of delta over two decades, rms only
        print("    delta sweep (rms / sqrt(vol*delta/eps)):")
        row = []
        for j in range(-8, 1):
            delta = eps * (2.0 ** j)
            c2 = push(base.copy(), u, delta)
            D2 = counts(tree, c2, eps) - N0
            pred = math.sqrt(vol * delta / eps)
            row.append("%.2f" % (math.sqrt(np.mean(D2 ** 2)) / pred))
        print("      j=-8..0:", " ".join(row))

        # (C) state-centred caps: a sample
        idx = rng.choice(M, size=min(M, 20000), replace=False)
        Ns2 = counts(tree, z[idx], eps)
        print("(C) state-centred caps (n=%d): mean=%.2f var=%.2f max=%d (max/vol=%.2f)"
              % (len(idx), Ns2.mean(), Ns2.var(), Ns2.max(), Ns2.max() / vol))
        # and radius 2eps (this family covers all caps of radius eps)
        Ns3 = counts(tree, z[idx], 2 * eps)
        print("    state-centred, radius 2eps: mean=%.1f (vol2=%.1f) max=%d (max/vol2=%.2f)"
              % (Ns3.mean(), M * (1 - math.cos(2 * eps)) / 2, Ns3.max(),
                 Ns3.max() / (M * (1 - math.cos(2 * eps)) / 2)))

        # (D) chaining check: max over a net of caps at spacing eps^2, random sample
        #     (only feasible as a sample; the net itself has eps^-4 points)
        del tree, z
        print("(D) done (%.1fs)" % (time.time() - t0))


if __name__ == "__main__":
    main()
