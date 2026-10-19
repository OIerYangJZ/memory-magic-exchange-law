"""dsh round 19: Wick / hypercontractive route to the centred fourth moment.

Route (see scratch/round_dsh19_alpha_gt_5_2.md):
  (V) single-band Poisson variance  D(W) = sum_cell (N_c - vol)^2 ~ vol^3
  (G) Wick (Gaussian fourth moment)  sum_cell (N_c - vol)^4 <= C D(W)^2 / #cells
  (V)+(G)  =>  max_cell |N_c - vol| <= (C vol^2)^(1/2) = C' vol  << vol^2,
  i.e. alpha = 3.  Conversely the vol^2 spike (one point per delta-cell)
  saturates the provable Parseval bound D <= vol^4 but has Wick ratio = #cells.

This script measures, at the critical scale eps = R'^{-8/5}:
  (A) random caps: mean, var, centred m4, Wick ratio (extends round 18 to k=9,10);
  (B) band-wise (a z-band of width eps cut into square azimuth cells):
      |W|, #cells, vol_cell, D, m4, Wick ratio, max/vol_cell;
  (C) the exact Fourier identity D(W) = sum_l c_l |S_l|^2 (l != 0) and the
      l-space Wick ratio (#l * sum|S_l|^4 / (sum|S_l|^2)^2).
"""
import math
import time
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


def states(k):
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


def cap_moments(z, eps, ncaps=600, seed=1):
    M = len(z)
    vol = M * (1.0 - math.cos(eps)) / 2.0
    rng = np.random.default_rng(seed)
    Ns = np.empty(ncaps)
    for i in range(ncaps):
        v = rng.normal(size=3); v /= np.linalg.norm(v)
        Ns[i] = np.sum(np.sum((z - v) ** 2, axis=1) <= eps * eps)
    m1 = Ns.mean(); X = Ns - m1
    D = (X ** 2).mean(); m4 = (X ** 4).mean()
    return dict(vol=vol, ncap=ncaps, mean=m1, var=D, m4=m4,
                wick=m4 / (3 * D * D), max=Ns.max(), cells=1.0 / eps ** 2)


def band_stats(z, a, eps, ell_max=None):
    sel = (z[:, 2] >= a) & (z[:, 2] <= a + eps)
    zb = z[sel]
    W = len(zb)
    phi = math.acos(min(1.0, max(-1.0, a + eps / 2)))
    sp = max(math.sin(phi), 1e-9)
    delta = eps / sp                      # azimuth cell width (square cells)
    nb = max(1, int(round(2 * math.pi / delta)))
    delta = 2 * math.pi / nb
    th = np.arctan2(zb[:, 1], zb[:, 0])
    b = np.floor((th + math.pi) / delta).astype(np.int64) % nb
    cnt = np.bincount(b, minlength=nb).astype(float)
    vol = W * delta / (2 * math.pi)
    X = cnt - vol
    D = float((X * X).sum()); m4 = float((X ** 4).sum())
    out = dict(a=a, W=W, nb=nb, vol=vol, D=D, m4=m4,
               wick=nb * m4 / D ** 2 if D > 0 else float('nan'),
               max=cnt.max(), max_over_vol=cnt.max() / vol)
    # (C) l-space form of D.  Centring removes l = 0, so with S_l = sum_c X_c e^{-2 pi i l c/nb}
    # Parseval on the cyclic group gives  sum_l |S_l|^2 = nb * D  exactly.
    # lamb = nb * sum_l |S_l|^4 / (sum_l |S_l|^2)^2 is the l-space concentration
    # (= 1 for a "flat" l-spectrum, = nb if one frequency dominates).
    S = np.fft.fft(X)
    S2 = float((np.abs(S) ** 2).sum())
    S4 = float((np.abs(S) ** 4).sum())
    out.update(parseval_err=abs(S2 - nb * D) / (nb * D),
               ell_wick=nb * S4 / S2 ** 2 if S2 > 0 else float('nan'),
               occupied=int((cnt > 0).sum()))
    return out


if __name__ == "__main__":
    ks = [int(x) for x in (__import__('sys').argv[1:] or ['8', '9', '10'])]
    for k in ks:
        t0 = time.time()
        z = states(k)
        M = len(z)
        Rr = math.sqrt(1 << k)
        eps = Rr ** (-1.6)              # a0 = 8/5
        print("k=%d  M=%d  eps=%.6g  1/eps=%.1f  vol_geo=%.2f  (%.1fs)"
              % (k, M, eps, 1 / eps, M * (1 - math.cos(eps)) / 2, time.time() - t0))
        A = cap_moments(z, eps, ncaps=600)
        print("  A caps: mean=%.1f var=%.1f (vol=%.1f)  m4=%.1f  Wick=%.3f  max=%d  (max/1e-1=%.2f)"
              % (A['mean'], A['var'], A['vol'], A['m4'], A['wick'], A['max'], A['max'] * eps))
        print("     m4/(vol^2)=%.2f   m4/(3 var^2)=%.3f" % (A['m4'] / A['vol'] ** 2, A['wick']))
        for a in (0.2, 0.5, 0.8):
            B = band_stats(z, a, eps)
            print("  B band a=%.1f: |W|=%.0f  #cells=%d  vol=%.1f  D=%.1f (D/vol=%.2f)  "
                  "Wick=%.2f  max/vol=%.2f  ell_wick=%.2f  parseval=%.1e  occ=%d"
                  % (a, B['W'], B['nb'], B['vol'], B['D'], B['D'] / B['vol'],
                     B['wick'], B['max_over_vol'], B['ell_wick'], B['parseval_err'], B['occupied']))
        print("     [spike benchmarks: D_spike<=#cells*(1-vol)^2=%.2g, Wick_spike=#cells=%.0f, "
              "ell_wick_spike=#l=%.0f]" % (B['nb'] * (1 - B['vol']) ** 2, B['nb'], B['nb']))
        del z
