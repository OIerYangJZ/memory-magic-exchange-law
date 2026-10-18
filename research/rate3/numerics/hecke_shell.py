#!/usr/bin/env python3
"""
Round dsh15, numerics: the Hecke-shell (arithmetic-frame) reformulation of the
height-uniform cap count.

State set: Bloch points z_W = W.north of the T-count shell / ball of the Clifford+T
group (enumerated through the SO(3) recursion of hecke_spectral.word_rotations and
deduplicated at 1e-9).  At sde k the state count is N ~ 12*4^k, the critical cap
radius is eps = 2^{-4k/5} (paper dictionary eps = R'^{-8/5}, R' = 2^{t/4}), the
volume is vol = N eps^2/4 and the cell count (determinant bound) is 1/eps.

Tests
  A. covering radius of the frame shell Gamma_{2L} (L = 4k/5) on S^2;
  B. shell statistics of N(G) = #{states in the eps-cap centred at z_G},
     G ranging over a T-count shell: mean vs vol, var/vol, max vs vol and 1/eps,
     E[N^4] vs 3 vol^2 + vol, and the single-shell l^4 bound (sum N^4)^{1/4};
  C. the Lipschitz/epsilon-net inequality max_{all caps} <= max_{shell} + C vol;
  D. the relativisation inequality N(G) <= N_id(T+t(G)) on a small instance.

Usage: python3 hecke_shell.py   (about 3-6 minutes, <= 4 GB)
"""
import sys, os, time, math
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hecke_spectral import word_rotations

NORTH = np.array([0.0, 0.0, 1.0])


def states_by_t(tmax):
    """Distinct Bloch points of each T-count shell t = 0..tmax (dedup 1e-9)."""
    shells = word_rotations(tmax)
    out = []
    for t, S in enumerate(shells):
        P = np.array([R @ NORTH for R in S])
        # dedupe
        key = np.round(P, 9)
        _, idx = np.unique(key, axis=0, return_index=True)
        out.append(P[np.sort(idx)])
    return out


def counts(points, frames, eps):
    """#points within chord distance eps of each frame; chunked."""
    thr = 1.0 - eps * eps / 2.0
    res = np.zeros(len(frames), dtype=np.int64)
    chunk = max(1, int(2e7 // max(1, len(points))))
    for i in range(0, len(frames), chunk):
        F = frames[i:i + chunk]
        M = points @ F.T
        res[i:i + chunk] = (M >= thr).sum(axis=0)
    return res


def covering_radius(points, ntest=4000, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(ntest, 3))
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    best = np.full(ntest, 4.0)
    for i in range(0, len(points), 4000):
        P = points[i:i + 4000]
        C = np.clip(X @ P.T, -1.0, 1.0)
        d = np.arccos(C).min(axis=1)          # geodesic distance on S^2
        best = np.minimum(best, d)
    return best


def main():
    t0 = time.time()
    print("dsh15: Hecke-shell cap-count statistics")
    print("enumerating word shells ...", flush=True)
    S = states_by_t(12)
    for t in range(13):
        print("  t=%2d  shell points = %6d  ball points = %6d"
              % (t, len(S[t]), sum(len(S[s]) for s in range(t + 1))), flush=True)
    print("enumeration %.1f s" % (time.time() - t0), flush=True)

    # ---------------------------------------------------------------- A: covering
    print("\nA. covering radius of the frame shells (geodesic, S^2)")
    print("   h   |Gamma_h|      eps=2^{-2h/5}?  median  90%%    max    sqrt(log M/M)")
    for h in [5, 6, 7, 8, 9, 10]:
        F = S[h]
        d = covering_radius(F)
        rad = math.sqrt(math.log(len(F) + 1) / len(F))
        print("  %2d   %7d      %.4f       %.4f  %.4f  %.4f   %.4f"
              % (h, len(F), math.sqrt(2 - 2 * math.cos(2 * math.pi / len(F))),
                 np.median(d), np.quantile(d, 0.9), d.max(), rad), flush=True)

    # ------------------------------------------------------- B: shell statistics
    print("\nB. frame-shell statistics of N(G), G in a T-count shell")
    for k in [4, 5, 6]:
        t = 2 * k
        P = S[t]
        N = len(P)
        eps = 2.0 ** (-4.0 * k / 5.0)
        L = 4.0 * k / 5.0
        vol = N * eps * eps / 4.0
        cells = 1.0 / eps
        # frames: shell at height h = 2L (nearest integer), subsampled for k=6
        h = int(round(2 * L))
        h = min(h, 12)
        F = S[h]
        if k >= 6 and len(F) > 2500:
            rng = np.random.default_rng(1)
            F = F[rng.choice(len(F), 2500, replace=False)]
        n = counts(P, F, eps)
        m = len(F)
        mean = n.mean()
        var = n.var()
        maxn = int(n.max())
        m4 = (n.astype(float) ** 4).mean()
        l4 = (m * m4) ** 0.25
        print("\n  k=%d T=%d: states N=%d, eps=%.5f (L=%.2f), vol=N eps^2/4=%.2f,"
              % (k, t, N, eps, L, vol))
        print("     cells=1/eps=%.2f, vol^2=%.2f, determinant bound (cells)" % (cells, vol * vol))
        print("     frames h=%d, m=%d:  mean=%.2f (vol=%.2f)  var/mean=%.3f"
              % (h, m, mean, vol, var / max(mean, 1e-9)))
        print("     max=%d   (vol=%.1f, cells=%.1f)   E[N^4]^(1/4)=%.2f   Poisson 3vol^2+vol=%.1f"
              % (maxn, vol, cells, m4 ** 0.25, 3 * vol * vol + vol))
        print("     single-shell l^4 bound (sum N^4)^(1/4)=%.2f   vs 2^L=%.2f, vs cells=%.2f"
              % (l4, 2.0 ** L, cells), flush=True)

    # ------------------------------------------------- C: net/Lipschitz check
    print("\nC. epsilon-net + Lipschitz check: max over random caps vs shell max")
    for k in [4, 5]:
        t = 2 * k
        P = S[t]
        eps = 2.0 ** (-4.0 * k / 5.0)
        L = 4.0 * k / 5.0
        h = int(round(2 * L))
        F = S[h]
        base = counts(P, F, eps)
        rng = np.random.default_rng(7)
        X = rng.normal(size=(300, 3))
        X /= np.linalg.norm(X, axis=1, keepdims=True)
        nmax = int(counts(P, X, eps).max())
        vol = len(P) * eps * eps / 4.0
        print("  k=%d: shell max=%d, random-cap max=%d, vol=%.1f, "
              "shell_max+vol=%.1f (Lipschitz allowance)"
              % (k, int(base.max()), nmax, vol, base.max() + vol), flush=True)

    # ------------------------------------------------- D: relativisation check
    print("\nD. relativisation N(G) <= N_id(T+t(G)) on small instances")
    for (T, h, kk) in [(4, 4, 2), (6, 4, 3), (6, 6, 3)]:
        P = S[T]
        G = S[h]
        eps = 2.0 ** (-4.0 * kk / 5.0)
        nG = counts(P, G, eps)
        ball = np.vstack([S[s] for s in range(T + h + 1)])
        nid = int(counts(ball, NORTH[None, :], eps)[0])
        print("  T=%d h=%d eps=%.4f: max_G N(G)=%d, N_id(T+h=%d)=%d  ok=%s"
              % (T, h, eps, int(nG.max()), T + h, nid, int(nG.max()) <= nid), flush=True)

    print("\ntotal %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
