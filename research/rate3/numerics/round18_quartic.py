"""dsh round 18: quartic (4-fold) route to the centred fourth moment.

Two experiments on the state set X_t (Bloch points) of the Clifford+T orbit:
  (A) cap-count moments at the critical scale eta = R'^{-8/5}, R'=2^{k/2},
      over random cap centres: mean, variance, third and fourth centred
      moments, Wick ratio m4/(3 var^2), max.
  (B) zonal spherical-harmonic partial sums of the cap count vs the exact
      count, to see at which degree the fluctuation lives.

Conventions: N = |X_t|, cap fraction (1-cos eta)/2, vol = N (1-cos eta)/2.
In the sde notation t ~ 2k, R' = 2^{k/2}, eta = R'^{-a0} with a0 = 8/5
(the alpha = 5/2 critical scale).  The constant in N = 32 n^2 + ... shifts
the *effective* critical a0 at small k; this is reported.
"""
import numpy as np, math, time, sys

sq2 = math.sqrt(2.0)


def quads(P):
    As, Bs, Qs = [], [], []
    R = int(math.isqrt(P)) + 1
    for a in range(-R, R + 1):
        for b in range(-R, R + 1):
            ab = a * a + b * b
            if ab > P:
                continue
            M = int(math.isqrt(P - ab))
            cc = np.arange(-M, M + 1, dtype=np.int64)
            C = np.repeat(cc, (2 * M + 1)).astype(np.int64)
            D = np.tile(cc, (2 * M + 1)).astype(np.int64)
            A = ab + C * C + D * D
            B = a * b + b * C + C * D - D * a
            keep = A <= P
            As.append(A[keep]); Bs.append(B[keep])
            Qs.append(np.stack([np.full(int(keep.sum()), a),
                                np.full(int(keep.sum()), b), C[keep], D[keep]], 1))
    return np.concatenate(As), np.concatenate(Bs), np.concatenate(Qs)


def states(k):
    """Bloch vectors of all states (u,t), |u|^2+|t|^2=2^k, both embeddings."""
    P = 1 << k
    A, B, Q = quads(P)
    key = A.astype(np.int64) * (2 * P + 2) + (B + P)
    o = np.argsort(key, kind='stable')
    ks, Ao, Bo, Qo = key[o], A[o], B[o], Q[o]
    U, T = [], []
    for i in np.where(2 * Ao <= P)[0]:
        kq = int((P - Ao[i]) * (2 * P + 2) + (-Bo[i] + P))
        lo = np.searchsorted(ks, kq, 'left'); hi = np.searchsorted(ks, kq, 'right')
        for j in range(lo, hi):
            U.append(Qo[i]); T.append(Qo[j])
    U = np.array(U); T = np.array(T)

    def cnum(X):
        a, b, c, d = (X[:, i].astype(float) for i in range(4))
        return (a + (b - d) / sq2) + 1j * (c + (b + d) / sq2)

    cu, ct = cnum(U), cnum(T)
    n = float(P)
    nu, nt = np.abs(cu) ** 2, np.abs(ct) ** 2
    return np.stack([2 * (cu * np.conj(ct)).real / n,
                     2 * (cu * np.conj(ct)).imag / n,
                     (nu - nt) / n], 1)


def legendre_all(x, J):
    P = [np.ones_like(x), x]
    for j in range(1, J):
        P.append(((2 * j + 1) * x * P[-1] - j * P[-2]) / (j + 1))
    return P


def run(k, ncaps=300, a0=1.6, seed=0):
    t0 = time.time()
    z = states(k); M = len(z)
    Rr = math.sqrt(1 << k); eta = Rr ** (-a0)
    vol = M * (1.0 - math.cos(eta)) / 2.0
    rng = np.random.default_rng(seed)
    Ns = []
    for _ in range(ncaps):
        v = rng.normal(size=3); v /= np.linalg.norm(v)
        Ns.append(int(np.sum(np.sum((z - v) ** 2, axis=1) <= eta * eta)))
    Ns = np.asarray(Ns, float)
    m1 = Ns.mean(); m2 = ((Ns - m1) ** 2).mean()
    m3 = ((Ns - m1) ** 3).mean(); m4 = ((Ns - m1) ** 4).mean()
    # effective critical a0: where vol = 1/eta (constant in M included)
    print("k=%d M=%d  eta=%.5g  1/eta=%.2f  vol=%.2f  #caps=%d  (%.1fs)"
          % (k, M, eta, 1 / eta, vol, ncaps, time.time() - t0))
    print("   mean=%.2f  var=%.2f (vol=%.2f, ratio %.2f)  m3=%.1f  m4=%.1f"
          % (m1, m2, vol, m2 / vol, m3, m4))
    print("   Wick ratio m4/(3 var^2)=%.3f   m4/vol^2=%.2f   max=%d  max/(1/eta)=%.2f"
          % (m4 / (3 * m2 * m2), m4 / (vol * vol), Ns.max(), Ns.max() * eta))
    return z, eta, vol


def partials(k, a0=1.6, ncap=3, Jmax=300, seed=3):
    z = states(k); M = len(z)
    Rr = math.sqrt(1 << k); eta = Rr ** (-a0)
    vol = M * (1.0 - math.cos(eta)) / 2.0
    x0 = math.cos(eta)
    def P(nn, x):
        if nn == 0: return 1.0
        if nn == 1: return x
        pm1, pm0 = 1.0, x
        for m in range(1, nn):
            pm1, pm0 = pm0, ((2 * m + 1) * x * pm0 - m * pm1) / (m + 1)
        return pm0
    co = np.array([2 * math.pi * (1 - x0) if j == 0 else
                   2 * math.pi * (P(j - 1, x0) - P(j + 1, x0)) / (2 * j + 1)
                   for j in range(Jmax + 1)])
    rng = np.random.default_rng(seed)
    print("   zonal partial sums 1_C = sum_j (2j+1)a_j/(4pi) P_j, vol=%.2f, 1/eta=%.1f"
          % (vol, 1 / eta))
    for trial in range(ncap):
        v = rng.normal(size=3); v /= np.linalg.norm(v)
        x = z @ v
        exact = int(np.sum(x >= x0))
        Pl = legendre_all(x, Jmax)
        out = []
        for J in [5, 10, 20, 40, 80, 160, 300]:
            s = sum((2 * j + 1) / (4 * math.pi) * co[j] * Pl[j].sum()
                    for j in range(0, J + 1))
            out.append("J=%d:%.1f" % (J, s))
        print("   cap %d: exact=%d  %s" % (trial, exact, "  ".join(out)))


if __name__ == "__main__":
    for k in [6, 7, 8]:
        run(k, ncaps=300)
    partials(8)
