#!/usr/bin/env python3
"""
Round dsh16 numerics: the additive (sumset) route to the cap count.

For a finite set X of spinnors w (unit vectors of C^2 = R^4, the sigma_1 images of
numerators, all of the same norm) the exact identity

    M(M-1) = sum_{t != 0} N_2(t),      N_2(t) = #{w in X : t-w in X},
    N_2(t) = #{w in X cap H_t},        H_t = {w : <w,t> = |t|^2/2}

holds (t = w + w').  Hence, with S(X) the sumset and Sigma_max = max_t N_2(t),

    (M-1) <= |S(X)| * Sigma_max / M .

Route: if |S(X)| were (1/eps)^{1+o} and Sigma_max <= (1/eps)^{1-delta}, then
M <= (1/eps)^{1-delta/2+o} < 1/eps, i.e. alpha > 5/2.  The route fails if the
sumset is spread out (sigma_2-blind).  This script measures, on the real orbit:

  A. the critical cap count M, the pair count M(M-1), |S(X)|, max N_2;
  B. the distribution of |t| (is the sumset concentrated near |t| = 2R' ?);
  C. controls: the same for a synthetic spike (a discrete arc of the core, one
     point per eps-cell) and for a genuinely clustered (ball) configuration.

Usage: python3 round16_sumset.py [tmax]
"""
import sys, time, itertools, math
import numpy as np

# ---------------- Clifford group mod phase (24 elements of SU(2)) ----------------
H = np.array([[1, 1], [1, -1]], dtype=complex) / math.sqrt(2)
S = np.diag([1.0 + 0j, 1j])

def _key(U):
    # U mod +-1 ; round to 8 decimals after fixing the sign
    v = np.concatenate([U.real.ravel(), U.imag.ravel()])
    # fix sign: first component with |v|> tol positive
    nz = np.flatnonzero(np.abs(v) > 1e-7)
    if len(nz) and v[nz[0]] < 0:
        v = -v
    return tuple(np.round(v, 8))

def clifford24():
    out = {}
    frontier = [np.eye(2, dtype=complex)]
    # words in H,S of length <= 5 (mod +-)
    for _ in range(5):
        new = []
        for U in frontier:
            for G in (H, S):
                V = U @ G
                k = _key(V)
                if k not in out:
                    out[k] = V
                    new.append(V)
        frontier = new
    return list(out.values())

CL = clifford24()
T = np.diag([1.0 + 0j, np.exp(1j * math.pi / 4)])

def shells(tmax):
    """Gamma_t = Cliff . T . Gamma_{t-1} as SU(2) matrices mod +-, t=0..tmax."""
    out = {0: list(CL)}
    cur = list(CL)
    for t in range(1, tmax + 1):
        prod = np.array([C @ T @ U for C in CL for U in cur]).reshape(-1, 2, 2)
        # dedup mod +-
        v = np.concatenate([prod.real.reshape(len(prod), -1),
                            prod.imag.reshape(len(prod), -1)], axis=1)
        nz = np.argmax(np.abs(v) > 1e-7, axis=1)
        sgn = np.sign(v[np.arange(len(v)), nz])
        sgn[sgn == 0] = 1
        v = v * sgn[:, None]
        _, idx = np.unique(np.round(v, 8), axis=0, return_index=True)
        cur = [prod[i] for i in np.sort(idx)]
        out[t] = cur
    return out

def bloch(U):
    """Bloch vector of the spinor U|0> = first column."""
    a = U[:, 0, 0]
    b = U[:, 1, 0]
    return np.stack([2 * (a.conj() * b).real, 2 * (a.conj() * b).imag,
                     (a.conj() * a - b.conj() * b).real], axis=1)

def spinors(U):
    """spinor U|0> as a unit vector in R^4."""
    a = U[:, 0, 0]; b = U[:, 1, 0]
    return np.stack([a.real, a.imag, b.real, b.imag], axis=1)

