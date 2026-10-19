"""dsh round 20: 2-adic (p-adic) determinant method at the ramified prime 2.

Measures, for the state set at level k:
  (A) the number of distinct residue classes of the spinor (u,t) mod 2^s,
      globally and inside critical caps, versus the local-density prediction 2^{6s};
  (B) the occupancy distribution (mean, max) and the first-layer threshold
      occupancy  E_s = (points in cap)/(#classes in cap).
Theory: the p-adic first layer needs >=5 points in one class at the box size
where the 5-point determinant is forced to vanish.  Gain 2^{8s/5} in box size,
cost 2^{6s} classes => occupancy exponent 16/5-6 = -14/5, so the method is
vacuous for every s>=1 unless the orbit is 2-adically concentrated.
"""
import math, time, sys
import numpy as np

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


def states_full(k):
    """Return U,T (integer quad coordinates in Z[zeta_8], each M x 4)
    and Bloch vectors z (M x 3)."""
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
    z = np.stack([2 * (cu * np.conj(ct)).real / n,
                  2 * (cu * np.conj(ct)).imag / n,
                  (nu - nt) / n], 1)
    return U, T, z


def packed(U, T, s):
    """Pack the 8 coordinates mod 2^s into a uint64 (works for s<=8)."""
    m = (1 << s) - 1
    key = np.zeros(len(U), dtype=np.uint64)
    for arr in (U, T):
        for j in range(4):
            key = (key << np.uint64(s)) | (arr[:, j].astype(np.uint64) & np.uint64(m))
    return key


def classes_for(idx, U, T, s):
    if len(idx) == 0:
        return 0, 0
    if s <= 8:
        key = packed(U[idx], T[idx], s)
    else:
        # two-level hash for s>8: use Python ints
        m = (1 << s) - 1
        key = None
        for arr in (U[idx], T[idx]):
            for j in range(4):
                v = (arr[:, j].astype(object) & m)
                key = v if key is None else (key * (1 << s) + v)
        return len(set(key.tolist())), 0
    _, cnt = np.unique(key, return_counts=True)
    return len(cnt), int(cnt.max())


def main(ks):
    for k in ks:
        t0 = time.time()
        U, T, z = states_full(k)
        M = len(z)
        Rr = math.sqrt(1 << k)
        eps = Rr ** (-1.6)          # critical a0 = 8/5
        vol = M * (1.0 - math.cos(eps)) / 2.0
        print("k=%d  M=%d  eps=%.6g  1/eps=%.1f  vol=%.2f  (%.1fs)"
              % (k, M, eps, 1 / eps, vol, time.time() - t0))
        # (A) global number of classes
        for s in range(1, min(k, 8) + 1):
            ncl, mx = classes_for(np.arange(M), U, T, s)
            print("   global s=%2d: classes=%d  log2=%.2f  (6s=%d)  maxocc=%d"
                  % (s, ncl, math.log2(ncl) if ncl else 0, 6 * s, mx))
        # (B) caps
        rng = np.random.default_rng(7)
        rows = []
        for trial in range(30):
            v = rng.normal(size=3); v /= np.linalg.norm(v)
            idx = np.where(np.sum((z - v) ** 2, axis=1) <= eps * eps)[0]
            if len(idx) < 5:
                continue
            rec = [len(idx)]
            for s in (1, 2, 4, 6, 8):
                if s <= k:
                    ncl, mx = classes_for(idx, U, T, s)
                    rec.append((ncl, mx))
                else:
                    rec.append((0, 0))
            rows.append(rec)
        if rows:
            A = np.array([[r[0]] + [x for pair in r[1:] for x in pair] for r in rows])
            print("   caps=%d  mean points=%.1f" % (len(rows), A[:, 0].mean()))
            for j, s in enumerate((1, 2, 4, 6, 8)):
                if s <= k:
                    print("     s=%d: classes mean=%.1f max=%.0f | max-class-occ mean=%.2f max=%.0f | mean occ=%.2f"
                          % (s, A[:, 1 + 2 * j].mean(), A[:, 1 + 2 * j].max(),
                             A[:, 2 + 2 * j].mean(), A[:, 2 + 2 * j].max(),
                             A[:, 0].mean() / max(1, A[:, 1 + 2 * j].mean())))
        del U, T, z


if __name__ == "__main__":
    ks = [int(x) for x in (sys.argv[1:] or ['8', '9', '10'])]
    main(ks)