def sumset_stats(W, tol=1e-7, cap_pairs=400000):
    """|distinct sums|, max multiplicity, |t| distribution."""
    n = len(W)
    idx = [(i, j) for i in range(n) for j in range(i + 1, n)]
    if len(idx) > cap_pairs:
        rng = np.random.default_rng(1)
        idx = [idx[k] for k in rng.choice(len(idx), cap_pairs, replace=False)]
    idx = np.array(idx, dtype=np.int64)
    t = W[idx[:, 0]] + W[idx[:, 1]]
    mod = np.linalg.norm(t, axis=1)
    keys = np.round(t / tol).astype(np.int64)
    _, counts = np.unique(keys, axis=0, return_counts=True)
    return dict(pairs=len(idx), distinct=len(counts), maxmult=int(counts.max()),
                mean=float(counts.mean()),
                mod_mean=float(mod.mean()), mod_std=float(mod.std()),
                mod_frac_high=float(np.mean(mod > 1.8)),
                mod_frac_low=float(np.mean(mod < 0.5)))

def run(tmax):
    t0 = time.time()
    Sh = shells(tmax)
    print("shell sizes:", {t: len(Sh[t]) for t in range(tmax + 1)}, flush=True)
    for t in (tmax - 2, tmax - 1, tmax):
        if t < 6:
            continue
        U = np.array(Sh[t])
        Z = bloch(U); W = spinors(U)
        eps = 2.0 ** (-2.0 * t / 5.0)
        rng = np.random.default_rng(7)
        # a few random cap centres
        best = None
        for trial in range(6):
            c = rng.normal(size=3); c /= np.linalg.norm(c)
            d2 = np.sum((Z - c) ** 2, axis=1)
            m = d2 <= eps * eps
            M = int(m.sum())
            if M < 4:
                continue
            st = sumset_stats(W[m])
            vol = len(Z) * eps * eps / 4.0
            print(f"t={t} eps={eps:.5f} |X_t|={len(Z)} vol={vol:.1f} M={M} "
                  f"pairs={st['pairs']} |S|={st['distinct']} maxN2={st['maxmult']} "
                  f"mean={st['mean']:.3f} |t|mean={st['mod_mean']:.3f}+-{st['mod_std']:.3f} "
                  f"P(|t|>1.8)={st['mod_frac_high']:.2f} P(|t|<0.5)={st['mod_frac_low']:.2f} "
                  f"[cells=1/eps={1/eps:.0f}]", flush=True)
            if best is None or M > best[0]:
                best = (M, st, Z[m], W[m])
        # controls at the same M, eps
        if best is not None:
            M, st, Zc, Wc = best
            # (i) spike on a discrete core arc: one point per eps-cell, random phases
            L = int(1 / eps)
            ph = rng.uniform(0, 2 * np.pi, size=L)
            arc = np.linspace(0, 2 * np.pi, L, endpoint=False)
            # spinor of a point with core phase ph and Bloch direction on a tiny arc
            Wsp = np.stack([np.cos(ph / 2) * np.cos(arc / 2),
                            np.cos(ph / 2) * np.sin(arc / 2),
                            np.sin(ph / 2) * np.cos(arc / 2),
                            np.sin(ph / 2) * np.sin(arc / 2)], axis=1)
            ssp = sumset_stats(Wsp)
            print(f"   CONTROL spike (|X|={L}): pairs={ssp['pairs']} |S|={ssp['distinct']} "
                  f"maxN2={ssp['maxmult']} |t|mean={ssp['mod_mean']:.3f}+-{ssp['mod_std']:.3f} "
                  f"P(|t|>1.8)={ssp['mod_frac_high']:.2f}", flush=True)
            # (ii) ball cluster: M points uniformly in a ball of radius eps in R^4
            B = rng.normal(size=(M, 4)); B /= np.linalg.norm(B, axis=1, keepdims=True)
            B *= rng.uniform(0, eps, size=(M, 1))
            sb = sumset_stats(B)
            print(f"   CONTROL ball (M={M}): pairs={sb['pairs']} |S|={sb['distinct']} "
                  f"maxN2={sb['maxmult']} |t|mean={sb['mod_mean']:.3f}+-{sb['mod_std']:.3f} "
                  f"P(|t|>1.8)={sb['mod_frac_high']:.2f}", flush=True)
    print("elapsed %.1f s" % (time.time() - t0))

if __name__ == "__main__":
    tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    run(tmax)
